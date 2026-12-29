#!/usr/bin/env python3
"""Unit & integration tests for the Cloud Reup Localization Pipeline (`reup_pipeline` + `reup_dispatch`).

Runs 100% locally on Windows without FFmpeg/Whisper/VOICEVOX, verifying:
  1. `TimelineMap` subtitle timing scaling with `speed_factor` and `micro_cut` (`0.18s` scene-cut trims)
  2. Anti-blink micro-gap bridging (`<= 0.12s`), overlap prevention, and long Japanese card auto-splitting
  3. Japanese morphological wrapping (`news.jp_wrap`) + inline `**keyword**` multi-color span preservation
  4. Source-to-canvas coordinate & crop math (`cinema_box`, `face_crop_4x3`, `vertical_cover`,
     `crop_bottom_pct` hardsub slicing, and `mask_band` ruler percentage mapping)
  5. Balanced binary-tree FFmpeg `crop_x` expression generation for zero-jitter per-shot YuNet face framing
  6. Contact sheet (`_frames.jpg` ruler & `_sheet.jpg` 3x3) and Skia/Pillow RGBA overlay rendering
  7. Spec schema validation in both `reup_pipeline.py` and stdlib-only `reup_dispatch.py`
"""
from __future__ import annotations

from pathlib import Path
import sys
import tempfile
import unittest

REPO_ROOT = Path(__file__).resolve().parent.parent
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from tools import reup_dispatch, reup_pipeline


class ReupPipelineUnitTests(unittest.TestCase):
    def test_uniform_speed_factor_subtitle_scaling_and_zero_blink(self):
        tl = reup_pipeline.TimelineMap.uniform(duration=104.0, speed_factor=1.04)
        self.assertAlmostEqual(tl.total_out_duration, 100.0, places=4)
        self.assertAlmostEqual(tl.to_output_time(52.0), 50.0, places=4)

        raw_subs = [
            {"start": 1.04, "end": 3.12, "text": "すぐにオペ室を空けてくれ！"},
            # 0.08s gap after scaling (3.00 -> 3.0769s) should bridge cleanly to 0.000s gap (ZERO blink!)
            {"start": 3.20, "end": 6.24, "text": "患者のバイタルが急激に落ちている！"},
        ]
        out_subs = reup_pipeline.prepare_output_subtitles(raw_subs, tl, tl.total_out_duration)
        self.assertEqual(len(out_subs), 2)
        self.assertAlmostEqual(out_subs[0]["start"], 1.0, places=3)
        # Bridged directly to second subtitle's start -> zero 2-frame flicker!
        self.assertAlmostEqual(out_subs[0]["end"], out_subs[1]["start"], places=4)
        self.assertAlmostEqual(out_subs[1]["end"], 6.0, places=3)

    def test_micro_cut_timeline_sync(self):
        # 30s clip with scene cuts at 10.0s and 20.0s, dropping 0.18s before each cut, speed_factor=1.04
        tl = reup_pipeline.TimelineMap.with_micro_cuts(
            duration=30.0,
            cut_times=[10.0, 20.0],
            speed_factor=1.04,
            trim_sec=0.18,
        )
        self.assertTrue(tl.is_monotonic_uniform_speed())
        self.assertEqual(len(tl.segments), 3)
        # Total kept source duration = 30.0 - 2 * 0.18 = 29.64s
        self.assertAlmostEqual(tl.total_out_duration, 29.64 / 1.04, places=4)
        # Timestamp at 15.0s has passed 1 cut (0.18s dropped) -> (15.0 - 0.18) / 1.04
        self.assertAlmostEqual(tl.to_output_time(15.0), (15.0 - 0.18) / 1.04, places=4)
        # Timestamp at 25.0s has passed 2 cuts (0.36s dropped) -> (25.0 - 0.36) / 1.04
        self.assertAlmostEqual(tl.to_output_time(25.0), (25.0 - 0.36) / 1.04, places=4)

    def test_long_japanese_subtitle_auto_split_and_styled_wrapping(self):
        tl = reup_pipeline.TimelineMap.uniform(duration=20.0, speed_factor=1.0)
        long_line = "手術中に突然オペ室を飛び出した研修医のショーンは、誰も気づかなかった致命的な血栓を見抜いていた。"
        subs = reup_pipeline.prepare_output_subtitles(
            [{"start": 1.0, "end": 6.5, "text": long_line}],
            tl,
            out_duration=20.0,
            max_card_chars=26,
        )
        self.assertGreaterEqual(len(subs), 2)
        self.assertEqual("".join(s["text"] for s in subs), long_line)
        # Continuous back-to-back display with zero overlap and zero blink gap
        for prev, nxt in zip(subs, subs[1:]):
            self.assertAlmostEqual(prev["end"], nxt["start"], places=4)

        # Styled wrapping with `**keyword**` accent highlight preserved across BudouX rows
        styled = reup_pipeline.wrap_styled_japanese_rows(
            "誰も信じなかった**天才研修医**が命を救った瞬間",
            base_color="#FFFFFF",
            accent_color="#FFD43B",
            max_rows=2,
            max_chars_one=11,
            target_max_chars=13,
        )
        self.assertEqual(len(styled), 2)
        reconstructed = "".join(seg for row in styled for seg, _ in row)
        self.assertEqual(reconstructed, "誰も信じなかった天才研修医が命を救った瞬間")
        gold_chars = "".join(seg for row in styled for seg, col in row if col == "#FFD43B")
        self.assertEqual(gold_chars, "天才研修医")

    def test_layout_geometry_crop_bottom_and_mask_band_mapping(self):
        # 1. Horizontal 1920x1080 with 12% bottom hardsub sliced off cleanly
        g_box = reup_pipeline.compute_layout_geometry(
            src_w=1920,
            src_h=1080,
            layout="cinema_box",
            edge_crop_factor=1.04,
            crop_bottom_pct=0.12,
        )
        self.assertEqual(g_box.layout, "cinema_box")
        self.assertEqual(g_box.dst_w, 1080)
        self.assertEqual(g_box.dst_h % 2, 0)
        self.assertEqual(g_box.crop_w % 2, 0)
        self.assertEqual(g_box.crop_h % 2, 0)
        # Bottom 12% of 1080 = y >= 950.4 must be excluded from visible crop window!
        self.assertLessEqual(g_box.src_y0 + g_box.crop_h, 952)
        # Safe vertical separation: hook above dst_y, subtitles in lower safe zone
        self.assertGreaterEqual(g_box.dst_y, 480)
        self.assertTrue(1320 <= g_box.default_sub_cy <= 1450)

        # 2. Horizontal 1920x1080 with `face_crop_4x3` (`1080x960` fuller portrait cinema window)
        g_4x3 = reup_pipeline.compute_layout_geometry(
            src_w=1920,
            src_h=1080,
            layout="face_crop_4x3",
            edge_crop_factor=1.04,
        )
        self.assertEqual(g_4x3.layout, "face_crop_4x3")
        self.assertEqual((g_4x3.dst_w, g_4x3.dst_h), (1080, 960))
        self.assertGreaterEqual(g_4x3.dst_y, 370)

        # 3. Vertical 1080x1920 with `edge_crop_factor=1.04` and mid-lower hardsub `mask_band: [0.74, 0.82]`
        g_vert = reup_pipeline.compute_layout_geometry(
            src_w=1080,
            src_h=1920,
            layout="auto",
            edge_crop_factor=1.04,
        )
        self.assertEqual(g_vert.layout, "vertical_cover")
        self.assertEqual((g_vert.dst_w, g_vert.dst_h), (1080, 1920))
        y1_c = g_vert.map_source_ypct_to_canvas(0.74)
        y2_c = g_vert.map_source_ypct_to_canvas(0.82)
        # Accounting for 1.04x center zoom: 0.50 stays at 960, while 0.82 expands slightly below 0.82*1920=1574
        self.assertEqual(g_vert.map_source_ypct_to_canvas(0.50), 960)
        self.assertGreater(y2_c, int(0.82 * 1920))
        self.assertLess(y1_c, y2_c)

    def test_binary_tree_crop_x_expr_and_atempo_chain(self):
        shots = [(float(i * 3), float((i + 1) * 3), 100 + i * 12) for i in range(17)]
        expr = reup_pipeline.build_piecewise_crop_x_expr(shots)
        self.assertIn("if(lt(t,", expr)
        # Max nesting depth for 17 shots must be <= ceil(log2(17)) = 5
        max_depth = 0
        cur_d = 0
        for ch in expr:
            if ch == "(":
                cur_d += 1
                max_depth = max(max_depth, cur_d)
            elif ch == ")":
                cur_d -= 1
        self.assertEqual(cur_d, 0)
        self.assertLessEqual(max_depth, 12)  # 2 parens per level -> <= 6 levels

        self.assertEqual(reup_pipeline.build_atempo_chain(1.0), "anull")
        self.assertIn("atempo=1.04", reup_pipeline.build_atempo_chain(1.04))

    def test_spec_validation_and_visual_render_helpers(self):
        valid_sub = {
            "channel": 1,
            "audio_mode": "sub_vocal",
            "speed_factor": 1.04,
            "hook_lines": ["手術中にオペ室を飛び出した**天才研修医**", "残された患者の命と**衝撃の真実**"],
            "subtitles": [{"start": 0.5, "end": 3.0, "text": "すぐに検査室へ運んでくれ！"}],
        }
        norm = reup_pipeline.validate_and_normalize_spec(valid_sub)
        self.assertEqual(norm["channel"], 1)
        self.assertEqual(norm["bgm_db"], -26.0)
        reup_dispatch.validate_spec_stdlib(valid_sub)

        valid_narr = {
            "channel": 5,
            "audio_mode": "narration",
            "speaker": "aivis:まお/おちつき",
            "narration": ["凍える雪道で動けなくなっていた小さな子犬。"],
        }
        norm_n = reup_pipeline.validate_and_normalize_spec(valid_narr)
        self.assertEqual(norm_n["audio_mode"], "narration")
        reup_dispatch.validate_spec_stdlib(valid_narr)

        with self.assertRaises(ValueError):
            reup_pipeline.validate_and_normalize_spec({"audio_mode": "sub_vocal", "subtitles": []})
        with self.assertRaises(ValueError):
            reup_dispatch.validate_spec_stdlib({"audio_mode": "sub_vocal", "mask_band": [0.85, 0.70], "subtitles": [{"start": 0, "end": 1, "text": "a"}]})

        # Verify static chrome + subtitle RGBA card + ruler contact sheet render cleanly via Pillow
        from PIL import Image

        geom = reup_pipeline.compute_layout_geometry(1920, 1080, layout="face_crop_4x3")
        chrome = reup_pipeline.render_static_chrome_rgba(
            geom=geom,
            hook_lines=norm["hook_lines"],
            hook_accent_color="#FFD43B",
            mask_band_canvas=(1360, 1460),
        )
        self.assertEqual(chrome.size, (1080, 1920))

        font_p = reup_pipeline.resolve_japanese_font("gothic")
        card_buf = reup_pipeline.render_subtitle_strip_card_bytes("患者の**バイタル**が落ちている！", font_p)
        self.assertEqual(len(card_buf), reup_pipeline.SUB_STRIP_W * reup_pipeline.SUB_STRIP_H * 4)

        with tempfile.TemporaryDirectory() as tmp:
            tdir = Path(tmp)
            f0 = tdir / "f0.jpg"
            Image.new("RGB", (1920, 1080), (40, 60, 90)).save(f0, "JPEG")
            ruler_jpg = tdir / "frames.jpg"
            reup_pipeline.build_inspection_contact_sheet([f0, f0, f0, f0], [5.0, 15.0, 25.0, 35.0], 0.0, 1920, 1080, ruler_jpg)
            self.assertTrue(ruler_jpg.is_file() and ruler_jpg.stat().st_size > 10000)

    def test_anti_dedup_non_linear_clips_guard(self):
        # Valid non-linear scrambled micro-clips (< 36% of 300s source, each <= 3.8s, >= 40% non-monotonic)
        good_clips = [
            {"src_start": 210.0, "src_end": 213.0},
            {"src_start": 45.0, "src_end": 48.2},
            {"src_start": 130.0, "src_end": 133.4},
            {"src_start": 28.0, "src_end": 31.0},
            {"src_start": 260.0, "src_end": 263.5},
            {"src_start": 88.0, "src_end": 91.2},
        ]
        res = reup_pipeline.validate_anti_dedup_clips(good_clips, source_duration=300.0)
        self.assertEqual(len(res), 6)
        reup_dispatch.validate_spec_stdlib({"audio_mode": "narration", "narration": ["テスト"], "clips": good_clips})

        # Reject clip > 3.8s
        with self.assertRaises(ValueError):
            reup_pipeline.validate_anti_dedup_clips(
                [{"src_start": 100.0, "src_end": 104.5}, {"src_start": 20.0, "src_end": 23.0}, {"src_start": 80.0, "src_end": 83.0}],
                source_duration=300.0,
            )

        # Reject monotonic linear sequence
        with self.assertRaises(ValueError):
            reup_pipeline.validate_anti_dedup_clips(
                [
                    {"src_start": 10.0, "src_end": 13.0},
                    {"src_start": 13.5, "src_end": 16.5},
                    {"src_start": 17.0, "src_end": 20.0},
                    {"src_start": 20.5, "src_end": 23.5},
                ],
                source_duration=300.0,
            )

        # Reject > 36% total source footage ratio on a 180s source (e.g. 25 clips * 3.0s = 75s = 41.6% > 36%)
        too_much = [
            {"src_start": float((i * 47) % 170), "src_end": float((i * 47) % 170) + 3.0}
            for i in range(25)
        ]
        with self.assertRaises(ValueError):
            reup_pipeline.validate_anti_dedup_clips(too_much, source_duration=180.0)

    def test_beat_locked_frame_exact_voice_to_shot_sync(self):
        # Verify Beat-Locked schema & frame-exact sub-shot allocation (0-frame drift, never overruns src_end!)
        beat_spec = {
            "channel": 4,
            "audio_mode": "narration",
            "beats": [
                {
                    "say": "映画『パラサイト』で9割が見落とした、「階段と匂い」の残酷な伏線。",
                    "shots": [{"src_start": 611.8, "src_end": 614.4}, {"src_start": 555.5, "src_end": 558.3}],
                },
                {
                    "say": "富豪は常に太陽へ向かって階段を上り、貧しい一家は地下へと下り続ける。",
                    "shots": [{"src_start": 476.8, "src_end": 479.5}, {"src_start": 218.2, "src_end": 220.8}],
                },
                {
                    "say": "半地下の家ではトイレさえ一番高い段に置かれ、彼らの低い立場を突きつける。",
                    "shots": [{"src_start": 439.8, "src_end": 442.6}, {"src_start": 522.0, "src_end": 525.0}],
                },
            ],
        }
        norm = reup_pipeline.validate_and_normalize_spec(beat_spec, source_duration=995.0)
        self.assertEqual(len(norm["beats"]), 3)
        reup_dispatch.validate_spec_stdlib(beat_spec)

        # Allocate 133 frames (4.4333s) across 2 narrow 1.8s source windows -> must sum to exact 133 frames AND never exceed src_end!
        segs = reup_pipeline.allocate_beat_subshots(
            [{"src_start": 100.0, "src_end": 101.8}, {"src_start": 50.0, "src_end": 51.8}],
            beat_frames=133,
            trim_start=0.0,
            clip_dur=300.0,
            base_spd=1.04,
            max_clip_sec=3.5,
        )
        self.assertEqual(sum(s.exact_frames or 0 for s in segs), 133)
        self.assertLessEqual(segs[0].src_end, 101.8 + 1e-6)
        self.assertLessEqual(segs[1].src_end, 51.8 + 1e-6)

        # Sample-exact PCM normalizer must preserve exact byte length
        raw_pcm = (b"\x10\x04\xf0\xfb" * 800)  # 1600 samples = 3200 bytes
        norm_pcm = reup_pipeline.normalize_pcm_s16le_exact(raw_pcm)
        self.assertEqual(len(norm_pcm), len(raw_pcm))

    def test_live_motion_guard_rejects_static_slideshow_even_with_single_cut_spike(self):
        from PIL import Image
        import numpy as np

        # 3 frozen frames + 1 cut spike at the end -> median L1 must be ~0.0 (< 1.2) -> caught as static photo!
        still_a = Image.fromarray(np.full((180, 320, 3), 80, dtype=np.uint8))
        still_b = Image.fromarray(np.full((180, 320, 3), 200, dtype=np.uint8))
        med_static = reup_pipeline.compute_frames_median_motion_l1([still_a, still_a, still_a, still_b])
        self.assertLess(med_static, 0.5)

        # 4 genuinely moving frames -> median L1 >> 1.2 -> passes Live-Motion Guard!
        moving = []
        for k in range(4):
            arr = np.zeros((180, 320, 3), dtype=np.uint8)
            x0 = 30 + k * 35
            arr[40:150, x0:x0 + 90, :] = 220
            moving.append(Image.fromarray(arr))
        med_live = reup_pipeline.compute_frames_median_motion_l1(moving)
        self.assertGreater(med_live, 10.0)

        # Tripod dark-lit medium close-up (actor moving in 15% of frame against static dark wall) -> passes >= 1.2!
        tripod = []
        for k in range(4):
            arr = np.full((180, 320, 3), 24, dtype=np.uint8)
            arr[50:140, 120 + k * 4:175 + k * 4, :] = 140
            tripod.append(Image.fromarray(arr))
        self.assertGreater(reup_pipeline.compute_frames_median_motion_l1(tripod), 1.5)


if __name__ == "__main__":
    unittest.main(verbosity=2)
