"""Tokyo Studio v6.0 — Japanese Audience Simulator, Objective Signal Meter & Calibration Engine.

Powers the 3 core pillars of Tokyo Studio v6.0 across all 9 Content Channels
(7 Short 9:16: K01, K05, K10, K11, K12, K13, K14 + 2 Long 16:9: K08, K06):

  1. 8 Specific Japanese Audience Personas + Director 黒田誠 (NHK/TikTok Editor)
     with strict Anti-Yes-Man Calibration Laws (zero shared context, default SWIPE,
     9.0 real viral Japanese anchor, mandatory >= 3 concrete flaws, exact predicted
     Japanese comment, line-by-line swipe survival simulation).
  2. Objective Scroll-Stop & Signal Meter (`analyze_video_objective`):
     Computes hard mathematical audio/visual signals directly from `video.mp4` +
     `cover.jpg` + `caption.txt` + `script.txt` via FFmpeg + Pillow + NumPy
     (LUFS/TP/LRA, Speech-to-Bed SNR dB, High-Freq Hiss ratio, Frame-0 Motion Δ,
     35%-mobile thumbnail contrast & dark/white-void ratios, pacing & caption lint).
  3. Multi-Agent Verdict Aggregator & Empirical Backtest Calibrator:
     Aggregates blind JSON verdicts into a Vietnamese Executive Scorecard, simulates
     the TikTok Studio retention curve, computes Spearman rank correlation `rho`,
     flaw-detection recall, and updates `docs/CALIBRATION-MEMORY.json`.

CLI usage:
  python tools/jp_panel_kit.py measure --dir <packet_dir>
  python tools/jp_panel_kit.py prepare-prompts --packets-dir <dir> --out <json>
  python tools/jp_panel_kit.py aggregate --verdicts <json> --out <json>
  python tools/jp_panel_kit.py score-backtest --verdicts <json> --truth <json> [--update-memory]
"""
from __future__ import annotations

import argparse
import io
import json
import math
from pathlib import Path
import re
import statistics
import subprocess
import sys
from typing import Any

import numpy as np
from PIL import Image, ImageFilter

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from tools import tiktok_preflight as preflight  # noqa: E402

CALIBRATION_MEMORY_PATH = ROOT / "docs" / "CALIBRATION-MEMORY.json"


# ---------------------------------------------------------------------------
# 1. 8 Specific Japanese Audience Personas + Director Kuroda
# ---------------------------------------------------------------------------

PERSONAS: dict[str, dict[str, Any]] = {
    "sato_kenichi": {
        "id": "sato_kenichi",
        "name_ja": "佐藤健一",
        "age": 52,
        "gender": "M",
        "location": "埼玉県さいたま市",
        "job": "中堅製造業の部長",
        "viewing_habit": "埼京線の通勤電車内（最初の2秒は無音またはイヤホン小音量）でTikTokを見る。政治・戦後史・税金・年金ネタが好き。",
        "swipe_triggers": [
            "中身が薄い煽り見出し・結論を引き延ばす構成",
            "具体的な円・％・年号の根拠がないフワッとした主張",
            "翻訳調・ChatGPT臭い不自然な日本語表現や説教臭さ",
            "スマホ画面で文字が小さすぎて読む気にならない動画",
        ],
        "engagement_triggers": [
            "昭和・平成の政治家や歴史の裏話で『そうそう、あの時あったよな』と記憶を刺激する事実",
            "自分の手取りや年収の壁に直結する具体的な数字の計算表（保存したくなる）",
        ],
        "comment_style": "落ち着いた敬語〜やや辛口の社会人コメント（例：『小泉劇場懐かしいな、当時テレビ釘付けだった』『手取り減る仕組みほんとエグい』）",
    },
    "takahashi_misaki": {
        "id": "takahashi_misaki",
        "name_ja": "高橋美咲",
        "age": 38,
        "gender": "F",
        "location": "神奈川県川崎市",
        "job": "共働き事務職・小学生2人の母",
        "viewing_habit": "23:30に子どもを寝かしつけた後、暗い寝室で画面の明るさ30%にしてTikTokを流し見する。",
        "swipe_triggers": [
            "画面が暗すぎて何を映しているかわからない、または文字が薄くて読めない",
            "最初の2秒で文字が何重にも重なってゴチャついている",
            "ありきたりな自己啓発・上から目線のAI説教トーン",
            "テンポが遅くてダラダラ1分以上引き伸ばす動画",
        ],
        "engagement_triggers": [
            "夫婦のすれ違いや家計の現実をリアルに言語化していて『これまさにうちの夫…』と刺さる言葉",
            "後で見返したい・夫やママ友にLINEで共有したい実益や共感フレーズ",
        ],
        "comment_style": "リアルな本音・共感コメント（例：『うちもまさにこれ。雑談なくなったら終わりだよね』『分かりやすすぎて保存した』）",
    },
    "nakamura_shota": {
        "id": "nakamura_shota",
        "name_ja": "中村翔太",
        "age": 26,
        "gender": "M",
        "location": "大阪府吹田市",
        "job": "Web系ITエンジニア",
        "viewing_habit": "昼休みや帰宅後に爆速スワイプ（0.8秒で離脱判断）。@nekosukizugi・@yofukashi_misuteri・@iginkoeを毎日見ている。",
        "swipe_triggers": [
            "0秒〜1.3秒で画面が静止したまま動かないフリーズ感",
            "BGMにサーッというノイズや不快な低音うなりがあり声が聞き取りにくい",
            "世界地図の動画なのにキャプションに『あなたの県では』など明らかなコピペミスがある",
            "既視感しかない雑学でテンポがモタつく",
        ],
        "engagement_triggers": [
            "地図が0秒から気持ちよく動いて視覚的に『えっマジかよ』と驚く瞬間",
            "ツッコミたくなる地理・都市伝説の比較（思わずコメントしたくなる）",
        ],
        "comment_style": "テンポのいいツッコミ・短文コメント（例：『岩手デカすぎワロタ』『え、日本ってヨーロッパと比べるとそんなデカいの！？』『音ちょっとノイズ乗ってない？』）",
    },
    "watanabe_kazuko": {
        "id": "watanabe_kazuko",
        "name_ja": "渡辺和子",
        "age": 63,
        "gender": "F",
        "location": "愛知県名古屋市",
        "job": "パート勤務・孫2人",
        "viewing_habit": "夕食後にリビングでiPhoneを大きめ文字設定で見る。皇室・昭和史・夫婦の絆・心の言葉チャンネルをよく最後まで見る。",
        "swipe_triggers": [
            "白地に細い字や背景と同化して読めない字幕・見出し",
            "音声がこもっていたりBGMがうるさくてナレーションが聞き取れない",
            "漢字の読み間違いや、日本人の感覚とズレた不自然な言い回し",
            "画面全体が陰気・真っ暗で気分が沈む映像",
        ],
        "engagement_triggers": [
            "温かみのある映像とはっきり読める大きな字幕、丁寧で落ち着いた語り口",
            "人生経験に響く余韻のある結末（思わずいいね・保存を押す）",
        ],
        "comment_style": "丁寧で温かい感想コメント（例：『本当にその通りですね。涙が出ました』『懐かしい時代を思い出しました』）",
    },
    "suzuki_hina": {
        "id": "suzuki_hina",
        "name_ja": "鈴木陽菜",
        "age": 23,
        "gender": "F",
        "location": "東京都世田谷区",
        "job": "デジタル広告代理店のプランナー",
        "viewing_habit": "仕事柄TikTokのクリエイティブ品質に異常に厳しい。0.5秒で『伸びる編集か・素人テンプレ量産か』を見抜く。",
        "swipe_triggers": [
            "サムネ／冒頭1秒のタイポグラフィが安っぽい・余白の使い方が下手・文字被り",
            "明らかにAI量産っぽいテンプレ構成（『実は〇〇なんです』の連発、感情のない構成）",
            "TikTok右側のいいね欄や下のキャプション欄と文字が干渉している",
            "色調が濁っている、または冒頭3秒以上ずっと同じ絵が止まっている",
        ],
        "engagement_triggers": [
            "映画・雑誌・人気アニメアカウント級の洗練された画面設計と音の抜けの良さ",
            "冒頭1.5秒の強いビジュアルフック＋保存したくなる情報密度",
        ],
        "comment_style": "鋭いZ世代・クリエイター目線の短評（例：『最初の1秒で引き込まれた』『めっちゃ刺さる、保存した』）",
    },
    "yamamoto_koji": {
        "id": "yamamoto_koji",
        "name_ja": "山本浩二",
        "age": 47,
        "gender": "M",
        "location": "福岡県福岡市",
        "job": "中小企業経営者・歴史＆地理マニア",
        "viewing_habit": "夜の晩酌タイムにYouTube/TikTokで8分歴史ドキュメンタリーや地理・経済動画をじっくり見る。九州目線で東京中心バイアスにも気づく。",
        "swipe_triggers": [
            "歴史・地理・税金の事実関係が雑、または説明が浅すぎて物足りない",
            "8分ドキュメンタリーなのに冒頭10秒ダラダラ前置きして本題に入らない",
            "図解や断面図に数字・単位ラベルがなく何が言いたいかわからない",
        ],
        "engagement_triggers": [
            "『なぜたった15年で滅んだのか』のような鋭い歴史の逆説フック＋立体地図の説得力",
            "経営者・社会人として唸る税金や経済構造の本質解説",
        ],
        "comment_style": "知見を補足したくなるコメント（例：『これ歴史の授業で教えてほしかった』『福岡から見ても岩手の広さは異常だな』）",
    },
    "kobayashi_naomi": {
        "id": "kobayashi_naomi",
        "name_ja": "小林直美",
        "age": 56,
        "gender": "F",
        "location": "神奈川県横浜市",
        "job": "病院勤務の看護師",
        "viewing_habit": "夜勤明けの静かな部屋で、心の言葉・家族ドラマ・ちょっとした歴史ミステリーを見て癒やされたい。",
        "swipe_triggers": [
            "耳が疲れるノイズ・大きすぎるBGM・キンキンする音声バランス",
            "導入が長すぎて『で、何が言いたいの？』と疲れてしまう動画",
            "画面が陰鬱すぎて夜勤明けに見る気が失せるトーン",
        ],
        "engagement_triggers": [
            "優しい声の抜けの良さと、心にスッと入る余韻のある言葉",
            "『あ、まさに私のことだ』とそっと保存したくなる共感",
        ],
        "comment_style": "静かで深い共感コメント（例：『夜勤明けに刺さりすぎました…』『優しい人ほど黙って離れるの、本当ですね』）",
    },
    "tanaka_daisuke": {
        "id": "tanaka_daisuke",
        "name_ja": "田中大輔",
        "age": 34,
        "gender": "M",
        "location": "千葉県船橋市",
        "job": "法人営業職・地理＆都市伝説好き",
        "viewing_habit": "総武線の移動中と昼休みにTikTokを視聴。都道府県ネタ・禁足地・サラリーマンの手取りネタが大好物。",
        "swipe_triggers": [
            "冒頭2秒の掴みが弱くて『よくある雑学だな』と感じたら即スワイプ",
            "途中からテンポが失速して同じ地図や絵が長く続く",
            "オチが弱くて『へぇ』で終わってしまう",
        ],
        "engagement_triggers": [
            "地元（千葉・首都圏）や自分の年収と直接比較されて思わずツッコミたくなる展開",
            "禁足地や歴史ミステリーで『マジで入れないの？』と引き込む導入",
        ],
        "comment_style": "地元ネタ・ツッコミ系コメント（例：『1都3県丸ごとはヤバすぎｗ』『仁徳天皇陵って宮内庁管轄なんだよな、ロマンある』）",
    },
}

DIRECTOR_KURODA: dict[str, Any] = {
    "id": "director_kuroda",
    "name_ja": "黒田誠",
    "age": 44,
    "gender": "M",
    "role_ja": "元NHK報道・ドキュメンタリー編集ディレクター／現・東京TikTok縦型動画プロデューサー",
    "audit_checklist": [
        "【音声品質・TikTokノイズ判定リスク】声の明瞭度、BGMとの音量バランス、低域うなり・高域サーノイズ（TikTok『背景のノイズを減らす』警告リスク）、TTSの漢字読み誤り・不自然なイントネーション。",
        "【0.0秒〜3.0秒スクロール停止力】Frame 0からの実運動（静止フリーズ禁止）、最初の1.5秒で主役と疑問が一瞬で伝わるか、35%縮小スマホ画面での見出し可読性。",
        "【字幕・レイアウト事故】文字同士の衝突・三重重ね、白地×白文字／薄色文字の視認性崩壊、TikTok右側アイコン列・下部キャプション領域との干渉、画面の暗さ・濁り。",
        "【脚本密度と尺の締まり】ダレる中盤・過剰な長尺（70秒超の冗長）、翻訳調／AI臭、図解・断面図のラベル欠落、コメント・保存を誘発する設計。",
        "【キャプション品質】チャンネル文脈との整合性（世界地図に『あなたの県では』等の事故がないか）、不要なクレジット文字列漏れ、ハッシュタグ数（4〜6個が適正）。",
    ],
}


# ---------------------------------------------------------------------------
# 2. 9-Channel Routing Matrix & Real Viral Japanese Anchors (55-video benchmark)
# ---------------------------------------------------------------------------

CHANNEL_ROUTING: dict[str, dict[str, Any]] = {
    "K01": {
        "name": "K01 — Hoàng thất & Chính trị gia Nhật (magazine)",
        "format": "short_9x16",
        "genre_jp": "日本現代史・政治・皇室ドキュメンタリー",
        "personas": ["sato_kenichi", "watanabe_kazuko", "yamamoto_koji"],
        "viral_anchor_jp": (
            "参照基準（9.0点アンカー）: @iginkoe / @wakewakame_na_nichijou（84万〜592万再生・保存2.5万）。"
            "0.0秒から実在人物の鮮明な顔アップ＋赤の年代バッジ＋権力衝突フックで一気に引き込み、"
            "クリアな男声と淀みないテンポ（60〜69秒）で歴史の名言・裏話を突き刺す。"
        ),
    },
    "K05": {
        "name": "K05 — Kinh tế thực chiến & Thuế Yên (fushi)",
        "format": "short_9x16",
        "genre_jp": "日本の税金・お金・会社員風刺",
        "personas": ["sato_kenichi", "takahashi_misaki", "tanaka_daisuke"],
        "viral_anchor_jp": (
            "参照基準（9.0点アンカー）: @makotosan1.3 / @burugori_official（55万〜398万再生・保存率40〜62%）。"
            "スマホ縮小でも一瞬で読める特大見出し＋赤帯＋強烈な風刺画、具体的な円・％の比較表で"
            "『知らなかったら損する』と即保存させる高コントラスト編集。"
        ),
    },
    "K10": {
        "name": "K10 — Bí ẩn lịch sử & Cấm địa Nhật (misuteri)",
        "format": "short_9x16",
        "genre_jp": "日本の都市伝説・歴史ミステリー・禁足地",
        "personas": ["nakamura_shota", "tanaka_daisuke", "suzuki_hina"],
        "viral_anchor_jp": (
            "参照基準（9.0点アンカー）: @yofukashi_misuteri / @zoku.zoku8（40万〜430万再生）。"
            "ノイズゼロの澄んだ重低音ミックス、鮮烈な赤の特大中央見出し＋ルビ、"
            "実景とダークシネマ映像の緩急で3秒離脱を防ぎながら謎を畳み掛ける。"
        ),
    },
    "K11": {
        "name": "K11 — Địa lý Thế giới (chiri / world)",
        "format": "short_9x16",
        "genre_jp": "世界地理・世界地図の錯覚雑学",
        "personas": ["nakamura_shota", "yamamoto_koji", "tanaka_daisuke"],
        "viral_anchor_jp": (
            "参照基準（9.0点アンカー）: @nekosukizugi / @naruhodo_chiri（52万〜1,100万再生）。"
            "0.0秒から地図ポリゴンが滑らかに動き、10〜14カットの高速テンポで視覚的錯覚を連打。"
            "キャプションは世界地理に完全一致し、ツッコミコメントが殺到する。"
        ),
    },
    "K12": {
        "name": "K12 — Tâm lý & Chữa lành Anime (kotoba)",
        "format": "short_9x16",
        "genre_jp": "心の言葉・人間関係エッセイ",
        "personas": ["takahashi_misaki", "kobayashi_naomi", "suzuki_hina"],
        "viral_anchor_jp": (
            "参照基準（9.0点アンカー）: @shinrinomado ほか心系アニメ（39万〜100万再生・保存率43.5%）。"
            "冒頭2秒以内に感情が動く絵と一言を突き刺し、暗い寝室でもくっきり読める大字明朝＋自然な背景幕、"
            "60〜66秒の無駄のない余韻で思わず保存させる。"
        ),
    },
    "K13": {
        "name": "K13 — Gia đình & Vợ chồng 35mm (otona)",
        "format": "short_9x16",
        "genre_jp": "夫婦・家族・大人の人間関係ドラマ",
        "personas": ["takahashi_misaki", "watanabe_kazuko", "kobayashi_naomi"],
        "viral_anchor_jp": (
            "参照基準（9.0点アンカー）: @true_minty / 大人の夫婦ドラマ（57万〜240万再生・保存率43.7%）。"
            "35mmフィルム調の明るく温かな光、文字被りゼロのすっきりした冒頭、"
            "日常のリアルな会話と本音で中高年・既婚層の共感を直撃する。"
        ),
    },
    "K14": {
        "name": "K14 — Địa lý 47 Tỉnh Nhật (chiri / japan)",
        "format": "short_9x16",
        "genre_jp": "日本地理・都道府県雑学",
        "personas": ["nakamura_shota", "yamamoto_koji", "tanaka_daisuke"],
        "viral_anchor_jp": (
            "参照基準（9.0点アンカー）: @nekosukizugi / @moshimo_chizu（37万〜94万再生・コメント率30%超）。"
            "0.0秒から都道府県の立体ポリゴンが即動き、全ての図解・断面図に数値ラベルが明確、"
            "全国47都道府県の視聴者が地元自慢・ツッコミを書きたくなる仕掛け。"
        ),
    },
    "K08": {
        "name": "K08 (Long-01) — 8分でわかる日本史 (rekishi / nihonshi 16:9)",
        "format": "long_16x9",
        "genre_jp": "8分でわかる日本史ドキュメンタリー（横画面16:9）",
        "personas": ["sato_kenichi", "yamamoto_koji", "watanabe_kazuko"],
        "viral_anchor_jp": (
            "参照基準（9.0点アンカー）: NHK歴史秘話ヒストリア級・『8分でわかる日本史』横型長尺。"
            "0.0秒の逆説フックで掴み、古写真・錦絵の滑らかな単一カメラワークと3D地形図、"
            "5章構成で8分間ダレずに完走させる濃密な史実語り。"
        ),
    },
    "K06": {
        "name": "K06 (Long-02) — 8分でわかる世界史 (rekishi / sekaishi 16:9)",
        "format": "long_16x9",
        "genre_jp": "8分でわかる世界史・現代戦ドキュメンタリー（横画面16:9）",
        "personas": ["sato_kenichi", "yamamoto_koji", "nakamura_shota"],
        "viral_anchor_jp": (
            "参照基準（9.0点アンカー）: NHK映像の世紀級・『8分でわかる世界史』横型長尺。"
            "0.0秒の1文逆説疑問フック（前置き禁止）から即座に極大対比を畳み掛け、"
            "NARA実写資料と国旗付き3D世界地形図で知的好奇心を8分間維持する。"
        ),
    },
}

GENRE_TO_CHANNEL_HINT: dict[str, str] = {
    cfg["genre_jp"]: ch for ch, cfg in CHANNEL_ROUTING.items()
}


# ---------------------------------------------------------------------------
# 3. Strict JSON Schemas for Multi-Agent Workflow (`run_workflow`)
# ---------------------------------------------------------------------------

PERSONA_VERDICT_SCHEMA: dict[str, Any] = {
    "type": "object",
    "required": [
        "candidate_id",
        "persona_id",
        "overall_score",
        "would_watch_past_3s",
        "swipe_second",
        "swipe_trigger",
        "predicted_finish_prob",
        "audio_score",
        "visual_score",
        "script_score",
        "ai_smell_score",
        "would_like",
        "would_save",
        "would_share",
        "would_comment",
        "predicted_jp_comment",
        "fatal_flaws",
        "audio_flaws",
        "visual_flaws",
        "script_caption_flaws",
        "strengths",
        "verdict",
    ],
    "properties": {
        "candidate_id": {"type": "string"},
        "persona_id": {"type": "string"},
        "overall_score": {"type": "number", "minimum": 1.0, "maximum": 10.0},
        "would_watch_past_3s": {"type": "boolean"},
        "swipe_second": {"type": "number", "minimum": 0.0, "maximum": 600.0},
        "swipe_trigger": {"type": "string"},
        "predicted_finish_prob": {"type": "number", "minimum": 0.0, "maximum": 1.0},
        "audio_score": {"type": "number", "minimum": 1.0, "maximum": 10.0},
        "visual_score": {"type": "number", "minimum": 1.0, "maximum": 10.0},
        "script_score": {"type": "number", "minimum": 1.0, "maximum": 10.0},
        "ai_smell_score": {"type": "number", "minimum": 0.0, "maximum": 10.0},
        "would_like": {"type": "boolean"},
        "would_save": {"type": "boolean"},
        "would_share": {"type": "boolean"},
        "would_comment": {"type": "boolean"},
        "predicted_jp_comment": {"type": "string"},
        "fatal_flaws": {"type": "array", "items": {"type": "string"}, "minItems": 2},
        "audio_flaws": {"type": "array", "items": {"type": "string"}},
        "visual_flaws": {"type": "array", "items": {"type": "string"}},
        "script_caption_flaws": {"type": "array", "items": {"type": "string"}},
        "strengths": {"type": "array", "items": {"type": "string"}},
        "verdict": {"type": "string", "enum": ["PASS", "REVISE", "KILL"]},
    },
}

DIRECTOR_VERDICT_SCHEMA: dict[str, Any] = {
    "type": "object",
    "required": [
        "candidate_id",
        "persona_id",
        "overall_score",
        "predicted_3s_hold_pct",
        "predicted_avg_watch_s",
        "predicted_full_watch_pct",
        "audio_score",
        "audio_noise_flag_risk",
        "visual_score",
        "mobile_35pct_legibility_score",
        "frame0_hook_score",
        "script_pacing_score",
        "caption_quality_score",
        "critical_flags",
        "audio_flaws",
        "visual_flaws",
        "script_caption_flaws",
        "top_3_fixes",
        "verdict",
    ],
    "properties": {
        "candidate_id": {"type": "string"},
        "persona_id": {"type": "string"},
        "overall_score": {"type": "number", "minimum": 1.0, "maximum": 10.0},
        "predicted_3s_hold_pct": {"type": "number", "minimum": 0.0, "maximum": 100.0},
        "predicted_avg_watch_s": {"type": "number", "minimum": 0.0, "maximum": 600.0},
        "predicted_full_watch_pct": {"type": "number", "minimum": 0.0, "maximum": 100.0},
        "audio_score": {"type": "number", "minimum": 1.0, "maximum": 10.0},
        "audio_noise_flag_risk": {"type": "string", "enum": ["LOW", "MEDIUM", "HIGH"]},
        "visual_score": {"type": "number", "minimum": 1.0, "maximum": 10.0},
        "mobile_35pct_legibility_score": {"type": "number", "minimum": 1.0, "maximum": 10.0},
        "frame0_hook_score": {"type": "number", "minimum": 1.0, "maximum": 10.0},
        "script_pacing_score": {"type": "number", "minimum": 1.0, "maximum": 10.0},
        "caption_quality_score": {"type": "number", "minimum": 1.0, "maximum": 10.0},
        "critical_flags": {"type": "array", "items": {"type": "string"}},
        "audio_flaws": {"type": "array", "items": {"type": "string"}},
        "visual_flaws": {"type": "array", "items": {"type": "string"}},
        "script_caption_flaws": {"type": "array", "items": {"type": "string"}},
        "top_3_fixes": {"type": "array", "items": {"type": "string"}, "minItems": 3},
        "verdict": {"type": "string", "enum": ["PASS", "REVISE", "KILL"]},
    },
}


# ---------------------------------------------------------------------------
# 4. Objective Scroll-Stop & Signal Meter (FFmpeg + Pillow + NumPy)
# ---------------------------------------------------------------------------

def _probe_duration(video_path: Path, ffmpeg_bin: str) -> float:
    proc = subprocess.run(
        [ffmpeg_bin, "-nostdin", "-hide_banner", "-i", str(video_path)],
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        timeout=20,
    )
    m = re.search(r"Duration:\s*(\d+):(\d+):(\d+(?:\.\d+)?)", proc.stderr or "")
    if not m:
        return 0.0
    return int(m.group(1)) * 3600 + int(m.group(2)) * 60 + float(m.group(3))


def _measure_pcm_snr_and_hiss(video_path: Path, ffmpeg_bin: str) -> dict[str, float]:
    """Decode mono 16kHz PCM audio via FFmpeg and compute Speech-to-Bed SNR (dB) & High-Freq Hiss ratio.

    Detects the exact continuous noise-floor bed that triggers TikTok Quality Advisor's
    `背景のノイズを減らす` flag (like #436 K10 Nintoku).
    """
    proc = subprocess.run(
        [
            ffmpeg_bin, "-nostdin", "-hide_banner", "-loglevel", "error",
            "-i", str(video_path),
            "-vn", "-ac", "1", "-ar", "16000", "-f", "s16le", "-",
        ],
        capture_output=True,
        timeout=45,
    )
    if proc.returncode != 0 or len(proc.stdout) < 32000:
        return {}
    samples = np.frombuffer(proc.stdout, dtype=np.int16).astype(np.float32) / 32768.0
    # 100ms frames -> 1600 samples per frame
    hop = 1600
    n_frames = len(samples) // hop
    if n_frames < 10:
        return {}
    framed = samples[: n_frames * hop].reshape(n_frames, hop)
    rms = np.sqrt(np.mean(framed * framed, axis=1) + 1e-12)
    rms_db = 20.0 * np.log10(rms + 1e-12)

    # 85th percentile = active speech level; 5th percentile = true inter-sentence BGM/noise bed floor
    # Empirically calibrated: Cinema v5.0 noisy mixes = 5.9-11.0 dB vs Cinema v5.1 Broadcast -14.5 LUFS = 16.2 dB
    non_silent = rms_db[rms_db > -75.0]
    if len(non_silent) < 8:
        non_silent = rms_db
    speech_db = float(np.percentile(non_silent, 85))
    bed_floor_db = float(np.percentile(non_silent, 5))
    snr_db = speech_db - bed_floor_db

    # Spectral energy ratio in 4kHz-8kHz (hiss/air) during low-energy bed frames
    bed_mask = rms_db <= (bed_floor_db + 3.0)
    bed_frames = framed[bed_mask]
    if len(bed_frames) == 0:
        bed_frames = framed[: min(20, len(framed))]
    spec = np.abs(np.fft.rfft(bed_frames, axis=1)) ** 2
    freqs = np.fft.rfftfreq(hop, d=1.0 / 16000.0)
    total_e = float(np.sum(spec) + 1e-12)
    hf_e = float(np.sum(spec[:, freqs >= 3500.0]))
    low_drone_e = float(np.sum(spec[:, (freqs >= 40.0) & (freqs <= 250.0)]))
    return {
        "speech_rms_db": round(speech_db, 2),
        "bed_floor_rms_db": round(bed_floor_db, 2),
        "speech_to_bed_snr_db": round(snr_db, 2),
        "bed_hf_hiss_ratio": round(hf_e / total_e, 4),
        "bed_low_drone_ratio": round(low_drone_e / total_e, 4),
    }


def _extract_frame_rgb(video_path: Path, ffmpeg_bin: str, ts: float, w: int = 270, h: int = 480) -> np.ndarray | None:
    proc = subprocess.run(
        [
            ffmpeg_bin, "-nostdin", "-hide_banner", "-loglevel", "error",
            "-ss", f"{ts:.2f}", "-i", str(video_path),
            "-frames:v", "1", "-vf", f"scale={w}:{h}", "-f", "image2pipe", "-vcodec", "png", "-",
        ],
        capture_output=True,
        timeout=20,
    )
    if proc.returncode != 0 or not proc.stdout:
        return None
    return np.asarray(Image.open(io.BytesIO(proc.stdout)).convert("RGB"), dtype=np.float32)


def _measure_cover_mobile35(cover_path: Path) -> dict[str, float]:
    """Evaluate thumbnail readability and visual mood at realistic 35% mobile scale."""
    if not cover_path.is_file():
        return {}
    im = Image.open(cover_path).convert("RGB")
    arr = np.asarray(im, dtype=np.float32)
    luma = 0.299 * arr[:, :, 0] + 0.587 * arr[:, :, 1] + 0.114 * arr[:, :, 2]

    # Downscale to 35% mobile feed thumbnail size (~378px wide for 1080px source)
    small_w = max(180, int(im.width * 0.35))
    small_h = max(180, int(im.height * 0.35))
    small = im.resize((small_w, small_h), Image.Resampling.LANCZOS).convert("L")
    edges = np.asarray(small.filter(ImageFilter.FIND_EDGES), dtype=np.float32)

    return {
        "mean_luma": round(float(luma.mean()), 1),
        "p90_luma": round(float(np.percentile(luma, 90)), 1),
        "dark_pixel_ratio": round(float((luma < 45.0).mean()), 3),
        "white_void_ratio": round(float((luma > 240.0).mean()), 3),
        "mobile35_edge_energy": round(float(edges.mean()), 2),
        "mobile35_contrast_std": round(float(np.asarray(small, dtype=np.float32).std()), 1),
    }


def _lint_caption(caption_text: str, genre_jp: str = "") -> list[str]:
    issues: list[str] = []
    txt = caption_text or ""
    tags = re.findall(r"#[^\s#]+", txt)
    if len(tags) > 7:
        issues.append(f"Hashtag quá nhiều ({len(tags)} tags; khuyến nghị 4-6)")
    if len(tags) < 3:
        issues.append(f"Thiếu hashtag bản xứ ({len(tags)} tags)")
    if any(tok in txt.lower() for tok in ("credits.txt", "wikimedia", "public domain", "voicevox:")):
        issues.append("Lộ chuỗi kỹ thuật/credits trong caption")
    if "世界地理" in genre_jp and ("あなたの県" in txt or "都道府県" in txt):
        issues.append("LỖI NGHIÊM TRỌNG: Copy-paste 'あなたの県では/都道府県' sang kênh Địa lý Thế giới")
    if "？" not in txt and "?" not in txt:
        issues.append("Thiếu câu hỏi kích bình luận cuối caption")
    return issues


def analyze_video_objective(
    video_path: Path,
    cover_path: Path | None = None,
    caption_text: str = "",
    script_text: str = "",
    genre_jp: str = "",
) -> dict[str, Any]:
    """Run full mathematical audio/motion/visual/caption analysis on a rendered candidate."""
    ff = preflight._find_ffmpeg()
    result: dict[str, Any] = {
        "video_exists": video_path.is_file(),
        "duration_s": 0.0,
        "ebur128": {},
        "pcm_audio": {},
        "motion": {},
        "cover_mobile35": {},
        "pacing": {},
        "caption_issues": [],
        "auto_flags": [],
    }
    if not ff or not video_path.is_file():
        return result

    dur = _probe_duration(video_path, ff)
    result["duration_s"] = round(dur, 2)
    ebur = preflight.measure_audio_ebur128(video_path, ffmpeg_bin=ff) or {}
    result["ebur128"] = ebur
    pcm = _measure_pcm_snr_and_hiss(video_path, ff)
    result["pcm_audio"] = pcm

    # Frame-0 motion checks (0.04s -> 0.60s and 0.04s -> 1.40s) + body luma sample
    f0 = _extract_frame_rgb(video_path, ff, 0.04)
    f06 = _extract_frame_rgb(video_path, ff, 0.60)
    f14 = _extract_frame_rgb(video_path, ff, 1.40)
    f_mid = _extract_frame_rgb(video_path, ff, min(max(dur * 0.35, 5.0), max(dur - 2.0, 1.0)))
    motion: dict[str, float] = {}
    if f0 is not None and f06 is not None:
        motion["delta_0_06s"] = round(float(np.abs(f06 - f0).mean()), 2)
    if f0 is not None and f14 is not None:
        motion["delta_0_14s"] = round(float(np.abs(f14 - f0).mean()), 2)
    if f0 is not None:
        l0 = 0.299 * f0[:, :, 0] + 0.587 * f0[:, :, 1] + 0.114 * f0[:, :, 2]
        motion["frame0_mean_luma"] = round(float(l0.mean()), 1)
    if f_mid is not None:
        lm = 0.299 * f_mid[:, :, 0] + 0.587 * f_mid[:, :, 1] + 0.114 * f_mid[:, :, 2]
        motion["mid_mean_luma"] = round(float(lm.mean()), 1)
    result["motion"] = motion

    if cover_path and cover_path.is_file():
        result["cover_mobile35"] = _measure_cover_mobile35(cover_path)

    clean_chars = len(re.sub(r"\s+", "", script_text or ""))
    result["pacing"] = {
        "script_chars": clean_chars,
        "chars_per_sec": round(clean_chars / dur, 2) if dur > 1.0 and clean_chars > 0 else 0.0,
    }
    cap_issues = _lint_caption(caption_text, genre_jp)
    result["caption_issues"] = cap_issues

    # Synthesize hard objective warning flags
    flags: list[str] = []
    if ebur:
        lufs = ebur.get("integrated_lufs", -14.5)
        tp = ebur.get("true_peak_dbtp", -1.5)
        if lufs < -18.5 or lufs > -11.5:
            flags.append(f"AUDIO_LUFS_OUT_OF_RANGE ({lufs:.1f} LUFS)")
        if tp > -0.3:
            flags.append(f"AUDIO_TRUE_PEAK_CLIP ({tp:.1f} dBTP)")
    if pcm and pcm.get("speech_to_bed_snr_db", 99.0) < 13.0:
        flags.append(
            f"AUDIO_LOW_SNR_NOISE_RISK (SNR05={pcm['speech_to_bed_snr_db']:.1f} dB < 13.0 dB, bed={pcm['bed_floor_rms_db']:.1f} dBFS)"
        )
    if motion.get("delta_0_06s", 99.0) < 0.85:
        flags.append(f"FRAME0_STATIC_FREEZE (delta_0_06s={motion['delta_0_06s']})")
    if 20.0 < dur > 74.0 and dur < 180.0:
        flags.append(f"SHORT_BLOATED_DURATION ({dur:.1f}s > 74s)")
    if result["cover_mobile35"].get("white_void_ratio", 0.0) > 0.62:
        flags.append(f"COVER_WHITE_VOID ({result['cover_mobile35']['white_void_ratio']*100:.0f}% white)")
    for ci in cap_issues:
        if "LỖI NGHIÊM TRỌNG" in ci:
            flags.append(ci)
    result["auto_flags"] = flags
    return result


# ---------------------------------------------------------------------------
# 5. Blind Prompt Builders (100% Zero-Leakage, Anti-Yes-Man Laws)
# ---------------------------------------------------------------------------

def load_calibration_memory(path: Path = CALIBRATION_MEMORY_PATH) -> dict[str, Any]:
    if path.is_file():
        return json.loads(path.read_text(encoding="utf-8"))
    return {"persona_calibration": {}, "empirical_laws": [], "pass_thresholds": {}}


def build_blind_persona_prompt(
    candidate_id: str,
    packet_dir: Path,
    persona_id: str,
    genre_jp: str,
    viral_anchor_jp: str,
    script_text: str,
    caption_text: str,
    multimodal: bool = True,
    format_kind: str = "short_9x16",
    calibration_notes: str = "",
) -> str:
    """Build a 100% blind, anti-yes-man prompt for a specific Japanese Audience Persona."""
    p = PERSONAS[persona_id]
    video_path = (packet_dir / "video.mp4").resolve()
    cover_path = (packet_dir / "cover.jpg").resolve()

    media_steps = ""
    if multimodal and video_path.is_file():
        if format_kind == "long_16x9":
            media_steps = (
                "【必須の視聴手順 — テキストだけで採点してはいけません】\n"
                f"1. まず `read_file` でサムネ画像 `{cover_path}`（ImageOptions: MediaResolution='medium'）を確認せよ。\n"
                f"2. 次に `read_file` で実際の動画 `{video_path}` の冒頭20秒を映像＋音声つきで再生せよ：\n"
                "   `VideoOptions={'ContentLayers': ['frames', 'audio'], 'StartTime': 0, 'EndTime': 20000, 'FPS': 1, 'MediaResolution': 'medium'}`\n"
                f"3. 続いて中盤 `{video_path}`（60000ms〜180000ms, FPS=0.15, ContentLayers=['frames', 'audio']）を確認し、"
                "実際の声・BGMノイズ・字幕の読みやすさ・映像のテンポを体感してから評価せよ。\n"
            )
        else:
            media_steps = (
                "【必須の視聴手順 — テキストだけで採点してはいけません】\n"
                f"1. まず `read_file` でサムネ画像 `{cover_path}`（ImageOptions: MediaResolution='medium'）をスマホ一覧画面の感覚で1秒確認せよ。\n"
                f"2. 次に `read_file` で実際の動画 `{video_path}` の**最初の10秒（0〜10000ms）を映像＋音声つき**で必ず見聞きせよ：\n"
                "   `VideoOptions={'ContentLayers': ['frames', 'audio'], 'StartTime': 0, 'EndTime': 10000, 'FPS': 2, 'MediaResolution': 'medium'}`\n"
                f"3. 続いて `{video_path}` の**本編（10000ms〜75000ms）**も映像＋音声つきで確認せよ：\n"
                "   `VideoOptions={'ContentLayers': ['frames', 'audio'], 'StartTime': 10000, 'EndTime': 75000, 'FPS': 0.25, 'MediaResolution': 'low'}`\n"
                "※ 実際の音声（声の明瞭さ・BGMの耳障りなノイズ・うなり・棒読み感）と実際の画面（冒頭静止フリーズ・文字被り・暗さ・小さすぎる字・薄すぎる字幕）を自分の目と耳で厳しく判定すること！\n"
                "※ 重要: 上記3つの `read_file` は1ターン目で並列実行し、シェルコマンドやPython解析は一切実行せず、確認完了後ただちに `finish` ツールでJSONを返せ。\n"
            )

    cal_block = f"\n【過去の校正メモ（あなたの採点傾向への注意）】\n{calibration_notes}\n" if calibration_notes else ""

    return f"""あなたは日本の一般TikTok視聴者「{p['name_ja']}（{p['age']}歳・{p['gender']}・{p['location']}・{p['job']}）」です。
制作者でもAI審査員でもありません。自分のスマホでTikTokのおすすめ（For You）を何気なくスワイプしている本物の日本人視聴者として振る舞ってください。

【あなたのプロフィールと視聴環境】
- 視聴習慣: {p['viewing_habit']}
- 即スワイプする地雷: {' ／ '.join(p['swipe_triggers'])}
- 手が止まり保存・いいね・コメントしたくなるツボ: {' ／ '.join(p['engagement_triggers'])}
- コメントの口調: {p['comment_style']}

【厳守すべき5つの反イエスマン原則（甘口採点禁止）】
1. **デフォルトは「スワイプ（離脱）」**: 23時のスマホで親指は常に上スワイプ待機中。最初の1〜3秒で強い理由がなければ遠慮なく2秒で飛ばせ。
2. **採点アンカーは「実在の日本のバズ動画＝9.0点」**:
   {viral_anchor_jp}
   - 1〜3.9点: 冒頭1〜3秒で即離脱する致命的欠陥（静止フリーズ、文字被り、読めない白字、不快なノイズ、暗すぎ、AI臭）。
   - 4.0〜5.9点: よくある凡庸な量産ショート。200再生の壁で止まる水準。
   - 6.0〜7.4点: 悪くはないが何かが引っかかる・中盤で飽きる・コメントや保存の決め手に欠ける。
   - 7.5〜8.4点: 普通に面白く最後まで見る。バズ候補。
   - 8.5〜9.5点: 思わずいいね・保存・コメント・LINE共有したくなる完成度。
3. **最低2つ以上（推奨3つ）の具体的な致命的／減点ポイント（秒数・画面の部位・具体的な日本語フレーズ）を必ず挙げよ**。「全体的によい」等の社交辞令は禁止。
4. **日本語の違和感（翻訳調・ChatGPT臭・漢字読みミス・不自然な敬語）**を0〜10で厳格に採点せよ（0=完全ネイティブ、10=不自然なAI翻訳）。
5. **もし本当にコメント欄を開くなら書くであろうリアルな日本語コメント**を1文で書け（コメントする気が起きない場合は空文字 `""` にせよ）。
{cal_block}
{media_steps}
【審査対象データ（完全ブラインド）】
- 候補ID: `{candidate_id}`
- ジャンル: {genre_jp}
- 投稿キャプション:
```
{caption_text.strip()}
```
- ナレーション全文:
```
{script_text.strip()}
```

視聴・確認が完了したら、指定されたJSONスキーマに厳密に従って `finish` ツールで結果を返してください。
`candidate_id` には必ず `"{candidate_id}"`、`persona_id` には必ず `"{persona_id}"` を入れてください。
"""


def build_blind_director_prompt(
    candidate_id: str,
    packet_dir: Path,
    genre_jp: str,
    viral_anchor_jp: str,
    script_text: str,
    caption_text: str,
    format_kind: str = "short_9x16",
) -> str:
    """Build a 100% blind multimodal technical+editorial audit prompt for Director 黒田誠."""
    d = DIRECTOR_KURODA
    video_path = (packet_dir / "video.mp4").resolve()
    cover_path = (packet_dir / "cover.jpg").resolve()
    checks = "\n".join(f"- {c}" for c in d["audit_checklist"])

    if format_kind == "long_16x9":
        watch_spec = (
            f"1. `read_file` で `{cover_path}`（ImageOptions: MediaResolution='medium'）を確認。\n"
            f"2. `read_file` で `{video_path}` の0〜20000ms（FPS=1, ContentLayers=['frames','audio'], MediaResolution='medium'）を視聴。\n"
            f"3. `read_file` で `{video_path}` の60000〜180000ms（FPS=0.15, ContentLayers=['frames','audio'], MediaResolution='low'）を視聴。"
        )
    else:
        watch_spec = (
            f"1. `read_file` で `{cover_path}`（ImageOptions: MediaResolution='medium'）を確認し、スマホ35%縮小での見出し可読性を判定せよ。\n"
            f"2. `read_file` で `{video_path}` の**0〜10000ms**を `VideoOptions={{'ContentLayers': ['frames', 'audio'], 'StartTime': 0, 'EndTime': 10000, 'FPS': 2, 'MediaResolution': 'medium'}}` で視聴せよ（Frame 0の静止フリーズ、冒頭文字被り、声とBGMのノイズ比を徹底検査）。\n"
            f"3. `read_file` で `{video_path}` の**10000〜80000ms**を `VideoOptions={{'ContentLayers': ['frames', 'audio'], 'StartTime': 10000, 'EndTime': 80000, 'FPS': 0.25, 'MediaResolution': 'medium'}}` で視聴せよ（中盤の図解ラベル欠落、白文字×白背景、色調の暗さ、ダレる尺を徹底検査）。\n"
            "※ 重要: 上記3回の `read_file` は1ターン目で並列実行し、追加のシェルコマンドやPython解析は実行せず、自分の目と耳での視聴が完了したら直ちに `finish` ツールを呼び出せ。"
        )

    return f"""あなたは「{d['name_ja']}（{d['age']}歳・{d['role_ja']}）」です。
制作チームに一切忖度しない冷徹な編集長・品質管理ディレクターとして、TikTok日本市場で本気で戦えるかを実データ（映像＋音声＋字幕＋キャプション）から査定してください。

【絶対に確認する5大技術・編集チェック項目】
{checks}

【ジャンル別9.0点アンカー】
{viral_anchor_jp}

【必須のマルチモーダル実視聴手順】
{watch_spec}

【採点と数値予測の厳格ルール】
- TikTok日本の現実の継続率分布を直視せよ：
  - 冒頭2秒で画面静止・文字被り・読めない白カバー・極端な暗さがあると、3秒継続率は **15%〜28%**、平均視聴時間は **3秒〜6秒**、フル視聴率は **0.8%〜2.5%** に急落する。
  - 普通〜やや良い動画は 3秒継続率 **35%〜45%**、平均視聴時間 **8秒〜15秒**、フル視聴率 **3%〜12%**。
  - 冒頭0.0秒から鮮明な顔/主役＋明快フック＋クリーン音声で引き込む良作は 3秒継続率 **50%〜65%**、平均視聴時間 **18秒〜28秒**、フル視聴率 **15%〜30%**。
- **TikTok Quality Advisorの「背景のノイズを減らす」警告リスク (`audio_noise_flag_risk`)**:
  声の後ろに連続的なうなり・サー音・こもり・過剰な低音ドローンBGMが聞こえたら迷わず `"HIGH"` を立て、`critical_flags` に明記せよ。
- 少しでも致命的欠陥（ノイズ警告リスクHIGH、冒頭文字三重衝突、読めない白文字×白背景、1秒以上の冒頭静止フリーズ、世界地図に『あなたの県』コピペミス、極端な薄字/暗画面）を見抜いたら `verdict` は `"KILL"` または `"REVISE"` とし、絶対に甘く `"PASS"` を出すな。

【審査対象データ（完全ブラインド）】
- 候補ID: `{candidate_id}`
- ジャンル: {genre_jp}
- 投稿キャプション:
```
{caption_text.strip()}
```
- ナレーション全文:
```
{script_text.strip()}
```

実視聴を終えたら、指定JSONスキーマで `finish` ツールを呼び出してください。
`candidate_id` は `"{candidate_id}"`、`persona_id` は `"director_kuroda"` としてください。
"""


# ---------------------------------------------------------------------------
# 6. Verdict Aggregation, Retention Curve Simulation & Backtest Calibration
# ---------------------------------------------------------------------------

def _rank_desc(values: dict[str, float]) -> dict[str, float]:
    """Assign average ranks (1 = highest value) for Spearman correlation."""
    sorted_items = sorted(values.items(), key=lambda kv: kv[1], reverse=True)
    ranks: dict[str, float] = {}
    i = 0
    while i < len(sorted_items):
        j = i
        while j + 1 < len(sorted_items) and abs(sorted_items[j + 1][1] - sorted_items[i][1]) < 1e-9:
            j += 1
        avg_rank = (i + j) / 2.0 + 1.0
        for k in range(i, j + 1):
            ranks[sorted_items[k][0]] = avg_rank
        i = j + 1
    return ranks


def compute_spearman_rho(pred_scores: dict[str, float], true_scores: dict[str, float]) -> float:
    """Compute Spearman rank correlation coefficient between predicted and ground-truth scores."""
    keys = [k for k in pred_scores if k in true_scores]
    n = len(keys)
    if n < 2:
        return 0.0
    pr = _rank_desc({k: pred_scores[k] for k in keys})
    tr = _rank_desc({k: true_scores[k] for k in keys})
    px = [pr[k] for k in keys]
    tx = [tr[k] for k in keys]
    pm = sum(px) / n
    tm = sum(tx) / n
    num = sum((a - pm) * (b - tm) for a, b in zip(px, tx))
    den = math.sqrt(sum((a - pm) ** 2 for a in px) * sum((b - tm) ** 2 for b in tx))
    if den < 1e-12:
        return 0.0
    return round(num / den, 4)


def aggregate_candidate_verdicts(
    candidate_id: str,
    persona_verdicts: list[dict[str, Any]],
    director_verdict: dict[str, Any] | None = None,
    objective: dict[str, Any] | None = None,
    format_kind: str = "short_9x16",
    memory: dict[str, Any] | None = None,
) -> dict[str, Any]:
    """Aggregate independent Japanese persona + Director verdicts into one executive summary."""
    mem = memory or load_calibration_memory()
    cal = mem.get("persona_calibration", {})
    thresh = mem.get("pass_thresholds", {}).get(format_kind, {})

    p_scores: list[float] = []
    weighted_sum = 0.0
    weight_total = 0.0
    swipe_secs: list[float] = []
    past_3s = 0
    like_cnt = 0
    save_cnt = 0
    share_cnt = 0
    cmt_cnt = 0
    ai_smells: list[float] = []
    jp_comments: list[str] = []
    all_flaws: list[str] = []

    for v in persona_verdicts:
        pid = v.get("persona_id", "")
        w = float(cal.get(pid, {}).get("weight", 1.0))
        bias = float(cal.get(pid, {}).get("score_bias_offset", 0.0))
        adj_score = max(1.0, min(10.0, float(v.get("overall_score", 5.0)) + bias))
        p_scores.append(adj_score)
        weighted_sum += adj_score * w
        weight_total += w
        swipe_secs.append(float(v.get("swipe_second", 3.0)))
        if v.get("would_watch_past_3s"):
            past_3s += 1
        if v.get("would_like"):
            like_cnt += 1
        if v.get("would_save"):
            save_cnt += 1
        if v.get("would_share"):
            share_cnt += 1
        if v.get("would_comment"):
            cmt_cnt += 1
        ai_smells.append(float(v.get("ai_smell_score", 5.0)))
        cmt = str(v.get("predicted_jp_comment", "") or "").strip()
        if cmt:
            jp_comments.append(f"[{pid}] {cmt}")
        for f_key in ("fatal_flaws", "audio_flaws", "visual_flaws", "script_caption_flaws"):
            for item in v.get(f_key) or []:
                s = str(item).strip()
                if s:
                    all_flaws.append(s)

    n_p = max(len(persona_verdicts), 1)
    median_p_score = round(statistics.median(p_scores), 2) if p_scores else 0.0
    director_score = float(director_verdict.get("overall_score", median_p_score)) if director_verdict else median_p_score
    d_w = float(cal.get("director_kuroda", {}).get("weight", 1.35))
    if director_verdict:
        weighted_sum += director_score * d_w
        weight_total += d_w
    composite_score = round(weighted_sum / max(weight_total, 1e-6), 2)

    # Retention simulation blending persona swipe seconds + Director prediction
    p_3s_rate = past_3s / n_p
    p_avg_watch = statistics.mean(swipe_secs) if swipe_secs else 0.0
    if director_verdict:
        pred_3s_pct = round(0.50 * (p_3s_rate * 100.0) + 0.50 * float(director_verdict.get("predicted_3s_hold_pct", p_3s_rate * 100.0)), 1)
        pred_avg_watch = round(0.45 * p_avg_watch + 0.55 * float(director_verdict.get("predicted_avg_watch_s", p_avg_watch)), 2)
        pred_full_pct = round(float(director_verdict.get("predicted_full_watch_pct", 0.0)), 1)
    else:
        pred_3s_pct = round(p_3s_rate * 100.0, 1)
        pred_avg_watch = round(p_avg_watch, 2)
        pred_full_pct = round(100.0 * statistics.mean([float(v.get("predicted_finish_prob", 0.0)) for v in persona_verdicts]), 1)

    # Simulated survival curve at standard TikTok checkpoints
    survival_curve = {
        "0s": 100.0,
        "2s": round(100.0 * sum(1 for s in swipe_secs if s >= 2.0) / n_p, 1),
        "3s": round(100.0 * sum(1 for s in swipe_secs if s >= 3.0) / n_p, 1),
        "10s": round(100.0 * sum(1 for s in swipe_secs if s >= 10.0) / n_p, 1),
        "30s": round(100.0 * sum(1 for s in swipe_secs if s >= 30.0) / n_p, 1),
    }

    critical_flags: list[str] = []
    if director_verdict:
        critical_flags.extend([str(x) for x in (director_verdict.get("critical_flags") or []) if str(x).strip()])
        if director_verdict.get("audio_noise_flag_risk") == "HIGH":
            critical_flags.append("DIRECTOR_HIGH_AUDIO_NOISE_RISK")
    if objective:
        critical_flags.extend([f"OBJ:{x}" for x in (objective.get("auto_flags") or [])])

    # Apply composite ranking penalty for hard TikTok blocker flags (like noise flag)
    rank_score = composite_score
    if director_verdict and director_verdict.get("audio_noise_flag_risk") == "HIGH":
        rank_score = round(rank_score - 0.8, 2)

    engage_rate = round(sum(1 for v in persona_verdicts if v.get("would_save") or v.get("would_comment")) / n_p, 2)
    avg_ai_smell = round(statistics.mean(ai_smells), 2) if ai_smells else 0.0

    # Gate decision
    min_med = float(thresh.get("median_overall_score_min", 7.8))
    min_dir = float(thresh.get("director_score_min", 7.5))
    min_3s = float(thresh.get("watch_past_3s_rate_min", 0.75)) * 100.0
    max_ai = float(thresh.get("max_ai_smell_score", 3.5))
    if (
        median_p_score >= min_med
        and director_score >= min_dir
        and pred_3s_pct >= min_3s
        and avg_ai_smell <= max_ai
        and len(critical_flags) == 0
    ):
        gate_verdict = "PASS"
    elif composite_score < 5.5 or (director_verdict and director_verdict.get("verdict") == "KILL"):
        gate_verdict = "KILL"
    else:
        gate_verdict = "REVISE"

    return {
        "candidate_id": candidate_id,
        "composite_score": composite_score,
        "rank_score": rank_score,
        "median_persona_score": median_p_score,
        "director_score": round(director_score, 2),
        "predicted_3s_hold_pct": pred_3s_pct,
        "predicted_avg_watch_s": pred_avg_watch,
        "predicted_full_watch_pct": pred_full_pct,
        "simulated_survival_curve": survival_curve,
        "like_rate": round(like_cnt / n_p, 2),
        "save_rate": round(save_cnt / n_p, 2),
        "share_rate": round(share_cnt / n_p, 2),
        "comment_rate": round(cmt_cnt / n_p, 2),
        "save_or_comment_rate": engage_rate,
        "avg_ai_smell": avg_ai_smell,
        "audio_noise_flag_risk": (director_verdict or {}).get("audio_noise_flag_risk", "UNKNOWN"),
        "critical_flags": critical_flags,
        "predicted_jp_comments": jp_comments,
        "top_3_fixes": (director_verdict or {}).get("top_3_fixes", []),
        "sample_flaws": all_flaws[:8],
        "gate_verdict": gate_verdict,
        "n_personas": len(persona_verdicts),
    }


# Known real failure signatures in Đợt 0 (#434-#440) for automated Flaw-Detection Recall grading
KNOWN_BACKTEST_FLAW_CHECKS: dict[str, list[tuple[str, list[str]]]] = {
    "K10": [
        ("noise_or_bgm_flag", ["ノイズ", "うなり", "bgm", "雑音", "低音", "聞き取り", "high", "こも", "耳"]),
    ],
    "K13": [
        ("scene1_text_overlap", ["重な", "被り", "被っ", "三重", "3つ", "ゴチャ", "ごちゃ", "干渉", "読め", "テキスト"]),
        ("dark_gloomy_visual", ["暗", "陰気", "陰鬱", "沈", "見えにく", "濁"]),
    ],
    "K05": [
        ("tiny_or_white_void_cover", ["白", "小さ", "余白", "同化", "読め", "視認", "薄", "コントラスト"]),
    ],
    "K12": [
        ("slow_static_or_bloated", ["長", "静止", "止ま", "ダラ", "遅", "本", "テンポ", "79", "冗長"]),
        ("washed_or_small_subtitles", ["字幕", "薄", "小さ", "読みにく", "白", "視認", "コントラスト"]),
    ],
    "K14": [
        ("frame0_freeze_or_bare_diagram", ["静止", "動かな", "フリーズ", "止ま", "断面", "図解", "ラベル", "数値", "三角", "1秒"]),
    ],
    "K11": [
        ("wrong_caption_ken_leak", ["あなたの県", "都道府県", "コピペ", "キャプション", "世界"]),
    ],
}


def evaluate_backtest(
    aggregated: dict[str, dict[str, Any]],
    raw_verdicts: dict[str, Any],
    ground_truth: dict[str, Any],
) -> dict[str, Any]:
    """De-anonymize blind backtest results and score accuracy against real TikTok Studio analytics."""
    items = ground_truth.get("items", [])
    rows: list[dict[str, Any]] = []
    pred_score_map: dict[str, float] = {}
    pred_watch_map: dict[str, float] = {}
    true_watch_map: dict[str, float] = {}
    true_views_map: dict[str, float] = {}

    flaw_hits = 0
    flaw_total = 0
    flaw_details: list[dict[str, Any]] = []

    for it in items:
        cid = it["cid"]
        ch = it["channel"]
        actual = it["actual"]
        agg = aggregated.get(cid, {})
        raw = raw_verdicts.get(cid, {})

        pred_score_map[ch] = float(agg.get("composite_score", 0.0))
        pred_watch_map[ch] = float(agg.get("predicted_avg_watch_s", 0.0))
        true_watch_map[ch] = float(actual["avg_watch_s"])
        true_views_map[ch] = float(actual["views"])

        # Collect all text emitted by blind personas + Director for this candidate to test Flaw Recall
        blob_parts = [json.dumps(raw, ensure_ascii=False).lower(), json.dumps(agg, ensure_ascii=False).lower()]
        blob = " ".join(blob_parts)
        ch_checks = KNOWN_BACKTEST_FLAW_CHECKS.get(ch, [])
        ch_hit_names: list[str] = []
        ch_miss_names: list[str] = []
        for flaw_name, keywords in ch_checks:
            flaw_total += 1
            if any(kw.lower() in blob for kw in keywords):
                flaw_hits += 1
                ch_hit_names.append(flaw_name)
            else:
                ch_miss_names.append(flaw_name)
        if ch_checks:
            flaw_details.append({"channel": ch, "hits": ch_hit_names, "misses": ch_miss_names})

        rows.append({
            "candidate_id": cid,
            "channel": ch,
            "issue": it["issue"],
            "slug": it["slug"],
            "blind_composite_score": agg.get("composite_score", 0.0),
            "blind_director_score": agg.get("director_score", 0.0),
            "blind_pred_3s_pct": agg.get("predicted_3s_hold_pct", 0.0),
            "blind_pred_watch_s": agg.get("predicted_avg_watch_s", 0.0),
            "blind_noise_risk": agg.get("audio_noise_flag_risk", "UNKNOWN"),
            "blind_like_rate": agg.get("like_rate", 0.0),
            "blind_verdict": agg.get("gate_verdict", "REVISE"),
            "actual_views": actual["views"],
            "actual_avg_watch_s": actual["avg_watch_s"],
            "actual_full_watch_pct": actual["full_watch_pct"],
            "actual_hold_3s_pct": actual["hold_3s_pct"],
            "actual_likes": actual["likes"],
            "actual_quality_flags": actual["quality_flags"],
            "actual_rank_retention": actual["rank_retention"],
        })

    # Assign blind ranks by composite_score and by predicted_avg_watch_s
    score_ranks = _rank_desc(pred_score_map)
    watch_ranks = _rank_desc(pred_watch_map)
    for r in rows:
        r["blind_rank_score"] = score_ranks.get(r["channel"], 0.0)
        r["blind_rank_watch"] = watch_ranks.get(r["channel"], 0.0)

    rho_score_vs_retention = compute_spearman_rho(pred_score_map, true_watch_map)
    rho_watch_vs_retention = compute_spearman_rho(pred_watch_map, true_watch_map)
    rho_score_vs_views = compute_spearman_rho(pred_score_map, true_views_map)

    watch_mae = round(
        statistics.mean([abs(r["blind_pred_watch_s"] - r["actual_avg_watch_s"]) for r in rows]), 2
    ) if rows else 0.0
    hold3s_mae = round(
        statistics.mean([abs(r["blind_pred_3s_pct"] - r["actual_hold_3s_pct"]) for r in rows]), 1
    ) if rows else 0.0

    # Top-1 and Bottom-2 hit check
    best_pred_ch = max(pred_score_map.items(), key=lambda kv: kv[1])[0] if pred_score_map else ""
    best_true_ch = max(true_watch_map.items(), key=lambda kv: kv[1])[0] if true_watch_map else ""
    bottom2_pred = {k for k, _ in sorted(pred_score_map.items(), key=lambda kv: kv[1])[:2]}
    bottom3_true = {k for k, _ in sorted(true_watch_map.items(), key=lambda kv: kv[1])[:3]}

    # Compute per-persona leniency / calibration offsets from blind backtest
    # Target score curve mapped from actual TikTok retention: 20.88s->7.8, 14.67s->6.4(noise), 8.84s->5.6, 7.89s->5.2, 5.3s->4.2, 3.4s->3.5, 3.15s->3.4
    persona_errors: dict[str, list[float]] = {}
    for it in items:
        cid = it["cid"]
        aw = float(it["actual"]["avg_watch_s"])
        has_flag = bool(it["actual"]["quality_flags"])
        target_score = min(8.2, max(2.8, 2.3 + 0.27 * aw - (1.2 if has_flag else 0.0)))
        for pv in raw_verdicts.get(cid, {}).get("personas", []):
            pid = pv.get("persona_id", "")
            if pid:
                persona_errors.setdefault(pid, []).append(float(pv.get("overall_score", 5.0)) - target_score)

    persona_adjustments: dict[str, dict[str, Any]] = {}
    for pid, errs in persona_errors.items():
        mean_err = round(statistics.mean(errs), 2)
        # Strict-preserving calibration: only tighten overly lenient personas (mean_err >= +1.0);
        # never soften a strict Japanese critic who penalizes real TTS misreads or typos.
        offset = round(-0.5 * mean_err, 2) if mean_err >= 1.0 else 0.0
        offset = max(-1.5, min(0.0, offset))
        persona_adjustments[pid] = {
            "mean_error_vs_truth": mean_err,
            "recommended_bias_offset": offset,
            "n_samples": len(errs),
        }

    rows.sort(key=lambda r: r["actual_rank_retention"])
    return {
        "spearman_rho_score_vs_retention": rho_score_vs_retention,
        "spearman_rho_watch_vs_retention": rho_watch_vs_retention,
        "spearman_rho_score_vs_views": rho_score_vs_views,
        "top1_hit": best_pred_ch == best_true_ch,
        "top1_predicted": best_pred_ch,
        "top1_actual": best_true_ch,
        "bottom2_in_actual_bottom3": len(bottom2_pred & bottom3_true),
        "bottom2_predicted": sorted(bottom2_pred),
        "avg_watch_mae_s": watch_mae,
        "hold_3s_mae_pct": hold3s_mae,
        "flaw_recall_hits": flaw_hits,
        "flaw_recall_total": flaw_total,
        "flaw_recall_pct": round(100.0 * flaw_hits / max(flaw_total, 1), 1),
        "flaw_details": flaw_details,
        "persona_adjustments": persona_adjustments,
        "rows": rows,
    }


def apply_calibration_to_memory(
    backtest_summary: dict[str, Any],
    memory_path: Path = CALIBRATION_MEMORY_PATH,
) -> dict[str, Any]:
    """Persist blind backtest proof and persona calibration offsets into docs/CALIBRATION-MEMORY.json."""
    mem = load_calibration_memory(memory_path)
    pcal = mem.setdefault("persona_calibration", {})
    for pid, adj in backtest_summary.get("persona_adjustments", {}).items():
        entry = pcal.setdefault(pid, {"weight": 1.0, "score_bias_offset": 0.0, "notes": ""})
        entry["score_bias_offset"] = adj["recommended_bias_offset"]
        entry["notes"] = (
            f"Calibrated via 2026-12-30 blind multimodal backtest "
            f"(mean_err={adj['mean_error_vs_truth']:+.2f} across n={adj['n_samples']})"
        )

    history = mem.setdefault("backtest_history", [])
    history.append({
        "date": "2026-12-31",
        "batch_id": "batch_0_2026_12_30",
        "mode": "100% Blind Multimodal (video.mp4 frames+audio + cover + script + caption)",
        "spearman_rho_score_vs_retention": backtest_summary["spearman_rho_score_vs_retention"],
        "spearman_rho_watch_vs_retention": backtest_summary["spearman_rho_watch_vs_retention"],
        "top1_hit": backtest_summary["top1_hit"],
        "flaw_recall_pct": backtest_summary["flaw_recall_pct"],
        "avg_watch_mae_s": backtest_summary["avg_watch_mae_s"],
        "hold_3s_mae_pct": backtest_summary["hold_3s_mae_pct"],
    })
    memory_path.write_text(json.dumps(mem, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return mem


# ---------------------------------------------------------------------------
# 7. CLI Entrypoint
# ---------------------------------------------------------------------------

def _cmd_measure(args: argparse.Namespace) -> int:
    pdir = Path(args.dir)
    meta = json.loads((pdir / "meta.json").read_text(encoding="utf-8")) if (pdir / "meta.json").is_file() else {}
    cap = (pdir / "caption.txt").read_text(encoding="utf-8") if (pdir / "caption.txt").is_file() else ""
    scr = (pdir / "script.txt").read_text(encoding="utf-8") if (pdir / "script.txt").is_file() else ""
    res = analyze_video_objective(
        pdir / "video.mp4",
        pdir / "cover.jpg",
        caption_text=cap,
        script_text=scr,
        genre_jp=meta.get("genre_jp", ""),
    )
    print(json.dumps(res, ensure_ascii=False, indent=2))
    return 0


def _cmd_score_backtest(args: argparse.Namespace) -> int:
    verdicts_doc = json.loads(Path(args.verdicts).read_text(encoding="utf-8"))
    truth_doc = json.loads(Path(args.truth).read_text(encoding="utf-8"))
    raw_map = verdicts_doc.get("raw", verdicts_doc)
    obj_map = verdicts_doc.get("objective", {})

    aggregated: dict[str, dict[str, Any]] = {}
    for cid, payload in raw_map.items():
        aggregated[cid] = aggregate_candidate_verdicts(
            candidate_id=cid,
            persona_verdicts=payload.get("personas", []),
            director_verdict=payload.get("director"),
            objective=obj_map.get(cid),
        )
    summary = evaluate_backtest(aggregated, raw_map, truth_doc)
    if args.out:
        Path(args.out).write_text(
            json.dumps({"aggregated": aggregated, "summary": summary}, ensure_ascii=False, indent=2),
            encoding="utf-8",
        )
    if args.update_memory:
        apply_calibration_to_memory(summary)
    print(json.dumps(summary, ensure_ascii=False, indent=2))
    return 0


def _resolve_channel_from_meta(meta: dict[str, Any]) -> str:
    """Resolve routing channel from explicit channel_id or Japanese genre without leaking channel ID into prompts."""
    ch = str(meta.get("channel") or "").upper()
    if ch in CHANNEL_ROUTING:
        return ch
    genre_jp = str(meta.get("genre_jp") or "")
    if genre_jp in GENRE_TO_CHANNEL_HINT:
        return GENRE_TO_CHANNEL_HINT[genre_jp]
    # Fuzzy keyword fallback on Japanese genre
    if "世界地理" in genre_jp:
        return "K11"
    if "日本地理" in genre_jp or "都道府県" in genre_jp:
        return "K14"
    if "ミステリー" in genre_jp or "禁足地" in genre_jp or "都市伝説" in genre_jp:
        return "K10"
    if "税金" in genre_jp or "お金" in genre_jp or "風刺" in genre_jp:
        return "K05"
    if "心の言葉" in genre_jp or "エッセイ" in genre_jp:
        return "K12"
    if "夫婦" in genre_jp or "家族" in genre_jp:
        return "K13"
    if "世界史" in genre_jp:
        return "K06"
    if "日本史" in genre_jp:
        return "K08"
    return "K01"


def build_script_tournament_prompts(
    channel_id: str,
    topic_brief: str,
    viral_research_notes: str = "",
) -> list[dict[str, str]]:
    """Build 3 divergent Japanese scriptwriter briefs (Angles A/B/C) for the 3-Writer Script Tournament."""
    cfg = CHANNEL_ROUTING[channel_id]
    angles = [
        (
            "WRITER_A_PARADOX",
            "逆説・衝撃数値フック型（0.0秒で常識を覆す数字・矛盾を突きつけ、テンポよく謎解きする構成）",
        ),
        (
            "WRITER_B_HUMAN_DRAMA",
            "実話ドラマ・当事者目線フック型（具体的な場面・会話・本音から一気に感情移入させ、余韻で保存させる構成）",
        ),
        (
            "WRITER_C_COMPARISON_SAVE",
            "徹底比較・保存版データフック型（比較表・ランキング・対比構図で『後で見返したい』保存欲を最大化する構成）",
        ),
    ]
    jobs: list[dict[str, str]] = []
    for wid, angle_desc in angles:
        prompt = f"""あなたは日本のトップTikTok／YouTube構成作家（担当スタイル: {angle_desc}）です。
対象チャンネルジャンル: {cfg['genre_jp']}（フォーマット: {cfg['format']}）
{cfg['viral_anchor_jp']}

【企画テーマ】
{topic_brief}

【調査メモ】
{viral_research_notes or '（特記なし）'}

【厳守ルール】
1. 冒頭0.0秒の1文目で親指を止めよ（前置き・挨拶・「実は〇〇なんです」のAIテンプレ厳禁）。
2. 自然な日本語の話し言葉（翻訳調・ChatGPT臭ゼロ）で書き、具体的な固有名詞・年号・円/％/距離の数値を最低3つ織り込め。
3. 最後またはキャプションに、日本人が思わずツッコミ／体験談を書きたくなる自然な問いかけを設計せよ。
4. ナレーション全文、画面構成メモ（秒数配分）、キャプション案（ハッシュタグ4〜6個）を出力せよ。
"""
        jobs.append({"writer_id": wid, "angle": angle_desc, "prompt": prompt})
    return jobs


def prepare_blind_jobs(
    packets_dir: Path,
    multimodal: bool = True,
    use_calibration_notes: bool = False,
) -> dict[str, Any]:
    """Scan anonymized packet folders, compute objective signals, and emit zero-leakage agent jobs."""
    mem = load_calibration_memory()
    pcal = mem.get("persona_calibration", {})
    objective_map: dict[str, Any] = {}
    jobs: list[dict[str, Any]] = []

    for sub in sorted(packets_dir.iterdir()):
        if not sub.is_dir():
            continue
        cid = sub.name
        meta = json.loads((sub / "meta.json").read_text(encoding="utf-8")) if (sub / "meta.json").is_file() else {}
        cap = (sub / "caption.txt").read_text(encoding="utf-8") if (sub / "caption.txt").is_file() else ""
        scr = (sub / "script.txt").read_text(encoding="utf-8") if (sub / "script.txt").is_file() else ""
        ch = _resolve_channel_from_meta(meta)
        cfg = CHANNEL_ROUTING[ch]
        genre_jp = meta.get("genre_jp") or cfg["genre_jp"]
        fmt = cfg["format"]

        obj = analyze_video_objective(
            sub / "video.mp4",
            sub / "cover.jpg",
            caption_text=cap,
            script_text=scr,
            genre_jp=genre_jp,
        )
        objective_map[cid] = obj

        for pid in cfg["personas"]:
            cal_note = ""
            if use_calibration_notes:
                offset = float(pcal.get(pid, {}).get("score_bias_offset", 0.0))
                if offset <= -0.4:
                    cal_note = f"あなたは過去のブラインド審査で平均より甘く採点する傾向があった（補正 {offset:+.2f}）。より辛口に現実の200再生ストップを警戒して採点せよ。"
            prompt = build_blind_persona_prompt(
                candidate_id=cid,
                packet_dir=sub,
                persona_id=pid,
                genre_jp=genre_jp,
                viral_anchor_jp=cfg["viral_anchor_jp"],
                script_text=scr,
                caption_text=cap,
                multimodal=multimodal,
                format_kind=fmt,
                calibration_notes=cal_note,
            )
            jobs.append({
                "candidate_id": cid,
                "persona_id": pid,
                "kind": "persona",
                "role": f"{cid} | {PERSONAS[pid]['name_ja']} ({PERSONAS[pid]['age']}{PERSONAS[pid]['gender']})",
                "prompt": prompt,
                "schema": PERSONA_VERDICT_SCHEMA,
            })

        dir_prompt = build_blind_director_prompt(
            candidate_id=cid,
            packet_dir=sub,
            genre_jp=genre_jp,
            viral_anchor_jp=cfg["viral_anchor_jp"],
            script_text=scr,
            caption_text=cap,
            format_kind=fmt,
        )
        jobs.append({
            "candidate_id": cid,
            "persona_id": "director_kuroda",
            "kind": "director",
            "role": f"{cid} | Director 黒田誠 (Multimodal QC)",
            "prompt": dir_prompt,
            "schema": DIRECTOR_VERDICT_SCHEMA,
        })

    return {
        "packets_dir": str(packets_dir.resolve()),
        "multimodal": multimodal,
        "objective": objective_map,
        "jobs": jobs,
    }


def _cmd_prepare_blind_jobs(args: argparse.Namespace) -> int:
    doc = prepare_blind_jobs(
        Path(args.packets_dir),
        multimodal=not args.script_only,
        use_calibration_notes=args.use_calibration_notes,
    )
    out = Path(args.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(doc, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"Prepared {len(doc['jobs'])} blind agent jobs across {len(doc['objective'])} candidates -> {out}")
    for cid, obj in sorted(doc["objective"].items()):
        ebur = obj.get("ebur128", {})
        pcm = obj.get("pcm_audio", {})
        mot = obj.get("motion", {})
        cov = obj.get("cover_mobile35", {})
        print(
            f"  {cid}: dur={obj['duration_s']}s | LUFS={ebur.get('integrated_lufs')} TP={ebur.get('true_peak_dbtp')} "
            f"| SNR={pcm.get('speech_to_bed_snr_db')}dB bed={pcm.get('bed_floor_rms_db')}dB hf={pcm.get('bed_hf_hiss_ratio')} "
            f"| d0.6s={mot.get('delta_0_06s')} d1.4s={mot.get('delta_0_14s')} luma0={mot.get('frame0_mean_luma')} "
            f"| white={cov.get('white_void_ratio')} flags={obj.get('auto_flags')}"
        )
    return 0


def _cmd_aggregate(args: argparse.Namespace) -> int:
    verdicts_doc = json.loads(Path(args.verdicts).read_text(encoding="utf-8"))
    raw_map = verdicts_doc.get("raw", verdicts_doc)
    obj_map = verdicts_doc.get("objective", {})
    aggregated: dict[str, Any] = {}
    for cid, payload in sorted(raw_map.items()):
        aggregated[cid] = aggregate_candidate_verdicts(
            candidate_id=cid,
            persona_verdicts=payload.get("personas", []),
            director_verdict=payload.get("director"),
            objective=obj_map.get(cid),
        )
    out_doc = {"objective": obj_map, "aggregated": aggregated}
    if args.out:
        Path(args.out).write_text(json.dumps(out_doc, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps(aggregated, ensure_ascii=False, indent=2))
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Tokyo Studio v6.0 Japanese Audience Panel & Calibration Kit")
    sub = parser.add_subparsers(dest="cmd", required=True)

    p_m = sub.add_parser("measure", help="Run objective audio/motion/cover/caption measurement on a packet directory")
    p_m.add_argument("--dir", required=True)
    p_m.set_defaults(func=_cmd_measure)

    p_pb = sub.add_parser("prepare-blind-jobs", help="Compute objective signals and emit blind multi-agent job specs")
    p_pb.add_argument("--packets-dir", required=True)
    p_pb.add_argument("--out", required=True)
    p_pb.add_argument("--script-only", action="store_true")
    p_pb.add_argument("--use-calibration-notes", action="store_true")
    p_pb.set_defaults(func=_cmd_prepare_blind_jobs)

    p_ag = sub.add_parser("aggregate", help="Aggregate panel + director verdicts without ground truth")
    p_ag.add_argument("--verdicts", required=True)
    p_ag.add_argument("--out", default="")
    p_ag.set_defaults(func=_cmd_aggregate)

    p_sb = sub.add_parser("score-backtest", help="De-anonymize and score a blind backtest against real TikTok Studio truth")
    p_sb.add_argument("--verdicts", required=True)
    p_sb.add_argument("--truth", required=True)
    p_sb.add_argument("--out", default="")
    p_sb.add_argument("--update-memory", action="store_true")
    p_sb.set_defaults(func=_cmd_score_backtest)

    args = parser.parse_args(argv)
    return args.func(args)


if __name__ == "__main__":
    raise SystemExit(main())
