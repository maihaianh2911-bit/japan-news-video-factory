"""Render vertical news video with timed Japanese captions and stable motion."""
from dataclasses import dataclass, replace
from functools import lru_cache
import math
import os
from pathlib import Path
import re
import subprocess

import budoux
from PIL import Image, ImageChops, ImageColor, ImageDraw, ImageEnhance, ImageFilter, ImageFont, ImageOps

from .clips import WARN as CLIP_WARN, close_all as close_clips
from . import faces
from .edits import AUTO_CUT, CUTS, MOVES, edit_list
from .enhance import SOFT, sharp
from .story import VOICE_CREDIT, japanese_date

W, H, FPS = 1080, 1920, 30
# GitHub refuses a file over 100 MB on the renders branch: the video is kept under about 90 MB. Up to about
# 1 min 50 s it gets the full quality (6 Mbit/s at most); a longer one gets a lower bitrate instead of failing.
SIZE_BUDGET, MAX_VIDEO_KBPS, AUDIO_KBPS = 88_000_000, 11000, 160
FONT = "/usr/share/fonts/opentype/noto/Noto{}CJK"
WHITE, PAPER, INK = "#ffffff", "#f6f3ec", "#142232"
NAVY, MUTED, RED, GOLD = "#132133", "#99a9bb", "#b91835", "#ffda76"


@dataclass(frozen=True)
class Style:
    """Colours and typeface of the frame. "news": dark blue TV-news frame; "paper": pale yellow old newspaper."""
    family: str = "Sans"
    background: str = NAVY
    text: str = WHITE          # headline and evidence on a picture scene
    muted: str = MUTED         # date, source, credits
    accent: str = RED          # top bar, line under the picture, kicker
    tag: str = "#33475e"       # scene label
    tag_text: str = WHITE
    photo_bed: str = "#29394a"
    photo_tag: str = NAVY      # 資料写真 over the picture
    photo_tag_text: str = WHITE
    value: str = GOLD          # big figure on a picture scene
    card: str = PAPER
    card_ink: str = INK
    card_muted: str = "#5d6671"
    rule: str = "#506075"
    caption_box: str = "#0b1421"   # "" = no box: the caption is printed on the page
    caption_text: str = WHITE
    grain: bool = False
    layout: str = "news"           # "news": picture in the upper part; "story": a large picture with the text on it
    series: bool = False           # "jiken": the kicker is the series title, printed above the masthead (the case)
    square: bool = False           # "square": the "band" frame with the picture in a 1:1 square and a long title on top
    retro: bool = False            # "showa": the "nazo" frame with plain pictures, gothic captions, a picture chapter card
    drama: bool = False            # "sengoku": full-bleed plain picture, centered gothic hook (red keywords) & yellow-keyword captions
    shinen: bool = False           # "shinen": full-bleed archive frame (3選 & single-mystery hook + ① card on bright picture)
    dagashi: bool = False          # "dagashi": warm 1970s Showa anime illustration frame (yellow/white hook + ordinal highlights)
    omotenashi: bool = False       # "omotenashi": full-bleed Japan street-photo frame (red 「…」 quote hook + yellow-keyword captions)
    mochi: bool = False            # "mochi": pure white page, bold black masthead, 920x920 rounded 1:1 square & dark captions
    talk: str = ""                 # "bbs" / "2ch": a board that fills post by post (news/talk.py); "xpost": a long
    #                                post that fills sentence by sentence (news/xpost.py)
    countdown: bool = False        # "countdown": the "sengoku" frame with a clock counting down at the top
    kiroku: bool = False           # "kiroku": channel 6's calm documentary (a year tag, a red label, a dark caption box)
    uchu: bool = False             # "uchu": channel 4's space explainer (a starfield, the planet whole, a big label on top)
    fushi: bool = False            # "fushi": channel 14's harsh truths over drawn Showa caricatures (a white cover, glowing captions)
    meiga: bool = False            # "meiga": channel 14's historical painting frame
    ikimono: bool = False          # "ikimono": channel 13's historical creature window frame
    chiri: bool = False            # "chiri": channel 14's satellite & geographic map mystery frame (news/chiri.py)
    neon: bool = False             # "neon": channel 13's starry stage & neon stickman psychology frame (news/neon.py)
    edo: bool = False              # "edo": channel 8's full-bleed Edo & Sengoku woodblock / archive frame
    kagaku: bool = False           # "kagaku": channel 2's uncovered space & Earth science frame
    mukashi: bool = False          # "mukashi": channel 5's uncovered Washi ink-watercolor & folklore frame
    okane: bool = False            # "okane": channel 7's uncovered money, pension & subsidy frame
    shoku: bool = False            # "shoku": channel 9's uncovered supermarket food & ingredient check frame
    jinja: bool = False            # "jinja": channel 10's uncovered 4K Shinto shrine & etiquette frame
    ura: bool = False              # "ura": channel 5's full-bleed 9:16 satirical graphic-novel frame (news/ura.py)
    yasei: bool = False            # "yasei": channel 4's uncovered 4K wildlife & deep-sea documentary frame
    tabi: bool = False             # "tabi": channel 11's uncovered 4K travel, transit & world wonders frame
    jintai: bool = False           # "jintai": channel 3's uncovered 4K human body, brain & biological science frame
    kotoba: bool = False           # "kotoba": channel 12's @kano_kotoba full-bleed realistic family/marital cinema frame
    otona: bool = False            # "otona": channel 13's serene 50+ Japanese life & adult psychology cinema frame
    showa_cinema: bool = False     # "showa_cinema": channel 6's full-bleed 1955-1995 Showa & Bubble Kodachrome cinema frame
    koshitsu: bool = False         # "koshitsu": channel 1's Navy-Gold Archival Infographic frame (news/koshitsu.py)
    rekishi: bool = False          # "rekishi": 16:9 (1920x1080) Long-Form History Documentary frame (news/rekishi.py)
    misuteri: bool = False         # "misuteri": channel 10's @yofukashi_misuteri dark historical-mystery 9:16 cinema frame (news/misuteri.py)


STYLES = {
    "news": Style(),
    "paper": Style(family="Serif", background="#eee2bf", text="#2a1d10", muted="#6f5d40", accent="#8e2b1b",
                   tag="#4a3520", tag_text="#f6ecd2", photo_bed="#d8c79e", photo_tag="#eee2bf", photo_tag_text="#2a1d10", value="#8e2b1b", card="#f7eed6",
                   card_ink="#2a1d10", card_muted="#6f5d40", rule="#9c8a68", caption_box="#2e2114",
                   caption_text="#f8f0da", grain=True),
    # "story": the old-newspaper page for a story told in pictures (history, a life, a love story): the picture
    # fills most of the page, the year of the scene stands at the top, the headline lies on the foot of the picture
    # and a quote is printed big over the picture while it is spoken.
    "story": Style(family="Serif", background="#eee2bf", text="#f8efd9", muted="#6f5d40", accent="#8e2b1b",
                   tag="#8e2b1b", tag_text="#f8efd9", photo_bed="#1a120a", photo_tag="#eee2bf",
                   photo_tag_text="#2a1d10", value="#f1c96b", card="#f7eed6", card_ink="#2a1d10",
                   card_muted="#6f5d40", rule="#9c8a68", caption_box="", caption_text="#2a1d10", grain=True,
                   layout="story"),
    # "history": the frame of the history channel (trial of 20/11/2026): a dark ink page, the picture or the clip
    # fills the upper three quarters and melts into the page at its foot, the kicker stands in a vermilion seal,
    # the headline lies on the melting foot and the captions are printed in ivory on the dark page.
    "history": Style(family="Serif", background="#100d0a", text="#f4ead2", muted="#857b68", accent="#b3261e",
                     tag="#b3261e", tag_text="#f4ead2", photo_bed="#100d0a", photo_tag="#100d0a",
                     photo_tag_text="#f4ead2", value="#d9b96a", card="#1b1612", card_ink="#f4ead2",
                     card_muted="#857b68", rule="#5a4d33", caption_box="", caption_text="#f4ead2", grain=False,
                     layout="ink"),
    # "full": the picture fills the whole frame, nothing dark laid over it; the headline, the quote and the captions
    # stand in the middle of the frame, a little under its centre (under the face), in white and pale gold with a
    # dark outline (owner, 21/11/2026: "để ảnh full màn hình… không cần khoảng tối… để chữ ở giữa màn hình").
    "full": Style(family="Serif", background="#0d0a08", text="#ffffff", muted="#f4ead2", accent="#b3261e",
                  tag="#b3261e", tag_text="#f4ead2", photo_bed="#0d0a08", photo_tag="#0d0a08",
                  photo_tag_text="#f4ead2", value="#ffe9a8", card="#1b1612", card_ink="#f4ead2",
                  card_muted="#857b68", rule="#5a4d33", caption_box="", caption_text="#ffe9a8", grain=False,
                  layout="full"),
    # "band" (owner, 24/11/2026, from a short he liked: "lịch sử dựng dạng này đẹp hơn, vì mình toàn tìm đc ảnh
    # ngang"): the scene's own picture, blurred and dark, fills the frame; the kicker and the big title (masthead)
    # stand at the top between gold rules, the era of the scene in gold on the right, the picture itself in a wide
    # band across the middle between two thin gold lines, the headline and the pale gold captions under it.
    "band": Style(family="Serif", background="#0e0b09", text="#ffffff", muted="#d9cdb4", accent="#b3261e",
                  tag="#b3261e", tag_text="#f4ead2", photo_bed="#0e0b09", photo_tag="#0e0b09",
                  photo_tag_text="#f4ead2", value="#ffe9a8", card="#1b1612", card_ink="#f4ead2",
                  card_muted="#857b68", rule="#7a6744", caption_box="", caption_text="#f3dfae", grain=False,
                  layout="band"),
    # "album" (owner, 25/11/2026: "M có thể tự làm vài khung nữa, khoảng 5 khung đổi liên thiên là ổn"): a family photo
    # album for love, couple and mother-and-child stories: warm cream paper, the picture as a print in a white mat
    # with a strip of tape, the era written on the mat under the picture, the headline and the captions in dark ink.
    "album": Style(family="Serif", background="#efe4cf", text="#2f2116", muted="#7a6a55", accent="#b3452f",
                   tag="#b3452f", tag_text="#fff8ee", photo_bed="#efe4cf", photo_tag="#efe4cf",
                   photo_tag_text="#2f2116", value="#b3452f", card="#fbf6ec", card_ink="#2f2116",
                   card_muted="#7a6a55", rule="#b9a789", caption_box="", caption_text="#2f2116", grain=False,
                   layout="album"),
    # "magazine" (same day): a clean white weekly-magazine page for today's stories: the picture across the top,
    # a red rule, the era in red, a bold black headline set left, dark captions; the kicker as a red tag on the picture.
    "magazine": Style(family="Sans", background="#fbfaf7", text="#111111", muted="#6b6b6b", accent="#c8102e",
                      tag="#c8102e", tag_text="#ffffff", photo_bed="#fbfaf7", photo_tag="#fbfaf7",
                      photo_tag_text="#111111", value="#c8102e", card="#f2f0eb", card_ink="#111111",
                      card_muted="#6b6b6b", rule="#d8d4cc", caption_box="", caption_text="#1b1b1b", grain=False,
                      layout="magazine"),
    # "slide" (owner, 27/11/2026, from a short he showed: "kiểu dựng 1 bên có hình ảnh, 1 bên là chữ … hợp làm kiểu
    # video có số liệu nhiều"): a light presentation card over the blurred picture; the title in yellow at the top,
    # in the card a small header, the headline in black and red with numbered boxes (01, 02, 03) on the left, the
    # picture in a window on the right, the captions in a dark pill, a ticker running under the card.
    "slide": Style(family="Sans", background="#1a1a1a", text="#151515", muted="#555555", accent="#c8231b",
                   tag="#c8231b", tag_text="#ffffff", photo_bed="#111111", photo_tag="#111111",
                   photo_tag_text="#ffffff", value="#c8231b", card="#e8e5de", card_ink="#151515",
                   card_muted="#555555", rule="#c9c4ba", caption_box="#161616", caption_text="#ffffff", grain=False,
                   layout="slide"),
    # "jidai" (owner, 30/11/2026, of the history frames: "khung của phần lịch sử khá là k ổn, cả phần trình bày và
    # text cũng k ổn, đề xuất cách mới"): the history videos with the picture large and the words large and plain.
    # A black bar at the top with the title of the story in big white type over a red rule; the picture under it
    # across the whole width (1080 x 1180), its foot darkened so that the scene's headline stands there in big white
    # type (its second row yellow) with a dark outline; the era in a red tag at the top left of the picture; the
    # captions in big white gothic type with a dark outline on the black under the picture; the hook in big yellow
    # type over the foot of the picture. No ornaments, no card, no blurred copy of the picture.
    "jidai": Style(family="Sans", background="#0b0b0b", text="#ffffff", muted="#c9c9c9", accent="#c8231b",
                   tag="#c8231b", tag_text="#ffffff", photo_bed="#0b0b0b", photo_tag="#0b0b0b",
                   photo_tag_text="#ffffff", value="#ffd21f", card="#1d1d1d", card_ink="#ffffff",
                   card_muted="#c9c9c9", rule="#3a3a3a", caption_box="", caption_text="#ffffff", grain=False,
                   layout="jidai"),
}
# "jiken": the crime channel (owner, 30/11/2026: "mình sẽ có cái tiêu đề trên đầu video: những vụ án chấn động nước
# nhật, ở dưới sẽ ghi tên vụ, hình ảnh sẽ dùng hình thật của hung thủ, hiện trường, công an"): the "jidai" frame with a
# taller title bar of two rows, the series title (the story's "kicker", 「日本を震撼させた事件」) in white on a red band
# and under it the name of the case (the "masthead") in big yellow type; the picture under it, the captions under that.
STYLES["jiken"] = replace(STYLES["jidai"], accent="#d11f1f", tag="#d11f1f", series=True)
# "square" (owner, 2/12/2026, for the history anecdotes of channel 6: "để câu nói … ở trên đầu, dựng ảnh khung 1:1 và cho
# có nền"): the story's "masthead" (a real line of the story, up to 3 rows) stays at the top of the frame for the whole
# video, the picture stands in a 960 x 960 square in the middle over its own blurred, darkened copy (the background),
# the captions under the square. No kicker, no era, no headline: only the title, the picture and the words spoken.
STYLES["square"] = replace(STYLES["band"], caption_text="#fff4d6", square=True)
# "goods": the frame of the goods channel (owner, 21/11/2026, "kiểu 3"): a light page, the product's card at the top
# with its rank on a red ribbon, its name on a black bar, the footage of it in use in a card below and the line spoken
# on a yellow bar; a rank turns away like a card ("flip") before the next one.
STYLES["goods"] = Style(family="Sans", background="#fafafa", text="#1c1c1e", muted="#8a8a8e", accent="#ff5c5c",
                        tag="#ff5c5c", tag_text="#ffffff", photo_bed="#fafafa", value="#ff5c5c", card="#ffffff",
                        card_ink="#1c1c1e", card_muted="#8a8a8e", rule="#d9d9de", caption_box="#ffd600",
                        caption_text="#1c1c1e", layout="goods")
# "kami": the goods ranking in the look of the two shorts that drew views (owner, 30/11/2026: 「正直高いけどクソ買う
# べき3coinsの神商品8選」 and 「再入荷してもスグ即消えるセリアの神商品8選」): the footage of the product in use fills the
# frame; the rank big and yellow at the top; the product's name in a yellow box while it is said; white captions with a
# black outline in the lower middle, all there at once; the hook stacked in big yellow-to-orange letters.
STYLES["kami"] = Style(family="Sans", background="#000000", text="#ffffff", muted="#dddddd", accent="#ffe100",
                       tag="#ffe100", tag_text="#111111", photo_bed="#000000", photo_tag="#000000", value="#ffe100",
                       card="#111111", card_ink="#ffffff", card_muted="#bbbbbb", rule="#333333", caption_box="",
                       caption_text="#ffffff", layout="kami")
# "nazo": Japan's mysteries, top 3 (owner, 30/11/2026, from 「調べてはいけない日本の秘密3選」): dark cinematic pictures
# filling the frame (every picture graded teal and orange, the corners darkened), white serif captions in the lower
# middle with the story's keywords in orange, a dark chapter card 「― 一つ目 ―」 for each secret, a big gold figure
# over the picture where a scene has a value, the hook in big white letters with its keywords in red.
STYLES["nazo"] = Style(family="Serif", background="#07090b", text="#ffffff", muted="#cfc6b2", accent="#ffa035",
                       tag="#ffa035", tag_text="#111111", photo_bed="#07090b", photo_tag="#07090b", value="#f3c66b",
                       card="#07090b", card_ink="#ffffff", card_muted="#cfc6b2", rule="#3a3328", caption_box="",
                       caption_text="#ffffff", layout="nazo")
# "showa": the goods channel's new form (owner, 3/12/2026, of the channel 不思議な探究者: "Kênh 9 đổi sang dạng này"):
# Showa photographs filling the frame as they are (black and white stays black and white, a soft vignette only), the
# hook stacked in big rows of yellow and red with the count 「3選」 in white, a chapter card for each item laid on its
# own darkened picture (「1つ目」 in white, the item's name in big yellow) with a deep hit on the sound, white gothic
# captions with a heavy black outline in the middle, the story's keywords in yellow. The "nazo" frame underneath.
STYLES["showa"] = replace(STYLES["nazo"], family="Sans", value="#ffe14d", accent="#ffe14d", tag="#ffe14d", retro=True)
# "sengoku" (owner, 4/12/2026, from ほんまかいな日本史 1.04M views): full-bleed 1080x1920 period picture, zero bars/tags/boxes,
# centered bold gothic hook with red keywords, and short centered 74px white gothic captions with yellow keywords.
STYLES["sengoku"] = replace(STYLES["showa"], drama=True)
# "shinen" (owner, 4/12/2026, from 深淵のアーカイブ @mystery_shinen 3.4M views): full-bleed 1080x1920 cinematic picture,
# stacked white/red hook with big golden 「3選」 (or bold red-keyword hook on single-mystery stories), 「① + Name」
# chapter card directly over the bright opening picture with a deep hit, and centered 74px white gothic captions.
STYLES["shinen"] = replace(STYLES["showa"], shinen=True)
# "dagashi" (owner, 4/12/2026, from 昭和ルーティン): full-bleed warm 1970s Ghibli/Showa illustration, bright warm grade,
# stacked yellow + white hook, and centered 74px white gothic captions with 1つ目は..4つ目は & keywords in warm yellow.
STYLES["dagashi"] = replace(STYLES["showa"], dagashi=True)
# "omotenashi" (owner, 5/12/2026, from 知られざる日本の輝き): full-bleed candid Japan street AI photo, bright daylight grade,
# centered bold gothic hook highlighting spoken 「…」 exclamations & keywords in vivid red, yellow-keyword captions.
STYLES["omotenashi"] = replace(STYLES["showa"], omotenashi=True)
# "mochi" (owner, 5/12/2026, from もちもちラボ 190K views): pure white page (#ffffff), bold black 2-row masthead above,
# 920x920 rounded-corner 1:1 illustration in the middle, and crisp bold black captions (red keywords) underneath.
STYLES["mochi"] = Style(family="Sans", background="#ffffff", text="#111111", muted="#555555", accent="#d11f1f",
                        tag="#d11f1f", tag_text="#ffffff", photo_bed="#ffffff", photo_tag="#ffffff",
                        photo_tag_text="#111111", value="#d11f1f", card="#f5f5f5", card_ink="#111111",
                        card_muted="#555555", rule="#e0e0e0", caption_box="", caption_text="#111111", grain=False,
                        layout="band", square=True, mochi=True)
# The frames of 8/12/2026 (owner: "thiết kế khung dọc 1080x1920 chữ to rõ cho người trung niên đọc trên điện thoại").
# "bbs" (channel 7, a thread board) and "2ch" (channels 12 and 13, a family story told by its speakers): the title of
# the thread on top, a board that fills post by post, the narrator's words under it (news/talk.py).
STYLES["bbs"] = Style(family="Sans", background="#fff3d4", text="#141414", muted="#6b6b6b", accent="#2f9e52",
                      caption_box="", caption_text="#141414", layout="talk", talk="bbs", retro=True)
STYLES["2ch"] = Style(family="Sans", background="#0c1526", text="#ffffff", muted="#9aa6ba", accent="#c62828",
                      caption_box="", caption_text="#ffffff", layout="talk", talk="2ch", retro=True)
# "countdown" (channel 14's 60-second situations of 8/12/2026; the kind stopped on 9/12/2026, the frame kept for its
# trial and belonging to no channel): the "sengoku" frame (the picture fills the screen, the hook
# big in the middle with red keywords, white gothic captions with yellow keywords, a chapter card for a scene with a
# "value" such as 「ルール1」) under a clock that counts the story's "clock" seconds down to zero at the end.
STYLES["countdown"] = replace(STYLES["sengoku"], countdown=True)
# "kiroku" (channel 6, owner, 9/12/2026, sending the 10-minute documentary 「10分でわかる満州国」: "dựng kiểu này nhưng
# nhanh hơn, thế này lâu quá, bỏ luật dựng cũ"): that video's look in the vertical frame, its pace quicker. The archive
# picture fills the frame, a little darker, the corners and the foot in dark navy; the year of the scene in a small
# gold-ruled tag at the top right; the scene's headline in a red label; what the picture shows (the picture's "note")
# small at the left after a gold bar; the captions in a dark box, bold mincho, the story's keywords in gold. The first
# scene opens on a title card (its headline the question, the kicker small in gold, the masthead big, its era spaced
# in gold); a scene with a "value" opens on a card over its darkened picture (an event and its date, or a figure).
STYLES["kiroku"] = replace(STYLES["nazo"], kiroku=True, value="#e2c27a", accent="#c62f2b", tag="#c62f2b")
# "uchu" (channel 4, owner, 9/12/2026, sending two space shorts, 「ピンク色の惑星わたあめ惑星」 and 「地球の台風と木星の嵐」:
# "dạng này dựng đc ko, nếu đc thì làm cho kênh 4"): their look in our frame. The picture as it is (no grade): a picture
# that fills the frame, or a planet shown whole ("fit": "contain") over a black starfield, its edges melting into it;
# what the picture shows (its "note": the name of the planet, a figure) big in white mincho at the top, the story's
# keywords in red; the story's kicker in a purple tag at the top left; the hook big in the middle (white, keywords
# red); the captions white mincho with a dark outline under the middle, short. The "nazo" frame underneath.
STYLES["uchu"] = replace(STYLES["nazo"], uchu=True, value="#ffffff", accent="#e3262c", tag="#5b2a86", tag_text="#ffffff")
# "xpost" (channel 13 since 9/12/2026, from the owner's sample 「亡くなった同級生を41人目の卒業生にした話」): a white page,
# the title of the post big and black on top, the story under it sentence by sentence, the row of counts under the
# post; a scene is one post of the thread (news/xpost.py).
STYLES["xpost"] = Style(family="Sans", background="#ffffff", text="#0f1419", muted="#536471", accent="#d8262c",
                        caption_box="", caption_text="#0f1419", layout="talk", talk="xpost", retro=True)
# "fushi" (channel 14, owner, 9/12/2026, sending a Japanese short of harsh truths about money told over drawn pictures,
# 「なぜ低学歴ほど金持ちになるのか残酷すぎる理由」: "làm dạng này đc ko", then "chốt kênh này vào kênh 14" and, of a trial of
# its first 12 seconds, "Ok chốt, đẩy lên nhánh main thay cho luật cũ"): its look. The first scene is a cover on a white
# page (the title in black in a grey box, the kicker big under it, the picture in a band under them), held while the
# hook is read, with no captions; then every picture fills the frame (drawn in the style of a 1970s Showa satirical
# caricature) and the captions stand a little under the middle, white heavy mincho with a soft dark glow, the story's
# keywords in orange; a scene with a "value" is a card over its darkened picture, the value big between 「」, a light
# leak and a hit on the sound. The "nazo" frame underneath; Noto Serif JP Black is its typeface.
STYLES["fushi"] = replace(STYLES["nazo"], fushi=True, value="#ffffff", accent="#f77a1c", tag="#f77a1c", tag_text="#ffffff")
# "ikimono" (channel 13, owner, 12/12/2026: strange creatures, real photographs and footage, no AI picture): the
# "uchu" frame (the kicker's tag at the top left, what the picture shows big at the top, white mincho captions with a
# dark outline, the hook big under the picture) with the picture in a 3:2 window in the middle, rounded, over its own
# blurred copy, the tag green and the keywords yellow (a nature documentary, not the space of channel 4).
STYLES["ikimono"] = replace(STYLES["uchu"], ikimono=True, tag="#1d7a46", tag_text="#ffffff")
# "meiga" (channel 14, owner, 12/12/2026, choosing 名画の秘密 among the topics that need no AI picture: "ok chọn cái 4";
# the story told from the painting after the owner's two samples; of the trial 「晩鐘」: "ổn r, đẩy lên đi"): the "uchu"
# frame over a painting. Its pictures are clips of tools/meiga_zoom.py (the camera moving over the painting) and
# tools/meiga_card.py (the painter's photograph in a wooden frame, a paper label with the year); a picture shown whole
# ("fit": "contain") stands across the width on black. A picture's note, when one is given, stands big at the top, a
# second part after 「｜」 small in gold under it; the kicker in a crimson tag, the keywords in gold.
STYLES["meiga"] = replace(STYLES["uchu"], meiga=True, tag="#7a1c22", tag_text="#f3d68e")
STYLES["chiri"] = replace(STYLES["nazo"], chiri=True)
STYLES["neon"] = replace(STYLES["nazo"], neon=True)
STYLES["edo"] = replace(STYLES["meiga"], edo=True, tag="#9e1b1b", tag_text="#fff3d1")
STYLES["kagaku"] = replace(STYLES["uchu"], family="Sans", kagaku=True, tag="#0a3d62", tag_text="#7ef9ff")
STYLES["mukashi"] = replace(STYLES["meiga"], family="Serif", mukashi=True, tag="#7c1d18", tag_text="#f9ebd2")
STYLES["okane"] = replace(STYLES["meiga"], family="Sans", okane=True, tag="#0b6e3b", tag_text="#fff7d6")
STYLES["shoku"] = replace(STYLES["meiga"], family="Sans", shoku=True, tag="#b91c1c", tag_text="#fffbeb")
STYLES["jinja"] = replace(STYLES["meiga"], family="Serif", jinja=True, tag="#b81d13", tag_text="#fff3c4")
STYLES["ura"] = replace(STYLES["nazo"], ura=True)
STYLES["yasei"] = replace(STYLES["nazo"], yasei=True)
STYLES["tabi"] = replace(STYLES["meiga"], family="Sans", tabi=True, tag="#0b4f8a", tag_text="#f0f9ff")
STYLES["jintai"] = replace(STYLES["meiga"], family="Sans", jintai=True, tag="#0f766e", tag_text="#ecfeff")
STYLES["kotoba"] = replace(STYLES["nazo"], family="Sans", kotoba=True)
STYLES["otona"] = replace(STYLES["nazo"], family="Serif", otona=True)
STYLES["showa_cinema"] = replace(STYLES["nazo"], family="Serif", showa_cinema=True)
STYLES["koshitsu"] = replace(STYLES["nazo"], family="Serif", koshitsu=True)
STYLES["rekishi"] = replace(STYLES["nazo"], family="Serif", rekishi=True)
STYLES["misuteri"] = replace(STYLES["nazo"], family="Serif", misuteri=True)
style = STYLES["news"]
KEYWORDS = ()   # "nazo": the words printed in colour in the captions and the hook (the story's "keywords")


def board_frame():
    """The module that draws the frames without pictures: news/xpost.py for "xpost", news/talk.py for the boards."""
    if style.talk == "xpost":
        from . import xpost
        return xpost
    from . import talk
    return talk


def clear_uchu_caches():
    for fn in (uchu_tag, meiga_label, uchu_label_rows, uchu_edge_ribbon):
        fn.cache_clear()


def use_keywords(words):
    global KEYWORDS
    KEYWORDS = tuple(sorted({word for word in (words or ()) if word}, key=len, reverse=True))
    clear_uchu_caches()


def use_style(name):
    global style, JIDAI_TOP, JIDAI_HEIGHT
    style = STYLES[name]
    # "jiken" has a taller title bar (two rows): its picture starts lower and ends where the "jidai" picture ends
    JIDAI_TOP, JIDAI_HEIGHT = (JIKEN_TOP, JIDAI_FOOT - JIKEN_TOP) if style.series else (290, 1180)
    BOXES["jidai"] = (JIDAI_TOP, JIDAI_HEIGHT)
    band_geometry()
    clear_uchu_caches()


# --- "host": a narrator character in the lower part of the "band" frame (owner, 26/11/2026, from a short he liked:
# "kiểu có 1 con nhân vật ở dưới, còn hình chạy ở trên"). The story names it: "host": {"name": "samurai",
# "poses": [one per scene]}; its pictures are stories/media/host/<name>/<pose>.png (transparent, waist up, made by
# tools/host_cut.py from the sheets the owner had drawn). The picture band moves up and gets shorter (16:9), the
# headline and the captions sit under it, the character stands at the foot, sways a little, moves its mouth while
# the voice speaks, and opens each scene with the scene's gesture.
HOST = None
HOST_POSES = ("neutral", "talk", "point", "cross", "present", "surprised")
HOST_TOP, HOST_PICTURE = 410, 608        # the picture band in the host frame: from y 410, 1080x608 (16:9)
HOST_CAPTION_CENTRE, HOST_QUOTE_CENTRE = 1196, 1160
HOST_FIGURE_HEIGHT, HOST_GESTURE = 640, 2.2   # the character's height on screen; how long a gesture is held
HOST_IMAGES = {}


def use_host(host):
    """Switch the "band" frame to its narrator form (or back to the plain band when `host` is None)."""
    global HOST
    HOST = dict(host) if host else None
    band_geometry()


def band_geometry():
    """Where the picture of the "band" frame stands: the narrator form, the square form, or the plain band."""
    global BAND_TOP, BAND_HEIGHT, BAND_QUOTE_CENTRE
    if HOST:
        BAND_TOP, BAND_HEIGHT, BAND_QUOTE_CENTRE = HOST_TOP, HOST_PICTURE, HOST_QUOTE_CENTRE
    elif style.square:   # the picture is made 1080 x 1080 and shown at 960 x 960 (SQUARE_SIDE) from SQUARE_X
        BAND_TOP, BAND_HEIGHT, BAND_QUOTE_CENTRE = SQUARE_TOP, W, SQUARE_QUOTE_CENTRE
    else:
        BAND_TOP, BAND_HEIGHT, BAND_QUOTE_CENTRE = 470, 780, 1490
    BOXES["band"] = (BAND_TOP, BAND_HEIGHT)
    band_shade.cache_clear()


def host_image(pose):
    name = HOST["name"]
    if (name, pose) not in HOST_IMAGES:
        image = Image.open(Path("stories/media/host") / name / f"{pose}.png").convert("RGBA")
        scale = HOST_FIGURE_HEIGHT / image.height
        HOST_IMAGES[name, pose] = image.resize((round(image.width * scale), HOST_FIGURE_HEIGHT),
                                               Image.Resampling.LANCZOS)
    return HOST_IMAGES[name, pose]


def draw_host(frame, scene_number, age, speaking, frame_index):
    """The narrator at the foot of the frame: the scene's gesture for its first seconds, then the calm pose with the
    mouth opening and closing while the voice speaks (`speaking`), a light sway all the time."""
    poses = HOST.get("poses") or []
    gesture = poses[scene_number] if scene_number < len(poses) else "neutral"
    if gesture != "neutral" and age < HOST_GESTURE:
        pose = gesture
    else:
        pose = "talk" if speaking and (frame_index // 4) % 2 == 0 else "neutral"
    figure = host_image(pose)
    sway = math.sin(frame_index / FPS * math.pi) * 6
    x = (W - figure.width) // 2
    frame.paste(figure, (x, H - figure.height + round(abs(sway))), figure)


def voice_levels(wav, frames):
    """For each video frame, whether the voice is speaking (loud enough), from the voice wav."""
    import wave
    import array
    with wave.open(str(wav), "rb") as sound:
        rate, width, channels = sound.getframerate(), sound.getsampwidth(), sound.getnchannels()
        data = sound.readframes(sound.getnframes())
    if width != 2:
        return [False] * frames
    samples = array.array("h", data)[::channels]
    step = rate / FPS
    levels = []
    for index in range(frames):
        chunk = samples[int(index * step):int((index + 1) * step)]
        levels.append((sum(value * value for value in chunk[::8]) / max(1, len(chunk[::8]))) ** 0.5 if chunk else 0.0)
    loud = sorted(levels)[int(len(levels) * 0.9)] if levels else 0.0
    return [level > loud * 0.18 for level in levels]


# Picture effects of a story ("fx" in stories/<name>.json), all off by default:
#   "motion": the camera has a rhythm (quick at first, then settling) instead of one even speed
#   "depth":  pictures that fill the frame get a light parallax from a depth map (news/depth.py)
#   "text":   the tag, the headline and a quote come in piece by piece; the caption darkens as it is spoken
#   "face":   a display typeface for the large text (headline, quote, year, captions): a font file, or true for
#             $NEWS_DISPLAY_FONT / fonts/ShipporiMinchoB1-ExtraBold.ttf (SIL Open Font License)
#   "enhance": every picked picture is lit when it is dull and enlarged by Real-ESRGAN when it is small, before
#             it goes into the frame (news/enhance.py; done where the story is read, news/custom.py)
#   "gentle": the moves keep nearly the whole picture: a push-in or pull-back of about a tenth, a short pan
#             (owner, 3/12/2026, channel 6: "mất ảnh nhiều quá … cắt khung xong còn zoom vào")
#   "window": "kiroku" only: every picture in a 1:1 window over its own blurred copy, the label, the note and the
#             captions under it (owner, 12/12/2026, of wide archive pictures cut to the middle by the tall frame:
#             "cho to lên nhưng k cho tràn viền, kiểu khung 1 1 ấy, xong có tí nền"); the title card and the summary
#             still fill the frame
FX = {}
DISPLAY_FONT = ""


def use_fx(fx):
    global FX, DISPLAY_FONT
    FX = dict(fx or {})
    face = FX.get("face")
    path = (os.environ.get("NEWS_DISPLAY_FONT") or "fonts/ShipporiMinchoB1-ExtraBold.ttf") if face is True else face or ""
    DISPLAY_FONT = path if path and Path(path).exists() else ""
    if face and not DISPLAY_FONT:
        print(f"warning: display font {path!r} not found, the usual typeface is used")
    kiroku_top_title.cache_clear()
CAPTION_WIDTH, CAPTION_SIZE = 866, 52
PHOTO_TEXT_BOTTOM = 1490   # the caption box (two lines) starts at about 1502
PHRASES = budoux.load_default_japanese_parser()


def font(size, bold=True):
    """The typeface of the frame; large bold text is set in the display face when the story has one ("fushi": its
    own face, whatever the story's "fx" says)."""
    if style.fushi and bold and size >= 40 and fushi_font_path():
        return fushi_face(fushi_font_path(), size)
    if DISPLAY_FONT and bold and size >= 40:
        return display_face(DISPLAY_FONT, size)
    return face_of(style.family, size, bold)


@lru_cache(maxsize=128)
def display_face(path, size):
    return ImageFont.truetype(path, size)


@lru_cache(maxsize=128)
def face_of(family, size, bold):
    weight = "Bold" if bold else "Regular"
    linux_path = f"{FONT.format(family)}-{weight}.ttc"
    if os.path.exists(linux_path):
        return ImageFont.truetype(linux_path, size, index=0)
    if family == "Serif" and os.path.exists("fonts/ShipporiMinchoB1-ExtraBold.ttf"):
        return ImageFont.truetype("fonts/ShipporiMinchoB1-ExtraBold.ttf", size)
    win = ("C:/Windows/Fonts/YuGothB.ttc" if bold else "C:/Windows/Fonts/YuGothM.ttc") if family == "Sans" else (
        "C:/Windows/Fonts/yuminb.ttf" if bold else "C:/Windows/Fonts/yumin.ttf")
    if os.path.exists(win):
        return ImageFont.truetype(win, size, index=0)
    if os.path.exists("C:/Windows/Fonts/YuGothB.ttc"):
        return ImageFont.truetype("C:/Windows/Fonts/YuGothB.ttc", size, index=0)
    return ImageFont.truetype("C:/Windows/Fonts/msgothic.ttc", size, index=0)


# Japanese line breaking rules (kinsoku): a line never ends with an opening bracket and never starts with
# a closing bracket, punctuation, a long-vowel mark or a small kana.
NO_END = "(（「『[〔【〈《"
NO_START = ")）」』]〕】〉》、。，．,.！？!?：；:;・ー…‥ぁぃぅぇぉっゃゅょゎァィゥェォッャュョヮヵヶ％%"
NUMBER_END = re.compile(r"[0-9０-９.,．，]$")
NUMBER_TAIL = re.compile(r"[0-9０-９.,．，％%]|[兆億万]?円")


def phrases(value):
    """Split one line of text into the pieces a line may break between: lexical-safe BudouX phrases
    (`news.jp_wrap.atomic_phrases`), keeping kana words, compound verbs, suffixes, numbers, and short quotes whole."""
    from .jp_wrap import atomic_phrases
    return atomic_phrases(value)


DIGIT = re.compile(r"[0-9０-９]")
MONTHS = re.compile(r"[0-9０-９数何幾][かヶカヵケ箇]$")   # "4か" + "月探し…": the counter "か月" stays whole


def script(letter):
    """The kind of a letter, for a cut inside a piece: kanji, hiragana, katakana, digit or other."""
    if DIGIT.match(letter):
        return "digit"
    if "ぁ" <= letter <= "ゟ":
        return "hiragana"
    if "゠" <= letter <= "ヿ":
        return "katakana"
    if "一" <= letter <= "鿿" or letter in "々〆ヶ":
        return "kanji"
    return "other"


def split_wide(piece, width, face):
    """Cut a piece wider than the box, between characters, keeping the kinsoku rules (last resort)."""
    out = []
    while face.getlength(piece) > width and len(piece) > 1:
        fits = max(1, max((i for i in range(1, len(piece)) if face.getlength(piece[:i]) <= width), default=1))
        allowed = [i for i in range(1, fits + 1) if piece[i] not in NO_START and piece[i - 1] not in NO_END
                   and not (DIGIT.match(piece[i - 1]) and DIGIT.match(piece[i]))]   # never "600" / "0匹"
        natural = [i for i in allowed if piece[i - 1] in " 、。）」』)]〕】"]   # after a space, comma or bracket
        # else where the kind of letters changes ("サンショウウオ" / "だったのです。", "あたり" / "6000匹"), not
        # wherever the width runs out ("だったので" / "す。")
        turns = [i for i in allowed if script(piece[i - 1]) != script(piece[i]) and len(piece) - i > 2]
        cut = (natural or turns or allowed or [fits])[-1]
        out.append(piece[:cut].rstrip())
        piece = piece[cut:]
    out.append(piece)
    return out


def wrap_lines(value, width, face):
    """Break text into lines no wider than width, at phrase boundaries. Never drops text."""
    lines = []
    for part in value.splitlines() or [""]:
        line = ""
        for phrase in phrases(part):
            if line and face.getlength(line + phrase) > width:
                lines.append(line.rstrip())
                line = ""
            if not line and face.getlength(phrase) > width:
                *full, phrase = split_wide(phrase.lstrip(), width, face)
                lines.extend(full)
            line += phrase.lstrip() if not line else phrase
        lines.append(line.rstrip())
    return lines


def fit(value, width, size, maximum, *, bold=True, smallest=None):
    """Wrap text in at most `maximum` lines, making the font smaller when needed (down to `smallest`).
    Returns (text with newlines, size). Text is never cut: at the smallest size every line is kept."""
    smallest = smallest or max(18, round(size * 0.7))
    for candidate in range(size, smallest - 1, -2):
        lines = wrap_lines(value, width, font(candidate, bold))
        if len(lines) <= maximum:
            return "\n".join(lines), candidate
    print(f"warning: text needs {len(lines)} lines (more than {maximum}) even at size {smallest}: {value!r}")
    return "\n".join(lines), smallest


def block_height(value, size, spacing=18):
    return len(value.splitlines()) * (size + spacing) - spacing


def balanced(parts, fits, size):
    """Join parts into the fewest groups that fit, of sizes as equal as possible."""
    best = [(0, 0.0, 0)]
    for end in range(1, len(parts) + 1):
        options = []
        for start in range(end - 1, -1, -1):
            group = parts[start:end]
            if end - start > 1 and not fits(group):
                break
            options.append((best[start][0] + 1, best[start][1] + size("".join(group)) ** 2, start))
        best.append(min(options))
    groups, end = [], len(parts)
    while end:
        start = best[end][2]
        groups.append(parts[start:end])
        end = start
    return groups[::-1]


KAGAKU_ATOMIC_TOKEN_RE = re.compile(
    r"「[^」]{1,14}」|『[^』]{1,14}』|N700S|アポロ[0-9０-９]+号|第[0-9０-９一二三四五]+(?:の謎|つの謎|位)"
    r"|はちみつ|ハチミツ|ではなく|ではない|から揚げ|唐揚げ"
    r"|果糖ぶどう糖液糖|ぶどう糖果糖液糖|高果糖液糖|異性化液糖|プロセスチーズ|ナチュラルチーズ"
    r"|[0-9０-９]+円玉[0-9０-９]+枚分"
    r"|(?:(?:昭和|平成|令和|明治|大正)?[0-9０-９元]+年[0-9０-９]+月(?:[0-9０-９]+日)?|[0-9０-９]+月[0-9０-９]+日)(?:前後|以降|以前|前|後|先|まで|から|間)?"
    r"|(?:約|およそ|わずか|たった)?(?:[0-9０-９]+兆[0-9０-９,]+(?:億|万)?円?|[0-9０-９]+億[0-9０-９,]+万円?)"
    r"|(?:約|およそ|わずか|たった)?[0-9０-９]+年[0-9０-９]+(?:か月|ヶ月|カ月|箇月)(?:前後|以降|以前|前|後|先|ぶり|間|半|弱|強|超|未満|以内|以上|以下|ほど|くらい|ぐらい)?"
    r"|(?:約|およそ|わずか|たった)?(?:数十分|[0-9０-９,]+(?:[.,][0-9０-９]+)?(?:億|万|千|百|兆)?)分の[0-9０-９]+(?:以下|以上|ほど|もの)?"
    r"|(?:マッハ|マグニチュード|マイナス|時速|秒速|直径|半径|高さ|水深)\s*[0-9０-９,]+(?:[.,][0-9０-９]+)?(?:億|万|千|百)?(?:キロメートル|キロ|km²|㎢|km/s|km|m/s|メートル|m|センチ|cm|ミリ|mm|度|℃|倍)?"
    r"|(?:約)?[0-9０-９,]+(?:[.,][0-9０-９]+)?(?:億|万|千|百|兆)?(?:秒後|分後|時間後|日後|か月後|年後|年前|秒間|秒|分間|分|時間以上|時間|日間|日|年間|年|か月|ヶ月|カ月|月|週間|週|歳|才|代|回|km²|㎢|km/s|km|キロ|m|メートル|センチ|cm|ミリ|mm|倍|度|℃|％|%|G|トン車|t車|トン|t|グラム|g|kg|hPa|気圧|光年|kHz|Hz|円玉|万円|億円|兆円|円|万人|千人|人|匹|頭|羽|本|枚|個|錠|粒|割|選|つ目|つの|つ|席|番目|点)"
    r"(?:前後|以降|以前|前|後|先|ぶり|目|玉|分|間|半|弱|強|超|未満|以内|以上|以下|ほど|くらい|ぐらい|ごと|近く)?"
)

ADNOMINAL_TAILS = (
    "この", "その", "あの", "どの", "こうした", "そうした", "そんな", "こんな", "あんな", "どんな",
    "ある", "約", "およそ", "たった", "わずか", "さらに", "まさに",
)


def is_clean_2tier_style() -> bool:
    """True for the 6 uncovered knowledge channels using Smart Adaptive 9:16/Window Framing & 2-Tier Safe-Zone HUD."""
    return bool(style.kagaku or style.jintai or style.shoku or style.jinja or style.tabi or style.edo)


def _clean_2tier_font(size: int):
    if style.edo or style.jinja:
        return mincho_font(size)
    if style.shoku:
        return shoku_font(size)
    return tabi_font(size)


def _kagaku_tokens(seg: str, width: int, face) -> list[str]:
    """Tokenize Japanese text while keeping short quoted terms, numbers+units, kinsoku marks, and adnominal determiners unbreakable."""
    enclitic_tails = ("なのに", "より", "すら", "さえ", "だけ", "しか", "ほど", "ばかり", "くらい", "ぐらい", "まで", "から")
    raw: list[str] = []
    pos = 0
    for m in KAGAKU_ATOMIC_TOKEN_RE.finditer(seg):
        if m.start() > pos:
            for part in phrases(seg[pos:m.start()]):
                raw.extend(split_wide(part, width, face))
        atom = m.group(0)
        # Attach trailing Japanese particles, enclitics (`なのに`, `とすら`, `しか`), and kinsoku marks (`・`, `、`, `）`)
        # so punctuation or postpositions never wrap onto the start of the next row.
        end = m.end()
        while end < len(seg):
            if seg[end:].startswith(("ではなく", "ではない", "はちみつ", "ハチミツ", "から揚げ")):
                break
            if seg[end] in NO_START:
                atom += seg[end]
                end += 1
                if atom[-1] in "、，。！？・":
                    break
                continue
            matched_enc = next(
                (ep for ep in enclitic_tails if seg[end:].startswith(ep) and face.getlength(atom + ep) <= width),
                None,
            )
            if matched_enc:
                atom += matched_enc
                end += len(matched_enc)
                while end < len(seg) and seg[end] in NO_START:
                    atom += seg[end]
                    end += 1
                    if atom[-1] in "、，。！？・":
                        break
                break
            if seg[end] in "のはがをにへでとやも":
                atom += seg[end]
                end += 1
                continue
            break
        raw.extend(split_wide(atom, width, face))
        pos = end
    if pos < len(seg):
        for part in phrases(seg[pos:]):
            raw.extend(split_wide(part, width, face))
    tokens = [t for t in raw if t]
    # First glue any leading kinsoku/enclitic fragments backward onto their host token
    kinsoku_fixed: list[str] = []
    for tok in tokens:
        if kinsoku_fixed and (
            tok[0] in NO_START
            or (
                not kinsoku_fixed[-1].endswith(("、", "，", "。", "！", "？", "・", "」", "』", "）"))
                and any(
                    tok == ep or (tok.startswith(ep) and len(tok) > len(ep) and tok[len(ep)] in "はがもをにへと、，。！？・")
                    for ep in ("すら", "さえ", "だけ", "しか", "ばかり", "なのに", "より")
                )
            )
        ) and face.getlength(kinsoku_fixed[-1] + tok) <= width:
            kinsoku_fixed[-1] += tok
        else:
            kinsoku_fixed.append(tok)
    # Merge standalone adnominal determiners (この / その / あの / 約 / たった ...) forward into the noun they modify
    merged: list[str] = []
    idx = 0
    while idx < len(kinsoku_fixed):
        cur = kinsoku_fixed[idx]
        if cur in ADNOMINAL_TAILS and idx + 1 < len(kinsoku_fixed) and face.getlength(cur + kinsoku_fixed[idx + 1]) <= width:
            kinsoku_fixed[idx + 1] = cur + kinsoku_fixed[idx + 1]
            idx += 1
            continue
        merged.append(cur)
        idx += 1
    return merged


def _kagaku_caption_chunks(line: str) -> list[str]:
    """Semantic, balanced 1-2 row caption chunker for 2-tier knowledge channels (Safe-Zone width <= 692px on kagaku/jintai)."""
    is_safe_cx = bool(style.kagaku or style.jintai)
    face = _clean_2tier_font(60 if is_safe_cx else 56)
    width = 692 if is_safe_cx else 736
    tokens = _kagaku_tokens(line, width, face)
    if not tokens:
        return []

    def one_row(group):
        return face.getlength("".join(group)) <= width

    def wrap_two(group):
        return ["".join(r).strip() for r in balanced(group, one_row, face.getlength)]

    full_rows = wrap_two(tokens)
    if len(full_rows) <= 2:
        return ["\n".join(full_rows)]

    # Prefer splitting cleanly at natural comma boundaries first (even across 3+ card sentences) so words like
    # 「見た目」 or 「ですが、」 are never torn mid-word across caption cards.
    from .jp_wrap import has_unclosed_quote
    comma_idxs = [
        i for i in range(1, len(tokens))
        if tokens[i - 1].endswith(("、", "，"))
        and len("".join(tokens[:i]).strip()) >= 6
        and len("".join(tokens[i:]).strip()) >= 6
        and not has_unclosed_quote("".join(tokens[:i]), "".join(tokens[i:]))
    ]
    if comma_idxs:
        total_len = face.getlength(line)
        best_ci = min(comma_idxs, key=lambda i: abs(face.getlength("".join(tokens[:i])) - total_len / 2))
        left_part = "".join(tokens[:best_ci]).strip()
        right_part = "".join(tokens[best_ci:]).strip()
        return _kagaku_caption_chunks(left_part) + _kagaku_caption_chunks(right_part)

    best_split = None
    best_diff = 1e9
    total_len = face.getlength(line)
    for allow_quote_split in (False, True):
        for i in range(1, len(tokens)):
            left_s = "".join(tokens[:i])
            right_s = "".join(tokens[i:])
            if len(left_s.strip()) < 6 or len(right_s.strip()) < 6:
                continue
            if not allow_quote_split and has_unclosed_quote(left_s, right_s):
                continue
            if any(left_s.endswith(ad) and not left_s.endswith("、" + ad) for ad in ("この", "その", "あの", "どの")):
                continue
            l_rows = wrap_two(tokens[:i])
            r_rows = wrap_two(tokens[i:])
            if (len(l_rows) <= 2 and len(r_rows) <= 2
                    and (len(l_rows) == 1 or all(len(r) >= 4 for r in l_rows))
                    and (len(r_rows) == 1 or all(len(r) >= 4 for r in r_rows))):
                diff = abs(face.getlength(left_s) - total_len / 2)
                if left_s.endswith(("、", "，")):
                    diff -= 260  # strongly prefer comma boundary when balanced
                if diff < best_diff:
                    best_diff = diff
                    best_split = ("\n".join(l_rows), "\n".join(r_rows))
        if best_split:
            return [best_split[0], best_split[1]]

    groups = balanced(tokens, lambda g: len(wrap_two(g)) <= 2, face.getlength)
    return ["\n".join(wrap_two(g)) for g in groups]


_KAGAKU_CLAUSE_SPLIT_RE = re.compile(r"(?<=[、，…])")
_KAGAKU_BUNSETSU_ENDINGS = (
    "に対して", "と比べても", "では説明が", "からは", "には", "では", "とは", "ても",
    "ですが", "なのに", "けれど", "ため", "から", "ので", "瞬間", "すると",
    "は", "が", "を", "に", "で", "も", "と",
)


def _kagaku_v4_wrap_beat(beat_txt: str, max_px: int = 708) -> str:
    """Keep <= 12 char clauses on 1 line; wrap 13..25 char full VREW clauses onto 2 balanced lines without breaking fractions."""
    s = beat_txt.strip()
    if not s:
        return ""
    if len(s) <= 12:
        return s
    face = tabi_font(68)
    toks = _kagaku_tokens(s, max_px, face)
    if len(toks) >= 2:
        from .jp_wrap import has_unclosed_quote
        tot = len(s) / 2.0
        best_i, best_d = None, 1e9
        for i in range(1, len(toks)):
            l_s, r_s = "".join(toks[:i]).strip(), "".join(toks[i:]).strip()
            if len(l_s) < 4 or len(r_s) < 4 or has_unclosed_quote(l_s, r_s):
                continue
            if any(l_s.endswith(ad) for ad in ADNOMINAL_TAILS):
                continue
            if r_s[0] in NO_START or l_s[-1] in NO_END:
                continue
            if ("\u4e00" <= l_s[-1] <= "\u9fff") and ("\u3041" <= r_s[0] <= "\u3096"):
                continue
            if (l_s.endswith("年") and re.match(r"^[0-9０-９]+月", r_s)) or (l_s.endswith("月") and re.match(r"^[0-9０-９]+日", r_s)):
                continue
            if r_s.startswith(("いう", "けた", "めた", "ている", "ていく", "れた", "れる", "ない", "なく", "なかった", "ちみつ", "すら", "さえ", "だけ", "しか", "ばかり", "なのに")):
                continue
            d = abs(len(l_s) - tot)
            if l_s.endswith("の") and not l_s.endswith(("もの", "こと", "なの")):
                d += 5.5
            if d < best_d:
                best_d, best_i = d, i
        if best_i is not None:
            return "".join(toks[:best_i]).strip() + "\n" + "".join(toks[best_i:]).strip()
        if len(s) <= 14:
            return s
    from .jp_wrap import split_balanced_rows
    return "\n".join(split_balanced_rows(s, max_rows=2, max_chars_one=12, target_max_chars=12, strip_comma_at_break=False))


def _kagaku_v4_split_clause(clause: str) -> list[str]:
    """Keep complete 10-23 char clauses intact so each subtitle rests 2.0-3.2s on screen; split only >23 char stretches."""
    c = clause.strip()
    if not c:
        return []
    if len(c) <= 23:
        return [c]
    face = tabi_font(68)
    toks = _kagaku_tokens(c, 708, face)
    if len(toks) <= 1:
        return [c]
    from .jp_wrap import has_unclosed_quote
    target = len(c) * 0.50
    best_i, best_score = None, 1e9
    for i in range(1, len(toks)):
        l_str = "".join(toks[:i]).strip()
        r_str = "".join(toks[i:]).strip()
        if len(l_str) < 8 or len(r_str) < 8:
            continue
        if has_unclosed_quote(l_str, r_str):
            continue
        if any(l_str.endswith(ad) for ad in ADNOMINAL_TAILS):
            continue
        if r_str[0] in NO_START or l_str[-1] in NO_END:
            continue
        if ("\u4e00" <= l_str[-1] <= "\u9fff") and ("\u3041" <= r_str[0] <= "\u3096"):
            continue
        if (l_str.endswith("年") and re.match(r"^[0-9０-９]+月", r_str)) or (l_str.endswith("月") and re.match(r"^[0-9０-９]+日", r_str)):
            continue
        if r_str.startswith(("いう", "けた", "めた", "ている", "ていく", "れた", "れる", "ない", "なく", "なかった", "ちみつ", "すら", "さえ", "だけ", "しか", "ばかり", "なのに")):
            continue
        score = abs(len(l_str) - target)
        if l_str.endswith("の") and not l_str.endswith(("もの", "こと", "なの")):
            score += 6.5
        if any(l_str.endswith(suf) for suf in _KAGAKU_BUNSETSU_ENDINGS):
            score -= 2.6
        if score < best_score:
            best_score = score
            best_i = i
    if best_i is None:
        return [c]
    left_part = "".join(toks[:best_i]).strip()
    right_part = "".join(toks[best_i:]).strip()
    out: list[str] = []
    for sub in (left_part, right_part):
        if len(sub) > 24:
            out.extend(_kagaku_v4_split_clause(sub))
        else:
            out.append(sub)
    return out


def _kagaku_v4_punch_chunks(line: str) -> list[str]:
    """Full-clause VREW subtitle chunker for Channel 2 ('kagaku' v4.0): 10-23 chars (1-2 lines) resting 2.0-3.2s per card."""
    s = line.strip()
    if not s:
        return []
    from .jp_wrap import has_unclosed_quote
    raw_clauses = [p.strip() for p in _KAGAKU_CLAUSE_SPLIT_RE.split(s) if p.strip()]
    clauses: list[str] = []
    idx = 0
    while idx < len(raw_clauses):
        cur = raw_clauses[idx]
        while idx + 1 < len(raw_clauses) and has_unclosed_quote(cur, "".join(raw_clauses[idx + 1:])):
            idx += 1
            cur += raw_clauses[idx]
        clauses.append(cur)
        idx += 1
    beats: list[str] = []
    for cl in clauses:
        beats.extend(_kagaku_v4_split_clause(cl))
    # Merge short <=7 char lead-ins (e.g. 「1つ目、」「実は今も、」) into their clause if combined <= 23 chars so cards never flash <1.5s
    merged: list[str] = []
    i = 0
    while i < len(beats):
        b = beats[i]
        b_core = len(b.rstrip("、，。！？!?"))
        if b_core <= 8 and i + 1 < len(beats):
            comb = b + beats[i + 1]
            if len(comb) <= 23:
                beats[i + 1] = comb
                i += 1
                continue
            if not (b_core >= 5 and b.endswith(("、", "，", "。"))):
                resplit = _kagaku_v4_split_clause(comb)
                if len(resplit) >= 2 and all(len(x.rstrip("、，。！？!?")) >= 8 for x in resplit):
                    merged.append(resplit[0])
                    beats[i + 1] = "".join(resplit[1:])
                    i += 1
                    continue
        merged.append(b)
        i += 1
    return [_kagaku_v4_wrap_beat(b) for b in (merged or [s])]


_JINTAI_NUM_TAIL_RE = re.compile(
    r"[0-9０-９一二三四五六七八九十百千万%％分秒時間歳倍割度℃人回個本枚つkgキロミリセンチm]$"
)
_JINTAI_POST_NUM_MODS = (
    "以上", "以下", "未満", "超え", "超", "ほど", "近く", "多く", "少なく",
    "長く", "短く", "高く", "低く", "速く", "遅く", "前後", "連続", "ぶり",
    "ずつ", "だけ", "しか", "も",
)


def _jintai_v4_split_single_card(clause: str) -> list[str]:
    """Split a clause into crisp 1-line @buzzskeleton cards (7-13 visible chars) without tearing quotes, numbers, or okurigana."""
    c = clause.strip()
    if not c:
        return []
    vis_len = len(re.sub(r"[、，。]", "", c))
    if vis_len <= 13:
        return [c]
    face = shoku_font(74)
    toks = _kagaku_tokens(c, 674, face)
    if len(toks) <= 1:
        return [c]
    from .jp_wrap import has_unclosed_quote
    n_parts = 3 if vis_len >= 27 else 2
    target = len(c) / float(n_parts)
    best_i, best_score = None, 1e9
    for i in range(1, len(toks)):
        l_str = "".join(toks[:i]).strip()
        r_str = "".join(toks[i:]).strip()
        l_vis = len(re.sub(r"[、，。]", "", l_str))
        r_vis = len(re.sub(r"[、，。]", "", r_str))
        allow_3char_topic = (l_vis == 3 and l_str.endswith(("は", "で", "に", "も", "と")) and 7 <= r_vis <= 12)
        if (l_vis < 4 and not allow_3char_topic) or r_vis < 4:
            continue
        if has_unclosed_quote(l_str, r_str):
            continue
        if any(l_str.endswith(ad) for ad in ADNOMINAL_TAILS):
            continue
        if r_str[0] in NO_START or l_str[-1] in NO_END:
            continue
        if ("\u4e00" <= l_str[-1] <= "\u9fff") and ("\u3041" <= r_str[0] <= "\u3096"):
            continue
        if r_str.startswith(("いう", "けた", "めた", "ている", "ていく", "れた", "れる", "ない", "です", "ます", "だ", "のだ", "なのだ", "だった", "すら", "さえ", "だけ", "しか", "ばかり", "なのに")):
            continue
        # Keep numeric ranges intact (e.g. 「10分から20分」 never splits into 「10分から」 / 「20分」)
        if l_str.endswith("から") and re.match(r"^[0-9０-９一二三四五六七八九十百千万]", r_str):
            continue
        # Keep numbers/units bound to post-numeric quantifiers/comparatives (「20分多く」「90分以上」「8分未満」)
        if _JINTAI_NUM_TAIL_RE.search(l_str) and r_str.startswith(_JINTAI_POST_NUM_MODS):
            continue
        score = abs(len(l_str) - target)
        # Penalize stranding adnominal 「の」 at the end of a card (「睡眠の / 質」)
        if l_str.endswith("の") and not l_str.endswith(("もの", "ことなの", "なの")):
            score += 9.0
        # Penalize stranding bound/formal head nouns (「〜ない / 人は」「〜する / こと」) onto the next card
        if r_str.startswith(("人は", "人が", "人も", "人の", "こと", "もの", "ため", "わけ", "はず")):
            score += 7.5
        if l_vis <= 4 or r_vis <= 4:
            score += 5.5
        if l_vis > 13:
            score += (l_vis - 13) * 3.5
        if any(l_str.endswith(suf) for suf in _KAGAKU_BUNSETSU_ENDINGS):
            score -= 2.4
        if score < best_score:
            best_score = score
            best_i = i
    if best_i is None:
        return [c]
    left_part = "".join(toks[:best_i]).strip()
    right_part = "".join(toks[best_i:]).strip()
    out: list[str] = []
    for sub in (left_part, right_part):
        if len(re.sub(r"[、，。]", "", sub)) > 13:
            out.extend(_jintai_v4_split_single_card(sub))
        else:
            out.append(sub)
    return out


def _jintai_v4_single_line_chunks(line: str) -> list[str]:
    """1-line giant sticker subtitle chunker for Channel 3 ('jintai' v4.1, @buzzskeleton 7-13 char rhythm).
    Preserves exact characters of `line` so `voice.py` phoneme timing stays 100% exact; punctuation is stripped at draw time."""
    s = line.strip()
    if not s:
        return []
    from .jp_wrap import has_unclosed_quote
    raw_clauses = [p.strip() for p in _KAGAKU_CLAUSE_SPLIT_RE.split(s) if p.strip()]
    clauses: list[str] = []
    idx = 0
    while idx < len(raw_clauses):
        cur = raw_clauses[idx]
        while idx + 1 < len(raw_clauses) and has_unclosed_quote(cur, "".join(raw_clauses[idx + 1:])):
            idx += 1
            cur += raw_clauses[idx]
        clauses.append(cur)
        idx += 1
    beats: list[str] = []
    for cl in clauses:
        beats.extend(_jintai_v4_split_single_card(cl))
    merged: list[str] = []
    i = 0
    while i < len(beats):
        b = beats[i]
        b_vis = len(re.sub(r"[、，。！？!?]", "", b))
        if b_vis <= 4 and i + 1 < len(beats):
            nxt_vis = len(re.sub(r"[、，。！？!?]", "", beats[i + 1]))
            if b_vis + nxt_vis <= 13:
                beats[i + 1] = b + beats[i + 1]
                i += 1
                continue
        if b_vis <= 4 and merged and not merged[-1].endswith(("、", "，", "。")):
            prev_vis = len(re.sub(r"[、，。！？!?]", "", merged[-1]))
            if prev_vis + b_vis <= 14:
                merged[-1] = merged[-1] + b
                i += 1
                continue
        merged.append(b)
        i += 1
    return merged or [s]


def caption_chunks(line):
    """Split a spoken line into captions of one or two lines, broken only between Japanese phrases."""
    from .jp_wrap import has_unclosed_quote
    line = re.sub(r"([0-9０-９])パーセント", r"\g<1>％", line)
    if getattr(style, "rekishi", False):
        from .rekishi import rekishi_caption_chunks
        return rekishi_caption_chunks(line)
    if style.jintai:
        return _jintai_v4_single_line_chunks(line)
    if style.kagaku or style.yasei or style.ura or style.okane or style.edo or style.shoku or style.jinja or style.tabi or getattr(style, "showa_cinema", False) or getattr(style, "kotoba", False) or getattr(style, "otona", False) or getattr(style, "chiri", False) or getattr(style, "misuteri", False) or style.layout == "magazine":
        return _kagaku_v4_punch_chunks(line)
    if style.koshitsu:
        from .koshitsu import split_koshitsu_sub_chunks
        from .jp_wrap import split_balanced_rows
        return [
            "\n".join(split_balanced_rows(ch, max_rows=2, max_chars_one=14, target_max_chars=14, strip_comma_at_break=False))
            for ch in split_koshitsu_sub_chunks(line, max_chars=22)
        ]
    if getattr(style, "kotoba", False):
        from .jp_wrap import split_balanced_rows
        return ["\n".join(split_balanced_rows(line, max_rows=3, max_chars_one=12, target_max_chars=11, strip_comma_at_break=False))]
    if getattr(style, "otona", False) or getattr(style, "chiri", False):
        from .jp_wrap import split_balanced_rows
        return ["\n".join(split_balanced_rows(line, max_rows=3, max_chars_one=14, target_max_chars=14, strip_comma_at_break=False))]
    if is_clean_2tier_style() or style.yasei:
        return _kagaku_caption_chunks(line)
    cap_size = MAG_CAPTION_SIZE if style.layout == "magazine" else CAPTION_SIZE
    face = font(cap_size) if style.layout == "magazine" else face_of(style.family, cap_size, True)
    # "showa", "kiroku" (and the board frames): shorter captions, printed larger; "magazine": 58px short beats left of x=918
    width = (SHOWA_CHUNK if style.retro or style.kiroku or style.uchu or style.fushi
             else MAG_CAPTION_WIDTH if style.layout == "magazine" else CAPTION_WIDTH)
    # Merge short `「…」` / `『…』` quotes that fit on one line so `balanced()` never tears a quote across two cards
    raw_pieces = [piece for part in phrases(line) for piece in split_wide(part, width, face)]
    pieces = []
    idx = 0
    while idx < len(raw_pieces):
        cur = raw_pieces[idx]
        if any(op in cur and cl not in cur for op, cl in (("「", "」"), ("『", "』"))):
            acc = cur
            j = idx + 1
            while j < len(raw_pieces):
                acc += raw_pieces[j]
                if not has_unclosed_quote(acc, "".join(raw_pieces[j + 1:])):
                    if face.getlength(acc) <= width:
                        cur = acc
                        idx = j
                    break
                j += 1
        pieces.append(cur)
        idx += 1
    if not pieces:
        return []

    def one_line(group):
        return face.getlength("".join(group)) <= width

    def lines(group):
        return ["".join(line).strip() for line in balanced(group, one_line, face.getlength)]

    captions = balanced(pieces, lambda group: len(lines(group)) <= 2, face.getlength)
    return ["\n".join(lines(group)) for group in captions]


def text(draw, x, y, value, size, fill=None, *, bold=True, anchor="lt", spacing=18):
    """Draw lines of text from y; returns the y just below the last line."""
    fill = fill or style.text
    for line_index, line in enumerate(value.splitlines()):
        draw.text((x, y + line_index * (size + spacing)), line, font=font(size, bold), fill=fill, anchor=anchor)
    return y + block_height(value, size, spacing)


def label(draw, x, y, value, fill=None, color=None):
    width = int(font(28).getlength(value)) + 42
    draw.rounded_rectangle((x, y, x + width, y + 58), radius=9, fill=fill or style.accent)
    text(draw, x + 21, y + 14, value, 28, color or style.tag_text)


@lru_cache(maxsize=2)
def paper_grain(color):
    """A flat paper colour with faint fibres and darker, aged edges."""
    import random
    rng = random.Random(7)
    small = Image.new("L", (W // 4, H // 4))
    small.putdata([rng.randint(0, 255) for _ in range(small.width * small.height)])
    noise = small.filter(ImageFilter.GaussianBlur(1.2)).resize((W, H), Image.Resampling.BICUBIC)
    base = Image.new("RGB", (W, H), color)
    darker = Image.eval(base, lambda level: int(level * 0.86))
    vignette = Image.new("L", (W, H), 0)
    ImageDraw.Draw(vignette).rounded_rectangle((60, 60, W - 60, H - 60), radius=200, fill=255)
    edges = Image.eval(vignette.filter(ImageFilter.GaussianBlur(110)), lambda level: 255 - level)
    aged = Image.composite(darker, base, edges)
    speckle = Image.eval(noise, lambda level: max(0, 150 - level) // 6)   # 0..25, mostly 0
    return Image.composite(Image.eval(aged, lambda level: int(level * 0.93)), aged, speckle)


# --- motion: pictures that move, text that comes in, transitions between scenes, film grain (paper) ---
PHOTO_TOP, PHOTO_HEIGHT = 338, 700
STORY_TOP, STORY_HEIGHT = 172, 1258     # "story": the picture from under the masthead to above the captions
INK_TOP, INK_HEIGHT = 0, 1480           # "history": the picture from the top of the frame, melting into the page
INK_GOLD = "#d9b96a"
FULL_TEXT_CENTRE, FULL_TEXT_FOOT, OUTLINE = 1300, 1420, "#140e08"   # "full": the middle of the headline and of a
# quote, the lowest their foot may come (the captions run under it), the colour of the text's outline
# "goods": the footage card is 960×760 at (60, 920) (the source is a vertical phone video: a tall card keeps more of
# it); its picture is made 1080 wide and then fitted. The product's card is 600 square at (240, 120).
GOODS_CARD, GOODS_PRODUCT, GOODS_BAR_Y, GOODS_CAPTION_Y = (60, 920, 960, 760), (240, 120, 600), 750, 1782
BAND_TOP, BAND_HEIGHT = 470, 780       # "band": the picture in a wide band across the middle (about 7:5)
# "square": the picture shown in a 960 x 960 square from (60, 470); the title rows above it, the middle of the captions
# and of a quote under it (clear of the app's text at the foot of the screen)
SQUARE_X, SQUARE_TOP, SQUARE_SIDE = 60, 470, 960
SQUARE_CAPTION_CENTRE, SQUARE_QUOTE_CENTRE, SQUARE_TITLE = 1548, 1566, (150, 445)
# "album": the picture is made full width (W x ALBUM_HEIGHT) and set into the print at ALBUM_W x ALBUM_SHOWN
ALBUM_X, ALBUM_TOP, ALBUM_W, ALBUM_SHOWN = 80, 196, 920, 1000
ALBUM_HEIGHT = round(ALBUM_SHOWN * W / ALBUM_W)
MAG_HEIGHT = 1000                      # "magazine": 1080x1000 portrait stage across the top (keeps lower page inside TikTok Safe-Zone y<=1465)
MAG_SAFE_CX, MAG_CAPTION_WIDTH, MAG_CAPTION_SIZE = 540, 708, 58   # "magazine" v4.0 centered Safe-Zone (cx = 540, x = 176..904 < 920)
MAG_INLINE_RED_RE = re.compile(
    r"(?:明治|大正|昭和|平成|令和)[0-9０-９一二三四五六七八九十元]+年"
    r"|[0-9０-９]+(?:[.,][0-9０-９]+)?(?:億|万|千|百)?(?:年間|年後|年前|年|週間|週|か月|ヶ月|カ月|月|日間|日後|日前|日|時間|分間|分|秒間|秒|歳|名|人|回|度|％|%|トン|円|ページ|通|機|隻|本|行|首|枚|倍|割|キロ|選|つ目|位)"
    r"|(?:一|二|三|四|五)つ目|第[一二三四五1-5１-５]位"
    r"|「[^」]{2,11}」|『[^』]{2,11}』"
    r"|全ての責任|全責任|全員無罪|命令違反|勅命違反|前代未聞|世界唯一|世界最高権威|世界最高|日本最高|史上初|歴史上初|側室ゼロ|増額なし|一切口をつけず|一本取られた|日本分断|北海道分断|ただ一人|一人も|命乞い|極秘|拒否|絶句|奇襲|誤解|奇跡|命の恩人|半日"
)


def _spans_from_mask(row: str, mask: list[bool]) -> list[tuple[str, bool]]:
    if not row:
        return [("", False)]
    spans: list[tuple[str, bool]] = []
    cur_ch, cur_flag = [row[0]], bool(mask[0])
    for ch, flag in zip(row[1:], mask[1:]):
        bflag = bool(flag)
        if bflag == cur_flag:
            cur_ch.append(ch)
        else:
            spans.append(("".join(cur_ch), cur_flag))
            cur_ch, cur_flag = [ch], bflag
    spans.append(("".join(cur_ch), cur_flag))
    return spans


def _magazine_highlight_spans(row: str) -> list[tuple[str, bool]]:
    """Split a 'magazine' text row into [(segment, is_crimson)] for Shukan-Bunshun style red accents (#c8102e)."""
    if not row:
        return [("", False)]
    auto_hits = {m.group(0) for m in MAG_INLINE_RED_RE.finditer(row)}
    terms = tuple(sorted({*KEYWORDS, *auto_hits}, key=len, reverse=True))
    if not terms:
        return [(row, False)]
    spans, rest = [], row
    while rest:
        hits = [(rest.find(w), w) for w in terms if w and w in rest]
        if not hits:
            spans.append((rest, False))
            break
        at, word = min(hits, key=lambda h: (h[0], -len(h[1])))
        if at:
            spans.append((rest[:at], False))
        spans.append((word, True))
        rest = rest[at + len(word):]
    return spans


def _draw_magazine_row(draw, cx: float, y_top: int, row: str, face, base_fill: str, accent_fill: str,
                       stroke_w: int = 0, precomputed_spans: list[tuple[str, bool]] | None = None):
    """Draw one centered 'magazine' row with common ascender baseline so inline crimson keywords/numbers align seamlessly."""
    if not row:
        return
    asc_top = y_top - face.getbbox(row, anchor="la")[1]
    x = cx - face.getlength(row) / 2.0
    spans = precomputed_spans if precomputed_spans is not None else _magazine_highlight_spans(row)
    for seg, is_accent in spans:
        col = accent_fill if is_accent else base_fill
        if stroke_w > 0:
            draw.text((x, asc_top), seg, font=face, fill=col, anchor="la", stroke_width=stroke_w, stroke_fill=col)
        else:
            draw.text((x, asc_top), seg, font=face, fill=col, anchor="la")
        x += face.getlength(seg)
# "slide": the card, the picture window in it (the picture is made W x SLIDE_HEIGHT, then set in at SLIDE_PW x SLIDE_PH)
SLIDE_CARD = (36, 620, W - 36, 1510)
SLIDE_PX, SLIDE_PY, SLIDE_PW, SLIDE_PH = 424, 790, 594, 400
SLIDE_HEIGHT = round(SLIDE_PH * W / SLIDE_PW)
SLIDE_YELLOW = "#ffd21f"
# "jidai": the picture from under the title bar (the top of the frame stays clear of the app's own tabs), the
# shade on its foot, where the headline's foot stands, the middle of the captions under the picture, their size
JIDAI_TOP, JIDAI_HEIGHT, JIDAI_SHADE = 290, 1180, 460
JIDAI_FOOT, JIKEN_TOP = 290 + 1180, 384   # "jiken": the same foot of the picture under a taller title bar
JIDAI_HEAD_FOOT, JIDAI_CAPTION_CENTRE, JIDAI_CAPTION = 1428, 1600, 60
JIDAI_QUOTE_FOOT = 1560
# "kami": the rank at the top, the name box, the middle of the captions; the yellow and orange of the letters
KAMI_RANK_Y, KAMI_NAME_Y, KAMI_CAPTION_Y, KAMI_CAPTION = 110, 1330, 1430, 66
KAMI_YELLOW, KAMI_ORANGE, KAMI_INK = "#ffe100", "#ff7a00", "#2b1200"
# "nazo": the middle of the captions, their size, the colours of the keywords, the figure, the hook's keywords
NAZO_CAPTION_Y, NAZO_CAPTION = 1290, 60
NAZO_ORANGE, NAZO_GOLD, NAZO_RED = "#ffa035", "#f3c66b", "#e3262c"
# "showa": the yellow and red of the hook and the chapter card, the size of the captions
SHOWA_YELLOW, SHOWA_RED, SHOWA_CAPTION = "#ffe14d", "#ff3b30", 74
# "kiroku": the gold, the red of the label, the ivory, the navy of the caption box; the top right of the year tag; the
# middle of the red label, the top of the picture's note, the middle of the captions and their size; how long the card
# of a scene with a value stays; the line (share of the frame's height) a face stays above, on the first picture (the
# title card) and on the others (the red label)
KIROKU_GOLD, KIROKU_RED, KIROKU_IVORY, KIROKU_NAVY = "#dcb86c", "#c62f2b", "#f4eddd", (8, 13, 23)
KIROKU_ERA = (W - 54, 196)
KIROKU_LABEL_Y, KIROKU_NOTE_Y, KIROKU_CAPTION_Y, KIROKU_CAPTION = 1088, 1196, 1396, 62
KIROKU_CARD_SECONDS = 3.0
# the summary (11/12/2026): the foot of its headline; its cards, rows one under the other since the trial of
# 11/12/2026 (their top, their size, the gap between two, the width of the picture at the head of a row)
KIROKU_SUMMARY_Y, KIROKU_POINT_Y, KIROKU_POINT_W, KIROKU_POINT_H, KIROKU_POINT_GAP = 566, 612, 1000, 204, 22
KIROKU_POINT_PICTURE = 300
# the title card of the first scene: about how long it stays, how long it takes to go (trial of 11/12/2026: on the
# first two videos it stayed for the whole first scene, 17 seconds on the Yamato video)
KIROKU_TITLE_SECONDS, KIROKU_TITLE_OUT = 5.0, 0.4
KIROKU_HOOK_LINE, KIROKU_LINE = 0.36, 0.54
# "kiroku" with "fx": window (12/12/2026): the top of the video's title (the question of the title card, there
# all through once the card has gone: owner, of the first trial, "có thể làm 1 cái tiêu đề trên đầu video đc k"); the
# window (left, top, side), the middle of the label (on the window's foot), the top of the note and the middle of the
# captions under it; the line a face stays above in the window (the label lies over its foot)
KIROKU_TOP_Y = 190
KIROKU_WINDOW = (100, 380, 880)
KIROKU_WINDOW_LABEL_Y, KIROKU_WINDOW_NOTE_Y, KIROKU_WINDOW_CAPTION_Y = 1260, 1320, 1480
KIROKU_WINDOW_LINE = 0.93
KIROKU_TOP = ""   # the question of the title card (the first scene's headline): scenes_for() and stills() set it
# "uchu": the purple tag of the kicker (its top), the top of the big label (a picture's note, a scene's value), the
# middle of the hook (share of the height), the size of the captions, the red of the keywords
UCHU_TAG_Y, UCHU_LABEL_Y, UCHU_HOOK, UCHU_CAPTION, UCHU_RED = 196, 318, 0.62, 64, "#ff3b3b"
UCHU_WHOLE = 0.44   # the middle of a whole picture (a planet), as a share of the height
# "ikimono": the window (left, top, width, height: 3:2), the height the picture is shot at (W wide), the top of the
# big label, the middle of the captions and of the hook, the largest size of the label and of the hook, the yellow of
# the keywords, the radius of the window's corners
IKIMONO_WINDOW = (60, 540, 960, 640)
IKIMONO_SHOT = 720
IKIMONO_LABEL_Y, IKIMONO_CAPTION_Y, IKIMONO_HOOK_Y = 318, 1310, 1360
IKIMONO_LABEL, IKIMONO_HOOK, IKIMONO_YELLOW, IKIMONO_RADIUS = 92, 76, "#ffd43b", 28
# "meiga": the top of the label, the middle of the captions and of the hook, the gold of the keywords
MEIGA_LABEL_Y, MEIGA_CAPTION_Y, MEIGA_HOOK_Y = 300, 1410, 1405
MEIGA_GOLD = "#f2c14e"
# Center-Stage 4:3 frames (16/12/2026, owner: "k nên ép hình ảnh phải full 9:16... rất hợp lí, đẹp hơn hẳn"):
# "shoku" (K9), "jinja" (K10), "kagaku" (K2) and horizontal scenes of "edo" (K8 Smart Aspect) frame media inside an
# uncovered 1080x820 (~4:3) center stage at y=442..1262; "kiroku" (K6) frames archival 4:3 WWII films/ships/aircraft
# inside an exact 4:3 1080x810 stage at y=342..1152, keeping all titles and captions completely outside the picture.
STAGE_4_3_TOP, STAGE_4_3_H = 415, 820
STAGE_CAPTION_Y = 1350
KAGAKU_SAFE_CX = 486
KAGAKU_SAFE_RIGHT = 888
KAGAKU_CAPTION_Y, KAGAKU_HOOK_Y = 1342, 1338
KIROKU_STAGE_TOP, KIROKU_STAGE_H = 342, 810
KIROKU_STAGE_NOTE_Y, KIROKU_STAGE_LABEL_Y, KIROKU_STAGE_CAPTION_Y = 1162, 1336, 1555
# "fushi": the orange of the keywords, the white page and the grey box of the cover; the band of the cover's picture
# (its top and height); the middle of the captions and their size; the middle of a card's words; the seconds the cover
# takes to go white at its end; the typeface (Noto Serif JP, the variable font, set at its heaviest weight)
FUSHI_ORANGE, FUSHI_PAGE, FUSHI_BOX = "#f77a1c", "#fdfdfd", "#d2d2d2"
FUSHI_COVER_TOP, FUSHI_COVER_HEIGHT = 790, 920
FUSHI_CAPTION_Y, FUSHI_CAPTION, FUSHI_CARD_Y = 1210, 66, 900
FUSHI_WHITE_OUT = 0.3
FUSHI_LINE = 0.56   # the line (share of the frame's height) a face stays above on a picture under the captions
FUSHI_FONT = "fonts/NotoSerifJP-wght.ttf"
SHOWA_CHUNK = 690   # the width a caption row may take at CAPTION_SIZE: about 13 characters, 980 px once printed   # the hook runs from the foot of the picture onto the black under it: it covers less of the face
BOXES = {"story": (STORY_TOP, STORY_HEIGHT), "ink": (INK_TOP, INK_HEIGHT), "full": (0, H),
         "band": (BAND_TOP, BAND_HEIGHT), "album": (ALBUM_TOP, ALBUM_HEIGHT), "magazine": (0, MAG_HEIGHT),
         "slide": (0, SLIDE_HEIGHT), "jidai": (JIDAI_TOP, JIDAI_HEIGHT),
         "goods": (GOODS_CARD[1], round(GOODS_CARD[3] * W / GOODS_CARD[2])), "kami": (0, H), "nazo": (0, H),
         "talk": (360, 560)}
ON_PICTURE = ("story", "ink", "full")   # frames whose headline and quote are printed on the picture


def box_height(name):
    """Height of the picture in the frame of the style `name` (for what is cut to fit it: a clip)."""
    if name == "rekishi":
        return 1080
    if name == "yasei":
        return 880
    if name == "okane":
        return 1350
    if name == "kiroku":
        return KIROKU_STAGE_H
    return BOXES.get(STYLES[name].layout, (PHOTO_TOP, PHOTO_HEIGHT))[1]


def photo_box():
    """Top and height of the picture in the current frame."""
    return BOXES.get(style.layout, (PHOTO_TOP, PHOTO_HEIGHT))


def page_area():
    """The part of the frame that turns like a page, goes dark in a dip (the rest stays)."""
    if style.layout == "band":   # the title at the top stays while the scene changes under it
        return (0, BAND_TOP - (16 if style.square else 90), W, H)
    if style.layout in ("full", "magazine", "slide", "goods", "kami", "nazo", "talk"):
        return (0, 0, W, H)
    if style.layout == "jidai":   # the title bar stays while the scene changes under it
        return (0, JIDAI_TOP, W, H)
    if style.layout == "album":   # the kicker at the top stays
        return (0, 150, W, H)
    return (0, 0, W, 1752) if style.layout in ON_PICTURE else (0, 245, W, 1700)


def caption_centre():
    if HOST and style.layout == "band":
        return HOST_CAPTION_CENTRE
    if style.square:
        return SQUARE_CAPTION_CENTRE
    if style.ikimono:
        return IKIMONO_CAPTION_Y
    if style.kagaku:
        return KAGAKU_CAPTION_Y
    if style.shoku or style.jinja or style.edo:
        return STAGE_CAPTION_Y
    if style.meiga:
        return MEIGA_CAPTION_Y
    return {"story": 1590, "ink": 1614, "full": 1560, "band": 1590, "album": 1652, "magazine": 1356,
            "slide": 1392, "jidai": JIDAI_CAPTION_CENTRE, "goods": GOODS_CAPTION_Y, "kami": KAMI_CAPTION_Y,
            "nazo": NAZO_CAPTION_Y}.get(style.layout, 1598)
TEXT_IN, CAPTION_IN, PHOTO_FADE, TRANSITION = 0.45, 0.2, 0.5, 0.5   # seconds
HOOK_SECONDS = 5.0   # the first picture of a video with "fx" stays at most this long (owner, 21/11/2026)
MOTIONS = ("in", "right", "out", "left")   # one per picture, in turn


def ease(value):
    value = min(1.0, max(0.0, value))
    return value * value * (3 - 2 * value)


def crop_photo(image, height, focus=(0.5, 0.5), zoom=1.0, shift=0.0):
    """The part of the picture shown: `zoom` 1 fills the frame, `shift` moves the window sideways (-1 to 1)."""
    iw, ih = image.size
    scale = max(W / iw, height / ih) * zoom
    cw, ch = min(iw, W / scale), min(ih, height / scale)
    left = max(0.0, (iw - cw) * min(1, max(0, focus[0] + shift)))
    top = max(0.0, (ih - ch) * min(1, max(0, focus[1])))
    return image.resize((W, height), Image.Resampling.BICUBIC, box=(left, top, left + cw, top + ch))


@lru_cache(maxsize=8)
def backdrop(key, height):
    image = BACKDROPS[key]
    soft = crop_photo(image, height).resize((W // 8, height // 8)).filter(ImageFilter.GaussianBlur(6))
    return Image.eval(soft.resize((W, height), Image.Resampling.BICUBIC), lambda level: level * 0.45)


BACKDROPS = {}


def whole_photo(image, position, height):
    """Show the whole picture (portraits, charts, documents) over a blurred copy of itself; it grows slowly."""
    if style.meiga:
        return meiga_whole(image, position, height)
    if style.uchu and not style.ikimono:
        return uchu_whole(image, position, height)
    if image.info.get("clip"):   # a frame of a clip: its own backdrop each time (the id of a frame is reused)
        soft = crop_photo(image, height).resize((W // 8, height // 8)).filter(ImageFilter.GaussianBlur(6))
        frame = Image.eval(soft.resize((W, height), Image.Resampling.BICUBIC), lambda level: level * 0.45)
    else:
        BACKDROPS[id(image)] = image
        frame = backdrop(id(image), height).copy()
    scale = min(W / image.width, height / image.height) * (0.86 + 0.14 * position)
    size = (round(image.width * scale), round(image.height * scale))
    frame.paste(image.resize(size, Image.Resampling.BICUBIC), ((W - size[0]) // 2, (height - size[1]) // 2))
    return frame


def moving_photo(photo, t, kind, height=PHOTO_HEIGHT):
    """The picture at time t (0 at its start, 1 at its end, a little more while it fades out)."""
    t = min(1.25, max(0.0, t))
    if photo.fit == "contain":
        return whole_photo(photo.image, t if kind in ("in", "right") else 1 - min(1, t), height)
    if kind == "in":
        return crop_photo(photo.image, height, photo.focus, zoom=1.0 + 0.2 * t)
    if kind == "out":
        return crop_photo(photo.image, height, photo.focus, zoom=1.25 - 0.2 * t)
    direction = 1 if kind == "right" else -1
    return crop_photo(photo.image, height, photo.focus, zoom=1.18, shift=direction * (-0.3 + 0.6 * t))


# --- Moves chosen by name (news/edits.py MOVES). Their speed follows the time the picture is on screen: a short
# picture moves a shorter way, a long one a longer way, so neither rushes nor crawls.

CLOSE_UP = 1.8   # how close a close-up starts (1 = the picture fills the frame)


def clamp(value, low, high):
    return min(high, max(low, value))


def view(image, height, zoom, x, y):
    """The window of the picture at `zoom` (1 fills the frame); x and y (0 to 1) place it within the room left.
    Uses single-pass float32 sub-pixel bicubic warp when OpenCV is present to prevent 30fps integer-grid jitter.
    """
    iw, ih = image.size
    scale = max(W / iw, height / ih) * zoom
    cw, ch = min(float(iw), W / scale), min(float(ih), height / scale)
    left, top = max(0.0, (iw - cw) * clamp(x, 0, 1)), max(0.0, (ih - ch) * clamp(y, 0, 1))
    if image.mode == "RGB":
        try:
            import cv2
            import numpy as np
            arr = image.info.get("_np_rgb")
            if arr is None or arr.shape[:2] != (ih, iw):
                arr = np.asarray(image)
                image.info["_np_rgb"] = arr
            sx = cw / W
            sy = ch / height
            mat = np.array([[sx, 0.0, left + 0.5 * sx - 0.5],
                            [0.0, sy, top + 0.5 * sy - 0.5]], dtype=np.float32)
            warped = cv2.warpAffine(arr, mat, (W, height),
                                    flags=cv2.INTER_CUBIC | cv2.WARP_INVERSE_MAP,
                                    borderMode=cv2.BORDER_REFLECT_101)
            return Image.fromarray(warped)
        except Exception:
            pass
    return image.resize((W, height), Image.Resampling.BICUBIC, box=(left, top, left + cw, top + ch))


def pan_plan(size, across, along, centre, seconds, gentle=False):
    """Zoom, start and end (0 to 1 of the room) and length in pixels of a pan along one side of the picture.
    `size` is that side of the picture and `across` the same side of the frame; `along` is the scale that fills
    the frame. About 70 pixels a second around the focus point, kept inside the picture."""
    if gentle or FX.get("gentle"):   # "fx": gentle or 4:3 Center Stage: a short pan that keeps nearly the whole picture
        travel = clamp(40 * seconds, 120, 240)
        zoom = clamp((across + travel) / (size * along), 1.0, 1.12)
    else:
        travel = clamp(120 * seconds, 200, 760)   # owner, 19/11/2026: a picture must be seen to move all the time
        zoom = clamp((across + travel) / (size * along), 1.10, 1.50)
    room = size * along * zoom - across
    half = min(travel, room) / room / 2
    middle = clamp(centre, half, 1 - half)
    return zoom, middle - half, middle + half, min(travel, room)


def paced(t):
    """The rhythm of the camera ("fx": motion): it starts quicker and settles, but never stops. 0 to 1, as t."""
    if not FX.get("motion"):
        return t
    # a light rhythm only: the camera keeps moving to the end (the end speed is three quarters of the start);
    # the stronger settling of 17/11 looked like a still picture in its second half (owner, 19/11/2026)
    return 0.85 * t + 0.15 * (1 - (1 - min(t, 1.0)) ** 2)


PARALLAX = {}
PUSH, PAN = 0.07, 0.012   # how much more the nearest things grow in a push-in; their shift in a pan (share of the side)


def with_depth(photo, name, p):
    """The picture as the moving camera sees it at progress p of its move ("fx": depth): near things move more
    than far ones. A light move around the focus point, so that a face there keeps its shape."""
    if not FX.get("depth") or photo.fit == "contain" or not getattr(photo, "depth", True):
        return photo.image
    key = id(photo.image)
    if key not in PARALLAX:
        try:   # needs numpy, onnxruntime, opencv and the model: without them the picture simply stays flat
            from .depth import Parallax
            PARALLAX[key] = Parallax(photo.image, photo.focus)
        except Exception as error:
            if not PARALLAX.get("warned"):
                print(f"warning: depth effect off ({type(error).__name__}: {str(error)[:120]})")
            PARALLAX["warned"] = True
            PARALLAX[key] = None
    scene = PARALLAX[key]
    if scene is None:
        return photo.image
    width, height = scene.image.size
    swing = 2 * min(p, 1.25) - 1
    if name in ("pan-right", "pan-left"):
        return scene.at(pan_x=(-1 if name == "pan-right" else 1) * PAN * width * swing, push=0.3 * PUSH * p)
    if name in ("rise", "fall"):
        return scene.at(pan_y=(1 if name == "rise" else -1) * PAN * height * swing, push=0.3 * PUSH * p)
    if name in ("pull-back", "reveal"):
        return scene.at(push=PUSH * (1 - min(p, 1.0)))
    return scene.at(push=PUSH * p * (0.5 if name in ("hold", "close-up") else 1))


def _parallax_scene(photo):
    """Cached Depth-Anything-V2 Parallax instance for `photo`, or None when depth is disabled/unavailable."""
    if not FX.get("depth") or photo.fit == "contain" or not getattr(photo, "depth", True):
        return None
    key = id(photo.image)
    if key not in PARALLAX:
        try:
            from .depth import Parallax
            PARALLAX[key] = Parallax(photo.image, photo.focus)
        except Exception as error:
            if not PARALLAX.get("warned"):
                print(f"warning: depth effect off ({type(error).__name__}: {str(error)[:120]})")
            PARALLAX["warned"] = True
            PARALLAX[key] = None
    return PARALLAX[key]


def _camera_view(photo, name, p, height, zoom, vx, vy):
    """Render `photo` at `(zoom, vx, vy)` with single-pass float32 3D parallax (no double-resample jitter)."""
    scene = _parallax_scene(photo)
    if scene is None:
        return view(photo.image, height, zoom, vx, vy)
    width_s, height_s = scene.image.size
    push_k = 0.14 if style.kagaku else PUSH
    pan_k = 0.028 if style.kagaku else PAN
    swing = 2 * min(p, 1.25) - 1
    pan_x = pan_y = push_v = 0.0
    if name in ("pan-right", "pan-left"):
        pan_x = (-1 if name == "pan-right" else 1) * pan_k * width_s * swing
        push_v = 0.35 * push_k * p
    elif name in ("rise", "fall"):
        pan_y = (1 if name == "rise" else -1) * pan_k * height_s * swing
        push_v = 0.35 * push_k * p
    elif name in ("pull-back", "reveal"):
        push_v = push_k * (1 - min(p, 1.0))
    else:
        push_v = push_k * p * (0.65 if name in ("hold", "close-up") else 1.0)
    return scene.view_at(W, height, zoom, vx, vy, pan_x=pan_x, pan_y=pan_y, push=push_v)


def named_photo(photo, t, name, seconds, height=PHOTO_HEIGHT, delay=0.0):
    """The picture at time t (0 at its start, 1 at its end, a little more while it fades out) for a move of the
    catalogue; `seconds` is how long the picture stays. `delay`: seconds a punch-in waits (until the scene has
    arrived), so that its hit is seen."""
    t = clamp(t, 0.0, 1.25)
    p = paced(t)   # the steady moves follow the rhythm of the camera; reveal and punch-in have their own
    (fx, fy) = photo.focus
    if photo.fit == "contain":   # the whole picture: it grows, shrinks or stays
        # a quarter or more in size (owner, 25/11/2026: a whole picture growing by a tenth looked still, mostly in
        # the "album" print, which is smaller than the frame)
        small = 1 - clamp(0.05 * seconds, 0.22, 0.32)
        size = {"push-in": small + (1 - small) * min(1, p), "pull-back": 1 - (1 - small) * min(1, p)}.get(name, 1.0)
        return whole_photo(photo.image, (size - 0.86) / 0.14, height)
    gentle_stage = (height <= 860 and (is_clean_2tier_style() or style.kiroku))
    # at least 25 % closer or wider, so that even a 2-second picture is seen to move; stronger on full-bleed kagaku
    gain = clamp(0.11 * seconds, 0.34, 0.54) if (style.kagaku and not gentle_stage) else clamp(0.08 * seconds, 0.25, 0.45)
    if gentle_stage or FX.get("gentle"):   # "fx": gentle or 4:3 Center Stage: subtle zoom preserving full subject edges
        gain = clamp(0.025 * seconds, 0.08, 0.13)
    p_depth = t if name in ("reveal", "punch-in") else p
    if name == "push-in":
        return _camera_view(photo, name, p_depth, height, 1.0 + gain * p, fx, fy)
    if name == "pull-back":
        return _camera_view(photo, name, p_depth, height, max(1.0, 1.02 + gain * (1 - p)), fx, fy)
    if name == "close-up":   # tight around the focus point, continuously gliding closer (never stagnant)
        cu_gain = clamp(0.08 * seconds, 0.22, 0.42) if style.kagaku else clamp(0.05 * seconds, 0.10 if gentle_stage else 0.15, 0.22 if gentle_stage else 0.35)
        return _camera_view(photo, name, p_depth, height, (1.28 if gentle_stage else CLOSE_UP) + cu_gain * p, fx, fy)
    if name == "reveal":
        start, done = 1.0 + clamp(0.16 * seconds, 0.24 if gentle_stage else 0.45, 0.40 if gentle_stage else 0.8), 1 - (1 - min(1, t)) ** 2
        return _camera_view(photo, name, p_depth, height, start - (start - 1.0) * done, fx, fy)
    if name == "punch-in":
        quick, now = min(0.42, seconds * 0.28), max(0.0, t * seconds - delay)
        punch = 0.14 if gentle_stage else 0.22
        tail_rate = 0.025 if gentle_stage else (0.092 if style.kagaku else 0.065)
        if now < quick:
            u = now / max(1e-4, quick)
            # C1-continuous cubic surge whose velocity at u=1 smoothly matches `tail_rate * quick` (never freezes!)
            v1 = tail_rate * quick
            z = 1.0 + (2 * u ** 3 - 3 * u ** 2 + 1) * 0.0 + (u ** 3 - 2 * u ** 2 + u) * (2.2 * punch) + (-2 * u ** 3 + 3 * u ** 2) * punch + (u ** 3 - u ** 2) * v1
            return _camera_view(photo, name, p_depth, height, max(1.0, z), fx, fy)
        drift_x = clamp(fx + (0.035 if style.kagaku else 0.015) * math.sin(0.9 * (now - quick)), 0.05, 0.95)
        return _camera_view(photo, name, p_depth, height, 1.0 + punch + tail_rate * (now - quick), drift_x, fy)
    fill = max(W / photo.image.width, height / photo.image.height)
    if name in ("pan-right", "pan-left"):
        zoom, first, last, _ = pan_plan(photo.image.width, W, fill, fx, seconds, gentle=gentle_stage)
        if name == "pan-left":
            first, last = last, first
        return _camera_view(photo, name, p_depth, height, zoom, first + (last - first) * p, fy)
    if name in ("rise", "fall"):
        zoom, first, last, _ = pan_plan(photo.image.height, height, fill, fy, seconds, gentle=gentle_stage)
        if name == "rise":
            first, last = last, first
        return _camera_view(photo, name, p_depth, height, zoom, fx, first + (last - first) * p)
    hold_gain = clamp(0.06 * seconds, 0.16, 0.28) if style.kagaku else clamp(0.03 * seconds, 0.07, 0.13)
    return _camera_view(photo, name, p_depth, height, 1.0 + hold_gain * p, fx, fy)   # hold: smooth continuous drift


def move_warning(photo, seconds=5.0, height=PHOTO_HEIGHT):
    """Why the chosen move will not look good on this picture, or None."""
    image, name = photo.image, photo.move
    if not name or photo.fit == "contain":
        return None
    if is_clean_2tier_style() and adaptive_photo_is_landscape(photo):
        if (image.width / max(1, image.height)) > 2.10:
            return None
        height = adaptive_window_height(photo)
    fill = max(W / image.width, height / image.height)
    if name in ("pan-right", "pan-left") and pan_plan(image.width, W, fill, photo.focus[0], seconds)[3] < 100:
        return f"{name}: the picture is not wide enough to pan across (try rise, fall or push-in)"
    if name in ("rise", "fall") and pan_plan(image.height, height, fill, photo.focus[1], seconds)[3] < 100:
        return f"{name}: the picture is not tall enough to move along (try pan-left, pan-right or push-in)"
    if name == "close-up" and tuple(photo.focus) == (0.5, 0.5):
        return "close-up: no \"focus\" given, it closes in on the middle of the picture (put focus on the detail)"
    closest = {"close-up": CLOSE_UP + 0.25, "reveal": 1.8, "punch-in": 1.3}.get(name)
    if closest and W / (fill * closest) < 500:
        return f"{name}: the picture is small ({image.width}x{image.height}), it will look soft that close"
    return None


def clip_frame(photo, seconds):
    """The frame of a clip `seconds` after it starts, in the tone of its picture entry."""
    frame = photo.clip.at(seconds)
    if photo.tone != "color":
        from .custom import toned
        frame = toned(frame, photo.tone)
    frame = frame.copy()
    frame.info["clip"] = True
    return frame


# The rules of the edit about pictures (owner, 19/11/2026: "hook 5s đầu phải là ảnh đẹp, rồi ảnh k bị mất mặt").
# In the "story" frame the headline is printed on the foot of the picture and the hook line higher still: a face
# whose middle lies in that part is under the text. The first picture is the best one of the video.
HEADLINE_ZONE, HOOK_ZONE, HOOK_SIDE = 0.22, 0.34, 900
HOOK_SIDE_ENHANCED = 640   # a first picture that "fx": enhance enlarged may be this small, not smaller
FULL_LINE = 0.6   # "full": the text stands from about three fifths of the frame down: a face ends above it


def frame_windows(photo, seconds=5.0, height=PHOTO_HEIGHT):
    """The part of the picture the frame shows at the start and at the end of its move: two windows (left, top,
    right, bottom) in 0–1 of the picture. Asked of the code that makes the video itself: a picture whose grey rises
    from one side to the other is sent through the same move, and its edges in the frame say where they came from."""
    size = photo.image.size
    down = Image.linear_gradient("L").resize(size, Image.Resampling.BILINEAR)
    across = Image.linear_gradient("L").transpose(Image.Transpose.TRANSPOSE).resize(size, Image.Resampling.BILINEAR)
    windows = []
    for moment in (0.0, 1.0):
        def shown(probe):
            if photo.move:
                return named_photo(replace(photo, image=probe, depth=False), moment, photo.move, seconds, height)
            return view(probe, height, 1.0 + 0.2 * moment, *photo.focus)   # the automatic moves: up to a fifth closer
        sideways, upright = shown(across), shown(down)
        windows.append((sideways.getpixel((0, height // 2)) / 255, upright.getpixel((W // 2, 0)) / 255,
                        sideways.getpixel((W - 1, height // 2)) / 255, upright.getpixel((W // 2, height - 1)) / 255))
    return windows


def inside(box, window, slack=0.006):
    return (box[0] >= window[0] - slack and box[1] >= window[1] - slack
            and box[2] <= window[2] + slack and box[3] <= window[3] + slack)


def head_box(box):
    """Face box extended upward for hair, tiara (ティアラ) or headgear when the source photograph has room above the brow."""
    face_h = max(0.0, box[3] - box[1])
    share = 0.28 if style.layout == "magazine" else 0.10
    top = max(0.015, box[1] - share * face_h) if box[1] > 0.03 else box[1]
    return (box[0], min(box[1], top), box[2], box[3])


def edge_sliced(box, window):
    """Whether the left or right edge of `window` slices vertically through the interior of `box`."""
    bw, bh = box[2] - box[0], box[3] - box[1]
    if bw <= 0 or bh <= 0:
        return False
    if box[3] <= window[1] + 0.1 * bh or box[1] >= window[3] - 0.1 * bh:
        return False
    inner_l, inner_r = box[0] + 0.15 * bw, box[2] - 0.15 * bw
    return (inner_l < window[0] < inner_r) or (inner_l < window[2] < inner_r)


def face_warnings(photo, hook=False, seconds=5.0, height=PHOTO_HEIGHT, line=None):
    """Which of the owner's picture rules this picture breaks as it is framed (CLAUDE.md, "The picture rules of the
    edit"): the whole face (plus crown/hat headroom) stays inside the frame from the start of its move to the end, no
    bystander face is sliced vertically in half at the left/right edge, the text printed on the picture does not lie
    over it, and on the first picture (`hook`) the face is in the upper half. The faces are found by news/faces.py."""
    if photo.fit == "contain":
        return []
    if is_clean_2tier_style() and adaptive_photo_is_landscape(photo):
        if (photo.image.width / max(1, photo.image.height)) > 2.10:
            return []
        height = adaptive_window_height(photo)
        line = 1.01
    found = faces.find(photo.image)
    if not found:
        return []
    main = faces.main_faces(found)
    if not main:   # a crowd
        return []
    windows = frame_windows(photo, seconds, height)
    zone = (HOOK_ZONE if hook else HEADLINE_ZONE) if style.layout in ON_PICTURE + ("jidai",) else 0.0

    def place(box, window, part=0.5):   # how far down the frame the middle (or `part`) of the face is (0 top, 1 bottom)
        return (box[1] + (box[3] - box[1]) * part - window[1]) / max(0.001, window[3] - window[1])
    heads = [head_box(box) for box in main]
    face_cut = any(not inside(box, window) for box in main for window in windows)
    crown_cut = not face_cut and any(not inside(hbox, window) for hbox in heads for window in windows)
    cut = face_cut or crown_cut
    side_faces = [b for b in found if b not in main and faces.area(b) >= 0.12 * faces.area(found[0])] if len(found) <= faces.CROWD else []
    half_side = any(edge_sliced(b, window) for b in side_faces for window in windows)
    kept = [box for box, hbox in zip(main, heads) if all(inside(hbox, window) for window in windows)]
    if not kept:
        kept = [box for box in main if all(inside(box, window) for window in windows)]
    under = bool(zone) and any(place(box, window) > 1 - zone for box in kept for window in windows)
    if style.layout in ("full", "kami", "nazo"):   # the text stands in the middle of the picture: the whole face stays above it
        line = line or ((KIROKU_HOOK_LINE if hook else KIROKU_LINE) if style.kiroku else FULL_LINE)
        if style.fushi:   # nothing lies on the cover's picture; on the others the captions stand from about 0.57
            line = 1.01 if hook else FUSHI_LINE
        under = any(place(box, window, 1.0) > line for box in kept for window in windows)
    low = hook and any(place(box, windows[0]) > 0.5 for box in kept)
    advice = 'another move, the whole picture ("fit": "contain") or another picture'
    if cut and photo.move not in ("pan-right", "pan-left", "rise", "fall"):
        # the focus that puts the faces + headroom in the middle of the frame at its closest, if the frame can hold them
        tight = min(windows, key=lambda window: window[2] - window[0])
        wide, tall = tight[2] - tight[0], tight[3] - tight[1]
        targets = heads if (max(b[3] for b in heads) - min(b[1] for b in heads) < tall - 0.02) else main
        left, top = min(box[0] for box in targets), min(box[1] for box in targets)
        right, bottom = max(box[2] for box in targets), max(box[3] for box in targets)
        if right - left < wide - 0.02 and bottom - top < tall - 0.02:
            centred = (round(clamp(((left + right) / 2 - wide / 2) / max(0.001, 1 - wide), 0, 1), 2),
                       round(clamp(((top + bottom) / 2 - tall / 2) / max(0.001, 1 - tall), 0, 1), 2))
            again = frame_windows(replace(photo, focus=centred), seconds, height)
            if all(inside(box, window) for box in targets for window in again):
                advice = f'try "focus": {list(centred)}; or {advice}'
    said = []
    if face_cut:
        said.append("a face is cut by the frame or leaves it during the move (the whole face stays in the frame): "
                    + advice)
    elif crown_cut:
        said.append("headroom above a face (hair, tiara/crown or hat) is cut at the top edge during the move: "
                    + advice)
    if half_side:
        said.append("a person standing beside the subject is sliced vertically in half by the left/right edge: "
                    "shift focus_x, crop cleanly, mask or choose another picture")
    if under:
        said.append("a face lies under the " + ("captions" if style.fushi else "hook line" if hook else "headline")
                    + " printed on the "
                    + ("middle" if style.layout == "full" else "foot") + " of the picture: a picture or a framing "
                    "with the face higher")
    elif low:
        said.append("the hook: the face is in the lower half of the first picture (it belongs in the upper half, "
                    "clear of the hook line): a picture or a framing with the face higher")
    return said


def hook_warnings(photo):
    """The first picture of a video (the hook, about its first 5 seconds) is its best one: large and sharp, a
    photograph and not a page, a document or a collage (owner, 19/11/2026)."""
    said = []
    width, height = photo.source or photo.image.size   # the size of the file, before "fx": enhance enlarged it
    side = HOOK_SIDE_ENHANCED if photo.source else HOOK_SIDE
    if min(width, height) < side:
        said.append(f"the hook: the first picture is small ({width}x{height}, under {side} px on one side"
                    + (", even enlarged by the model" if photo.source else "")
                    + "), it will look soft: open on the best picture of the video")
    if photo.fit == "contain" or (not photo.depth and not photo.clip):   # a clip never gets the depth effect
        said.append("the hook: the first picture is shown whole or marked flat (a document, a page, a collage): "
                    "open on a photograph of the person, the place or the thing")
    crisp = sharp(photo.image)
    if crisp < SOFT:
        said.append(f"the hook: the first picture looks soft (sharpness {crisp}, under {SOFT}): look at it in "
                    f"full size, and open on a crisper picture if it is blurred")
    return said


STORY_TEXT = "#f8efd9"


def piece(kind, paint, order=0):
    """One element of a scene's text on its own layer, cut to what it holds: (kind, picture, (x, y), order). A row
    of text gets a soft shadow, so that it stands clear of the picture."""
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    paint(ImageDraw.Draw(layer))
    box = layer.getbbox()
    if not box:
        return None
    if kind == "row":
        box = (max(0, box[0] - 24), max(0, box[1] - 24), min(W, box[2] + 24), min(H, box[3] + 28))
        ink = layer.crop(box)
        soft = ImageChops.offset(ink.getchannel("A"), 0, 4).filter(ImageFilter.GaussianBlur(7))
        shadow = Image.new("RGBA", ink.size, (10, 6, 2, 0))
        shadow.putalpha(soft.point(lambda level: round(level * 0.6)))
        return kind, Image.alpha_composite(shadow, ink), box[:2], order
    return kind, layer.crop(box), box[:2], order


def story_layout(beat, release, has_photo, demo):
    """The "story" page: masthead with the kicker and the year of the scene, a large picture with the headline on its
    foot, the captions printed on the page under it, the credits at the bottom. Returns the page, the layer of the
    scene's text and, with "fx": text, that text as separate pieces that come in one after the other."""
    animated, parts = bool(FX.get("text")) and has_photo, []
    image = paper_grain(style.background).copy()
    draw = ImageDraw.Draw(image)
    ink = "#2a1d10"
    draw.rectangle((0, 0, W, 10), fill=style.accent)
    draw.rectangle((36, 26, W - 36, 31), fill=ink)
    draw.rectangle((36, 36, W - 36, 37), fill=ink)
    draw.rectangle((36, 146, W - 36, 147), fill=ink)
    draw.rectangle((36, 152, W - 36, 157), fill=ink)
    label(draw, 60, 62, release.kicker or "日本のニュース", style.accent, STORY_TEXT)
    if demo:
        text(draw, W // 2, 76, "動作確認", 28, GOLD, anchor="mt")
    if has_photo:
        draw.rectangle((0, STORY_TOP - 4, W, STORY_TOP + STORY_HEIGHT + 4), fill=style.photo_bed)
    draw.line((60, 1752, W - 60, 1752), fill=style.rule, width=2)
    if release.publisher:
        text(draw, 60, 1812, f"出典  {release.publisher}", 24, style.muted, bold=False)
    text(draw, W - 60, 1774, VOICE_CREDIT, 24, style.muted, bold=False, anchor="rt")
    if release.music:
        music = f"音楽  {release.music.title.rsplit('.', 1)[0]}"
        music, music_size = fit(music, 600, 22, 1, bold=False, smallest=16)
        text(draw, W - 60, 1812, music, music_size, style.muted, bold=False, anchor="rt")

    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    if not animated:   # animated: the year belongs to the page and stays still, only the scene's own text moves
        draw = ImageDraw.Draw(layer)
    if beat.era:
        era, era_size = fit(beat.era, 520, 68, 1, smallest=40)
        text(draw, W - 60, 46, era, era_size, style.accent, anchor="rt")
    else:
        text(draw, W - 60, 74, japanese_date(release), 35, style.muted, anchor="rt")
    draw = ImageDraw.Draw(layer)
    if not has_photo:   # a text card in the place of the picture
        draw.rounded_rectangle((70, 260, 1010, 1340), radius=32, fill=style.card, outline=style.rule, width=3)
        headline, size = fit(beat.headline, 840, 64, 3, smallest=40)
        y = text(draw, 119, 360, headline, size, style.card_ink)
        if beat.value:
            value, value_size = fit(beat.value, 840, 120, 1, smallest=56)
            y = text(draw, 119, y + 70, value, value_size, style.accent)
        if beat.evidence:
            evidence, evidence_size = fit(beat.evidence, 830, 40, 5, bold=False, smallest=26)
            text(draw, 119, y + 60, evidence, evidence_size, style.card_ink, bold=False)
        return image, layer, parts
    if animated:
        parts.append(piece("tag", lambda d: label(d, 60, STORY_TOP + 34, beat.label, style.tag, STORY_TEXT)))
    else:
        label(draw, 60, STORY_TOP + 34, beat.label, style.tag, STORY_TEXT)
    # the headline lies on the foot of the picture, over a dark gradient; built from the bottom up
    bottom = STORY_TOP + STORY_HEIGHT - 44
    blocks = []
    if beat.value:
        value, value_size = fit(beat.value, 960, 80, 1, smallest=56)
        blocks.append((value, value_size, style.value, True, 18))
    headline, size = fit(beat.headline, 960, 68 if len(beat.headline) < 25 else 56, 3, smallest=46)
    blocks.append((headline, size, STORY_TEXT, True, 18))
    if beat.evidence:
        evidence, evidence_size = fit(beat.evidence, 960, 34, 2, bold=False, smallest=26)
        blocks.append((evidence, evidence_size, STORY_TEXT, False, 12))
    heights = [block_height(value, size, spacing) for value, size, _, _, spacing in blocks]
    y = bottom - sum(heights) - 22 * (len(blocks) - 1)
    if animated:   # a short red rule is drawn first, then the rows rise into place one after the other
        parts.append(piece("rule", lambda d, y=y: d.rectangle((60, y - 34, 156, y - 28), fill="#c23a26")))
    order = 0
    for (value, size, colour, bold, spacing), height in zip(blocks, heights):
        if animated:
            for row, line in enumerate(value.splitlines()):
                parts.append(piece("row", lambda d, line=line, at=y + row * (size + spacing), size=size, colour=colour,
                                   bold=bold: d.text((60, at), line, font=font(size, bold), fill=colour), order))
                order += 1
        else:
            text(draw, 60, y, value, size, colour, bold=bold, spacing=spacing)
        y += height + 22
    return image, layer, [part for part in parts if part]


@lru_cache(maxsize=2)
def story_shade(height):
    """Dark gradients over the picture of the "story" page: a strong one at the foot (the headline lies on it) and a
    light one at the top (the tag)."""
    shade = Image.new("RGBA", (W, height), (0, 0, 0, 0))
    draw = ImageDraw.Draw(shade)
    start = int(height * 0.52)
    for y in range(start, height):
        draw.line((0, y, W, y), fill=(14, 9, 4, round(225 * ((y - start) / (height - start)) ** 1.6)))
    for y in range(0, 150):
        draw.line((0, y, W, y), fill=(14, 9, 4, round(90 * (1 - y / 150) ** 2)))
    return shade


def upright_text(draw, x, y, value, size, fill, step=None):
    """Japanese written downwards: one character under the other, centred on x, from y. Returns the y below."""
    step = step or round(size * 1.22)
    for index, char in enumerate(value):
        draw.text((x, y + index * step + size // 2), char, font=font(size), fill=fill, anchor="mm")
    return y + len(value) * step


@lru_cache(maxsize=2)
def ink_shade(height):
    """Over the picture of the "history" page: its foot melts into the dark page (the headline lies there) and its
    top is a little darker (the seal and the year)."""
    shade = Image.new("RGBA", (W, height), (0, 0, 0, 0))
    draw = ImageDraw.Draw(shade)
    for y in range(0, 280):
        draw.line((0, y, W, y), fill=(8, 6, 4, round(150 * (1 - y / 280) ** 2)))
    return shade


@lru_cache(maxsize=2)
def ink_mask(height):
    """How much of the picture is seen, line by line: all of it down to three fifths, then it melts into the page."""
    mask = Image.new("L", (W, height), 255)
    draw = ImageDraw.Draw(mask)
    start, gone = int(height * 0.60), height - 30
    for y in range(start, height):
        draw.line((0, y, W, y), fill=round(255 * (1 - ease((y - start) / (gone - start)) ** 0.9)))
    return mask


def ink_layout(beat, release, has_photo, demo):
    """The "history" page. Returns the page, the layer of the scene's text and its pieces: the seal and the year are
    "fixed" (drawn over the picture, never moving), the rest comes in piece by piece with "fx": text."""
    animated, parts = bool(FX.get("text")) and has_photo, []
    image = paper_grain(style.background).copy()
    draw = ImageDraw.Draw(image)
    draw.line((60, 1752, W - 60, 1752), fill=style.rule, width=2)
    if release.publisher:
        text(draw, 60, 1812, f"出典  {release.publisher}", 24, style.muted, bold=False)
    text(draw, W - 60, 1774, VOICE_CREDIT, 24, style.muted, bold=False, anchor="rt")
    if release.music:
        music, music_size = fit(f"音楽  {release.music.title.rsplit('.', 1)[0]}", 600, 22, 1, bold=False, smallest=16)
        text(draw, W - 60, 1812, music, music_size, style.muted, bold=False, anchor="rt")

    def seal(d):   # the kicker in a vermilion seal, written downwards
        kicker = release.kicker or "歴史の物語"
        d.rounded_rectangle((52, 62, 118, 62 + len(kicker) * 40 + 30), radius=7, fill=style.accent)
        d.rounded_rectangle((57, 67, 113, 62 + len(kicker) * 40 + 25), radius=4, outline="#e8b9a6", width=1)
        upright_text(d, 85, 80, kicker, 32, style.text, 40)

    def year(d):
        era, size = fit(beat.era, 620, 60, 1, smallest=40)
        d.text((W - 54, 74 + 3), era, font=font(size), fill=(6, 4, 2, 200), anchor="rt", stroke_width=1, stroke_fill=(6, 4, 2, 200))
        d.text((W - 56, 74), era, font=font(size), fill=INK_GOLD, anchor="rt")
        width = round(font(size).getlength(era))
        d.rectangle((W - 56 - width, 74 + size + 22, W - 56, 74 + size + 24), fill=INK_GOLD)

    parts.append(piece("fixed", seal))
    if beat.era:
        parts.append(piece("fixed", year))
    if demo:
        parts.append(piece("fixed", lambda d: text(d, W // 2, 76, "動作確認", 28, GOLD, anchor="mt")))
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    draw = ImageDraw.Draw(layer)
    if not has_photo:   # a text card in the place of the picture
        draw.rounded_rectangle((70, 300, 1010, 1340), radius=18, fill=style.card, outline=style.rule, width=2)
        draw.rectangle((119, 372, 215, 378), fill=style.accent)
        headline, size = fit(beat.headline, 840, 68, 3, smallest=40)
        y = text(draw, 119, 430, headline, size, style.card_ink)
        if beat.value:
            value, value_size = fit(beat.value, 840, 120, 1, smallest=56)
            y = text(draw, 119, y + 70, value, value_size, style.value)
        if beat.evidence:
            evidence, evidence_size = fit(beat.evidence, 830, 40, 5, bold=False, smallest=26)
            text(draw, 119, y + 60, evidence, evidence_size, style.card_ink, bold=False)
        return image, layer, [part for part in parts if part]
    bottom = INK_TOP + INK_HEIGHT - 44
    blocks = []
    if beat.value:
        value, value_size = fit(beat.value, 960, 84, 1, smallest=56)
        blocks.append((value, value_size, style.value, True, 18))
    headline, size = fit(beat.headline, 960, 80 if len(beat.headline) < 20 else 60, 3, smallest=46)
    blocks.append((headline, size, style.text, True, 18))
    if beat.evidence:
        evidence, evidence_size = fit(beat.evidence, 960, 34, 2, bold=False, smallest=26)
        blocks.append((evidence, evidence_size, style.text, False, 12))
    heights = [block_height(value, size, spacing) for value, size, _, _, spacing in blocks]
    y = bottom - sum(heights) - 22 * (len(blocks) - 1)

    def rule(d, y=y):
        d.rectangle((60, y - 36, 150, y - 31), fill="#c23a26")

    def tag(d, y=y):   # the scene's label beside the rule, in gold
        d.text((168, y - 34), beat.label, font=font(30), fill=INK_GOLD, anchor="lm")

    if animated:
        parts += [piece("rule", rule), piece("tag", tag)]
    else:
        rule(draw), tag(draw)
    order = 0
    for (value, size, colour, bold, spacing), height in zip(blocks, heights):
        if animated:
            for row, line in enumerate(value.splitlines()):
                parts.append(piece("row", lambda d, line=line, at=y + row * (size + spacing), size=size, colour=colour,
                                   bold=bold: d.text((60, at), line, font=font(size, bold), fill=colour), order))
                order += 1
        else:
            text(draw, 60, y, value, size, colour, bold=bold, spacing=spacing)
        y += height + 22
    return image, layer, [part for part in parts if part]


def outlined(d, x, y, value, size, fill, *, bold=True, anchor="mt", stroke=7):
    """A line of text with a dark outline, so that it reads on any picture with nothing dark laid under it."""
    d.text((x, y), value, font=font(size, bold), fill=fill, anchor=anchor, stroke_width=stroke, stroke_fill=OUTLINE)


def full_layout(beat, release, has_photo, demo):
    """The "full" frame (owner, 21/11/2026): the picture fills the whole frame and nothing dark is laid over it.
    The tag stands at the top left; the headline stands in the middle of the frame, a little under its centre
    (under the face), white with a dark outline, and comes in row by row after the picture; the captions run
    under it as they are spoken. Everything is drawn as pieces over the picture ("fixed": the credits)."""
    animated, parts = bool(FX.get("text")) and has_photo, []
    image = Image.new("RGB", (W, H), style.background)

    # no credits on the picture (owner, 24/11/2026: the small lines at the foot cluttered the full picture): the
    # source, the voice, the music and every picture are named in credits.txt, which goes in the video's description
    if demo:
        parts.append(piece("fixed", lambda d: outlined(d, W // 2, 90, "動作確認", 28, GOLD, stroke=3)))
    tag = beat.era or release.kicker or "日本のニュース"
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    draw = ImageDraw.Draw(layer)
    if not has_photo:   # a text card in the place of the picture
        draw.rounded_rectangle((70, 300, 1010, 1340), radius=18, fill=style.card, outline=style.rule, width=2)
        draw.rectangle((119, 372, 215, 378), fill=style.accent)
        headline, size = fit(beat.headline, 840, 68, 3, smallest=40)
        y = text(draw, 119, 430, headline, size, style.card_ink)
        if beat.value:
            value, value_size = fit(beat.value, 840, 120, 1, smallest=56)
            y = text(draw, 119, y + 70, value, value_size, style.value)
        if beat.evidence:
            evidence, evidence_size = fit(beat.evidence, 830, 40, 5, bold=False, smallest=26)
            text(draw, 119, y + 60, evidence, evidence_size, style.card_ink, bold=False)
        label(draw, 60, 80, tag, style.tag, style.tag_text)
        return image, layer, [part for part in parts if part]
    blocks = []
    headline, size = fit(beat.headline, 960, 92 if len(beat.headline) < 20 else 72, 3, smallest=48)
    blocks.append((headline, size, style.text, True, 22))
    if beat.value:
        value, value_size = fit(beat.value, 960, 96, 1, smallest=56)
        blocks.append((value, value_size, style.value, True, 18))
    if beat.evidence:
        evidence, evidence_size = fit(beat.evidence, 960, 36, 2, bold=False, smallest=26)
        blocks.append((evidence, evidence_size, style.muted, False, 12))
    heights = [block_height(value, size, spacing) for value, size, _, _, spacing in blocks]
    total = sum(heights) + 22 * (len(blocks) - 1)
    y = min(FULL_TEXT_CENTRE - total // 2, FULL_TEXT_FOOT - total)
    if animated:
        parts.append(piece("tag", lambda d: label(d, 60, 80, tag, style.tag, style.tag_text)))
    else:
        label(draw, 60, 80, tag, style.tag, style.tag_text)
    order = 0
    for (value, size, colour, bold, spacing), height in zip(blocks, heights):
        for row, line in enumerate(value.splitlines()):
            at = y + row * (size + spacing)
            if animated:
                parts.append(piece("row", lambda d, line=line, at=at, size=size, colour=colour, bold=bold:
                                   outlined(d, W // 2, at, line, size, colour, bold=bold,
                                            stroke=7 if bold else 4), order))
                order += 1
            else:
                outlined(draw, W // 2, at, line, size, colour, bold=bold, stroke=7 if bold else 4)
        y += height + 22
    return image, layer, [part for part in parts if part]


def kami_layout(beat, release, has_photo, demo):
    """The "kami" frame: nothing over the footage but the rank at the top (the scene's label, when it names a rank:
    「第1位：」), wiped in like a tag; a scene without a picture shows its headline big in the middle."""
    image = Image.new("RGB", (W, H), style.background)
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    parts = []
    rank = beat.label.strip()
    if "位" in rank:
        words, size = fit(rank, 1000, 132, 1, smallest=70)
        words = words.replace("\n", "")   # one row whatever its length (pillow draws no anchor on several rows)
        parts.append(piece("tag", lambda d: d.text((W // 2, KAMI_RANK_Y), words, font=face_of("Sans", size, True),
                                                   fill=KAMI_YELLOW, anchor="mt", stroke_width=11,
                                                   stroke_fill="#000000")))
    if not has_photo:
        draw = ImageDraw.Draw(layer)
        headline, size = fit(beat.headline, 940, 100, 3, smallest=56)
        for row_index, row in enumerate(headline.splitlines()):
            draw.text((W // 2, 760 + row_index * (size + 24)), row, font=face_of("Sans", size, True),
                      fill="#ffffff", anchor="mt", stroke_width=9, stroke_fill="#000000")
    return image, layer, [part for part in parts if part]


@lru_cache(maxsize=1)
def nazo_vignette():
    """The dark corners and the darker foot of the "nazo" frame (the captions stand there)."""
    small = Image.new("L", (108, 192), 0)
    pixels = small.load()
    for y in range(192):
        for x in range(108):
            r = math.hypot((x - 54) / 54, (y - 86) / 106)
            level = 175 * clamp((r - 0.55) / 0.6, 0.0, 1.0) ** 1.6
            level += 120 * clamp((y - 110) / 82, 0.0, 1.0) ** 1.4   # under the middle, for the captions
            pixels[x, y] = round(clamp(level, 0, 225))
    alpha = small.resize((W, H), Image.Resampling.BICUBIC).filter(ImageFilter.GaussianBlur(20))
    shade = Image.new("RGBA", (W, H), (4, 6, 8, 255))
    shade.putalpha(alpha)
    return shade


@lru_cache(maxsize=1)
def nazo_tables():
    """Teal shadows and warm highlights, a little darker and harder: the cinematic grade of every "nazo" picture."""
    tables = []
    for channel, push in ((0, 0.09), (1, 0.0), (2, -0.09)):
        table = []
        for level in range(256):
            v = clamp((level / 255 - 0.5) * 1.12 + 0.46, 0.0, 1.0)
            v = clamp(v + push * (v - 0.45) * 1.6 - (0.02 if channel == 1 else 0.0), 0.0, 1.0)
            table.append(round(v * 255))
        tables += table
    return tables


@lru_cache(maxsize=1)
def showa_vignette():
    """The soft dark corners of the "showa" frame: the old photograph stays as it is, only its edges go quiet."""
    small = Image.new("L", (108, 192), 0)
    pixels = small.load()
    for y in range(192):
        for x in range(108):
            r = math.hypot((x - 54) / 54, (y - 92) / 100)
            pixels[x, y] = round(clamp(150 * clamp((r - 0.7) / 0.55, 0.0, 1.0) ** 1.5, 0, 170))
    alpha = small.resize((W, H), Image.Resampling.BICUBIC).filter(ImageFilter.GaussianBlur(20))
    shade = Image.new("RGBA", (W, H), (0, 0, 0, 255))
    shade.putalpha(alpha)
    return shade


@lru_cache(maxsize=16)
def _tabi_callout_layer(circ, arr, tag_txt: str = ""):
    SS = 2
    overlay = Image.new("RGBA", (W * SS, H * SS), (0, 0, 0, 0))
    d = ImageDraw.Draw(overlay)
    max_x_ss = (KAGAKU_SAFE_RIGHT - 10) * SS
    if circ:
        cx, cy, rx, ry = circ
        rx_p, ry_p = round(rx * W * SS), round(ry * H * SS)
        px = min(max_x_ss - rx_p - 18, max(54 * SS + rx_p, round(cx * W * SS)))
        py = min(1160 * SS - ry_p, max(445 * SS + ry_p, round(cy * H * SS)))
        x0, y0, x1, y1 = px - rx_p, py - ry_p, px + rx_p, py + ry_p
        d.ellipse((x0 - 6, y0 - 6, x1 + 6, y1 + 6), outline=(255, 255, 255, 245), width=26)
        d.ellipse((x0, y0, x1, y1), outline=(255, 32, 32, 255), width=16)
    if arr:
        ax0, ay0, ax1, ay1 = arr
        p0 = (min(max_x_ss, round(ax0 * W * SS)), round(ay0 * H * SS))
        p1 = (min(max_x_ss, round(ax1 * W * SS)), round(ay1 * H * SS))
        ang = math.atan2(p1[1] - p0[1], p1[0] - p0[0])
        head_len, head_ang = 56 * SS, 0.52
        wing1 = (round(p1[0] - head_len * math.cos(ang - head_ang)), round(p1[1] - head_len * math.sin(ang - head_ang)))
        wing2 = (round(p1[0] - head_len * math.cos(ang + head_ang)), round(p1[1] - head_len * math.sin(ang + head_ang)))
        shaft_end = (round(p1[0] - head_len * 0.55 * math.cos(ang)), round(p1[1] - head_len * 0.55 * math.sin(ang)))
        for col, w_line, pad in (((255, 255, 255, 245), 32, 7), ((255, 32, 32, 255), 20, 0)):
            d.line((p0, shaft_end), fill=col, width=w_line)
            tip = (round(p1[0] + pad * math.cos(ang)), round(p1[1] + pad * math.sin(ang)))
            d.polygon([tip, wing1, wing2], fill=col)
    resized = overlay.resize((W, H), Image.Resampling.LANCZOS)
    if tag_txt:
        tdraw = ImageDraw.Draw(resized)
        sz_t = 26
        f_tag = tabi_font(sz_t)
        while sz_t > 20 and f_tag.getlength(tag_txt) > 620:
            sz_t -= 2
            f_tag = tabi_font(sz_t)
        tw = min(684, round(f_tag.getlength(tag_txt)) + 58)
        hx = W // 2 - tw // 2
        hy = 372
        if circ and abs(circ[1] * H - (hy + 24)) < (circ[3] * H + 46):
            hy = min(1110, round((circ[1] + circ[3]) * H + 22))
        tdraw.rounded_rectangle((hx, hy, hx + tw, hy + 48), radius=13,
                                fill=(7, 16, 30, 226), outline=(125, 211, 252, 205), width=2)
        tdraw.ellipse((hx + 16, hy + 17, hx + 30, hy + 31), fill=(255, 209, 102, 248))
        tdraw.text((hx + 40, hy + 24), tag_txt, font=f_tag, fill="#f0f9ff", anchor="lm")
    return resized


def draw_tabi_callout(frame, cfg):
    """Anti-aliased 2x-supersampled Japanese TV red ellipse/arrow callout with white halo for Channel 11 ('tabi') detail shots."""
    if not isinstance(cfg, dict):
        return frame
    c = cfg.get("circle")
    a = cfg.get("arrow")
    tag_txt = str(cfg.get("tag") or "").strip()
    circ = tuple(float(v) for v in c) if isinstance(c, (list, tuple)) and len(c) == 4 else None
    arr = tuple(float(v) for v in a) if isinstance(a, (list, tuple)) and len(a) == 4 else None
    if not circ and not arr and not tag_txt:
        return frame
    rgba = frame.convert("RGBA")
    rgba.alpha_composite(_tabi_callout_layer(circ, arr, tag_txt))
    return rgba.convert("RGB")


@lru_cache(maxsize=16)
def _jintai_callout_layer(circ, arr, tag_txt: str = ""):
    SS = 2
    overlay = Image.new("RGBA", (W * SS, H * SS), (0, 0, 0, 0))
    d = ImageDraw.Draw(overlay)
    max_x_ss = (KAGAKU_SAFE_RIGHT - 10) * SS
    if circ:
        cx, cy, rx, ry = circ
        rx_p, ry_p = round(rx * W * SS), round(ry * H * SS)
        px = min(max_x_ss - rx_p - 18, max(54 * SS + rx_p, round(cx * W * SS)))
        py = min(1160 * SS - ry_p, max(445 * SS + ry_p, round(cy * H * SS)))
        x0, y0, x1, y1 = px - rx_p, py - ry_p, px + rx_p, py + ry_p
        d.ellipse((x0 - 6, y0 - 6, x1 + 6, y1 + 6), outline=(255, 255, 255, 242), width=24)
        d.ellipse((x0, y0, x1, y1), outline=(255, 46, 76, 255), width=15)
        tick = 22
        for (tx0, ty0, tx1, ty1) in (
            (px, y0 - 12 - tick, px, y0 - 10),
            (px, y1 + 10, px, y1 + 12 + tick),
            (x0 - 12 - tick, py, x0 - 10, py),
            (x1 + 10, py, x1 + 12 + tick, py),
        ):
            d.line((tx0, ty0, tx1, ty1), fill=(10, 20, 24, 235), width=14)
            d.line((tx0, ty0, tx1, ty1), fill=(79, 240, 200, 255), width=8)
    if arr:
        ax0, ay0, ax1, ay1 = arr
        p0 = (min(max_x_ss, round(ax0 * W * SS)), round(ay0 * H * SS))
        p1 = (min(max_x_ss, round(ax1 * W * SS)), round(ay1 * H * SS))
        ang = math.atan2(p1[1] - p0[1], p1[0] - p0[0])
        head_len, head_ang = 54 * SS, 0.52
        wing1 = (round(p1[0] - head_len * math.cos(ang - head_ang)), round(p1[1] - head_len * math.sin(ang - head_ang)))
        wing2 = (round(p1[0] - head_len * math.cos(ang + head_ang)), round(p1[1] - head_len * math.sin(ang + head_ang)))
        shaft_end = (round(p1[0] - head_len * 0.55 * math.cos(ang)), round(p1[1] - head_len * 0.55 * math.sin(ang)))
        for col, w_line, pad in (((255, 255, 255, 245), 30, 7), ((255, 46, 76, 255), 18, 0)):
            d.line((p0, shaft_end), fill=col, width=w_line)
            tip = (round(p1[0] + pad * math.cos(ang)), round(p1[1] + pad * math.cos(0) * 0 + pad * math.sin(ang)))
            d.polygon([tip, wing1, wing2], fill=col)
    resized = overlay.resize((W, H), Image.Resampling.LANCZOS)
    if tag_txt:
        tdraw = ImageDraw.Draw(resized)
        f_tag = tabi_font(26)
        tw = min(640, round(f_tag.getlength(tag_txt)) + 44)
        hx, hy = 40, 416
        tdraw.rounded_rectangle((hx, hy, hx + tw, hy + 48), radius=13,
                                fill=(6, 20, 26, 206), outline=(79, 240, 200, 185), width=2)
        tdraw.ellipse((hx + 14, hy + 17, hx + 28, hy + 31), fill=(79, 240, 200, 245))
        t_fit, _ = fit(tag_txt, tw - 46, 26, 1, smallest=20)
        tdraw.text((hx + 36, hy + 24), t_fit, font=f_tag, fill="#ecfeff", anchor="lm")
    return resized


def draw_jintai_callout(frame, cfg):
    """Anti-aliased 2x-supersampled biometric medical target ring, arrow & clinical ratio badge for Channel 3 ('jintai')."""
    if not isinstance(cfg, dict):
        return frame
    c = cfg.get("circle")
    a = cfg.get("arrow")
    tag_txt = str(cfg.get("tag") or "").strip()
    circ = tuple(float(v) for v in c) if isinstance(c, (list, tuple)) and len(c) == 4 else None
    arr = tuple(float(v) for v in a) if isinstance(a, (list, tuple)) and len(a) == 4 else None
    if not circ and not arr and not tag_txt:
        return frame
    rgba = frame.convert("RGBA")
    rgba.alpha_composite(_jintai_callout_layer(circ, arr, tag_txt))
    return rgba.convert("RGB")


@lru_cache(maxsize=1)
def _kagaku_grade_tables():
    import numpy as np
    shade_rgba = np.asarray(kagaku_shade(), dtype=np.uint16)
    alpha = shade_rgba[:, :, 3:4]
    keep_u8 = np.repeat((255 - alpha).astype(np.uint8), 3, axis=2)
    base_u8 = ((shade_rgba[:, :, :3] * alpha) // 255).astype(np.uint8)
    row_max = alpha[:, :, 0].max(axis=1)
    top_rows = np.where(row_max[:H // 2] > 0)[0]
    bot_rows = np.where(row_max[H // 2:] > 0)[0]
    top_end = int(top_rows[-1] + 1) if len(top_rows) else 440
    bot_start = int(H // 2 + bot_rows[0]) if len(bot_rows) else 1150
    lut = np.clip((np.arange(256, dtype=np.float32) - 126.0) * 1.10 + 126.0, 0, 255).astype(np.uint8)
    bloom_lut = np.clip((np.arange(256, dtype=np.float32) - 178.0) * (1.45 * 0.30), 0, 255).astype(np.uint8)
    return lut, bloom_lut, keep_u8, base_u8, top_end, bot_start


def _kagaku_fast_grade(picture: Image.Image) -> Image.Image:
    import cv2
    import numpy as np
    lut, bloom_lut, keep_u8, base_u8, top_end, bot_start = _kagaku_grade_tables()
    rgb = picture if picture.mode == "RGB" else picture.convert("RGB")
    arr = cv2.LUT(np.asarray(rgb), lut)
    small = cv2.resize(arr, (W // 6, H // 6), interpolation=cv2.INTER_LINEAR)
    hi = cv2.GaussianBlur(cv2.LUT(small, bloom_lut), (15, 15), 5.5)
    vivid = cv2.add(arr, cv2.resize(hi, (W, H), interpolation=cv2.INTER_LINEAR))
    vivid[:top_end] = cv2.add(cv2.multiply(vivid[:top_end], keep_u8[:top_end], scale=1.0 / 255.0), base_u8[:top_end])
    vivid[bot_start:] = cv2.add(cv2.multiply(vivid[bot_start:], keep_u8[bot_start:], scale=1.0 / 255.0), base_u8[bot_start:])
    return Image.fromarray(vivid)


def nazo_grade(picture):
    if getattr(style, "rekishi", False):
        from .rekishi import rekishi_caption_chunks
        return rekishi_caption_chunks(line)
    if style.jintai:   # "jintai": natural clinical clarity, zero plastic oversharpening, deep MRI-slate top/foot veil
        if picture.info.get("zu_exact"):
            graded = picture.convert("RGBA")
            graded.alpha_composite(faded(jintai_shade(), 0.72))
            return graded.convert("RGB")
        vivid = ImageEnhance.Color(ImageEnhance.Contrast(picture.convert("RGB")).enhance(1.03)).enhance(1.03)
        vivid = vivid.filter(ImageFilter.UnsharpMask(radius=0.95, percent=44, threshold=4))
        graded = vivid.convert("RGBA")
        graded.alpha_composite(jintai_shade())
        return graded.convert("RGB")
    if style.tabi:   # "tabi": natural rail/aviation photography grade, deep navy top/foot contrast
        if picture.info.get("zu_exact"):
            graded = picture.convert("RGBA")
            graded.alpha_composite(faded(tabi_shade(), 0.72))
            return graded.convert("RGB")
        vivid = ImageEnhance.Color(ImageEnhance.Contrast(picture.convert("RGB")).enhance(1.03)).enhance(1.03)
        vivid = vivid.filter(ImageFilter.UnsharpMask(radius=0.95, percent=44, threshold=4))
        graded = vivid.convert("RGBA")
        graded.alpha_composite(tabi_shade())
        return graded.convert("RGB")
    if style.shoku:   # "shoku": natural appetizing food tone (no waxy oversaturation), deep top/foot contrast
        if picture.info.get("zu_exact"):
            graded = picture.convert("RGBA")
            graded.alpha_composite(faded(shoku_shade(), 0.72))
            return graded.convert("RGB")
        vivid = ImageEnhance.Color(ImageEnhance.Contrast(picture.convert("RGB")).enhance(1.03)).enhance(1.03)
        vivid = vivid.filter(ImageFilter.UnsharpMask(radius=0.95, percent=45, threshold=4))
        graded = vivid.convert("RGBA")
        graded.alpha_composite(shoku_shade())
        return graded.convert("RGB")
    if style.yasei:   # "yasei": natural wildlife fur/insect detail, 100% uncovered center
        vivid = ImageEnhance.Color(ImageEnhance.Contrast(picture.convert("RGB")).enhance(1.04)).enhance(1.04)
        graded = vivid.convert("RGBA")
        graded.alpha_composite(faded(meiga_shade(), 0.66))
        return graded.convert("RGB")
    if style.edo:   # "edo": authentic warm washi woodblock/archive tone + sumi-ink top/foot readability shade
        if picture.info.get("zu_exact"):
            graded = picture.convert("RGBA")
            graded.alpha_composite(faded(edo_shade(), 0.78))
            return graded.convert("RGB")
        warm = ImageEnhance.Color(ImageEnhance.Contrast(picture.convert("RGB")).enhance(1.03)).enhance(1.02)
        graded = warm.convert("RGBA")
        graded.alpha_composite(edo_shade())
        return graded.convert("RGB")
    if style.jinja:   # "jinja": natural cedar/stone/vermilion photography grade, deep top/foot contrast
        if picture.info.get("zu_exact"):
            graded = picture.convert("RGBA")
            graded.alpha_composite(faded(jinja_shade(), 0.72))
            return graded.convert("RGB")
        sacred = ImageEnhance.Color(ImageEnhance.Contrast(picture.convert("RGB")).enhance(1.03)).enhance(1.03)
        sacred = sacred.filter(ImageFilter.UnsharpMask(radius=0.95, percent=42, threshold=4))
        graded = sacred.convert("RGBA")
        graded.alpha_composite(jinja_shade())
        return graded.convert("RGB")
    if style.meiga:   # "meiga" / "mukashi" / "okane": full-bleed center uncovered, top/foot soft shade
        graded = ImageEnhance.Contrast(picture.convert("RGB")).enhance(1.03).convert("RGBA")
        graded.alpha_composite(meiga_shade())
        return graded.convert("RGB")
    if style.kagaku:   # "kagaku" Cinema v2.5: SIMD OpenCV anamorphic highlight bloom & deep space top/bottom HUD shade (~16x faster than PIL)
        return _kagaku_fast_grade(picture)
    if style.uchu:   # "uchu": the space pictures as they are, a touch more contrast
        return ImageEnhance.Contrast(picture.convert("RGB")).enhance(1.03)
    if style.dagashi or style.omotenashi:   # keep warm sunlight / natural street daylight bright, light corner soften
        graded = ImageEnhance.Contrast(picture.convert("RGB")).enhance(1.04).convert("RGBA")
        soft_vig = faded(showa_vignette(), 0.4)
        graded.alpha_composite(soft_vig)
        return graded.convert("RGB")
    if style.retro:   # "showa": no colour grade, a little more contrast and the soft corners
        graded = ImageEnhance.Contrast(picture.convert("RGB")).enhance(1.06).convert("RGBA")
        graded.alpha_composite(showa_vignette())
        return graded.convert("RGB")
    graded = picture.convert("RGB").point(nazo_tables())
    graded = graded.convert("RGBA")
    graded.alpha_composite(nazo_vignette())
    return graded.convert("RGB")


@lru_cache(maxsize=1)
def nazo_card_page():
    """The page of a chapter card: near black, a faint warm light in the middle."""
    small = Image.new("RGB", (108, 192), "#07090b")
    pixels = small.load()
    for y in range(192):
        for x in range(108):
            glow = clamp(1 - math.hypot((x - 54) / 60, (y - 92) / 70), 0.0, 1.0) ** 2
            pixels[x, y] = (round(7 + 38 * glow), round(9 + 26 * glow), round(11 + 14 * glow))
    return small.resize((W, H), Image.Resampling.BICUBIC).filter(ImageFilter.GaussianBlur(8))


def nazo_layout(beat, release, has_photo, demo):
    """The "nazo" frame. A scene without a picture is a chapter card: its value (「一つ目」) big in gold between two
    rules, its headline (the name of the secret) under it. A picture scene with a value shows the figure big in gold
    over the picture, its headline small above it; otherwise nothing but the captions lies on the picture."""
    parts = []
    if style.uchu:
        return uchu_layout(beat, release, has_photo)
    if not has_photo:
        image = nazo_card_page().copy()
        chapter = beat.value or beat.label

        def head(d):
            face = face_of("Serif", 124, True)
            d.text((W // 2, 800), chapter, font=face, fill=NAZO_GOLD, anchor="mm")
            half = face.getlength(chapter) / 2
            for side in (-1, 1):
                x = W // 2 + side * (half + 40)
                d.rectangle((min(x, x + side * 110), 798, max(x, x + side * 110), 802), fill=NAZO_GOLD)

        def name(d):
            words, size = fit(beat.headline, 900, 58, 2, smallest=40)
            for row_index, row in enumerate(words.splitlines()):
                d.text((W // 2, 900 + row_index * (size + 18)), row, font=face_of("Serif", size, True),
                       fill="#f1e8d4", anchor="mt")
        parts.append(piece("row", head, 0))
        if beat.headline:
            parts.append(piece("row", name, 1))
        return image, Image.new("RGBA", (W, H), (0, 0, 0, 0)), [part for part in parts if part]
    image = Image.new("RGB", (W, H), style.background)
    if style.shinen and beat.value:
        return shinen_card(beat, image)
    if style.retro and beat.value:
        return showa_card(beat, image)
    if beat.value:
        value, value_size = fit(beat.value, 960, 170, 1, smallest=80)
        value = value.replace("\n", "")   # one row (pillow draws no anchor on several rows)
        order = 0
        if beat.headline:
            words, size = fit(beat.headline, 900, 52, 1, smallest=36)
            words = words.replace("\n", "")
            parts.append(piece("row", lambda d: d.text((W // 2, 880), words, font=face_of("Serif", size, True),
                                                       fill="#f1e8d4", anchor="mt", stroke_width=4,
                                                       stroke_fill="#050505"), order))
            order += 1
        parts.append(piece("row", lambda d: d.text((W // 2, 950), value, font=face_of("Serif", value_size, True),
                                                   fill=NAZO_GOLD, anchor="mt", stroke_width=5,
                                                   stroke_fill="#050505"), order))
    return image, Image.new("RGBA", (W, H), (0, 0, 0, 0)), [part for part in parts if part]


# --- "uchu": channel 4's space explainer (STYLES["uchu"]).

@lru_cache(maxsize=4)
def starfield(height=H):
    """The black sky of "uchu": many faint stars, a few bright ones with a soft glow, a faint blue haze across it.
    The same sky every time (a fixed seed), so that it stays still while the pictures move over it."""
    import random
    rng = random.Random(4)
    sky = Image.new("RGB", (W, height), (3, 4, 10))
    haze = Image.new("L", (W // 8, height // 8), 0)
    pixels = haze.load()
    for y in range(haze.height):
        for x in range(haze.width):
            band = math.exp(-(((x - 0.85 * y * W / height) / (W / 8)) ** 2) / 0.9)   # a soft diagonal band
            pixels[x, y] = round(26 * band * (0.6 + 0.4 * rng.random()))
    haze = haze.resize((W, height), Image.Resampling.BICUBIC).filter(ImageFilter.GaussianBlur(30))
    sky = Image.composite(Image.new("RGB", (W, height), (40, 52, 92)), sky, haze)
    glow = Image.new("RGB", (W, height), (0, 0, 0))
    draw, glow_draw = ImageDraw.Draw(sky), ImageDraw.Draw(glow)
    for _ in range(round(2200 * height / H)):
        x, y = rng.uniform(0, W), rng.uniform(0, height)
        level = rng.random() ** 4
        tint = rng.choice(((255, 255, 255), (210, 225, 255), (255, 236, 205)))
        colour = tuple(round(c * (0.18 + 0.82 * level)) for c in tint)
        radius = 0.5 + 1.4 * level
        draw.ellipse((x - radius, y - radius, x + radius, y + radius), fill=colour)
        if level > 0.7:
            glow_draw.ellipse((x - 5, y - 5, x + 5, y + 5), fill=tuple(round(c * 0.45) for c in tint))
    return ImageChops.lighter(sky, glow.filter(ImageFilter.GaussianBlur(5)))


@lru_cache(maxsize=16)
def feather(size, edge):
    """A mask that fades a picture of `size` into what lies under it over `edge` pixels at each side."""
    mask = Image.new("L", size, 0)
    ImageDraw.Draw(mask).rectangle((edge, edge, size[0] - edge, size[1] - edge), fill=255)
    return mask.filter(ImageFilter.GaussianBlur(edge / 2))


def uchu_whole(image, position, height):
    """"uchu": the whole picture (a planet, a drawing of it) over the starfield. Its dark parts let the stars
    through (the lighter of the two) and its edges melt into the sky, so that a planet on black seems to float."""
    frame = starfield(height).copy()
    scale = min(W / image.width, height / image.height) * (0.86 + 0.14 * position)
    size = (max(1, round(image.width * scale)), max(1, round(image.height * scale)))
    # a little above the middle: the hook and the captions stand under it, the label over it
    at = ((W - size[0]) // 2, clamp(round(height * UCHU_WHOLE - size[1] / 2), 0, height - size[1]))
    shown = image.convert("RGB").resize(size, Image.Resampling.BICUBIC)
    under = frame.crop((at[0], at[1], at[0] + size[0], at[1] + size[1]))
    frame.paste(ImageChops.lighter(shown, under), at, feather(size, max(8, min(size) // 14)))
    return frame


@lru_cache(maxsize=16)
def uchu_tag(words):
    """The kicker in a channel-coloured seal at the top left (compact pill below TikTok y=180 on 2-tier channels)."""
    if is_clean_2tier_style():
        face = _clean_2tier_font(34 if (style.edo or style.jinja) else 33)
        pad_x, tall = 38, 56
        width = round(face.getlength(words)) + pad_x
        layer = Image.new("RGBA", (width, tall), (0, 0, 0, 0))
        draw = ImageDraw.Draw(layer)
        if style.kagaku:
            fill_c, out_c, bar_c, txt_c = (6, 18, 36, 228), (56, 189, 248, 215), "#38bdf8", "#7ef9ff"
        elif style.jintai:
            fill_c, out_c, bar_c, txt_c = (6, 22, 26, 232), (79, 240, 200, 215), "#4ff0c8", "#ecfeff"
        elif style.tabi:
            fill_c, out_c, bar_c, txt_c = (8, 20, 38, 232), (255, 209, 102, 215), "#ffd166", "#f0f9ff"
        elif style.shoku:
            fill_c, out_c, bar_c, txt_c = (28, 14, 8, 234), (255, 183, 3, 220), "#ffb703", "#fffbeb"
        elif style.jinja:
            fill_c, out_c, bar_c, txt_c = (26, 10, 8, 234), (255, 207, 86, 220), "#ffcf56", "#fff8e7"
        else:  # edo
            fill_c, out_c, bar_c, txt_c = (22, 12, 8, 234), (242, 193, 78, 220), "#f2c14e", "#fff8e7"
        draw.rounded_rectangle((0, 0, width - 1, tall - 1), 13, fill=fill_c, outline=out_c, width=2)
        draw.rounded_rectangle((0, 9, 7, tall - 10), 3, fill=bar_c)
        draw.text((width // 2 + 3, tall // 2), words, font=face, fill=txt_c, anchor="mm")
        return layer
    compact = style.shoku or style.jinja or style.tabi or style.jintai
    face = face_of(style.family, 48 if style.family == "Sans" else 50, True)
    width = round(face.getlength(words)) + (56 if compact else 64)
    tall = 76 if compact else 84
    layer = Image.new("RGBA", (width, tall), (0, 0, 0, 0))
    draw = ImageDraw.Draw(layer)
    draw.rectangle((0, 0, width, tall - 1), fill=style.tag)
    if style.yasei or style.mukashi or style.okane:
        draw.rectangle((width - 7, 0, width, tall - 1), fill=style.tag_text)
    draw.text((28 if compact else 30, tall // 2), words, font=face, fill=style.tag_text, anchor="lm")
    return layer


def uchu_label(words):
    if style.meiga or is_clean_2tier_style():
        return meiga_label(words)
    return uchu_label_rows(words)


@lru_cache(maxsize=64)
def tabi_font(size):
    """Geometric heavy Japanese TV Black Gothic (MPLUS1p-Black) for Channel 11 travel & Channel 3 human science overlays."""
    for candidate in ("fonts/MPLUS1p-Black.ttf", "fonts/MPLUSRounded1c-ExtraBold.ttf"):
        p = Path(__file__).resolve().parent.parent / candidate
        if p.exists():
            return ImageFont.truetype(str(p), size)
    return face_of("Sans", size, True)


@lru_cache(maxsize=64)
def shoku_font(size):
    """Rounded heavy Japanese TV Gothic (MPLUSRounded1c-ExtraBold) for Channel 9 food & health overlays."""
    for candidate in ("fonts/MPLUSRounded1c-ExtraBold.ttf", "fonts/MPLUS1p-Black.ttf"):
        p = Path(__file__).resolve().parent.parent / candidate
        if p.exists():
            return ImageFont.truetype(str(p), size)
    return face_of("Sans", size, True)


@lru_cache(maxsize=64)
def mincho_font(size):
    """Heavy Shippori Mincho ExtraBold (ShipporiMinchoB1-ExtraBold) for Edo & Shinto shrine frames regardless of fx.face."""
    env = os.environ.get("NEWS_DISPLAY_FONT") or ""
    for candidate in ([env] if env else []) + ["fonts/ShipporiMinchoB1-ExtraBold.ttf"]:
        p = Path(candidate) if Path(candidate).is_absolute() else Path(__file__).resolve().parent.parent / candidate
        if p.exists():
            return ImageFont.truetype(str(p), size)
    return face_of("Serif", size, True)


@lru_cache(maxsize=64)
def meiga_label(words):
    """"meiga" & specialized uncovered frames: what is before 「｜」 big at the top (1 or 2 rows, keywords highlighted),
    what is after it small under it. Leaves the center stage 100% uncovered."""
    big, _, small = words.partition("｜")
    layer = Image.new("RGBA", (W, 460), (0, 0, 0, 0))
    draw = ImageDraw.Draw(layer)
    family = style.family if (style.kagaku or style.yasei or style.okane or style.shoku or style.tabi or style.jintai) else "Serif"
    mark = uchu_mark()
    is_safe_2t = bool(style.kagaku or style.jintai or style.edo or style.shoku or style.jinja or style.tabi)
    max_big = (68 if style.edo else 70 if style.jinja else 72 if style.shoku
               else 72 if style.tabi else 76 if style.jintai
               else 78 if style.kagaku else (92 if family == "Sans" else 96))
    min_big = 42 if is_safe_2t else (48 if (style.edo or style.shoku or style.jinja or style.tabi) else 56)
    fit_w = 752 if is_safe_2t else 940
    max_row_px = 768 if is_safe_2t else 948
    rows, size = fit(big.strip(), fit_w, max_big, 1 if is_safe_2t else 2, smallest=min_big)
    face = (mincho_font(size) if (style.edo or style.jinja)
            else tabi_font(size) if (style.kagaku or style.tabi or style.jintai)
            else shoku_font(size) if style.shoku else face_of(family, size, True))
    while size > (42 if is_safe_2t else 46) and any(face.getlength(r) > max_row_px for r in rows.splitlines()):
        size -= 2
        face = (mincho_font(size) if (style.edo or style.jinja)
                else tabi_font(size) if (style.kagaku or style.tabi or style.jintai)
                else shoku_font(size) if style.shoku else face_of(family, size, True))
    stroke_w = 10 if style.kagaku else (9 if style.jintai else (8 if (style.shoku or style.jinja or style.tabi) else (7 if (family == "Sans" or style.edo) else 6)))
    y = 20
    row_list = rows.splitlines()
    for row in row_list:
        draw_marked_row(draw, y, row, face, "#ffffff", mark, stroke_w, "#050505")
        y += size + (12 if is_clean_2tier_style() else 20)
    if is_clean_2tier_style() and len(row_list) >= 2:
        small = ""  # Keep 2-row top headlines clean without pushing below y=405; allow 1-row + crisp sub-headline when big fits 1 row
    if small.strip():
        sub_fit_w = 744 if is_safe_2t else 920
        words_small, small_size = fit(
            small.strip(), sub_fit_w,
            34 if is_safe_2t else (38 if is_clean_2tier_style() else 44),
            1, smallest=26 if is_safe_2t else 28,
        )
        sub_colour = ("#99f6e4" if style.jintai else "#7dd3fc" if style.tabi else "#7ef9ff" if style.kagaku else "#86efac" if style.yasei
                      else "#ffd166" if style.shoku else "#ffe08a" if style.jinja else "#ffe8a3" if style.okane
                      else "#f5d78e" if style.edo else "#f3d68e")
        sub_face = (mincho_font(small_size) if (style.edo or style.jinja)
                    else tabi_font(small_size) if (style.kagaku or style.tabi or style.jintai)
                    else shoku_font(small_size) if style.shoku else face_of(family, small_size, True))
        while is_safe_2t and small_size > 24 and sub_face.getlength(words_small) > 756:
            small_size -= 2
            sub_face = (mincho_font(small_size) if (style.edo or style.jinja)
                        else shoku_font(small_size) if style.shoku
                        else tabi_font(small_size))
        draw_marked_row(draw, y + 4, words_small, sub_face, sub_colour, sub_colour,
                        6 if (style.kagaku or style.edo or style.shoku or style.jinja or style.tabi or style.jintai) else 5, "#050505")
    soft = ImageChops.offset(layer.getchannel("A"), 0, 7).filter(ImageFilter.GaussianBlur(10))
    shadow = Image.new("RGBA", layer.size, (0, 0, 0, 0))
    shadow_gain = 0.88 if is_safe_2t else (0.85 if (style.edo or style.shoku or style.jinja or style.tabi) else 0.6)
    shadow.putalpha(soft.point(lambda level: round(level * shadow_gain)))
    layer = Image.alpha_composite(shadow, layer)
    box = layer.getbbox() or (0, 0, 1, 1)
    cropped = layer.crop(box)
    if is_clean_2tier_style():
        if is_safe_2t:
            x_pos = max(36, min(KAGAKU_SAFE_RIGHT - cropped.width, round(KAGAKU_SAFE_CX - cropped.width / 2)))
            return cropped, (x_pos, 250)
        return cropped, ((W - cropped.width) // 2, 248)
    top_y = MEIGA_LABEL_Y - 24 + box[1]
    return cropped, (box[0], top_y)


@lru_cache(maxsize=1)
def meiga_wall():
    """"meiga": the page of a scene without a picture, a deep warm charcoal lit from above, a faint grain."""
    small = Image.new("RGB", (108, 192))
    pixels = small.load()
    for y in range(192):
        for x in range(108):
            light = clamp(1 - math.hypot((x - 54) / 70, (y - 78) / 96), 0.0, 1.0) ** 1.6
            pixels[x, y] = (round(16 + 46 * light), round(13 + 36 * light), round(11 + 27 * light))
    wall = small.resize((W, H), Image.Resampling.BICUBIC).filter(ImageFilter.GaussianBlur(10))
    grain = Image.effect_noise((W // 2, H // 2), 9).resize((W, H), Image.Resampling.BICUBIC)
    return Image.blend(wall, Image.merge("RGB", (grain, grain, grain)).point(lambda level: level // 6), 0.08)


@lru_cache(maxsize=1)
def jintai_shade():
    """"jintai" v4.0: clean minimalist dark-navy vignette leaving the 3D cyan glass organs (y = 260..1090) 100% vivid and unobstructed."""
    col = Image.new("L", (1, H), 0)
    px = col.load()
    for y in range(H):
        a = 0.0
        if y < 230:
            t = 1.0 - y / 230.0
            a = 52.0 * (t * t)
        elif 1180 <= y <= 1520:
            mid_d = abs(y - 1375.0) / 185.0
            if mid_d < 1.0:
                s = 1.0 - mid_d
                a = 96.0 * (s * s * (3.0 - 2.0 * s))
        elif y > 1520:
            t = min(1.0, (y - 1520) / 390.0)
            a = 104.0 * (t * t)
        px[0, y] = min(120, round(a))
    shade = Image.new("RGBA", (W, H), (3, 8, 20, 255))
    shade.putalpha(col.resize((W, H), Image.Resampling.BILINEAR))
    return shade


@lru_cache(maxsize=1)
def tabi_shade():
    """"tabi" v4.1: smooth horizon-navy vignette (zero banding at y=1460..1520) keeping aircraft, Shinkansen & cutaways vivid."""
    col = Image.new("L", (1, H), 0)
    px = col.load()
    for y in range(H):
        a = 0.0
        if y < 235:
            t = 1.0 - y / 235.0
            a = 58.0 * (t * t)
        elif y >= 1110:
            if y <= 1360:
                u = (y - 1110.0) / 250.0
                a = 102.0 * (u * u * (3.0 - 2.0 * u))
            else:
                u = min(1.0, (y - 1360.0) / 560.0)
                a = 102.0 + 26.0 * (u * u)
        px[0, y] = min(130, round(a))
    shade = Image.new("RGBA", (W, H), (7, 15, 28, 255))
    shade.putalpha(col.resize((W, H), Image.Resampling.BILINEAR))
    return shade


@lru_cache(maxsize=1)
def jinja_shade():
    """"jinja" v4.1: smooth solemn dark-cypress vignette (zero banding at y=1460..1520) keeping sacred architecture vivid."""
    col = Image.new("L", (1, H), 0)
    px = col.load()
    for y in range(H):
        a = 0.0
        if y < 240:
            t = 1.0 - y / 240.0
            a = 62.0 * (t * t)
        elif y >= 1110:
            if y <= 1360:
                u = (y - 1110.0) / 250.0
                a = 104.0 * (u * u * (3.0 - 2.0 * u))
            else:
                u = min(1.0, (y - 1360.0) / 560.0)
                a = 104.0 + 26.0 * (u * u)
        px[0, y] = min(132, round(a))
    shade = Image.new("RGBA", (W, H), (12, 8, 6, 255))
    shade.putalpha(col.resize((W, H), Image.Resampling.BILINEAR))
    return shade


@lru_cache(maxsize=1)
def shoku_shade():
    """"shoku" v4.1: smooth warm dark-espresso vignette (zero banding at y=1460..1520) keeping food & JAS labels vivid."""
    col = Image.new("L", (1, H), 0)
    px = col.load()
    for y in range(H):
        a = 0.0
        if y < 235:
            t = 1.0 - y / 235.0
            a = 58.0 * (t * t)
        elif y >= 1110:
            if y <= 1360:
                u = (y - 1110.0) / 250.0
                a = 102.0 * (u * u * (3.0 - 2.0 * u))
            else:
                u = min(1.0, (y - 1360.0) / 560.0)
                a = 102.0 + 26.0 * (u * u)
        px[0, y] = min(130, round(a))
    shade = Image.new("RGBA", (W, H), (14, 9, 6, 255))
    shade.putalpha(col.resize((W, H), Image.Resampling.BILINEAR))
    return shade


@lru_cache(maxsize=1)
def edo_shade():
    """"edo" v4.1: smooth minimalist warm sumi-ink vignette (zero banding at y=1460..1520) keeping Ukiyo-e & kurashi vivid."""
    col = Image.new("L", (1, H), 0)
    px = col.load()
    for y in range(H):
        a = 0.0
        if y < 245:
            t = 1.0 - y / 245.0
            a = 62.0 * (t * t)
        elif y >= 1110:
            if y <= 1360:
                u = (y - 1110.0) / 250.0
                a = 104.0 * (u * u * (3.0 - 2.0 * u))
            else:
                u = min(1.0, (y - 1360.0) / 560.0)
                a = 104.0 + 26.0 * (u * u)
        px[0, y] = min(132, round(a))
    shade = Image.new("RGBA", (W, H), (10, 7, 5, 255))
    shade.putalpha(col.resize((W, H), Image.Resampling.BILINEAR))
    return shade


@lru_cache(maxsize=1)
def kagaku_shade():
    """Minimalist dark-cinema vignette & subtle center-lower contrast veil for 'kagaku' v4.0 (zero top/bottom HUD bars)."""
    col = Image.new("L", (1, H), 0)
    px = col.load()
    for y in range(H):
        a = 0.0
        if y < 220:
            t = 1.0 - y / 220.0
            a = 58.0 * (t * t)
        elif 830 <= y <= 1260:
            # Gentle soft contrast cushion behind center-stage punch typography (y ~ 1020)
            mid_d = abs(y - 1030.0) / 215.0
            if mid_d < 1.0:
                s = 1.0 - mid_d
                a = 64.0 * (s * s * (3.0 - 2.0 * s))
        elif y > 1520:
            t = min(1.0, (y - 1520) / 390.0)
            a = 95.0 * (t * t)
        px[0, y] = min(115, round(a))
    shade = Image.new("RGBA", (W, H), (2, 4, 10, 255))
    shade.putalpha(col.resize((W, H), Image.Resampling.BILINEAR))
    return shade


@lru_cache(maxsize=1)
def meiga_shade():
    """"meiga": over a detail that fills the frame, a soft dark at the top (the label) and at the foot (the captions)."""
    shade = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    draw = ImageDraw.Draw(shade)
    for y in range(H):
        top = clamp((470 - y) / 470, 0.0, 1.0) ** 1.4 * 115
        foot = clamp((y - 1250) / 670, 0.0, 1.0) ** 1.2 * 125
        draw.line((0, y, W, y), fill=(8, 6, 5, round(top + foot)))
    return shade


def meiga_whole(image, position, height):
    """"meiga": the whole painting across the width on black (the opening of the owner's samples); it comes a little
    closer."""
    frame = Image.new("RGB", (W, H), (0, 0, 0))
    scale = min(W / image.width, H / image.height) * (0.96 + 0.04 * clamp(position, 0.0, 1.0))
    size = (max(1, round(image.width * scale)), max(1, round(image.height * scale)))
    frame.paste(image.convert("RGB").resize(size, Image.Resampling.LANCZOS), ((W - size[0]) // 2, (H - size[1]) // 2))
    if height != H:
        frame = frame.resize((W, height), Image.Resampling.BICUBIC)
    return frame


@lru_cache(maxsize=64)
def uchu_label_rows(words):
    """What the picture shows (its "note") or the scene's value, big at the top, keywords highlighted,
    a dark outline and a soft shadow; 1 or 2 rows ("\n"). Returns the layer, cut to what it holds, and where it goes."""
    layer = Image.new("RGBA", (W, 420), (0, 0, 0, 0))
    draw = ImageDraw.Draw(layer)
    family = style.family if (style.kagaku or style.yasei or style.okane or style.shoku or style.tabi) else "Serif"
    rows, size = fit(words, 980, IKIMONO_LABEL if style.ikimono else 112, 2, smallest=64)
    face = face_of(family, size, True)
    y = 24
    for row in rows.splitlines():
        draw_marked_row(draw, y, row, face, "#ffffff", uchu_mark(), 6, "#050505")
        y += size + 22
    soft = ImageChops.offset(layer.getchannel("A"), 0, 6).filter(ImageFilter.GaussianBlur(9))
    shadow = Image.new("RGBA", layer.size, (0, 0, 0, 0))
    shadow.putalpha(soft.point(lambda level: round(level * 0.6)))
    layer = Image.alpha_composite(shadow, layer)
    box = layer.getbbox() or (0, 0, 1, 1)
    return layer.crop(box), (box[0], (IKIMONO_LABEL_Y if style.ikimono else UCHU_LABEL_Y) - 24 + box[1])


def uchu_mark():
    """The keyword accent colour of each uncovered channel frame."""
    if style.ikimono:
        return IKIMONO_YELLOW
    if style.yasei:
        return "#ffd43b"
    if getattr(style, "rekishi", False):
        from .rekishi import rekishi_caption_chunks
        return rekishi_caption_chunks(line)
    if style.jintai:
        return "#4ff0c8"
    if style.tabi:
        return "#ffd166"
    if style.shoku:
        return "#ffb703"
    if style.kagaku:
        return "#ffe14d"
    if style.okane:
        return "#ffd54f"
    if style.jinja:
        return "#ffcf56"
    if style.mukashi:
        return "#f3c969"
    return MEIGA_GOLD if style.meiga else UCHU_RED


@lru_cache(maxsize=32)
def uchu_edge_ribbon(words):
    """Centered Japanese TV data/etiquette/ingredient ribbon (`y = 1392..1452`, `pill_w <= 792`, `x = 144..936`)
    strictly inside TikTok Safe-Zone (`y < 1480`, `x < 940`) for jintai, edo, shoku, jinja, tabi."""
    clean = " ".join(words.splitlines()).strip()
    if style.shoku or style.jinja or style.tabi or style.edo or style.jintai:
        if style.jinja:
            clean = re.sub(r"^(正しい作法|神社の作法|参拝の心得|年末年始の心得|作法|マナー)[：:]\s*", "", clean)
            badge_txt, face_fn = "正しい作法", mincho_font
            card_fill, outline_col, badge_fill = (15, 10, 8, 232), (255, 207, 86, 210), (184, 29, 19, 255)
            row1_col = "#fff8e7"
        elif style.edo:
            clean = re.sub(r"^(江戸史料|史料記録|江戸データ|当時の物価|現代換算|暮らし|史料|記録)[：:]\s*", "", clean)
            badge_txt, face_fn = "江戸史料", mincho_font
            card_fill, outline_col, badge_fill = (14, 10, 8, 232), (242, 193, 78, 210), (158, 27, 20, 255)
            row1_col = "#fff8e7"
        elif style.jintai:
            clean = re.sub(r"^(人体データ|医学データ|脳科学データ|生体データ|研究データ|実験データ|ポイント)[：:]\s*", "", clean)
            badge_txt, face_fn = "人体データ", tabi_font
            card_fill, outline_col, badge_fill = (6, 18, 22, 234), (79, 240, 200, 210), (15, 118, 110, 255)
            row1_col = "#ecfeff"
        elif style.tabi:
            clean = re.sub(r"^(現地データ|旅の裏知識|乗り物データ|世界データ|ポイント)[：:]\s*", "", clean)
            badge_txt, face_fn = "現地データ", tabi_font
            card_fill, outline_col, badge_fill = (8, 16, 28, 234), (125, 211, 252, 210), (11, 79, 138, 255)
            row1_col = "#f0f9ff"
        else:
            clean = re.sub(r"^(原材料チェック|食品データ|栄養データ|調理ポイント|ポイント)[：:]\s*", "", clean)
            badge_txt, face_fn = "原材料チェック", shoku_font
            card_fill, outline_col, badge_fill = (16, 11, 8, 230), (255, 183, 3, 210), (196, 26, 26, 255)
            row1_col = "#fffbeb"
        badge_face = face_fn(25)
        badge_w = round(badge_face.getlength(badge_txt)) + 28
        body_room = 748 - badge_w - 36
        one_line = clean.replace("｜", "・").replace("|", "・").strip()
        sz = 30
        while sz > 15 and face_fn(sz).getlength(one_line) > body_room:
            sz -= 1
        if face_fn(sz).getlength(one_line) > body_room and "・" in one_line:
            one_line = one_line.split("・")[0].strip()
            sz = 29
            while sz > 15 and face_fn(sz).getlength(one_line) > body_room:
                sz -= 1
        body_face = face_fn(sz)
        rw = min(body_room, round(body_face.getlength(one_line)))
        pill_w = min(748, badge_w + rw + 38)
        pill_h = 58
        layer = Image.new("RGBA", (pill_w, pill_h), (0, 0, 0, 0))
        draw = ImageDraw.Draw(layer)
        draw.rounded_rectangle((0, 0, pill_w - 1, pill_h - 1), 14, fill=card_fill, outline=outline_col, width=2)
        draw.rounded_rectangle((8, 8, 8 + badge_w, pill_h - 9), 9, fill=badge_fill)
        draw.text((8 + badge_w // 2, pill_h // 2), badge_txt, font=badge_face, fill="#ffffff", anchor="mm")
        text_clip_w = max(16, pill_w - (8 + badge_w + 12) - 10)
        text_sub = Image.new("RGBA", (text_clip_w, pill_h), (0, 0, 0, 0))
        ImageDraw.Draw(text_sub).text((max(0, (text_clip_w - rw) // 2), pill_h // 2), one_line, font=body_face, fill=row1_col, anchor="lm")
        layer.alpha_composite(text_sub, (8 + badge_w + 12, 0))
        rib_x = max(44, min(KAGAKU_SAFE_RIGHT - pill_w, round(KAGAKU_SAFE_CX - pill_w / 2)))
        return layer, (rib_x, 1394)
    clean = clean.replace("｜", "／")
    family = style.family if (style.kagaku or style.yasei or style.okane or style.shoku or style.tabi or style.jintai) else "Serif"
    fitted, size = fit(clean, 910, 36, 1, smallest=26)
    fitted = fitted.replace("\n", " ")
    face = mincho_font(size) if style.edo else face_of(family, size, True)
    text_w = min(920, round(face.getlength(fitted)))
    pill_w = min(1000, text_w + 68)
    pill_h = 66
    layer = Image.new("RGBA", (pill_w, pill_h), (0, 0, 0, 0))
    draw = ImageDraw.Draw(layer)
    draw.rounded_rectangle((0, 0, pill_w - 1, pill_h - 1), 14, fill=(10, 14, 20, 212),
                           outline=ImageColor.getrgb(uchu_mark()) + (195,), width=2)
    draw.rounded_rectangle((0, 0, 12, pill_h - 1), 6, fill=ImageColor.getrgb(style.tag) + (255,))
    draw.text((pill_w // 2 + 4, pill_h // 2), fitted, font=face, fill=style.tag_text, anchor="mm")
    return layer, ((W - pill_w) // 2, 1726)


@lru_cache(maxsize=1)
def ikimono_page():
    """"ikimono": the page of a scene without a picture, near black with a faint green light in the middle."""
    small = Image.new("RGB", (108, 192), "#050806")
    pixels = small.load()
    for y in range(192):
        for x in range(108):
            glow = clamp(1 - math.hypot((x - 54) / 64, (y - 88) / 76), 0.0, 1.0) ** 2
            pixels[x, y] = (round(5 + 14 * glow), round(8 + 34 * glow), round(6 + 20 * glow))
    return small.resize((W, H), Image.Resampling.BICUBIC).filter(ImageFilter.GaussianBlur(8))


@lru_cache(maxsize=1)
def ikimono_window_parts():
    """The shadow under the window, the mask of its rounded corners and its thin light rule, drawn once."""
    x, top, width, height = IKIMONO_WINDOW
    shadow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(shadow).rounded_rectangle((x + 4, top + 16, x + width + 4, top + height + 22), IKIMONO_RADIUS,
                                             fill=(0, 0, 0, 200))
    shadow = shadow.filter(ImageFilter.GaussianBlur(20))
    mask = Image.new("L", (width, height), 0)
    ImageDraw.Draw(mask).rounded_rectangle((0, 0, width - 1, height - 1), IKIMONO_RADIUS, fill=255)
    rule = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(rule).rounded_rectangle((x - 1, top - 1, x + width, top + height), IKIMONO_RADIUS + 1,
                                           outline=(255, 255, 255, 120), width=2)
    return shadow, mask, rule


def ikimono_plate(shot):
    """The whole frame of a picture of "ikimono": `shot` (the picture as it moves, W x IKIMONO_SHOT) in the rounded
    3:2 window, over a blurred, darkened copy of itself that fills the frame."""
    x, top, width, height = IKIMONO_WINDOW
    shot = shot.convert("RGB")
    small = shot.resize((W // 8, IKIMONO_SHOT // 8), Image.Resampling.BILINEAR)
    wide = round(small.height * W / H)
    small = small.crop(((small.width - wide) // 2, 0, (small.width - wide) // 2 + wide, small.height))
    ground = ImageEnhance.Brightness(small.filter(ImageFilter.GaussianBlur(3))).enhance(0.5)
    plate = ground.resize((W, H), Image.Resampling.BICUBIC).convert("RGBA")
    plate.alpha_composite(Image.new("RGBA", (W, H), (4, 10, 6, 110)))
    shadow, mask, rule = ikimono_window_parts()
    plate.alpha_composite(shadow)
    shown = ImageEnhance.Contrast(shot.resize((width, height), Image.Resampling.LANCZOS)).enhance(1.04)
    plate.paste(shown, (x, top), mask)
    plate.alpha_composite(rule)
    return plate.convert("RGB")


STAGE_PALETTES = {
    "shoku":  ((17, 11, 7),  "#ffb703", "#78490a", 0.16),
    "jinja":  ((12, 8, 6),   "#ffcf56", "#6e5118", 0.14),
    "kagaku": ((3, 5, 12),   "#38bdf8", "#163854", 0.08),
    "edo":    ((11, 8, 6),   "#d4a359", "#6b2016", 0.13),
    "kiroku": ((8, 13, 23),  "#dcb86c", "#6f592c", 0.10),
}
_STAGE_BG_CACHE: dict[tuple[int, str], tuple[object, Image.Image]] = {}
_STAGE_CONTAIN_BG_CACHE: dict[tuple[int, int], tuple[object, Image.Image]] = {}


def kiroku_staged() -> bool:
    """"kiroku" 4:3 Archival Stage (1080x810 at y=342..1152): preserves full horizontal warships, aircraft & 4:3 films."""
    return style.kiroku and not kiroku_window()


def adaptive_photo_is_landscape(photo) -> bool:
    """Smart Adaptive Aspect-Ratio Rule:
    - Portrait / vertical / 9:16 assets (`w / h <= 0.88`, or explicit `fit == "cover"`) render Full-Bleed `1080x1920`.
    - Landscape / documentary / wide assets (`w / h > 0.88`, or explicit `fit == "contain"`) render uncropped inside a
      centered moving window over a darkened Gaussian-blurred moving backdrop of the shot itself.
    """
    if photo is None:
        return False
    explicit_fit = photo.image.info.get("explicit_fit", "")
    if explicit_fit == "cover":
        return False
    if explicit_fit == "contain" or getattr(photo, "fit", "") == "contain":
        return True
    if getattr(photo, "clip", None) is not None and photo.image.size == (W, H):
        return False
    w, h = photo.image.size
    return (w / max(1, h)) > 0.88


def adaptive_window_height(photo) -> int:
    """Compute natural moving-window height (`620..760px`) for a landscape asset so full horizontal detail stays visible."""
    if photo is None:
        return 748
    w, h = photo.image.size
    aspect = w / max(1.0, float(h))
    if getattr(photo, "fit", "") == "contain":
        return max(620, min(760, round(W / max(1.22, min(aspect, 1.75)))))
    return max(620, min(760, round((W / max(1.02, min(aspect, 1.85))) * 1.02)))


def edo_photo_is_horizontal(photo) -> bool:
    return adaptive_photo_is_landscape(photo)


def adaptive_blur_plate(stage_shot: Image.Image, photo=None) -> Image.Image:
    """Compose a moving `(W, win_h)` shot over a live, darkened Gaussian-blurred `1080x1920` copy of itself."""
    if stage_shot.info.get("zu_exact"):
        return nazo_grade(stage_shot)
    shown = stage_shot.convert("RGB")
    win_h = shown.height
    win_top = max(310, min(425, round(665 - win_h / 2))) if style.kagaku else max(412, min(492, round(794 - win_h / 2)))

    # Fast live moving blurred 9:16 backdrop from the current camera frame itself (pitch-dark space on kagaku)
    sw_small = 96
    sh_small = max(54, round(sw_small * win_h / W))
    small = shown.resize((sw_small, sh_small), Image.Resampling.BILINEAR)
    crop_w = max(16, min(sw_small, round(sh_small * W / H)))
    ox = (sw_small - crop_w) // 2
    bg_small = small.crop((ox, 0, ox + crop_w, sh_small)).filter(ImageFilter.GaussianBlur(4.8 if style.kagaku else 4.2))
    bg_small = ImageEnhance.Color(
        ImageEnhance.Brightness(bg_small).enhance(0.11 if style.kagaku else 0.32)
    ).enhance(0.55 if style.kagaku else 0.72)
    plate = bg_small.resize((W, H), Image.Resampling.BICUBIC).convert("RGBA")

    # Soft studio shadow behind the moving foreground window
    sh = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(sh).rectangle((0, win_top - 10, W, win_top + win_h + 14), fill=(0, 0, 0, 175))
    plate.alpha_composite(sh.filter(ImageFilter.GaussianBlur(14)))

    if style.shoku or style.jinja or style.tabi or style.jintai:
        shown = ImageEnhance.Color(shown.point(_contrast_lut(1.03))).enhance(1.02)
    elif style.edo or style.kagaku:
        shown = shown.point(_contrast_lut(1.05 if style.kagaku else 1.02))

    if style.kagaku or style.jintai:
        # Seamless deep-space / dark-navy feathering on kagaku & jintai v4.0 (zero HUD reticle ticks)
        if style.kagaku:
            star_rgba = starfield(H).convert("RGBA")
            plate = Image.blend(plate, star_rgba, 0.74)
        else:
            navy_rgba = Image.new("RGBA", (W, H), (4, 10, 24, 255))
            plate = Image.blend(plate, navy_rgba, 0.68)
        shown_rgba = shown.convert("RGBA")
        feather = min(62, max(28, win_h // 10))
        alpha_m = Image.new("L", (W, win_h), 255)
        adraw = ImageDraw.Draw(alpha_m)
        for fy in range(feather):
            a_val = round(255 * ease((fy + 0.5) / feather))
            adraw.line((0, fy, W, fy), fill=a_val)
            adraw.line((0, win_h - 1 - fy, W, win_h - 1 - fy), fill=a_val)
        shown_rgba.putalpha(alpha_m)
        plate.alpha_composite(shown_rgba, (0, win_top))
    else:
        plate.paste(shown, (0, win_top))
        d = ImageDraw.Draw(plate)
        d.line((0, win_top - 1, W, win_top - 1), fill=(255, 255, 255, 68), width=2)
        d.line((0, win_top + win_h, W, win_top + win_h), fill=(255, 255, 255, 68), width=2)

    shade = (jintai_shade() if style.jintai else tabi_shade() if style.tabi else shoku_shade() if style.shoku
             else jinja_shade() if style.jinja else edo_shade() if style.edo else kagaku_shade())
    plate.alpha_composite(faded(shade, 0.72))
    return plate.convert("RGB")


def stage_style_key() -> str:
    if style.shoku:
        return "shoku"
    if style.jinja:
        return "jinja"
    if style.kagaku:
        return "kagaku"
    if style.kiroku:
        return "kiroku"
    return "edo"


@lru_cache(maxsize=8)
def stage_chrome(skey: str, stage_y: int, stage_h: int) -> tuple[Image.Image, Image.Image]:
    """Cached soft drop-shadow behind the 4:3 stage and crisp top/bottom hairline rules."""
    _, rule_col, inner_col, _ = STAGE_PALETTES[skey]
    sh = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(sh).rectangle((0, stage_y - 8, W, stage_y + stage_h + 14), fill=(0, 0, 0, 195))
    sh = sh.filter(ImageFilter.GaussianBlur(16))

    rules = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(rules)
    d.rectangle((0, stage_y - 2, W, stage_y), fill=rule_col)
    d.rectangle((0, stage_y + stage_h, W, stage_y + stage_h + 2), fill=rule_col)
    if skey != "kiroku":
        d.rectangle((0, stage_y + 3, W, stage_y + 4), fill=inner_col)
        d.rectangle((0, stage_y + stage_h - 4, W, stage_y + stage_h - 3), fill=inner_col)
    return sh, rules


def stage_studio_backdrop(ref_img: Image.Image, skey: str, stage_y: int | None = None,
                          stage_h: int | None = None, cacheable: bool = True) -> Image.Image:
    """Rich dark broadcast studio canvas with subtle ambient glow (+ pre-baked stage drop-shadow when stage_y/stage_h given)."""
    key = (id(ref_img), skey, stage_y, stage_h)
    if cacheable and key in _STAGE_BG_CACHE:
        return _STAGE_BG_CACHE[key][1].copy()
    base_rgb, _, _, amb = STAGE_PALETTES[skey]
    base = Image.new("RGB", (W, H), base_rgb)
    if amb > 0:
        tiny = ref_img.convert("RGB").resize((54, 96), Image.Resampling.BILINEAR).filter(ImageFilter.GaussianBlur(6))
        ambient = ImageEnhance.Brightness(tiny.resize((W, H), Image.Resampling.BICUBIC)).enhance(0.45)
        base = Image.blend(base, ambient, amb)
    if skey == "kagaku":
        base = Image.blend(base, starfield(H).convert("RGB"), 0.35)
    if stage_y is not None and stage_h is not None:
        sh, _ = stage_chrome(skey, stage_y, stage_h)
        rgba = base.convert("RGBA")
        rgba.alpha_composite(sh)
        base = rgba.convert("RGB")
    if cacheable:
        if len(_STAGE_BG_CACHE) >= 32:
            _STAGE_BG_CACHE.pop(next(iter(_STAGE_BG_CACHE)))
        _STAGE_BG_CACHE[key] = (ref_img, base)
    return base.copy()


def stage_contain_shot(image: Image.Image, stage_h: int, position: float, cacheable: bool = True) -> Image.Image:
    """Display a portrait or ultra-wide subject whole inside `(W, stage_h)` over a seamless blurred extension of itself."""
    iw, ih = image.size
    bkey = (id(image), stage_h)
    if cacheable and bkey in _STAGE_CONTAIN_BG_CACHE:
        _, bg_fill, fg_padded, pad_px = _STAGE_CONTAIN_BG_CACHE[bkey]
        out = bg_fill.copy()
    else:
        cover_sc = max(W / max(1, iw), stage_h / max(1, ih))
        cw, ch = max(W, round(iw * cover_sc)), max(stage_h, round(ih * cover_sc))
        bg_fill = image.convert("RGB").resize((cw, ch), Image.Resampling.BILINEAR)
        bx, by = (cw - W) // 2, (ch - stage_h) // 2
        bg_fill = bg_fill.crop((bx, by, bx + W, by + stage_h)).filter(ImageFilter.GaussianBlur(22))
        bg_fill = ImageEnhance.Brightness(ImageEnhance.Color(bg_fill).enhance(0.85)).enhance(0.62)
        base_sc = max(0.1, min(W / max(1, iw), stage_h / max(1, ih)))
        pad_px = max(20, round(32 / base_sc))
        blur_r = max(3, round(11 / base_sc))
        dx_s = round(6 / base_sc)
        fg_rgb = image.convert("RGBA")
        sh = Image.new("RGBA", (iw + pad_px * 2, ih + pad_px * 2), (0, 0, 0, 0))
        ImageDraw.Draw(sh).rectangle((pad_px - dx_s, pad_px, pad_px + iw + dx_s, pad_px + ih), fill=(0, 0, 0, 145))
        fg_padded = sh.filter(ImageFilter.GaussianBlur(blur_r))
        fg_padded.alpha_composite(fg_rgb, (pad_px, pad_px))
        if cacheable:
            if len(_STAGE_CONTAIN_BG_CACHE) >= 24:
                _STAGE_CONTAIN_BG_CACHE.pop(next(iter(_STAGE_CONTAIN_BG_CACHE)))
            _STAGE_CONTAIN_BG_CACHE[bkey] = (image, bg_fill, fg_padded, pad_px)
        out = bg_fill.copy()

    sc = min(W / max(1, iw), stage_h / max(1, ih)) * (0.94 + 0.06 * clamp(position, 0.0, 1.0))
    nw, nh = max(1.0, iw * sc), max(1.0, ih * sc)
    ox, oy = (W - nw) * 0.5, (stage_h - nh) * 0.5
    extent = (
        pad_px - ox * iw / nw,
        pad_px - oy * ih / nh,
        pad_px + (W - ox) * iw / nw,
        pad_px + (stage_h - oy) * ih / nh,
    )
    warped = fg_padded.transform((W, stage_h), Image.Transform.EXTENT, extent, resample=Image.Resampling.BICUBIC)
    out.paste(warped, (0, 0), warped)
    return out


@lru_cache(maxsize=8)
def _contrast_lut(factor: float) -> list[int]:
    return [max(0, min(255, round(128 + (v - 128) * factor))) for v in range(256)] * 3


def _draw_stage_rules(canvas: Image.Image, skey: str, stage_y: int, stage_h: int) -> None:
    _, rule_col, inner_col, _ = STAGE_PALETTES[skey]
    d = ImageDraw.Draw(canvas)
    d.rectangle((0, stage_y - 2, W, stage_y), fill=rule_col)
    d.rectangle((0, stage_y + stage_h, W, stage_y + stage_h + 2), fill=rule_col)
    if skey != "kiroku":
        d.rectangle((0, stage_y + 3, W, stage_y + 4), fill=inner_col)
        d.rectangle((0, stage_y + stage_h - 4, W, stage_y + stage_h - 3), fill=inner_col)


def center_stage_plate(stage_shot: Image.Image, photo=None) -> Image.Image:
    """Compose a 1080x820 (~4:3) shot onto a 1080x1920 broadcast canvas for shoku, jinja, kagaku, or horizontal edo."""
    if stage_shot.info.get("zu_exact"):
        return nazo_grade(stage_shot)
    skey = stage_style_key()
    is_static = photo is not None and getattr(photo, "footage", None) is None and getattr(photo, "clip", None) is None
    ref = photo.image if is_static else stage_shot
    canvas = stage_studio_backdrop(ref, skey, STAGE_4_3_TOP, STAGE_4_3_H, cacheable=is_static)

    shown = stage_shot.convert("RGB")
    if shown.size != (W, STAGE_4_3_H):
        shown = shown.resize((W, STAGE_4_3_H), Image.Resampling.BICUBIC)
    if skey == "shoku":
        shown = ImageEnhance.Color(shown.point(_contrast_lut(1.06))).enhance(1.08)
        shown = shown.filter(ImageFilter.UnsharpMask(radius=1.0, percent=85, threshold=3))
    elif skey == "jinja":
        shown = ImageEnhance.Color(shown.point(_contrast_lut(1.05))).enhance(1.07)
        shown = shown.filter(ImageFilter.UnsharpMask(radius=1.0, percent=82, threshold=3))
    elif skey == "edo":
        shown = ImageEnhance.Color(shown.point(_contrast_lut(1.05))).enhance(1.04)
    elif skey == "kagaku":
        shown = shown.point(_contrast_lut(1.04))

    canvas.paste(shown, (0, STAGE_4_3_TOP))
    _draw_stage_rules(canvas, skey, STAGE_4_3_TOP, STAGE_4_3_H)
    return canvas


def kiroku_stage_plate(stage_shot: Image.Image, photo=None) -> Image.Image:
    """Compose a 1080x810 (exact 4:3) archival shot onto Channel 6's deep-navy documentary canvas."""
    if stage_shot.info.get("zu_exact"):
        return stage_shot.convert("RGB")
    is_static = photo is not None and getattr(photo, "footage", None) is None and getattr(photo, "clip", None) is None
    ref = photo.image if is_static else stage_shot
    canvas = stage_studio_backdrop(ref, "kiroku", KIROKU_STAGE_TOP, KIROKU_STAGE_H, cacheable=is_static)

    shown = stage_shot.convert("RGB")
    if shown.size != (W, KIROKU_STAGE_H):
        shown = shown.resize((W, KIROKU_STAGE_H), Image.Resampling.BICUBIC)
    shown = ImageEnhance.Color(shown.point(_contrast_lut(1.06))).enhance(1.05)

    canvas.paste(shown, (0, KIROKU_STAGE_TOP))
    _draw_stage_rules(canvas, "kiroku", KIROKU_STAGE_TOP, KIROKU_STAGE_H)
    return canvas


def uchu_layout(beat, release, has_photo):
    """The "uchu" frame & specialized uncovered channel frames (kagaku, yasei, mukashi, okane, shoku, jinja, edo, tabi, jintai, meiga)."""
    parts = []
    specialized = (style.kagaku or style.yasei or style.mukashi or style.okane
                   or style.shoku or style.jinja or style.edo or style.tabi or style.jintai)
    if release.kicker:
        if is_clean_2tier_style():
            parts.append(("fixed", uchu_tag(release.kicker), (36, 188), 0))
        else:
            parts.append(("fixed", uchu_tag(release.kicker), (0, UCHU_TAG_Y), 0))
    if not has_photo:
        image = (ikimono_page() if style.ikimono else meiga_wall() if style.meiga else starfield(H)).copy()
        chapter = beat.value or beat.label
        family = style.family if (style.kagaku or style.yasei or style.okane or style.shoku or style.tabi or style.jintai) else "Serif"

        def head(d):
            words, size = fit(chapter, 980, 140, 2, smallest=72)
            face = (mincho_font(size) if (style.edo or style.jinja)
                    else tabi_font(size) if (style.kagaku or style.tabi or style.jintai) else face_of(family, size, True))
            rows = words.splitlines()
            for index, row in enumerate(rows):
                draw_marked_row(d, 760 + index * (size + 24) - (len(rows) - 1) * (size + 24) // 2, row, face,
                                "#ffffff", uchu_mark(), 7, "#050505")

        def name(d):
            words, size = fit(beat.headline, 940, 60, 2, smallest=42)
            n_face = (mincho_font(size) if (style.edo or style.jinja)
                      else tabi_font(size) if (style.kagaku or style.tabi or style.jintai) else face_of(family, size, True))
            for index, row in enumerate(words.splitlines()):
                draw_marked_row(d, 960 + index * (size + 20), row, n_face, "#ffffff",
                                uchu_mark(), 5, "#050505")
        parts.append(piece("row", head, 0))
        if beat.headline and beat.value:
            parts.append(piece("row", name, 1))
        return image, Image.new("RGBA", (W, H), (0, 0, 0, 0)), [part for part in parts if part]
    image = Image.new("RGB", (W, H), "#03040a")
    if beat.value:
        top_text = beat.value
        if style.kagaku or style.jintai or style.edo:
            top_text = top_text.split("｜")[0].strip()
            if beat.headline:
                clean_head = beat.headline.replace("\n", " ").strip()
                if clean_head and clean_head not in top_text:
                    top_text = f"{top_text}｜{clean_head}"
        elif is_clean_2tier_style():
            top_text = top_text.split("｜")[0].strip()
            if beat.headline and len(top_text) <= 4:
                clean_head = beat.headline.replace("\n", "").strip()
                if clean_head and clean_head not in top_text:
                    top_text = f"【{top_text}】{clean_head}"
        elif specialized and beat.headline and "｜" not in top_text:
            clean_head = beat.headline.replace("\n", "")
            if clean_head and clean_head not in top_text:
                top_text = f"【{top_text}】{clean_head}" if len(top_text) <= 4 else f"{top_text}｜{clean_head}"
        art, at = uchu_label(top_text)
        parts.append(("row", art, at, 0))
    if (specialized and not (style.kagaku or style.jintai)) and beat.evidence:
        ribbon, ribbon_at = uchu_edge_ribbon(beat.evidence)
        parts.append(("row", ribbon, ribbon_at, 1))
    return image, Image.new("RGBA", (W, H), (0, 0, 0, 0)), [part for part in parts if part]


# --- "kiroku": channel 6's documentary frame (STYLES["kiroku"]).

@lru_cache(maxsize=1)
def kiroku_shade():
    """What lies over every picture of "kiroku": the corners in dark navy, a darker band at the top (the year tag)
    and a deep one from the middle down (the label, the note and the captions stand there)."""
    small = Image.new("L", (108, 192), 0)
    pixels = small.load()
    for y in range(192):
        for x in range(108):
            r = math.hypot((x - 54) / 54, (y - 80) / 104)
            # (lighter since 11/12/2026, owner: "phần hình ảnh làm cho đẹp hơn, sáng hơn, nhanh hơn": 140, 90, 150)
            level = 100 * clamp((r - 0.66) / 0.6, 0.0, 1.0) ** 1.5
            level += 70 * clamp((34 - y) / 34, 0.0, 1.0) ** 1.6            # the top, under the year tag
            level += 110 * clamp((y - 104) / 64, 0.0, 1.0) ** 1.3          # from the middle down, the picture still seen
            pixels[x, y] = round(clamp(level, 0, 200))
    alpha = small.resize((W, H), Image.Resampling.BICUBIC).filter(ImageFilter.GaussianBlur(18))
    shade = Image.new("RGBA", (W, H), (*KIROKU_NAVY, 255))
    shade.putalpha(alpha)
    return shade


@lru_cache(maxsize=1)
def kiroku_title_shade():
    """The title card of the first scene: the picture a little darker still from its upper third down."""
    small = Image.new("L", (108, 192), 0)
    pixels = small.load()
    for y in range(192):
        level = 150 * clamp((y - 58) / 30, 0.0, 1.0)
        for x in range(108):
            pixels[x, y] = round(level)
    alpha = small.resize((W, H), Image.Resampling.BICUBIC).filter(ImageFilter.GaussianBlur(14))
    shade = Image.new("RGBA", (W, H), (*KIROKU_NAVY, 255))
    shade.putalpha(alpha)
    return shade


def kiroku_grade(picture):
    """The picture as it is, a little crisper and livelier (until 11/12/2026 it was darkened to 0.88: owner, "phần
    hình ảnh làm cho đẹp hơn, sáng hơn, nhanh hơn"), under the shade of the frame."""
    graded = ImageEnhance.Color(ImageEnhance.Contrast(picture.convert("RGB")).enhance(1.06)).enhance(1.06)
    graded = graded.convert("RGBA")
    graded.alpha_composite(kiroku_shade())
    return graded.convert("RGB")


def kiroku_window():
    """"kiroku" with "fx": window: the pictures in the 1:1 window (owner, 12/12/2026)."""
    return style.kiroku and bool(FX.get("window"))


def kiroku_era_top(draw, era):
    """The year of the first scene at the top right, as without the window (it goes with the title card)."""
    face = face_of("Serif", 38, True)
    width = face.getlength(era)
    right, top = KIROKU_ERA
    box = (right - width - 44, top, right, top + 66)
    draw.rectangle(box, fill=(*KIROKU_NAVY, 215), outline=KIROKU_GOLD, width=2)
    draw.text(((box[0] + box[2]) / 2, top + 33), era, font=face, fill=KIROKU_GOLD, anchor="mm")


def use_kiroku_top(beats, release=None):
    """"kiroku" with "fx": window (or fast 60s kiroku without legacy masthead cover): persistent top question."""
    global KIROKU_TOP
    has_legacy_cover = bool(release and getattr(release, "masthead", ""))
    KIROKU_TOP = (beats[0].headline or "") if beats and (kiroku_window() or (style.kiroku and not has_legacy_cover)) else ""


@lru_cache(maxsize=1)
def kiroku_top_veil():
    """Deep dark-navy header gradient (y = 0..430) so persistent full-bleed kiroku top titles stay razor-sharp even
    over bright white overcast archival naval/aviation skies."""
    col = Image.new("L", (1, 430), 0)
    px = col.load()
    for y in range(430):
        if y <= 245:
            a = 222
        elif y <= 345:
            a = round(222 - 64 * ((y - 245) / 100.0))
        else:
            t = (y - 345) / 85.0
            a = round(158 * ((1.0 - min(1.0, t)) ** 1.6))
        px[0, y] = a
    veil = Image.new("RGBA", (W, 430), (*KIROKU_NAVY, 255))
    veil.putalpha(col.resize((W, 430), Image.Resampling.BILINEAR))
    return veil


@lru_cache(maxsize=4)
def kiroku_top_title(words, keywords):
    """The video's title at the top: crisp white bold Mincho (50–66px, thick 5px navy stroke), keywords in vivid red,
    a gold rule under it."""
    if kiroku_staged():
        h_layer = KIROKU_STAGE_TOP - 4
        full_bleed = False
    elif kiroku_window():
        h_layer = KIROKU_WINDOW[1] - 6
        full_bleed = False
    else:
        h_layer = 430
        full_bleed = True
    layer = Image.new("RGBA", (W, h_layer), (0, 0, 0, 0))
    if full_bleed:
        layer.alpha_composite(kiroku_top_veil())
    text_layer = Image.new("RGBA", (W, h_layer), (0, 0, 0, 0))
    draw = ImageDraw.Draw(text_layer)
    max_sz = 62 if kiroku_staged() else 66
    words, size = fit(words, 996, max_sz, 2, smallest=48)
    face = mincho_font(size)
    y = (164 if kiroku_staged() else KIROKU_TOP_Y - 6)
    for row in words.splitlines():
        draw_marked_row(draw, y, row, face, "#ffffff", "#ff4b3e", 5, KIROKU_NAVY)
        y += size + 14
    draw.rectangle((W / 2 - 76, y + 3, W / 2 + 76, y + 6), fill=KIROKU_GOLD)
    layer.alpha_composite(shadowed(text_layer, spread=9, strength=0.88, drop=4))
    return layer


@lru_cache(maxsize=1)
def kiroku_window_shadow():
    """The soft shadow under the window and its gold rule, drawn once."""
    x, top, side = KIROKU_WINDOW
    shadow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(shadow).rectangle((x + 6, top + 14, x + side + 6, top + side + 18), fill=(0, 0, 0, 190))
    return shadow.filter(ImageFilter.GaussianBlur(18))


def kiroku_window_plate(square):
    """The whole frame of a picture in the window: `square` (the picture as it moves, W x W) a little crisper in
    the window, ruled in gold, over a blurred, darkened copy of itself that fills the frame."""
    x, top, side = KIROKU_WINDOW
    square = square.convert("RGB")
    small = square.resize((W // 8, W // 8), Image.Resampling.BILINEAR)
    wide = round(small.width * W / H)
    small = small.crop(((small.width - wide) // 2, 0, (small.width - wide) // 2 + wide, small.height))
    ground = ImageEnhance.Brightness(small.filter(ImageFilter.GaussianBlur(4))).enhance(0.55)
    plate = ground.resize((W, H), Image.Resampling.BICUBIC).convert("RGBA")
    plate.alpha_composite(Image.new("RGBA", (W, H), (*KIROKU_NAVY, 120)))
    plate.alpha_composite(kiroku_window_shadow())
    shown = square.resize((side, side), Image.Resampling.LANCZOS)
    shown = ImageEnhance.Color(ImageEnhance.Contrast(shown).enhance(1.06)).enhance(1.06)
    plate.paste(shown, (x, top))
    ImageDraw.Draw(plate).rectangle((x, top, x + side - 1, top + side - 1), outline=(220, 184, 108), width=3)
    return plate.convert("RGB")


@lru_cache(maxsize=1)
def kiroku_page():
    """The page of a scene without a picture: dark navy, a faint light in the middle."""
    small = Image.new("RGB", (108, 192), KIROKU_NAVY)
    pixels = small.load()
    for y in range(192):
        for x in range(108):
            glow = clamp(1 - math.hypot((x - 54) / 64, (y - 88) / 76), 0.0, 1.0) ** 2
            pixels[x, y] = (round(8 + 26 * glow), round(13 + 30 * glow), round(23 + 40 * glow))
    return small.resize((W, H), Image.Resampling.BICUBIC).filter(ImageFilter.GaussianBlur(8))


def spaced(draw, cx, y, value, face, fill, tracking):
    """One row centred on cx with `tracking` pixels between its characters (the small gold rows of the title)."""
    widths = [face.getlength(char) for char in value]
    x = cx - (sum(widths) + tracking * (len(value) - 1)) / 2
    for char, width in zip(value, widths):
        draw.text((x, y), char, font=face, fill=fill, anchor="lt")
        x += width + tracking


def shadowed(layer, spread=8, strength=0.65, drop=5):
    """A layer of text with its soft dark shadow under it."""
    soft = ImageChops.offset(layer.getchannel("A"), 0, drop).filter(ImageFilter.GaussianBlur(spread))
    shadow = Image.new("RGBA", layer.size, (*KIROKU_NAVY, 0))
    shadow.putalpha(soft.point(lambda level: round(level * strength)))
    return Image.alpha_composite(shadow, layer)


def kiroku_era(draw, era):
    """The year of the scene in a small dark tag ruled in gold, at the top right."""
    face = face_of("Serif", 34 if kiroku_staged() else 38, True)
    width = face.getlength(era)
    right, top = KIROKU_ERA
    if kiroku_staged():
        right, top = W - 28, KIROKU_STAGE_TOP + 14
        box = (right - width - 36, top, right, top + 54)
        draw.rectangle(box, fill=(*KIROKU_NAVY, 228), outline=KIROKU_GOLD, width=2)
        draw.text(((box[0] + box[2]) / 2, top + 27), era, font=face, fill=KIROKU_GOLD, anchor="mm")
        return
    if kiroku_window():   # in the window's top right corner (the video's title stands over the window)
        right, top = KIROKU_WINDOW[0] + KIROKU_WINDOW[2] - 18, KIROKU_WINDOW[1] + 18
    elif KIROKU_TOP:   # full-bleed 60s kiroku with persistent top title: sit cleanly below the title & gold rule
        top = 352
    box = (right - width - 44, top, right, top + 66)
    draw.rectangle(box, fill=(*KIROKU_NAVY, 228), outline=KIROKU_GOLD, width=2)
    draw.text(((box[0] + box[2]) / 2, top + 33), era, font=face, fill=KIROKU_GOLD, anchor="mm")


def kiroku_label(draw, words, size):
    """The scene's headline in a red label in the middle of the lower half."""
    rows = words.splitlines()
    face = mincho_font(size)
    gap = 14 if kiroku_staged() else 16
    pad_v = 17 if kiroku_staged() else 20
    step = size + gap
    width = max(face.getlength(row) for row in rows)
    height = step * len(rows) - gap + pad_v * 2
    centre_y = KIROKU_STAGE_LABEL_Y if kiroku_staged() else (KIROKU_WINDOW_LABEL_Y if kiroku_window() else KIROKU_LABEL_Y)
    top = centre_y - height // 2
    draw.rectangle((W / 2 - width / 2 - 34, top, W / 2 + width / 2 + 34, top + height), fill=KIROKU_RED)
    draw.rectangle((W / 2 - width / 2 - 34, top, W / 2 + width / 2 + 34, top + height), outline="#e8a59a", width=2)
    for index, row in enumerate(rows):
        draw.text((W / 2, top + pad_v + index * step), row, font=face, fill="#ffffff", anchor="mt")


@lru_cache(maxsize=64)
def kiroku_note(note):
    """What the picture shows, small at the left after a gold bar inside a dark-navy pill so bright waves/uniforms never wash it out."""
    face = face_of("Serif", 34, True)
    tw = round(face.getlength(note))
    layer = Image.new("RGBA", (tw + 84, 76), (0, 0, 0, 0))
    draw = ImageDraw.Draw(layer)
    draw.rounded_rectangle((12, 10, tw + 66, 66), radius=8, fill=(*KIROKU_NAVY, 206), outline=(220, 184, 108, 95), width=1)
    draw.rectangle((22, 18, 27, 58), fill=KIROKU_GOLD)
    draw.text((40, 38), note, font=face, fill=KIROKU_IVORY, anchor="lm")
    return layer


def kiroku_title(beat, release):
    """The title card of the first scene, there from the first frame: the question (the scene's headline, its
    keywords in red), the kicker small and spaced in gold, the masthead big, a gold rule, the era spaced in gold."""
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    draw = ImageDraw.Draw(layer)
    y = 700
    if beat.headline:
        words, size = fit(beat.headline, 980, 84, 2, smallest=56)
        face = font(size)
        for row in words.splitlines():
            draw_marked_row(draw, y, row, face, "#ffffff", "#ff4b3e", 2, KIROKU_NAVY)
            y += size + 22
        y += 12
    if release.kicker:
        spaced(draw, W / 2, y, release.kicker, face_of("Serif", 40, True), KIROKU_GOLD, 14)
        y += 62
    if release.masthead:
        words, size = fit(release.masthead, 1000, 180, 1, smallest=110)
        draw.text((W / 2, y), words.replace("\n", ""), font=font(size), fill="#fbf7ee", anchor="mt")
        y += size + 34
        draw.rectangle((W / 2 - 90, y, W / 2 + 90, y + 2), fill=KIROKU_GOLD)
        y += 20
    if beat.era:
        spaced(draw, W / 2, y, beat.era, face_of("Serif", 46, True), KIROKU_GOLD, 18)
    return shadowed(layer, spread=10, strength=0.75, drop=6)


def kiroku_card(beat):
    """The card of a scene with a value, over its darkened picture: the value big (gold when it is a figure, ivory
    when it is a name), and under a red rule the evidence spaced in gold (the date of an event, what a figure counts)."""
    layer = Image.new("RGBA", (W, H), (*KIROKU_NAVY, 150))
    text_layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    draw = ImageDraw.Draw(text_layer)
    words, size = fit(beat.value, 980, 150, 2, smallest=90)
    figure = bool(re.search(r"[0-9０-９]", beat.value))
    rows = words.splitlines()
    y = 760 - (len(rows) - 1) * (size + 20) // 2
    for row in rows:
        draw.text((W / 2, y), row, font=font(size), fill=KIROKU_GOLD if figure else "#fbf7ee", anchor="mt")
        y += size + 20
    if beat.evidence:
        y += 14
        draw.rectangle((W / 2 - 120, y, W / 2 + 120, y + 3), fill=KIROKU_RED)
        evidence, small = fit(beat.evidence, 960, 48, 2, smallest=36)
        for row in evidence.splitlines():
            spaced(draw, W / 2, y + 28, row, face_of("Serif", small, True), KIROKU_GOLD, 8)
            y += small + 18
    layer.alpha_composite(shadowed(text_layer, spread=10, strength=0.8, drop=6))
    return layer


@lru_cache(maxsize=8)
def kiroku_backdrop_shade(size):
    """A light navy veil over the summary's picture, deeper behind its headline and its rows."""
    width, height = size
    column = Image.new("L", (1, height), 0)
    pixels = column.load()
    top, foot = KIROKU_SUMMARY_Y - 170, KIROKU_POINT_Y + 3 * (KIROKU_POINT_H + KIROKU_POINT_GAP) + 40
    for y in range(height):
        inside = clamp((y - top) / 140, 0.0, 1.0) * clamp((foot - y) / 140, 0.0, 1.0)
        pixels[0, y] = round(40 + 70 * ease(inside))
    shade = Image.new("RGBA", size, (*KIROKU_NAVY, 255))
    shade.putalpha(column.resize(size, Image.Resampling.BILINEAR))
    return shade


def kiroku_backdrop(picture):
    """The summary's page: its picture out of focus behind the rows. (Until the trial of 11/12/2026 it was darkened
    to 0.55 under a navy veil of 120: nearly black on the Yamato video.)"""
    small = picture.convert("RGB").resize((picture.width // 5, picture.height // 5), Image.Resampling.BILINEAR)
    small = ImageEnhance.Brightness(small.filter(ImageFilter.GaussianBlur(5))).enhance(0.92)
    page = small.resize(picture.size, Image.Resampling.BICUBIC).convert("RGBA")
    page.alpha_composite(kiroku_backdrop_shade(picture.size))
    return page.convert("RGB")


def kiroku_summary_title(draw, words, size):
    """The summary's headline in gold over its cards (「戦艦大和が沈んだ3つの理由」), a short red rule under it."""
    rows = words.splitlines()
    step = size + 18
    y = KIROKU_SUMMARY_Y - step * len(rows)
    for index, row in enumerate(rows):
        draw.text((W / 2, y + index * step), row, font=font(size), fill="#f2d48a", anchor="mt",
                  stroke_width=3, stroke_fill=KIROKU_NAVY)
    draw.rectangle((W / 2 - 80, KIROKU_SUMMARY_Y + 4, W / 2 + 80, KIROKU_SUMMARY_Y + 7), fill=KIROKU_RED)


def cover(image, width, height, x=0.5, y=0.5):
    """The picture filling a box of width x height, placed by x and y (0 to 1) within the room left."""
    iw, ih = image.size
    scale = max(width / iw, height / ih)
    cw, ch = min(iw, width / scale), min(ih, height / scale)
    left, top = max(0.0, (iw - cw) * clamp(x, 0, 1)), max(0.0, (ih - ch) * clamp(y, 0, 1))
    return image.resize((width, height), Image.Resampling.LANCZOS, box=(left, top, left + cw, top + ch))


def kiroku_point_card(number, point, photo=None):
    """One card of the summary, a row across the frame: at its head the picture of its reason with its number on a
    gold tab (without a picture, the number in a gold ring), then its title big in white, a short red rule and its
    small text in pale gold. (Until the trial of 11/12/2026 the cards stood side by side, 311 px wide each: their
    small text came out at 24 px, hard to read on a phone.)"""
    title, _, note = (value.strip() for value in point.partition("｜"))
    width, height = KIROKU_POINT_W, KIROKU_POINT_H
    layer = Image.new("RGBA", (width + 60, height + 60), (0, 0, 0, 0))
    draw = ImageDraw.Draw(layer)
    box = (30, 30, 30 + width - 1, 30 + height - 1)
    draw.rectangle(box, fill=(14, 23, 40, 242))
    soft = layer.getchannel("A").filter(ImageFilter.GaussianBlur(12)).point(lambda level: round(level * 0.6))
    shadow = Image.new("RGBA", layer.size, (0, 0, 0, 0))
    shadow.putalpha(ImageChops.offset(soft, 0, 8))
    layer = Image.alpha_composite(shadow, layer)
    draw = ImageDraw.Draw(layer)
    if photo is not None:
        art = cover(photo.image.convert("RGB"), KIROKU_POINT_PICTURE, height, *photo.focus)
        layer.paste(ImageEnhance.Contrast(art).enhance(1.05), (30, 30))
        draw.rectangle((30, 30, 30 + 64, 30 + 64), fill=KIROKU_GOLD)
        draw.text((30 + 32, 30 + 31), str(number), font=face_of("Serif", 44, True), fill=KIROKU_NAVY, anchor="mm")
        left = 30 + KIROKU_POINT_PICTURE + 36
    else:
        cx, cy = 30 + 92, 30 + height / 2
        draw.ellipse((cx - 42, cy - 42, cx + 42, cy + 42), outline=KIROKU_GOLD, width=3)
        draw.text((cx, cy - 1), str(number), font=face_of("Serif", 48, True), fill=KIROKU_GOLD, anchor="mm")
        left = 30 + 184
    draw.rectangle(box, outline=(220, 184, 108, 190), width=2)
    room = 30 + width - 30 - left
    # the title on one row when it stands there at 48 px or more (the story's own break is for narrow cards), else
    # on two
    words, size = fit(title.replace("\n", ""), room, 72, 1, smallest=48)
    if "\n" in words:
        words, size = fit(title.replace("\n", ""), room, 56, 2, smallest=40)
    rows = words.splitlines()
    small_rows, small = [], 0
    if note:
        small_words, small = fit(note, room, 42, 2, smallest=28)
        small_rows = small_words.splitlines()
    block = len(rows) * (size + 10) - 10
    if small_rows:
        block += 18 + 3 + 18 + len(small_rows) * (small + 10) - 10
    y = 30 + (height - block) / 2 - 4
    for row in rows:
        draw.text((left, y), row, font=font(size), fill="#ffffff", anchor="lt")
        y += size + 10
    if small_rows:
        y += 8
        draw.rectangle((left + 2, y, left + 74, y + 3), fill=KIROKU_RED)
        y += 3 + 18
        face = face_of("Serif", small, True)
        for row in small_rows:
            draw.text((left, y), row, font=face, fill="#e6d3a0", anchor="lt")
            y += small + 10
    return layer


def kiroku_point_photos(points, photos):
    """The pictures at the head of the summary's rows: the last pictures of the scene, one a row, in their order
    (the scene's first picture then stands behind its opening line); none when the scene has fewer pictures than
    rows."""
    count = len(points or ())
    return list(photos[len(photos) - count:]) if count and len(photos) >= count else [None] * count


def kiroku_points(points, photos=()):
    """The cards of the summary, rows one under the other below its title: (card, where) for each."""
    photos = list(photos) + [None] * len(points)
    left = (W - KIROKU_POINT_W) // 2
    return [(kiroku_point_card(number, point, photos[number - 1]),
             (left - 30, KIROKU_POINT_Y - 30 + (number - 1) * (KIROKU_POINT_H + KIROKU_POINT_GAP)))
            for number, point in enumerate(points, 1)]


def kiroku_layout(beat, release, has_photo, first, photos=()):
    """The "kiroku" frame. The title card of the first scene, there from the first frame ("title" parts:
    Scene.render takes them off after about KIROKU_TITLE_SECONDS). Then the year tag (wiped in) and the red label
    (rising in); a scene with a value first shows its card (a part of its own, drawn by Scene.render for its first
    seconds), and its year and label come after it. `photos`: the scene's pictures (the heads of a summary's rows)."""
    image = kiroku_page().copy() if not has_photo else Image.new("RGB", (W, H), KIROKU_NAVY)
    parts = []
    if first and release.masthead:
        parts.append(("title", kiroku_title_shade(), (0, 0), 0))
        parts.append(("title", kiroku_title(beat, release), (0, 0), 0))
    if beat.value:
        parts.append(("card", kiroku_card(beat), (0, 0), 0))
    if beat.era and not first:
        parts.append(piece("tag", lambda d: kiroku_era(d, beat.era), 0))
    if beat.era and first and kiroku_window() and release.masthead:
        parts.append(piece("title", lambda d: kiroku_era_top(d, beat.era), 0))
    elif beat.era and first:
        parts.append(piece("fixed", lambda d: kiroku_era(d, beat.era), 0))
    if beat.points and not first:   # the summary: the headline in gold on top, the cards come in with their lines
        if beat.headline:
            words, size = fit(beat.headline, 960, 64, 2, smallest=46)
            parts.append(piece("row", lambda d: kiroku_summary_title(d, words, size), 1))
        heads = kiroku_point_photos(beat.points, list(photos))
        parts += [("point", card, at, order) for order, (card, at) in enumerate(kiroku_points(beat.points, heads))]
    elif beat.headline and not first:
        words, size = fit(beat.headline, 920 if kiroku_staged() else 880, 48 if kiroku_staged() else 60, 2,
                          smallest=38 if kiroku_staged() else 44)
        parts.append(piece("row", lambda d: kiroku_label(d, words, size), 1))
    return image, Image.new("RGBA", (W, H), (0, 0, 0, 0)), [part for part in parts if part]


@lru_cache(maxsize=64)
def _cached_kiroku_caption_layer(staged: bool, keywords_key: tuple, display_key: str,
                                 fx_face: bool, caption: str) -> tuple[Image.Image, int]:
    rows = caption.splitlines()
    cap_sz = 58 if staged else KIROKU_CAPTION
    face = font(cap_sz)
    step = cap_sz + (20 if staged else 22)
    width = max(face.getlength(row) for row in rows)
    height = step * len(rows) - (20 if staged else 22) + (38 if staged else 44)
    layer = Image.new("RGBA", (W, height), (0, 0, 0, 0))
    draw = ImageDraw.Draw(layer)
    if not staged:
        draw.rectangle((W / 2 - width / 2 - 36, 0, W / 2 + width / 2 + 36, height - 1), fill=(*KIROKU_NAVY, 205))
    stroke_w = 5 if staged else 0
    for index, row in enumerate(rows):
        draw_marked_row(draw, (19 if staged else 22) + index * step, row, face, "#ffffff", "#f0c766",
                        stroke_w, KIROKU_NAVY if staged else "#ffffff")
    if staged:
        layer = shadowed(layer, spread=7, strength=0.80, drop=4)
    return layer, height


def draw_kiroku_caption(image, caption, age=1.0):
    """"kiroku": the caption whole at once in a dark navy box, bold mincho, the story's keywords in gold."""
    staged = kiroku_staged()
    layer, height = _cached_kiroku_caption_layer(
        staged, tuple(KEYWORDS), str(DISPLAY_FONT or ""), bool(FX.get("face")), caption
    )
    amount = ease(age / 0.15) if age < 0.15 else 1.0
    shown = faded(layer, amount) if amount < 1 else layer
    cap_cy = KIROKU_STAGE_CAPTION_Y if staged else (KIROKU_WINDOW_CAPTION_Y if kiroku_window() else KIROKU_CAPTION_Y)
    image.paste(shown, (0, cap_cy - height // 2), shown)


def draw_kiroku_quote(image, line, age):
    """"kiroku": a line marked "quote" (a real line of a person) big in ivory in the middle of the frame, between
    two short gold rules, over a soft dark band; its keywords in red."""
    size = next((size for size in (84, 76, 70) if font(size).getlength(line) <= 960), None)   # one row if it can
    words, size = (line, size) if size else fit(line, 940, 80, QUOTE_ROWS, smallest=56)
    rows = words.splitlines()
    step = size + 24
    amount = ease(age / QUOTE_IN) if age < QUOTE_IN else 1.0
    if amount <= 0:
        return
    block = step * len(rows) - 24
    top = 1010 - block // 2
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    band = Image.new("RGBA", (W, block + 220), (*KIROKU_NAVY, 170))
    layer.paste(band, (0, top - 110))
    draw = ImageDraw.Draw(layer)
    draw.rectangle((W / 2 - 70, top - 50, W / 2 + 70, top - 47), fill=KIROKU_GOLD)
    draw.rectangle((W / 2 - 70, top + block + 47, W / 2 + 70, top + block + 50), fill=KIROKU_GOLD)
    text_layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    text_draw = ImageDraw.Draw(text_layer)
    for index, row in enumerate(rows):
        draw_marked_row(text_draw, top + index * step, row, font(size), KIROKU_IVORY, "#ff4b3e", 2, KIROKU_NAVY)
    layer.alpha_composite(shadowed(text_layer))
    layer = faded(layer, amount) if amount < 1 else layer
    image.paste(layer, (0, 0), layer)


# --- "fushi": channel 14's harsh truths about money and life, told over drawn pictures in the look of a 1970s Showa
# satirical caricature (STYLES["fushi"]; owner, 9/12/2026, of a trial of its first 12 seconds: "Ok chốt").

@lru_cache(maxsize=1)
def fushi_font_path():
    """The typeface of "fushi": Noto Serif JP at its heaviest weight (the variable font of Google Fonts, SIL Open Font
    License; fetched into fonts/ by the workflow and tools/setup_session.sh). Empty when it is not there."""
    path = os.environ.get("NEWS_FUSHI_FONT") or FUSHI_FONT
    if Path(path).exists():
        return path
    print(f"warning: fushi font {path!r} not found, the usual typeface is used")
    return ""


@lru_cache(maxsize=64)
def fushi_face(path, size):
    face = ImageFont.truetype(path, size)
    try:   # the variable font: its heaviest weight (Black, 900)
        face.set_variation_by_axes([900])
    except (OSError, ValueError, AttributeError):
        pass
    return face


def fushi_grade(picture):
    """The drawn picture as it is, a touch more contrast."""
    return ImageEnhance.Contrast(picture.convert("RGB")).enhance(1.03)


def fushi_cover(release):
    """The cover of the first scene, there from the first frame: on the white page the title (the story's masthead,
    1–2 rows) in black in a grey box, under it the kicker (「残酷な理由3選」) big in black; the picture comes under them
    in its band (Scene.render)."""
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    draw = ImageDraw.Draw(layer)
    bottom = FUSHI_COVER_TOP - 70   # the kicker's foot
    kicker_size = 0
    if release.kicker:
        kicker, kicker_size = fit(release.kicker, 960, 76, 1, smallest=52)
        kicker = kicker.replace("\n", "")
    if release.masthead:
        words, size = fit(release.masthead, 900, 64, 2, smallest=46)
        rows = words.splitlines()
        face = font(size)
        step = round(size * 1.38)
        width = max(face.getlength(row) for row in rows)
        height = step * len(rows) - (step - size) + 2 * 30
        top = bottom - (kicker_size + 48 if kicker_size else 0) - height
        draw.rectangle((W / 2 - width / 2 - 46, top, W / 2 + width / 2 + 46, top + height), fill=FUSHI_BOX)
        for index, row in enumerate(rows):
            draw.text((W / 2, top + 30 + index * step), row, font=face, fill="#111111", anchor="mt")
    if kicker_size:
        draw.text((W / 2, bottom), kicker, font=font(kicker_size), fill="#111111", anchor="mb")
    return layer


def fushi_card(beat):
    """The card of a scene with a value (the word the scene turns on: 「残酷な理由」, 「断る勇気」): over the darkened
    picture, the value big in white between 「」, a soft dark glow round it; the evidence (「1つ目」) small in orange
    above it. Returns the dark veil and the words apart: the words pop in."""
    veil = Image.new("RGBA", (W, H), (0, 0, 0, 150))
    words = beat.value if beat.value.startswith("「") else f"「{beat.value}」"
    # one row while it stands at 100 px or more (「搾取される側」 at 134 px left 「側」」 alone on a second row);
    # two rows of phrases only for a longer value (「嫌われることを / 恐れている」)
    one = next((size for size in range(134, 99, -2) if font(size).getlength(words) <= 1000), None)
    rows, size = (words, one) if one else fit(words, 1000, 134, 2, smallest=80)
    layer = Image.new("RGBA", (W, 700), (0, 0, 0, 0))
    draw = ImageDraw.Draw(layer)
    y = 60
    if beat.evidence:
        small, small_size = fit(beat.evidence, 900, 60, 1, smallest=40)
        draw_marked_row(draw, y, small.replace("\n", ""), font(small_size), FUSHI_ORANGE, FUSHI_ORANGE, 0, "#000000")
        y += small_size + 34
    for row in rows.splitlines():   # the value white as on the trial the owner approved, the glow round it
        draw_marked_row(draw, y, row, font(size), "#ffffff", "#ffffff", 0, "#ffffff")
        y += size + 24
    layer = fushi_glow(layer)
    words = layer.crop(layer.getbbox() or (0, 0, 1, 1))
    return veil, words, (W // 2 - words.width // 2, FUSHI_CARD_Y - words.height // 2)


def fushi_glow(layer):
    """White words with a soft dark glow round them (no hard outline), as the captions of the sample have."""
    alpha = layer.getchannel("A")
    wide = alpha.filter(ImageFilter.MaxFilter(9)).filter(ImageFilter.GaussianBlur(16))
    near = alpha.filter(ImageFilter.GaussianBlur(4))
    glow = ImageChops.lighter(wide.point(lambda level: round(level * 0.8)), near.point(lambda level: min(255, level * 2)))
    shadow = Image.new("RGBA", layer.size, (0, 0, 0, 0))
    shadow.putalpha(glow.point(lambda level: round(level * 0.92)))
    return Image.alpha_composite(shadow, layer)


@lru_cache(maxsize=2)
def fushi_leak_blob(colour):
    """A soft round light (red or blue) for the light leak of the card."""
    small = Image.new("RGB", (110, 140), (0, 0, 0))
    pixels = small.load()
    for y in range(140):
        for x in range(110):
            level = clamp(1 - math.hypot((x - 55) / 55, (y - 70) / 70), 0.0, 1.0) ** 1.6
            pixels[x, y] = tuple(round(c * level) for c in colour)
    return small.resize((1100, 1400), Image.Resampling.BICUBIC).filter(ImageFilter.GaussianBlur(30))


def fushi_leak(frame, age):
    """The light leak over the card: a red light at the left and a blue one at the right, drifting slowly."""
    light = Image.new("RGB", (W, H), (0, 0, 0))
    dx, dy = round(220 * math.sin(age * 1.6)), round(120 * math.cos(age * 1.1))
    light.paste(fushi_leak_blob((255, 60, 40)), (-370 + dx, dy))
    blue = Image.new("RGB", (W, H), (0, 0, 0))
    blue.paste(fushi_leak_blob((60, 110, 255)), (350 - dx, 450 - dy))
    light = ImageChops.add(light, blue)
    return ImageChops.screen(frame, Image.eval(light, lambda level: round(level * 0.62)))


def fushi_layout(beat, release, has_photo, first):
    """The "fushi" frame. The first scene is the cover (a part there from the first frame); nothing else lies on the
    picture but the captions and, in a scene with a value, its card (Scene.fushi_card)."""
    parts = []
    if first:
        image = Image.new("RGB", (W, H), FUSHI_PAGE)
        parts.append(("fixed", fushi_cover(release), (0, 0), 0))
    else:
        image = Image.new("RGB", (W, H), "#0b0907")
    return image, Image.new("RGBA", (W, H), (0, 0, 0, 0)), parts


def draw_fushi_card(frame, card, age):
    """The card of a scene with a value at `age`: the picture goes dark, the words shrink into place from a little
    larger, a white flash and the light leak over them; it stays to the end of the scene."""
    veil, words, (x, y) = card
    shown = ease(age / 0.18)
    frame = frame.convert("RGBA")
    frame.alpha_composite(faded(veil, shown) if shown < 1 else veil)
    frame = frame.convert("RGB")
    if shown < 1:
        lit = fushi_leak(frame, age)
        frame = Image.blend(frame, lit, shown)
    else:
        frame = fushi_leak(frame, age)
    scale = 1.28 - 0.28 * shown
    if scale > 1.001:
        size = (max(1, round(words.width * scale)), max(1, round(words.height * scale)))
        big = words.resize(size, Image.Resampling.BICUBIC)
        x, y = x + (words.width - size[0]) // 2, y + (words.height - size[1]) // 2
        words = big
    words = faded(words, shown) if shown < 1 else words
    frame.paste(words, (x, y), words)
    flash = 0.55 * (1 - age / 0.14)
    if flash > 0:
        frame = Image.blend(frame, Image.new("RGB", (W, H), "#ffffff"), flash)
    return frame


@lru_cache(maxsize=32)
def fushi_caption_art(caption):
    rows = caption.splitlines()
    face = font(FUSHI_CAPTION)
    step = round(FUSHI_CAPTION * 1.34)
    height = step * len(rows) - (step - FUSHI_CAPTION) + 120
    layer = Image.new("RGBA", (W, height), (0, 0, 0, 0))
    draw = ImageDraw.Draw(layer)
    for index, row in enumerate(rows):
        draw_marked_row(draw, 60 + index * step, row, face, "#ffffff", FUSHI_ORANGE, 0, "#ffffff")
    return fushi_glow(layer)


def draw_fushi_caption(image, caption, age=1.0):
    """"fushi": the caption whole at once, white heavy mincho with a soft dark glow, the story's keywords in orange,
    a little under the middle of the frame."""
    layer = fushi_caption_art(caption)
    amount = ease(age / 0.12) if age < 0.12 else 1.0
    layer = faded(layer, amount) if amount < 1 else layer
    image.paste(layer, (0, FUSHI_CAPTION_Y - layer.height // 2), layer)


@lru_cache(maxsize=1)
def showa_card_shade():
    """The dark veil over the picture of a "showa" chapter card: the picture is still seen, the words stand clear."""
    shade = Image.new("RGBA", (W, H), (0, 0, 0, 150))
    return shade


def showa_card(beat, image):
    """"showa": a chapter card on the scene's own picture, darkened: 「1つ目」 in white over a short red rule, the
    item's name under it in big yellow gothic with a heavy black outline. Both stand from the first frame of the card,
    with the hit of the sound: a card read as 「1つ目。」 lasts about a second, too short for words that rise in."""
    number = beat.value.strip()
    chapter = f"{number}つ目" if number.isdigit() else number
    parts = [("fixed", showa_card_shade(), (0, 0), 0)]

    def head(d):
        d.text((W // 2, 640), chapter, font=face_of("Sans", 150, True), fill="#ffffff", anchor="mt",
               stroke_width=10, stroke_fill="#000000")
        d.rectangle((W // 2 - 90, 830, W // 2 + 90, 842), fill=SHOWA_RED)

    def name(d):
        words, size = fit(beat.headline, 980, 140, 2, smallest=84)
        for row_index, row in enumerate(words.splitlines()):
            d.text((W // 2, 890 + row_index * (size + 24)), row, font=face_of("Sans", size, True),
                   fill=SHOWA_YELLOW, anchor="mt", stroke_width=12, stroke_fill="#000000")
    parts.append(piece("fixed", head))
    if beat.headline:
        parts.append(piece("fixed", name))
    return image, Image.new("RGBA", (W, H), (0, 0, 0, 0)), [part for part in parts if part]


CIRCLE_NUMS = {"1": "①", "2": "②", "3": "③", "4": "④", "5": "⑤", "１": "①", "２": "②", "３": "③"}


@lru_cache(maxsize=1)
def shinen_card_shade():
    """Soft lower-middle band so the main object in the upper/middle AI picture stays vivid while ① + Name pop."""
    small = Image.new("L", (108, 192), 0)
    pixels = small.load()
    for y in range(192):
        band = math.exp(-((y - 116) / 28) ** 2)
        for x in range(108):
            pixels[x, y] = round(115 * band)
    shade = Image.new("RGBA", (W, H), (0, 0, 0, 255))
    shade.putalpha(small.resize((W, H), Image.Resampling.BICUBIC).filter(ImageFilter.GaussianBlur(18)))
    return shade


def shinen_card(beat, image):
    """"shinen": ① / ② / ③ and the item's name in crisp bold white gothic with heavy black outline, placed directly
    on the bright opening picture of the item (lower-middle, y ≈ 55-63%) with a deep hit sound."""
    raw = beat.value.strip()
    chapter = CIRCLE_NUMS.get(raw, raw)
    parts = [("fixed", shinen_card_shade(), (0, 0), 0)]

    def head(d):
        d.text((W // 2, 1020), chapter, font=face_of("Sans", 104, True), fill="#ffffff", anchor="mt",
               stroke_width=10, stroke_fill="#000000")

    def name(d):
        words, size = fit(beat.headline, 960, 96, 2, smallest=64)
        for row_index, row in enumerate(words.splitlines()):
            d.text((W // 2, 1148 + row_index * (size + 20)), row, font=face_of("Sans", size, True),
                   fill="#ffffff", anchor="mt", stroke_width=11, stroke_fill="#000000")
    parts.append(piece("fixed", head))
    if beat.headline:
        parts.append(piece("fixed", name))
    return image, Image.new("RGBA", (W, H), (0, 0, 0, 0)), [part for part in parts if part]


def goods_font(size):
    return face_of("Sans", size, True)


def goods_layout(beat, release, has_photo, demo):
    """The "goods" page: the plain light page with the credits at the foot; the scene's text is the rank on a red
    ribbon (the scene's label, e.g. 第4位) and the product's name on a black bar (its headline). With "fx": text the
    ribbon is wiped in and the bar rises; without, both stand from the start."""
    image = Image.new("RGB", (W, H), style.background)
    draw = ImageDraw.Draw(image)
    credit = VOICE_CREDIT + (f"  ・  音楽 {release.music.title.rsplit('.', 1)[0]}" if release.music else "")
    credit, size = fit(credit, 620, 22, 1, bold=False, smallest=14)
    text(draw, W - 60, 1878, credit, size, style.muted, bold=False, anchor="rt")
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    animated, parts = bool(FX.get("text")), []

    def ribbon(d):
        if not beat.label:
            return
        face = goods_font(80)
        width = round(face.getlength(beat.label)) + 120
        d.polygon([(0, 120), (width - 40, 120), (width, 190), (width - 40, 260), (0, 260)], fill=style.accent)
        d.text((40, 190), beat.label, font=face, fill=style.tag_text, anchor="lm")

    def bar(d):
        value, size = fit(beat.headline.replace("\n", " "), 900, 58, 2, smallest=38)
        rows = value.count("\n") + 1
        height = 140 if rows == 1 else 80 + rows * (size + 18)
        d.rounded_rectangle((60, GOODS_BAR_Y, 1020, GOODS_BAR_Y + height), 30, fill=style.text)
        d.multiline_text((540, GOODS_BAR_Y + height / 2), value, font=goods_font(size), fill="#ffffff",
                         anchor="mm", align="center", spacing=18)

    if animated:
        parts += [piece("tag", ribbon), piece("row", bar)]
    else:
        draw = ImageDraw.Draw(layer)
        ribbon(draw)
        bar(draw)
    return image, layer, [part for part in parts if part]


@lru_cache(maxsize=4)
def goods_mask(width, height, radius):
    mask = Image.new("L", (width, height), 0)
    ImageDraw.Draw(mask).rounded_rectangle((0, 0, width - 1, height - 1), radius, fill=255)
    return mask


@lru_cache(maxsize=4)
def goods_shadow(width, height, radius, alpha=60):
    pad = 40
    shadow = Image.new("RGBA", (width + 2 * pad, height + 2 * pad), (0, 0, 0, 0))
    ImageDraw.Draw(shadow).rounded_rectangle((pad, pad + 12, pad + width, pad + height + 12), radius,
                                             fill=(0, 0, 0, alpha))
    return shadow.filter(ImageFilter.GaussianBlur(26))


def overshoot(value):
    """0 to 1 with a small overshoot at the end, for what pops in."""
    value = clamp(value, 0.0, 1.0)
    return 1 + 2.6 * (value - 1) ** 3 + 1.6 * (value - 1) ** 2


def square_view(image, size, zoom, x, y):
    """A square window of the picture at `zoom` (1 fills the square), placed by x and y (0 to 1)."""
    iw, ih = image.size
    side = min(iw, ih) / zoom
    left, top = (iw - side) * clamp(x, 0, 1), (ih - side) * clamp(y, 0, 1)
    return image.resize((size, size), Image.Resampling.BICUBIC, box=(left, top, left + side, top + side))


BAND_GOLD, BAND_IVORY = "#d9b96a", "#e9dcbd"


def band_layout(beat, release, has_photo, demo):
    """The "band" frame (owner, 24/11/2026): the kicker between two gold rules and the big title (masthead) at the
    top, a small ornament under it, the era of the scene in gold on the right above the picture, the picture in a
    band across the middle (drawn by Scene.render over its own blurred copy), the headline under the band. The
    masthead and the ornament are "fixed"; the era and the headline come in with "fx": text."""
    animated, parts = bool(FX.get("text")) and has_photo, []
    image = Image.new("RGB", (W, H), style.background)
    kicker = release.kicker or "日本の物語"
    title = release.masthead or ""

    def masthead(d):
        size = 38
        width = font(size).getlength(kicker)
        y = 132 if title else 210
        d.text((W // 2, y), kicker, font=font(size), fill=BAND_IVORY, anchor="mm")
        for x0, x1 in ((70, W // 2 - width / 2 - 26), (W // 2 + width / 2 + 26, W - 70)):
            d.line((x0, y, x1, y), fill=BAND_GOLD, width=2)
        if title:
            words, title_size = fit(title, 940, 112, 1, smallest=72)
            d.text((W // 2 + 3, 262 + 5), words, font=font(title_size), fill=(0, 0, 0, 150), anchor="mm")
            d.text((W // 2, 262), words, font=font(title_size), fill="#ffffff", anchor="mm")
        y = 352 if title else 262
        d.line((W // 2 - 150, y, W // 2 - 22, y), fill=BAND_GOLD, width=2)
        d.line((W // 2 + 22, y, W // 2 + 150, y), fill=BAND_GOLD, width=2)
        d.polygon(((W // 2, y - 10), (W // 2 + 10, y), (W // 2, y + 10), (W // 2 - 10, y)), fill="#c23a26")

    if style.square:   # the long title (a real line of the story) on top, nothing else but the picture and captions
        parts.append(piece("fixed", lambda d: square_title(d, title)))
        layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        if not has_photo:   # a text card in the place of the picture
            draw = ImageDraw.Draw(layer)
            draw.rectangle((SQUARE_X, SQUARE_TOP, SQUARE_X + SQUARE_SIDE, SQUARE_TOP + SQUARE_SIDE), fill=style.card)
            headline, size = fit(beat.headline, SQUARE_SIDE - 120, 68, 3, smallest=40)
            text(draw, SQUARE_X + 60, SQUARE_TOP + 90, headline, size, style.card_ink)
        return image, layer, [part for part in parts if part]
    parts.append(piece("fixed", masthead))
    if demo:
        parts.append(piece("fixed", lambda d: text(d, W // 2, 40, "動作確認", 26, GOLD, anchor="mt")))

    def era(d):   # the era of the scene, in gold on the right above the picture, underlined
        value, size = fit(beat.era, 600, 46, 1, smallest=32)
        d.text((W - 62, BAND_TOP - 30), value, font=font(size), fill=BAND_GOLD, anchor="rs")
        width = font(size).getlength(value)
        d.line((W - 62 - width - 6, BAND_TOP - 16, W - 56, BAND_TOP - 16), fill=BAND_GOLD, width=2)

    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    draw = ImageDraw.Draw(layer)
    if beat.era:
        if animated:
            parts.append(piece("tag", era))
        else:
            era(draw)
    if not has_photo:   # a text card in the place of the picture
        draw.rectangle((0, BAND_TOP, W, BAND_TOP + BAND_HEIGHT), fill=style.card)
        headline, size = fit(beat.headline, 900, 68, 3, smallest=40)
        y = text(draw, 90, BAND_TOP + 90, headline, size, style.card_ink)
        if beat.value:
            value, value_size = fit(beat.value, 900, 120, 1, smallest=56)
            y = text(draw, 90, y + 60, value, value_size, style.value)
        if beat.evidence:
            evidence, evidence_size = fit(beat.evidence, 900, 40, 5, bold=False, smallest=26)
            text(draw, 90, y + 50, evidence, evidence_size, style.card_ink, bold=False)
        return image, layer, [part for part in parts if part]
    blocks = []
    headline, size = fit(beat.headline, 960, 56 if HOST else 70, 1 if HOST else 2, smallest=40)
    blocks.append((headline, size, style.text, True, 16))
    if beat.value:
        value, value_size = fit(beat.value, 960, 84, 1, smallest=52)
        blocks.append((value, value_size, style.value, True, 16))
    if beat.evidence:
        evidence, evidence_size = fit(beat.evidence, 960, 34, 2, bold=False, smallest=26)
        blocks.append((evidence, evidence_size, style.muted, False, 10))
    y = BAND_TOP + BAND_HEIGHT + (30 if HOST else 44)
    order = 0
    for value, size, colour, bold, spacing in blocks:
        for row, line in enumerate(value.splitlines()):
            at = y + row * (size + spacing)
            paint = (lambda d, line=line, at=at, size=size, colour=colour, bold=bold:
                     d.text((W // 2, at), line, font=font(size, bold), fill=colour, anchor="mt"))
            if animated:
                parts.append(piece("row", paint, order))
                order += 1
            else:
                part = piece("row", paint)
                if part:
                    layer.paste(part[1], part[2], part[1])
        y += block_height(value, size, spacing) + 18
    return image, layer, [part for part in parts if part]


def square_title(d, title):
    """The title of the "square" frame: up to 3 rows, white with a dark outline and a soft shadow, in the middle of
    the band above the square, a short gold rule under it. On "mochi": bold black Sans directly on the white page."""
    if not title:
        return
    if style.mochi:
        explicit = [r.strip() for r in title.splitlines() if r.strip()]
        if len(explicit) >= 2:
            face100 = face_of("Sans", 100, True)
            size = min(74, int(940 * 100 / max(face100.getlength(r) for r in explicit)))
            rows = explicit
        else:
            rows, size = showa_rows(title.replace("\n", ""), width=940, largest=74)
        spacing = 18
        block = len(rows) * size + (len(rows) - 1) * spacing
        y = 175 + (270 - block) // 2
        for index, row in enumerate(rows):
            d.text((W // 2, y + index * (size + spacing)), row, font=face_of("Sans", size, True),
                   fill="#111111", anchor="mt", stroke_width=2, stroke_fill="#111111")
        return
    top, foot = SQUARE_TITLE
    words, size = fit(title.replace("\n", ""), 960, 76, 3, smallest=50)
    rows = words.splitlines()
    spacing = 16
    block = len(rows) * size + (len(rows) - 1) * spacing
    y = top + (foot - 24 - top - block) // 2
    for index, row in enumerate(rows):
        at = y + index * (size + spacing)
        d.text((W // 2 + 3, at + 5), row, font=font(size), fill=(0, 0, 0, 140), anchor="mt")
        d.text((W // 2, at), row, font=font(size), fill="#ffffff", anchor="mt", stroke_width=3,
               stroke_fill=(20, 14, 8))
    rule = y + block + 22
    d.line((W // 2 - 120, rule, W // 2 + 120, rule), fill=BAND_GOLD, width=3)


@lru_cache(maxsize=1)
def band_shade():
    """Over the blurred backdrop of the "band" frame: darker at the top (the title) and at the foot (the captions)."""
    shade = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    draw = ImageDraw.Draw(shade)
    bottom = BAND_TOP + (SQUARE_SIDE if style.square and not HOST else BAND_HEIGHT)
    for y in range(H):
        top = max(0.0, 1 - y / BAND_TOP) ** 1.2 * 110
        foot = max(0.0, (y - bottom) / (H - bottom)) ** 1.1 * 120
        draw.line((0, y, W, y), fill=(6, 4, 2, round(min(200, 40 + top + foot))))
    return shade


@lru_cache(maxsize=1)
def square_shadow():
    """A soft shadow under the square of the "square" frame, so that it stands off its background."""
    size = (SQUARE_SIDE + 80, SQUARE_SIDE + 100)
    shadow = Image.new("RGBA", size, (0, 0, 0, 0))
    ImageDraw.Draw(shadow).rectangle((40, 50, 40 + SQUARE_SIDE, 50 + SQUARE_SIDE), fill=(0, 0, 0, 170))
    return shadow.filter(ImageFilter.GaussianBlur(18))


def band_backdrop(picture):
    """The picture of the band, blurred and dark, filling the whole frame behind it."""
    pw, ph = picture.size
    cw = ph * W / H
    small = picture.resize((27, 48), Image.Resampling.BILINEAR, box=((pw - cw) / 2, 0, (pw + cw) / 2, ph))
    soft = small.filter(ImageFilter.GaussianBlur(2.2)).resize((W, H), Image.Resampling.BICUBIC)
    frame = soft.point(lambda level: round(level * 0.42))
    frame.paste(band_shade(), (0, 0), band_shade())
    return frame


def jidai_layout(beat, release, has_photo, demo):
    """The "jidai" frame (owner, 30/11/2026): the title bar at the top ("fixed"), the era in a red tag at the top
    left of the picture, the headline at the darkened foot of the picture in big type, white then yellow, with a dark
    outline (with "fx": text the tag is wiped in and the rows rise into place)."""
    animated, parts = bool(FX.get("text")) and has_photo, []
    image = Image.new("RGB", (W, H), style.background)
    title = release.masthead or release.kicker or ""

    def head(d):
        d.rectangle((0, 0, W, JIDAI_TOP), fill=style.background)
        if style.series:   # "jiken": the series on a red band, the case under it in big yellow type
            if release.kicker:
                words, size = fit(release.kicker.replace("\n", ""), 900, 76, 1, smallest=48)
                width = int(font(size).getlength(words)) + 80
                d.rectangle(((W - width) // 2, 150, (W + width) // 2, 150 + size + 34), fill=style.accent)
                d.text((W // 2, 150 + (size + 34) // 2), words, font=font(size), fill="#ffffff", anchor="mm")
            if release.masthead:
                words, size = fit(release.masthead.replace("\n", ""), 1000, 92, 1, smallest=56)
                outlined(d, W // 2, JIDAI_TOP - 64, words, size, style.value, anchor="mm", stroke=5)
        elif title:
            words, size = fit(title, 980, 104, 1, smallest=64)
            outlined(d, W // 2, JIDAI_TOP - 92, words, size, "#ffffff", anchor="mm", stroke=4)
        d.rectangle((0, JIDAI_TOP - 8, W, JIDAI_TOP - 1), fill=style.accent)

    parts.append(piece("fixed", head))
    if demo:
        parts.append(piece("fixed", lambda d: text(d, W // 2, 30, "動作確認", 26, GOLD, anchor="mt")))

    def era(d):
        value, size = fit(beat.era, 600, 44, 1, smallest=30)
        width = int(font(size).getlength(value)) + 48
        d.rounded_rectangle((36, JIDAI_TOP + 30, 36 + width, JIDAI_TOP + 30 + size + 30), radius=10, fill=style.tag)
        d.text((36 + 24, JIDAI_TOP + 30 + 15), value, font=font(size), fill=style.tag_text, anchor="lt")

    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    draw = ImageDraw.Draw(layer)
    if beat.era:
        if animated:
            parts.append(piece("tag", era))
        else:
            era(draw)
    if not has_photo:   # a text card in the place of the picture
        draw.rectangle((0, JIDAI_TOP, W, JIDAI_TOP + JIDAI_HEIGHT), fill=style.card)
        headline, size = fit(beat.headline, 900, 84, 3, smallest=48)
        y = text(draw, 90, JIDAI_TOP + 120, headline, size, style.card_ink)
        if beat.value:
            value, value_size = fit(beat.value, 900, 140, 1, smallest=64)
            y = text(draw, 90, y + 60, value, value_size, style.value)
        if beat.evidence:
            evidence, evidence_size = fit(beat.evidence, 900, 44, 5, bold=False, smallest=28)
            text(draw, 90, y + 50, evidence, evidence_size, style.card_muted, bold=False)
        return image, layer, [part for part in parts if part]
    rows = []   # (text, size, colour), from the top; the block stands with its foot at JIDAI_HEAD_FOOT
    if beat.value:
        value, value_size = fit(beat.value, 980, 132, 1, smallest=72)
        rows.append((value, value_size, style.value))
    headline, size = fit(beat.headline, 980, 92, 2, smallest=56)
    for number, line in enumerate(headline.splitlines()):
        rows.append((line, size, "#ffffff" if number == 0 else style.value))
    gap = 14
    y = JIDAI_HEAD_FOOT - sum(size for _, size, _ in rows) - gap * (len(rows) - 1)
    for order, (line, size, colour) in enumerate(rows):
        paint = (lambda d, line=line, at=y, size=size, colour=colour:
                 outlined(d, W // 2, at, line, size, colour, stroke=8))
        if animated:
            parts.append(piece("row", paint, order))
        else:
            part = piece("row", paint)
            if part:
                layer.paste(part[1], part[2], part[1])
        y += size + gap
    return image, layer, [part for part in parts if part]


@lru_cache(maxsize=1)
def jidai_shade():
    """Over the foot of the picture of the "jidai" frame: clear at its top, darker down to the picture's foot, where
    the headline stands (the picture stays bright above it)."""
    shade = Image.new("RGBA", (W, JIDAI_SHADE), (0, 0, 0, 0))
    draw = ImageDraw.Draw(shade)
    for y in range(JIDAI_SHADE):
        draw.line((0, y, W, y), fill=(0, 0, 0, round(215 * (y / JIDAI_SHADE) ** 1.6)))
    return shade


ALBUM_INK = "#2f2116"


@lru_cache(maxsize=1)
def album_page():
    """The cream page of the "album" frame with the print (a white mat with its soft shadow) and a strip of tape."""
    page = paper_grain(STYLES["album"].background).copy()
    mat = (ALBUM_X - 26, ALBUM_TOP - 26, ALBUM_X + ALBUM_W + 26, ALBUM_TOP + ALBUM_SHOWN + 96)
    shadow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(shadow).rectangle((mat[0] + 8, mat[1] + 14, mat[2] + 8, mat[3] + 16), fill=(60, 40, 20, 120))
    shadow = shadow.filter(ImageFilter.GaussianBlur(16))
    page.paste(shadow, (0, 0), shadow)
    ImageDraw.Draw(page).rectangle(mat, fill="#fffdf8")
    tape = Image.new("RGBA", (250, 62), (226, 190, 160, 165))
    ImageDraw.Draw(tape).line((0, 4, 250, 4), fill=(255, 255, 255, 60), width=3)
    tape = tape.rotate(-4, expand=True, resample=Image.Resampling.BICUBIC)
    page.paste(tape, (W // 2 - tape.width // 2, mat[1] - 30), tape)
    return page


def album_layout(beat, release, has_photo, demo):
    """The "album" frame: the kicker between two thin rules at the top, the picture as a print on the cream page
    (drawn by Scene.render), the era written on the mat under it, the headline in dark ink under the print."""
    animated, parts = bool(FX.get("text")) and has_photo, []
    image = album_page().copy()
    kicker = release.kicker or "日本の物語"

    def head(d):
        size = 34
        width = font(size).getlength(kicker)
        d.text((W // 2, 92), kicker, font=font(size), fill=ALBUM_INK, anchor="mm")
        for x0, x1 in ((90, W // 2 - width / 2 - 24), (W // 2 + width / 2 + 24, W - 90)):
            d.line((x0, 92, x1, 92), fill=style.rule, width=2)

    parts.append(piece("fixed", head))
    if demo:
        parts.append(piece("fixed", lambda d: text(d, W // 2, 30, "動作確認", 24, style.accent, anchor="mt")))
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    draw = ImageDraw.Draw(layer)
    if not has_photo:   # a text card in the place of the picture
        draw.rectangle((ALBUM_X, ALBUM_TOP, ALBUM_X + ALBUM_W, ALBUM_TOP + ALBUM_SHOWN), fill=style.card)
        headline, size = fit(beat.headline, 820, 66, 3, smallest=40)
        y = text(draw, ALBUM_X + 50, ALBUM_TOP + 90, headline, size, style.card_ink)
        if beat.value:
            value, value_size = fit(beat.value, 820, 120, 1, smallest=56)
            y = text(draw, ALBUM_X + 50, y + 60, value, value_size, style.value)
        if beat.evidence:
            evidence, evidence_size = fit(beat.evidence, 820, 40, 5, bold=False, smallest=26)
            text(draw, ALBUM_X + 50, y + 50, evidence, evidence_size, style.card_ink, bold=False)
        return image, layer, [part for part in parts if part]

    def era(d):   # written on the mat under the picture, like a note on a print
        value, size = fit(beat.era, 760, 46, 1, smallest=30)
        d.text((W // 2, ALBUM_TOP + ALBUM_SHOWN + 48), value, font=font(size), fill="#6b5236", anchor="mm")

    if beat.era:
        if animated:
            parts.append(piece("tag", era))
        else:
            era(draw)
    blocks = []
    headline, size = fit(beat.headline, 940, 62, 2, smallest=44)
    blocks.append((headline, size, ALBUM_INK, True, 16))
    if beat.value:   # small enough to stay clear of the captions under it
        value, value_size = fit(beat.value, 940, 62, 1, smallest=44)
        blocks.append((value, value_size, style.value, True, 16))
    y = ALBUM_TOP + ALBUM_SHOWN + 128
    order = 0
    for value, size, colour, bold, spacing in blocks:
        for row, line in enumerate(value.splitlines()):
            at = y + row * (size + spacing)
            paint = (lambda d, line=line, at=at, size=size, colour=colour, bold=bold:
                     d.text((W // 2, at), line, font=font(size, bold), fill=colour, anchor="mt"))
            if animated:
                parts.append(piece("text", paint, order))
                order += 1
            else:
                paint(draw)
        y += block_height(value, size, spacing) + 16
    return image, layer, [part for part in parts if part]


def magazine_layout(beat, release, has_photo, demo):
    """The "magazine" frame: the picture across the top (drawn by Scene.render), the kicker as a red tag on it, a red
    rule under it, the era in red, the headline in bold black set left, the captions under it on the white page.
    All editorial elements are strictly locked inside TikTok's Safe-Zone (y = 188..1464, x = 48..912)."""
    animated, parts = bool(FX.get("text")) and has_photo, []
    image = Image.new("RGB", (W, H), style.background)
    draw = ImageDraw.Draw(image)
    draw.rectangle((0, MAG_HEIGHT, W, MAG_HEIGHT + 9), fill=style.accent)
    draw.line((172, 1464, 908, 1464), fill=style.rule, width=2)
    kicker = release.kicker or "日本のニュース"
    parts.append(piece("fixed", lambda d: label(d, 48, 190, kicker, style.tag, style.tag_text)))
    if demo:
        parts.append(piece("fixed", lambda d: text(d, 908, 204, "動作確認", 24, style.accent, anchor="rt")))
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    draw = ImageDraw.Draw(layer)
    if not has_photo:   # a text card in the place of the picture
        draw.rectangle((0, 0, W, MAG_HEIGHT), fill=style.card)
        headline, size = fit(beat.headline, 736, 66, 3, smallest=38)
        y = text(draw, 172, 280, headline, size, style.card_ink)
        if beat.value:
            value, value_size = fit(beat.value, 736, 116, 1, smallest=52)
            y = text(draw, 172, y + 48, value, value_size, style.value)
        if beat.evidence:
            evidence, evidence_size = fit(beat.evidence, 736, 38, 5, bold=False, smallest=26)
            text(draw, 172, y + 42, evidence, evidence_size, style.card_ink, bold=False)
        return image, layer, [part for part in parts if part]

    def era(d):   # centered crimson identity/era tag (`■ 第87代首相・小泉純一郎`, y = 1026..1046, x = 172..908 < 920)
        value, size = fit(beat.era, 696, 35, 1, smallest=25)
        f_era = face_of("Sans", size, True)
        tw_e = f_era.getlength(value)
        sq_sz = 18
        tot_w = sq_sz + 12 + tw_e
        x_start = max(172.0, min(908.0 - tot_w, MAG_SAFE_CX - tot_w / 2.0))
        d.rectangle((x_start, MAG_HEIGHT + 27, x_start + sq_sz, MAG_HEIGHT + 27 + sq_sz), fill=style.accent)
        d.text((x_start + sq_sz + 12, MAG_HEIGHT + 36), value, font=f_era, fill=style.accent, anchor="lm")

    if beat.era:
        if animated:
            parts.append(piece("tag", era))
        else:
            era(draw)
    blocks = []
    head_largest = 50 if (HOST or beat.value) else 54
    raw_hl = (beat.headline or "").strip()
    if raw_hl and not HOST:
        from .jp_wrap import split_balanced_rows
        hl_rows = [r.strip() for r in raw_hl.splitlines() if r.strip()] if "\n" in raw_hl else (
            [raw_hl] if len(raw_hl) <= 15 else split_balanced_rows(raw_hl, max_rows=2, max_chars_one=15, target_max_chars=15)
        )
        headline = "\n".join(hl_rows[:2])
        size = head_largest
        while size > 36 and any(font(size, True).getlength(r) > 728 for r in headline.splitlines()):
            size -= 2
    else:
        headline, size = fit(beat.headline, 728, head_largest, 1 if HOST else 2, smallest=36)
    blocks.append((headline, size, style.text, True, 12))
    if beat.value:
        value, value_size = fit(beat.value, 728, 56, 1, smallest=40)
        blocks.append((value, value_size, style.value, True, 10))
    y = MAG_HEIGHT + 68
    for value, size, colour, bold, spacing in blocks:
        f_blk = font(size, bold)
        for row, line in enumerate(value.splitlines()):
            at = y + row * (size + spacing)
            _draw_magazine_row(draw, MAG_SAFE_CX, at, line, f_blk, colour, style.accent, stroke_w=0)
        y += block_height(value, size, spacing) + 10
    return image, layer, [part for part in parts if part]


@lru_cache(maxsize=1)
def slide_card():
    """The light card of the "slide" frame, with a faint grid of dots and a soft shadow, as an RGBA layer."""
    x0, y0, x1, y1 = SLIDE_CARD
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    shadow = Image.new("L", (W, H), 0)
    ImageDraw.Draw(shadow).rounded_rectangle((x0 + 6, y0 + 14, x1 + 6, y1 + 14), radius=26, fill=150)
    shadow = shadow.filter(ImageFilter.GaussianBlur(18))
    layer.paste((0, 0, 0, 255), (0, 0), shadow)
    card = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    draw = ImageDraw.Draw(card)
    draw.rounded_rectangle(SLIDE_CARD, radius=26, fill=style.card)
    for y in range(y0 + 24, y1 - 10, 22):
        for x in range(x0 + 20, x1 - 10, 22):
            draw.ellipse((x - 1, y - 1, x + 1, y + 1), fill="#cdc8bd")
    layer.alpha_composite(card)
    return layer


def slide_window(picture):
    """The picture set in its window: a dark frame with three dots on its bar, the picture under it."""
    bar = 34
    window = Image.new("RGB", (SLIDE_PW + 12, SLIDE_PH + bar + 12), "#101010")
    draw = ImageDraw.Draw(window)
    for index, colour in enumerate(("#ff5f57", "#febc2e", "#28c840")):
        draw.ellipse((16 + index * 22, 12, 28 + index * 22, 24), fill=colour)
    window.paste(picture.resize((SLIDE_PW, SLIDE_PH), Image.Resampling.BICUBIC), (6, bar + 6))
    return window


def slide_backdrop(picture):
    """Behind the card: the scene's picture, blurred, greyed and dark, filling the frame."""
    pw, ph = picture.size
    cw = ph * W / H
    small = picture.resize((27, 48), Image.Resampling.BILINEAR, box=(max(0, (pw - cw) / 2), 0, min(pw, (pw + cw) / 2), ph))
    soft = small.filter(ImageFilter.GaussianBlur(2.2)).resize((W, H), Image.Resampling.BICUBIC)
    grey = ImageOps.grayscale(soft).convert("RGB")
    return Image.blend(soft, grey, 0.6).point(lambda level: round(level * 0.5))


@lru_cache(maxsize=4)
def slide_ticker(words):
    """The line of words that runs under the card, long enough to scroll."""
    face = font(26, bold=True)
    piece_width = round(face.getlength(words))
    strip = Image.new("RGBA", (piece_width * 6, 44), (12, 12, 12, 235))
    draw = ImageDraw.Draw(strip)
    for index in range(6):
        draw.text((index * piece_width, 22), words, font=face, fill="#e8e5de", anchor="lm")
    return strip, piece_width


def slide_badge(kicker):
    """The character in the red square at the head of the slide card: 史 for the history videos (a kicker
    "…の物語", or none), else the kicker's first kanji (お金のなぜ → 金), so that a video that is not history does
    not carry the history mark (29/11/2026, the first economy video)."""
    if not kicker or kicker.endswith("の物語"):
        return "史"
    return next((char for char in kicker if "\u4e00" <= char <= "\u9fff"), "史")


def slide_layout(beat, release, has_photo, demo):
    """The "slide" frame. The card, the picture window, the title at the top and the ticker are drawn by
    Scene.render; here: the card's header (a red square, the kicker, a red rule, the era on the right), the
    headline (its first row black, the next red) and the numbered boxes, which come in one after the other."""
    animated, parts = bool(FX.get("text")) and has_photo, []
    image = Image.new("RGB", (W, H), style.background)
    x0, y0, x1, y1 = SLIDE_CARD
    kicker = release.kicker or "日本の物語"

    def header(d):
        d.rounded_rectangle((x0 + 34, y0 + 30, x0 + 74, y0 + 70), radius=8, fill=style.accent)
        d.text((x0 + 54, y0 + 50), slide_badge(kicker), font=font(26), fill="#ffffff", anchor="mm")
        d.text((x0 + 88, y0 + 50), kicker, font=font(30), fill=style.card_ink, anchor="lm")
        d.rectangle((x0 + 34, y0 + 92, x0 + 330, y0 + 96), fill=style.accent)
        d.rectangle((x0 + 330, y0 + 93, x1 - 34, y0 + 95), fill=style.rule)
        if beat.era:
            era, size = fit(beat.era, 360, 30, 1, smallest=22)
            d.text((x1 - 34, y0 + 50), era, font=font(size), fill=style.card_muted, anchor="rm")

    parts.append(piece("fixed", header))
    if demo:
        parts.append(piece("fixed", lambda d: text(d, W - 60, 40, "動作確認", 24, GOLD, anchor="rt")))
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    rows = [row for row in beat.headline.split("\n") if row.strip()] or [beat.headline]
    y = y0 + 132
    order = 0
    for index, row in enumerate(rows[:3]):
        words, size = fit(row, SLIDE_PX - 24 - (x0 + 34), 60 if beat.points else 72, 1, smallest=30)
        colour = style.card_ink if index == 0 else style.accent
        paint = lambda d, words=words, y=y, size=size, colour=colour: d.text((x0 + 34, y), words, font=font(size),
                                                                          fill=colour)
        if animated:
            parts.append(piece("row", paint, order))
            order += 1
        else:
            paint(ImageDraw.Draw(layer))
        y += size + 14
    top = max(y + 26, SLIDE_PY + 120)
    for index, point in enumerate(beat.points[:3]):
        box = (x0 + 30, top + index * 92, SLIDE_PX - 20, top + index * 92 + 74)

        def paint(d, box=box, index=index, point=point):
            d.rounded_rectangle((box[0] + 5, box[1] + 6, box[2] + 5, box[3] + 6), radius=12, fill=(40, 40, 40, 255))
            d.rounded_rectangle(box, radius=12, fill="#ffffff", outline="#1b1b1b", width=3)
            d.text((box[0] + 18, (box[1] + box[3]) // 2), f"{index + 1:02}", font=font(30),
                   fill=(style.accent, "#1d3fc4", "#178a3a")[index], anchor="lm")
            words, size = fit(point, box[2] - box[0] - 84, 32, 1, smallest=20)
            d.text((box[0] + 70, (box[1] + box[3]) // 2), words, font=font(size), fill=style.card_ink, anchor="lm")
        parts.append(piece("point", paint, index))
    return image, layer, [part for part in parts if part]


def layout(beat, release, has_photo, demo):
    """The page of a scene: the background (what stays still) and the scene's text on a transparent layer
    (it slides in at the start of the scene)."""
    if style.layout == "slide":
        return slide_layout(beat, release, has_photo, demo)
    if style.layout == "album":
        return album_layout(beat, release, has_photo, demo)
    if style.layout == "magazine":
        return magazine_layout(beat, release, has_photo, demo)
    if style.layout == "band":
        return band_layout(beat, release, has_photo, demo)
    if style.layout == "jidai":
        return jidai_layout(beat, release, has_photo, demo)
    if style.layout == "story":
        return story_layout(beat, release, has_photo, demo)
    if style.layout == "ink":
        return ink_layout(beat, release, has_photo, demo)
    if style.layout == "full":
        return full_layout(beat, release, has_photo, demo)
    if style.layout == "goods":
        return goods_layout(beat, release, has_photo, demo)
    if style.layout == "kami":
        return kami_layout(beat, release, has_photo, demo)
    if style.layout == "nazo":
        return nazo_layout(beat, release, has_photo, demo)
    if style.layout == "talk":
        return board_frame().layout(beat, release, has_photo, demo)
    return (*plain_layout(beat, release, has_photo, demo), [])


def plain_layout(beat, release, has_photo, demo):
    image = paper_grain(style.background).copy() if style.grain else Image.new("RGB", (W, H), style.background)
    draw = ImageDraw.Draw(image)
    draw.rectangle((0, 0, W, 14), fill=style.accent)
    if style.grain:   # newspaper masthead rules
        draw.rectangle((40, 40, W - 40, 44), fill=style.text)
        draw.rectangle((40, 50, W - 40, 51), fill=style.text)
        draw.rectangle((40, 234, W - 40, 235), fill=style.text)
        draw.rectangle((40, 240, W - 40, 244), fill=style.text)
    label(draw, 70, 68, release.kicker or "日本のニュース")
    text(draw, 70, 152, japanese_date(release), 35, style.muted)
    if demo:
        text(draw, W - 70, 95, "過去のニュース・動作確認", 28, GOLD, anchor="rt")
    if has_photo:
        draw.rectangle((0, PHOTO_TOP, W, 1054), fill=style.photo_bed)
        draw.rectangle((0, 1038, W, 1054), fill=style.accent)
    draw.line((70, 1704, W - 70, 1704), fill=style.rule, width=2)
    if release.publisher:
        text(draw, 70, 1742, f"出典  {release.publisher}", 29, style.muted, bold=False)
    text(draw, W - 70, 1742, VOICE_CREDIT, 24, style.muted, bold=False, anchor="rt")

    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    draw = ImageDraw.Draw(layer)
    label(draw, 70, 261, beat.label, style.tag)
    if has_photo:
        # Picture scene: picture, then headline, value (big figure) and evidence (small text) under each other.
        headline, size = fit(beat.headline, 925, 70 if len(beat.headline) < 25 else 51, 3, smallest=44)
        y = text(draw, 70, 1100, headline, size)
        if beat.value:
            value, value_size = fit(beat.value, 925, 90, 1, smallest=60)
            y = text(draw, 70, y + 34, value, value_size, style.value)
        if beat.evidence:
            evidence, evidence_size = fit(beat.evidence, 925, 34, 2, bold=False, smallest=26)
            if y + 26 + block_height(evidence, evidence_size, 12) <= PHOTO_TEXT_BOTTOM:
                text(draw, 70, y + 26, evidence, evidence_size, style.text, bold=False, spacing=12)
            else:
                print(f"warning: no room for the evidence under the headline of scene {beat.label!r}: "
                      f"{beat.evidence!r} is not shown (shorten the headline or the evidence)")
        elif not beat.value:
            text(draw, 70, y + 40, release.publisher, 42, style.muted)
    else:
        # Text card: headline, then value and evidence. Nothing else from the story is shown on it.
        draw.rounded_rectangle((70, 350, 1010, 1410), radius=32, fill=style.card,
                               outline=style.rule if style.grain else None, width=3)
        draw.rectangle((117, 419, 172, 426), fill=style.accent)
        text(draw, 119, 472, release.publisher, 38, style.card_muted)
        headline, size = fit(beat.headline, 840, 60 if len(beat.headline) < 27 else 48, 3, smallest=40)
        y = text(draw, 119, 570, headline, size, style.card_ink)
        if beat.value:
            value, value_size = fit(beat.value, 840, 144 if len(beat.value) <= 7 else 98, 1, smallest=56)
            y = text(draw, 119, max(813, y + 60), value, value_size, style.accent)
            if beat.evidence:
                evidence, evidence_size = fit(beat.evidence, 830, 33, 5, bold=False, smallest=24)
                text(draw, 119, max(1055, y + 50), evidence, evidence_size, style.card_ink, bold=False)
        elif beat.evidence:
            evidence, evidence_size = fit(beat.evidence, 830, 47, 5, bold=False, smallest=30)
            text(draw, 119, max(839, y + 70), evidence, evidence_size, style.card_ink, bold=False)
        if release.publisher:
            text(draw, 119, 1304, "公表資料", 29, style.card_muted)
    return image, layer


def faded(layer, amount):
    """The layer with its opacity multiplied by amount (0 to 1)."""
    alpha = layer.getchannel("A").point(lambda level: round(level * amount))
    out = layer.copy()
    out.putalpha(alpha)
    return out


class Scene:
    """Draws one scene at any moment: its pictures one after the other, each moving and fading into the next,
    and its text coming in at the start."""

    def __init__(self, index, beat, release, photos, demo, start, end):
        self.index, self.beat, self.photos, self.start, self.end = index, beat, list(photos or ()), start, max(end, start + 0.1)
        # "goods": the product's card stands apart from the pictures that follow one another below it
        self.product = next((photo for photo in self.photos if photo.role == "product"), None)
        self.photos = [photo for photo in self.photos if photo.role != "product"]
        self.cut = beat.cut
        # how long the scene takes to arrive: a punch-in on its first picture waits for it
        staged_fast = is_clean_2tier_style() or kiroku_staged()
        if not index:
            self.arrival = 0.0
        elif staged_fast:
            self.arrival = 0.20 if beat.cut == "fade" else (CUT_SECONDS[beat.cut] if beat.cut else 0.18)
        else:
            self.arrival = CUT_SECONDS[beat.cut] if beat.cut else TRANSITION
        self.release = release
        if style.kagaku:   # kagaku v4.0 minimalist cinema: zero top HUD banner, zero seal badge during playback
            self.background = starfield(H)
            text_layer = Image.new("RGBA", (1, 1), (0, 0, 0, 0))
            self.parts = []
        elif style.jintai: # jintai v4.0 3D Glass Anatomy Cinema: zero seal badge, zero persistent top HUD across body scenes
            self.background = Image.new("RGB", (W, H), (4, 10, 24))
            text_layer = Image.new("RGBA", (1, 1), (0, 0, 0, 0))
            self.parts = []
        elif style.edo:    # edo v4.0 Minimalist Emaki Cinema: zero persistent top seal/value clutter, zero bottom ribbon
            self.background = Image.new("RGB", (W, H), (11, 8, 6))
            text_layer = Image.new("RGBA", (1, 1), (0, 0, 0, 0))
            self.parts = []
        elif style.shoku:  # shoku v4.0 Minimalist Food & Label Cinema: zero persistent top seal/value clutter, zero bottom ribbon
            self.background = Image.new("RGB", (W, H), (14, 9, 6))
            text_layer = Image.new("RGBA", (1, 1), (0, 0, 0, 0))
            self.parts = []
        elif style.jinja:  # jinja v4.0 Sacred Forbidden-Zone Cinema: zero persistent top seal/value clutter, zero bottom ribbon
            self.background = Image.new("RGB", (W, H), (12, 8, 6))
            text_layer = Image.new("RGBA", (1, 1), (0, 0, 0, 0))
            self.parts = []
        elif style.tabi:   # tabi v4.0 Aviation & Megastructure Cinema: zero persistent top seal/value clutter, zero bottom ribbon
            self.background = Image.new("RGB", (W, H), (7, 15, 28))
            text_layer = Image.new("RGBA", (1, 1), (0, 0, 0, 0))
            self.parts = []
        elif style.kiroku:   # the first scene opens on the title card
            self.background, text_layer, self.parts = kiroku_layout(beat, release, bool(self.photos), index == 0,
                                                                    self.photos)
        elif style.fushi:   # the first scene is the cover
            self.background, text_layer, self.parts = fushi_layout(beat, release, bool(self.photos), index == 0)
        else:
            self.background, text_layer, self.parts = layout(beat, release, bool(self.photos), demo)
        self.card = next((part for part in self.parts if part[0] == "card"), None)
        self.titled = any(part[0] == "title" for part in self.parts)   # "kiroku": the title card of the first scene
        # "kiroku": a scene with points is the summary; its cards come in with its last lines (encode() gives the
        # moment each line starts; the stills spread them over the scene)
        self.summary = style.kiroku and bool(beat.points) and index > 0
        self.line_count, self.line_starts = len(beat.lines), None
        self.top, self.height = photo_box()
        # "kiroku" (4:3 stage or 1:1 window), "ikimono", "shoku", "jinja", and "edo" (Smart Aspect):
        # framed() returns a finished 1080x1920 plate so crossfades and text zones stay 100% separated from the media.
        # "kagaku" v2.0 runs full-bleed 9:16 (window = False) for maximum disaster/cosmic visual scale.
        self.window = (((kiroku_window() or kiroku_staged()) and not self.summary)
                       or style.ikimono or is_clean_2tier_style())
        self.fushi_card = None
        if style.fushi:
            if index == 0:   # the cover's picture in its band on the white page
                self.top, self.height = FUSHI_COVER_TOP, FUSHI_COVER_HEIGHT
            elif beat.value:
                self.fushi_card = fushi_card(beat)
            # out of the cover's white at once, and into a card at once (its flash is the cut), as on the trial
            if (index == 1 or beat.value) and index and not beat.cut:
                self.cut, self.arrival = "hard", 0.0
        # the text layer is pasted over the picture each frame: keep only the part that holds text
        box = text_layer.getbbox() or (0, 0, 1, 1)
        self.text, self.text_at = text_layer.crop(box), box[:2]

    def lengths(self):
        """How long each picture of the scene stays: an equal share, except the hook. With "fx", the first picture
        of the video stays at most HOOK_SECONDS and the others share the rest (owner, 21/11/2026: "ảnh hook đầu
        không quá 5s")."""
        count, total = len(self.photos), self.end - self.start
        if ((style.kiroku or style.layout == "magazine" or style.talk == "2ch" or style.meiga or style.kagaku or style.shoku or style.jinja or style.edo or style.tabi or style.jintai)
                and any(photo.line > 0 for photo in self.photos[1:])):
            # "kiroku": a picture that names its line ("line") comes in as the voice reaches that line (a map, a
            # figure drawn in code starts with the words it shows); the pictures between two such share the time
            marks = [(0, 0.0)]
            for number, photo in enumerate(self.photos):
                moment = self.line_moment(photo.line) - 0.1 if number and photo.line > 0 else -1.0
                if marks[-1][1] + 0.3 < moment < total - 0.3:
                    marks.append((number, moment))
            marks.append((count, total))
            return [(end - start) / (last - first) for (first, start), (last, end) in zip(marks, marks[1:])
                    for _ in range(last - first)]
        if self.index == 0 and FX and count > 1 and total / count > HOOK_SECONDS:
            return [HOOK_SECONDS] + [(total - HOOK_SECONDS) / (count - 1)] * (count - 1)
        return [total / count] * count

    def line_moment(self, line):
        """Seconds into the scene at which the voice reaches its line `line` (encode() gives the moment each line
        starts; the stills spread the lines over the scene)."""
        if self.line_starts and line < len(self.line_starts):
            return self.line_starts[line] - self.start
        return (self.end - self.start) * line / max(1, self.line_count)

    def title_amount(self, moment):
        """"kiroku": how much of the first scene's title card is seen at `moment` (1 whole, 0 gone; always 0 in a
        scene without one). It stays about KIROKU_TITLE_SECONDS and goes as the voice reaches a new line, when one
        starts within a second and a half of that (encode() gives the moment each line starts); an opening scene
        shorter than two seconds more keeps it to its end."""
        if not self.titled:
            return 0.0
        if self.end - self.start < KIROKU_TITLE_SECONDS + 2.0:
            return 1.0
        near = [start - self.start for start in self.line_starts or ()
                if start > self.start and abs(start - self.start - KIROKU_TITLE_SECONDS) <= 1.5]
        until = min(near, key=lambda start: abs(start - KIROKU_TITLE_SECONDS)) if near else KIROKU_TITLE_SECONDS
        return ease((self.start + until - moment) / KIROKU_TITLE_OUT)

    def picture(self, moment):
        lengths = self.lengths()
        starts = [self.start + sum(lengths[:number]) for number in range(len(lengths))]
        number = max([0] + [n for n, start in enumerate(starts) if moment >= start])
        length = lengths[number]
        local = (moment - starts[number]) / length
        self.shown = (number, moment - starts[number])
        picture = self.framed(number, local, length, moment)
        # Fast Center-Stage channels cut cleanly on video/diagram clips (0.0s) and use snappy 0.14s micro-cuts on stills
        fade_s = PHOTO_FADE
        if is_clean_2tier_style() or kiroku_staged():
            cur_p = self.photos[number]
            prev_p = self.photos[number - 1] if number else None
            if cur_p.footage or cur_p.clip or (prev_p and (prev_p.footage or prev_p.clip)):
                fade_s = 0.0
            else:
                fade_s = 0.14
        # the previous picture fades into this one; a punch-in arrives by a hard cut, or its hit would be hidden
        if number and fade_s > 0 and local * length < fade_s and self.photos[number].move != "punch-in":
            previous = self.framed(number - 1, (moment - starts[number - 1]) / lengths[number - 1],
                                   lengths[number - 1], moment)
            picture = Image.blend(previous, picture, ease(local * length / fade_s))
        return picture, self.photos[number]

    def stage_shot(self, number, local, length, stage_h):
        """Render picture `number` into a `(W, stage_h)` (~4:3) Center Stage without cropping horizontal or portrait subjects."""
        photo = self.photos[number]
        if photo.footage:
            frame = photo.footage.at(local * length, length + PHOTO_FADE)
            if (style.kiroku or style.edo) and frame.size == (W, H) and _is_zu_diagram_photo(photo):
                frame = frame.copy()
                frame.info["zu_exact"] = True
                return frame
            return view(frame, stage_h, 1.0 + 0.04 * clamp(local, 0.0, 1.25), 0.5, 0.5)
        if photo.clip:
            rate = min(1.0, photo.clip.length() / max(0.1, length + PHOTO_FADE))
            cframe = clip_frame(photo, local * length * rate)
            if (style.kiroku or is_clean_2tier_style()) and cframe.size == (W, H) and _is_zu_diagram_photo(photo):
                cframe.info["zu_exact"] = True
                return cframe
            aspect = cframe.width / max(1, cframe.height)
            if photo.fit == "contain" or aspect > 2.10:
                pos = paced(clamp(local, 0.0, 1.0))
                if photo.move == "pull-back":
                    pos = 1.0 - pos
                return stage_contain_shot(cframe, stage_h, pos, cacheable=False)
            staged_photo = replace(photo, image=cframe, depth=False)
            if staged_photo.move:
                return named_photo(staged_photo, local, staged_photo.move, length, stage_h,
                                   delay=0.0 if number else self.arrival)
            return moving_photo(staged_photo, local, MOTIONS[(self.index + number) % len(MOTIONS)], stage_h)

        aspect = photo.image.width / max(1, photo.image.height)
        if photo.fit == "contain" or (style.kiroku and aspect < 0.95) or aspect > 2.10:
            pos = paced(clamp(local, 0.0, 1.0))
            if photo.move in ("pull-back", "reveal"):
                pos = 1.0 - pos
            return stage_contain_shot(photo.image, stage_h, pos, cacheable=True)
        return self.shot(number, local, length, stage_h)

    def framed(self, number, local, length, moment):
        """Picture `number` as the frame shows it (a full 1080x1920 plate when `self.window` is active)."""
        if not self.window:
            return self.shot(number, local, length)
        if style.ikimono:   # "ikimono": the picture in its 3:2 window over its blurred copy
            return ikimono_plate(self.shot(number, local, length, IKIMONO_SHOT))
        photo = self.photos[number]
        if is_clean_2tier_style():
            if not adaptive_photo_is_landscape(photo):
                return nazo_grade(self.shot(number, local, length, H))
            win_h = adaptive_window_height(photo)
            return adaptive_blur_plate(self.stage_shot(number, local, length, win_h), photo)
        title = self.title_amount(moment)
        if title >= 1:
            return kiroku_grade(self.shot(number, local, length))
        if kiroku_staged():
            plate = kiroku_stage_plate(self.stage_shot(number, local, length, KIROKU_STAGE_H), photo)
        else:
            plate = kiroku_window_plate(self.shot(number, local, length, W))
        if title > 0:
            plate = Image.blend(plate, kiroku_grade(self.shot(number, local, length)), title)
        return plate

    def shot(self, number, local, length, height=None):
        """Picture `number` at its time `local`: the move chosen for it, else the four old moves in turn. `height`:
        of the box it fills, the scene's by default (W: the 1:1 window of "kiroku")."""
        photo = self.photos[number]
        height = height or self.height
        if photo.footage:   # a clip plays at its own speed (slowed when it is shorter than its place), closing in a little
            frame = photo.footage.at(local * length, length + PHOTO_FADE)
            if (style.kiroku or is_clean_2tier_style()) and height == H and frame.size == (W, H) and _is_zu_diagram_photo(photo):
                frame = frame.copy()
                frame.info["zu_exact"] = True
                return frame   # 1080x1920 diagram/figure clip: 1:1 pixel-exact, never crop edge labels
            return view(frame, height, 1.0 + (0.13 if style.kagaku else 0.05) * clamp(local, 0.0, 1.25),
                        *(photo.focus if style.kagaku else (0.5, 0.5)))
        if photo.clip:   # a moving picture: its frame at this moment, then the move over it; a clip shorter than
            # its place plays a little slower so that it lasts (the goods channel shows one clip a product)
            rate = min(1.0, photo.clip.length() / max(0.1, length + PHOTO_FADE))
            cframe = clip_frame(photo, local * length * rate)
            if (style.kiroku or is_clean_2tier_style()) and height == H and cframe.size == (W, H) and _is_zu_diagram_photo(photo):
                cframe.info["zu_exact"] = True
                return cframe   # 1080x1920 diagram/figure clip: 1:1 pixel-exact, never crop edge labels
            photo = replace(photo, image=cframe, depth=False)
        if photo.move:
            return named_photo(photo, local, photo.move, length, height, delay=0.0 if number else self.arrival)
        return moving_photo(photo, local, MOTIONS[(self.index + number) % len(MOTIONS)], height)

    def product_card(self, age):
        """The product's card of the "goods" frame at `age`: it pops in, then comes slowly closer."""
        product, side = self.product, GOODS_PRODUCT[2]
        if product.clip:
            image = clip_frame(product, age)
        elif product.footage:
            image = product.footage.at(age, self.end - self.start + PHOTO_FADE)
        else:
            image = product.image
        grow = overshoot(age / 0.55) if age < 0.55 else 1.0
        zoom = 1.0 + 0.04 * clamp(age / max(0.1, self.end - self.start), 0.0, 1.0)
        size = max(2, round(side * (0.86 + 0.14 * grow)))
        card = square_view(image, side, zoom, *product.focus).resize((size, size), Image.Resampling.BICUBIC)
        return card, size, clamp(age / 0.3, 0.0, 1.0)

    def render_goods(self, moment):
        age = moment - self.start
        frame = self.background.copy().convert("RGBA")
        photo = None
        if self.product:
            card, size, shown = self.product_card(age)
            x0, y0, side = GOODS_PRODUCT
            cx, cy = x0 + side // 2, y0 + side // 2
            shadow = goods_shadow(size, size, 36, round(60 * shown))
            frame.alpha_composite(shadow, (cx - size // 2 - 40, cy - size // 2 - 40))
            mask = goods_mask(size, size, 36)
            if shown < 1:
                mask = mask.point(lambda level: round(level * shown))
            frame.paste(card, (cx - size // 2, cy - size // 2), mask)
        if self.photos:
            picture, photo = self.picture(moment)
            x, y, width, height = GOODS_CARD
            frame.alpha_composite(goods_shadow(width, height, 36), (x - 40, y - 40))
            frame.paste(picture.resize((width, height), Image.Resampling.BICUBIC), (x, y), goods_mask(width, height, 36))
        frame = frame.convert("RGB")
        if FX.get("text"):
            self.draw_parts(frame, age)
        else:
            amount = ease(age / TEXT_IN) if age < TEXT_IN else 1.0
            layer = faded(self.text, amount) if amount < 1 else self.text
            frame.paste(layer, (self.text_at[0], self.text_at[1] + round(36 * (1 - amount))), layer)
        shown = photo or self.product
        if shown:
            creator = shown.creator if len(shown.creator) <= 36 else shown.creator[:34] + "…"
            credit = ("映像  " if (shown.footage or shown.clip) else "写真  ") + creator
            credit, size = fit(credit, 380, 22, 1, bold=False, smallest=14)
            text(ImageDraw.Draw(frame), 60, 1878, credit, size, style.muted, bold=False)
        return frame

    def render(self, moment):
        if style.layout == "goods":
            return self.render_goods(moment)
        age = moment - self.start
        frame = self.background.copy()
        photo = None
        title = self.title_amount(moment)
        if self.photos:
            picture, photo = self.picture(moment)
            if style.layout == "ink":
                frame.paste(picture, (0, self.top), ink_mask(self.height))
            elif style.layout == "album":   # the picture set into the print, a little smaller than it was made
                frame.paste(picture.resize((ALBUM_W, ALBUM_SHOWN), Image.Resampling.BICUBIC), (ALBUM_X, ALBUM_TOP))
            elif style.layout == "slide":   # the card over the blurred picture, the picture in its window
                frame = slide_backdrop(picture)
                frame.paste(slide_card(), (0, 0), slide_card())
                frame.paste(slide_window(picture), (SLIDE_PX - 6, SLIDE_PY - 40))
                self.draw_slide_extras(frame, moment)
            elif style.kiroku and self.summary:   # the summary: the picture out of focus behind the cards
                frame.paste(kiroku_backdrop(picture), (0, self.top))
            elif style.kiroku:   # the corners and the foot in navy (or the window/stage: framed()), what the picture shows
                frame.paste(picture if self.window else kiroku_grade(picture), (0, self.top))
                if photo.note and title < 1:
                    art = kiroku_note(photo.note)   # (not under the title card of the first scene)
                    shown = min(ease((self.shown[1] - 0.15) / 0.4), 1 - title)
                    if shown > 0:
                        art = faded(art, shown) if shown < 1 else art
                        note_x = 18 if kiroku_staged() else 40
                        note_y = KIROKU_STAGE_NOTE_Y if kiroku_staged() else (KIROKU_WINDOW_NOTE_Y if self.window else KIROKU_NOTE_Y)
                        frame.paste(art, (note_x, note_y - 10 + round(10 * (1 - shown))), art)
            elif style.fushi:   # the drawn picture as it is (the cover's in its band)
                frame.paste(fushi_grade(picture), (0, self.top))
            elif style.layout == "nazo":   # the cinematic grade (or finished 4:3 Center-Stage plate when self.window is True)
                frame.paste(picture if self.window else nazo_grade(picture), (0, self.top))
                if style.kagaku:
                    # kagaku v4.0: draw ONLY an explicit What-If countdown timer if requested; zero callout/mute-spectrum clutter
                    k_list = (self.release.extra or {}).get("scene_kagakus") or ()
                    k_cfg = k_list[self.index] if self.index < len(k_list) else None
                    if isinstance(k_cfg, dict) and k_cfg.get("timer") and ("pic" not in k_cfg or self.shown[0] == int(k_cfg.get("pic", 0))):
                        frame = draw_kagaku_hud(frame, {"timer": k_cfg["timer"], "prefix": k_cfg.get("prefix", ""), "badge": k_cfg.get("badge", "")},
                                                moment - self.start, max(0.2, self.end - self.start), moment)
                elif style.tabi:
                    t_list = (self.release.extra or {}).get("scene_tabis") or ()
                    t_cfg = t_list[self.index] if self.index < len(t_list) else None
                    if isinstance(t_cfg, dict) and self.shown[0] == int(t_cfg.get("pic", 0)):
                        clean_t_cfg = {k: v for k, v in t_cfg.items() if k != "tag"} if self.index == 0 else t_cfg
                        frame = draw_tabi_callout(frame, clean_t_cfg)
                    if self.index == 0:
                        rem = max(0.0, self.end - moment)
                        alpha_h = clamp(rem / 0.25, 0.0, 1.0) if self.end > 0.5 else 1.0
                        frame = draw_tabi_v4_hook_banner(frame, self.release, self.beat, alpha=alpha_h)
                elif style.jintai:
                    # jintai v4.2 (@buzzskeleton 36.3K-share layout): smooth bottom dark-slate vignette dissolves lower torso edges
                    # behind cy=1382 sticker; 2-tier Curiosity Hook Banner appears ONLY in Scene 1 (0..~3.8s).
                    veil = _jintai_v4_foot_veil()
                    frame.paste(veil, (0, 0), veil)
                    if self.index == 0:
                        rem = max(0.0, self.end - moment)
                        alpha_h = clamp(rem / 0.25, 0.0, 1.0) if self.end > 0.5 else 1.0
                        frame = draw_jintai_v4_hook_banner(frame, self.release, self.beat, alpha=alpha_h)
                elif style.edo:
                    if self.index == 0:
                        rem = max(0.0, self.end - moment)
                        alpha_h = clamp(rem / 0.25, 0.0, 1.0) if self.end > 0.5 else 1.0
                        frame = draw_edo_v4_hook_banner(frame, self.release, self.beat, alpha=alpha_h)
                elif style.shoku:
                    if self.index == 0:
                        rem = max(0.0, self.end - moment)
                        alpha_h = clamp(rem / 0.25, 0.0, 1.0) if self.end > 0.5 else 1.0
                        frame = draw_shoku_v4_hook_banner(frame, self.release, self.beat, alpha=alpha_h)
                elif style.jinja:
                    if self.index == 0:
                        rem = max(0.0, self.end - moment)
                        alpha_h = clamp(rem / 0.25, 0.0, 1.0) if self.end > 0.5 else 1.0
                        frame = draw_jinja_v4_hook_banner(frame, self.release, self.beat, alpha=alpha_h)
                top_note = "" if (style.kagaku or style.jintai or style.edo or style.shoku or style.jinja or style.tabi or (is_clean_2tier_style() and self.beat.value)) else (photo.note or (
                    self.beat.headline if (not self.beat.value and (style.yasei or style.mukashi
                                                                    or style.okane or style.shoku or style.jinja
                                                                    or style.edo or style.tabi)) else ""
                ))
                if style.uchu and top_note:   # "uchu": what the picture shows (or scene headline fallback), big at top
                    art, at = uchu_label(top_note)
                    is_opening_hook = (self.index == 0 and self.shown[0] == 0)
                    shown = 1.0 if (is_opening_hook or not photo.note) else ease((self.shown[1] - 0.12) / 0.28)
                    if shown > 0:
                        art = faded(art, shown) if shown < 1 else art
                        frame.paste(art, (at[0], at[1] + round(18 * (1 - shown))), art)
            elif style.layout == "jidai":   # the picture under the title bar, its foot darkened for the headline
                frame.paste(picture, (0, self.top))
                frame.paste(jidai_shade(), (0, self.top + self.height - JIDAI_SHADE), jidai_shade())
            elif style.layout == "band" and style.square and not HOST:   # the 1:1 square over its blurred copy (or white page on mochi)
                if style.mochi:
                    frame = Image.new("RGB", (W, H), "#ffffff")
                    side = 920
                    mx = (W - side) // 2
                    shown = picture.resize((side, side), Image.Resampling.LANCZOS)
                    mask = Image.new("L", (side, side), 0)
                    ImageDraw.Draw(mask).rounded_rectangle((0, 0, side - 1, side - 1), radius=32, fill=255)
                    frame.paste(shown, (mx, self.top), mask)
                    ImageDraw.Draw(frame).rounded_rectangle((mx, self.top, mx + side - 1, self.top + side - 1),
                                                            radius=32, outline="#e4e4e7", width=2)
                else:
                    frame = band_backdrop(picture)
                    shown = picture.resize((SQUARE_SIDE, SQUARE_SIDE), Image.Resampling.LANCZOS)
                    frame.paste(square_shadow(), (SQUARE_X - 40, self.top - 30), square_shadow())
                    frame.paste(shown, (SQUARE_X, self.top))
                    ImageDraw.Draw(frame).rectangle((SQUARE_X - 3, self.top - 3, SQUARE_X + SQUARE_SIDE + 2,
                                                     self.top + SQUARE_SIDE + 2), outline="#f4ead2", width=3)
            elif style.layout == "band":   # the picture over its own blurred copy, between two thin gold lines
                frame = band_backdrop(picture)
                frame.paste(picture, (0, self.top))
                draw = ImageDraw.Draw(frame)
                for y in (self.top - 2, self.top + self.height):
                    draw.rectangle((0, y, W, y + 1), fill=BAND_GOLD)
            else:
                if style.talk == "2ch":
                    picture = ImageEnhance.Color(ImageEnhance.Contrast(picture.convert("RGB")).enhance(1.06)).enhance(1.14)
                    picture = picture.filter(ImageFilter.UnsharpMask(radius=1.0, percent=85, threshold=3))
                frame.paste(picture, (0, self.top))
                if style.talk:
                    board_frame().keep_picture(picture)
            if style.layout in ("story", "ink"):   # "full": nothing dark over the picture (owner, 21/11/2026)
                shade = ink_shade(self.height) if style.layout == "ink" else story_shade(self.height)
                frame.paste(shade, (0, self.top), shade)
        if style.talk and not self.photos:   # "2ch": a scene without a picture keeps the last one in the window
            kept = board_frame().last_picture()
            if kept is not None:
                frame.paste(kept, (0, self.top))
        for kind, part, at, _ in self.parts:   # what never moves: the seal and the year of the "history" page
            if kind == "fixed":
                frame.paste(part, at, part)
            elif kind == "title" and title > 0:   # "kiroku": the title card, going after its seconds
                part = faded(part, title) if title < 1 else part
                frame.paste(part, at, part)
        if self.fushi_card:   # "fushi": the card of a scene with a value
            frame = draw_fushi_card(frame, self.fushi_card, age)
        if style.fushi and self.index == 0:   # "fushi": the cover goes white at its end
            white = (moment - (self.end - FUSHI_WHITE_OUT)) / (FUSHI_WHITE_OUT - 0.05)
            if white > 0:
                frame = Image.blend(frame, Image.new("RGB", (W, H), "#ffffff"), clamp(white, 0.0, 1.0))
        if self.card:   # "kiroku": the card of the scene first (its year and its label come after it)
            _, card, at, _ = self.card
            shown = min(ease(age / 0.25), ease((KIROKU_CARD_SECONDS - age) / 0.4))
            if shown > 0:
                card = faded(card, shown) if shown < 1 else card
                frame.paste(card, at, card)
        if QUOTE_ON and (style.layout not in ("slide", "nazo") or style.kiroku):   # a quote stands on the picture: the headline comes in after it
            self.quiet_until = moment
            if style.layout in ("full", "band", "album", "magazine", "slide", "jidai", "kami") or style.kiroku:   # the tag (the era, the rank) comes in all the same
                self.draw_parts(frame, age, only="tag")
        else:
            age = moment - max(self.start, getattr(self, "quiet_until", self.start))
            if style.layout == "magazine":
                frame.paste(self.text, self.text_at, self.text)
            else:
                amount = ease(age / TEXT_IN) if age < TEXT_IN else 1.0
                layer = faded(self.text, amount) if amount < 1 else self.text
                frame.paste(layer, (self.text_at[0], self.text_at[1] + round(36 * (1 - amount))), layer)
            if self.card:   # "kiroku": the year and the label come once the card has gone
                age = moment - self.start - (KIROKU_CARD_SECONDS - 0.35)
            self.draw_parts(frame, age)
        if self.summary:
            self.draw_kiroku_points(frame, moment)
        if KIROKU_TOP and title < 1:   # "kiroku" with "fx": window: the video's title at the top, after the card
            top = kiroku_top_title(KIROKU_TOP, KEYWORDS)
            top = faded(top, 1 - title) if title > 0 else top
            frame.paste(top, (0, 0), top)
        if photo and style.layout not in ("full", "band", "album", "magazine", "slide", "jidai", "kami", "nazo", "talk"):   # credits.txt only
            draw = ImageDraw.Draw(frame)
            creator = photo.creator if len(photo.creator) <= 36 else photo.creator[:34] + "…"   # the full credit is in credits.txt
            credit = ("映像  " if photo.footage else "写真  ") + creator + (f" / {photo.license}" if photo.license else "")
            if style.layout in ON_PICTURE:
                credit, credit_size = fit(credit, 560, 24, 1, bold=False, smallest=16)
                text(draw, 60, 1774, credit, credit_size, style.muted, bold=False)
            else:
                label(draw, 70, 380, "資料写真", style.photo_tag, style.photo_tag_text)
                credit, credit_size = fit(credit, 940, 23, 2, bold=False, smallest=16)
                text(draw, 70, 1806, credit, credit_size, style.muted, bold=False)
        return frame


    def draw_kiroku_points(self, frame, moment):
        """"kiroku": the summary's cards, each coming in (from the left, out of nothing) as the voice reaches its
        line: the last lines of the scene, one a card (「一つ目は…」); they stay to the end of the scene."""
        points = [part for part in self.parts if part[0] == "point"]
        first = max(0, self.line_count - len(points))
        for kind, card, (x, y), order in points:
            line = min(first + order, self.line_count - 1)
            if self.line_starts and line < len(self.line_starts):
                arrive = self.line_starts[line] - 0.1
            else:
                arrive = self.start + (self.end - self.start) * line / max(1, self.line_count)
            amount = ease((moment - arrive) / 0.4)
            if amount <= 0:
                continue
            shown = faded(card, amount) if amount < 1 else card
            frame.paste(shown, (x - round(70 * (1 - amount)), y), shown)

    def draw_slide_extras(self, frame, moment):
        """The "slide" frame: the title in yellow at the top (not while a quote stands there), the numbered boxes
        coming in one after the other through the scene, the ticker running under the card."""
        release = self.release
        if not QUOTE_ON:
            title = release.masthead or release.kicker or ""
            if title:
                words, size = fit(title, 980, 118, 1, smallest=60)
                draw = ImageDraw.Draw(frame)
                draw.text((W // 2, 370), words, font=font(size), fill=SLIDE_YELLOW, anchor="mm",
                          stroke_width=7, stroke_fill="#141414")
        points = [part for part in self.parts if part[0] == "point"]
        span = self.end - self.start
        for kind, part, (x, y), order in points:
            arrive = 0.6 + order * max(1.0, span * 0.55 / max(1, len(points)))
            amount = ease((moment - self.start - arrive) / 0.35)
            if amount <= 0:
                continue
            shift = round((1 - amount) * 60)
            shown = faded(part, amount) if amount < 1 else part
            frame.paste(shown, (x - shift, y), shown)
        words = f"{release.kicker} ・ {release.masthead} ・ " if release.masthead else f"{release.kicker} ・ "
        strip, width = slide_ticker(words * 3)
        offset = round(moment * 90) % (width * 3 // 3 or 1)
        piece_ = strip.crop((offset, 0, offset + W, strip.height))
        frame.paste(piece_, (0, SLIDE_CARD[3] + 26), piece_)

    def draw_parts(self, frame, age, only=None):
        """The scene's text coming in piece by piece ("fx": text): the tag is wiped in from the left, a red rule is
        drawn, then each row of the headline rises into its place from behind its own lower edge. `only`: draw the
        pieces of that kind only."""
        start = 0.1 + 0.6 * self.arrival   # most of it is seen after the scene has arrived
        if style.layout == "full":   # the picture is seen alone a moment first, then the text comes (owner, 21/11/2026)
            start += 0.15
        for kind, picture, (x, y), order in self.parts:
            if kind in ("fixed", "point", "card", "title") or only and kind != only:
                continue
            if kind in ("tag", "rule"):
                amount = ease((age - start - (0.0 if kind == "tag" else 0.12)) / (0.3 if kind == "tag" else 0.4))
                width = round(picture.width * amount)
                if width > 0:
                    part = picture.crop((0, 0, width, picture.height))
                    frame.paste(part, (x, y), part)
                continue
            if self.index == 0 and (style.tabi or style.jintai or style.shoku or style.edo or style.jinja or style.kagaku):
                amount = 1.0
            else:
                amount = (age - start - 0.22 - 0.13 * order) / 0.45
            if amount <= 0:
                continue
            amount = 1 - (1 - min(1.0, amount)) ** 3
            drop = round((1 - amount) * 34)
            part = picture.crop((0, 0, picture.width, picture.height - drop)) if drop else picture
            if amount < 0.6:
                part = faded(part, amount / 0.6)
            frame.paste(part, (x, y + drop), part)


@lru_cache(maxsize=2)
def page_shadow(height=1460):
    shadow = Image.new("RGBA", (48, height), (0, 0, 0, 0))
    draw = ImageDraw.Draw(shadow)
    for x in range(48):
        draw.line((x, 0, x, height), fill=(20, 12, 4, round(110 * (x / 48) ** 2)))
    return shadow


CUT_SECONDS = {"fade": TRANSITION, "page": TRANSITION, "dip": 0.9, "hard": 0.0, "flash": 0.45, "slide": 0.5,
               "zoom": 0.6, "flip": 0.6}


def cut_area():
    """The part of the frame a "slide" or a "zoom" moves: in the "band" frame the picture, the era above it and the
    text under it (the title at the top stays put), elsewhere the page."""
    return page_area()


@lru_cache(maxsize=1)
def slide_shadow():
    shadow = Image.new("RGBA", (140, H), (0, 0, 0, 0))
    draw = ImageDraw.Draw(shadow)
    for x in range(140):
        draw.line((x, 0, x, H), fill=(0, 0, 0, round(170 * (x / 140) ** 2)))
    return shadow


def transition(old, new, amount, cut=""):
    """From one scene to the next. Without a chosen cut: a page turned from the right (paper) or a cross-fade
    (news). "dip": the old scene goes dark, then the new one comes up."""
    cut = cut or ("flip" if style.layout == "goods" else "page" if style.grain else "fade")
    if cut == "flip":   # the old scene turns away like a card, the new one turns towards us
        page = Image.new("RGB", (W, H), style.background)
        scene, share = (old, 1 - ease(amount * 2)) if amount < 0.5 else (new, ease(amount * 2 - 1))
        width = max(1, round(W * share))
        page.paste(scene.resize((width, H), Image.Resampling.BILINEAR), ((W - width) // 2, 0))
        return page
    if cut == "fade":
        return Image.blend(old, new, amount)
    if cut == "flash":   # a burst of pale light on the cut, then the new scene comes out of it (a blow, a betrayal)
        if style.kagaku:
            # Optical sensor overexposure bloom flash: explodes existing highlights into incandescent gold-white
            if amount < 0.28:
                u_f = amount / 0.28
                bright = ImageEnhance.Brightness(old).enhance(1.0 + 1.15 * u_f)
                return Image.blend(bright, Image.new("RGB", (W, H), "#fff6dc"), 0.82 * (u_f ** 1.4))
            u_f = ease((amount - 0.28) / 0.72)
            arriving = ImageEnhance.Brightness(new).enhance(1.0 + 0.55 * (1.0 - u_f))
            return Image.blend(Image.new("RGB", (W, H), "#fff6dc"), arriving, 0.22 + 0.78 * u_f)
        light = Image.new("RGB", (W, H), "#f6efe0")
        if amount < 0.25:
            return Image.blend(old, light, 0.85 * amount / 0.25)
        return Image.blend(light, new, 0.15 + 0.85 * ease((amount - 0.25) / 0.75))
    if cut in ("slide", "zoom"):
        step = ease(amount)
        frame = Image.blend(old, new, step)   # what does not move (the same in both scenes) stays as it is
        area = cut_area()
        left, top, right, bottom = area
        width, height = right - left, bottom - top
        before, after = old.crop(area), new.crop(area)
        if cut == "slide":   # Cinema v3.0: optical directional whip-pan with velocity motion-blur
            from .skia_text import optical_whip_slide
            moving = optical_whip_slide(before, after, amount)
            frame.paste(moving, (left, top))
            return frame
        # "zoom": Cinema v3.0 5-tap radial optical lens zoom-blur transition
        from .skia_text import optical_zoom_transition
        frame.paste(optical_zoom_transition(before, after, amount), (left, top))
        return frame
    if cut == "dip":
        # Only the scene (picture and its text) goes dark; the header and the foot change quietly and the caption,
        # drawn afterwards, stays readable.
        frame = Image.blend(old, new, ease(amount))
        area = page_area()
        dark = Image.new("RGB", (W, area[3] - area[1]), "#07090c" if not style.grain else "#1c140b")
        depth = 0.55   # how dark the middle of the dip gets
        scene = (Image.blend(old.crop(area), dark, depth * ease(amount * 2)) if amount < 0.5
                 else Image.blend(new.crop(area), dark, depth * (1 - ease(amount * 2 - 1))))
        frame.paste(scene, area[:2])
        return frame
    if not style.grain:
        # "page" in the news frame: the new scene slides in from the right over the whole height, behind a red
        # edge and a soft shadow (the paper page turn below is too faint on the dark frame).
        offset = round(W * (1 - amount))
        frame = old.copy()
        if offset < W:
            frame.paste(new.crop((0, 0, W - offset, H)), (offset, 0))
        if offset > 0:
            shadow = slide_shadow()
            left = max(0, offset - shadow.width)
            frame.paste(shadow.crop((shadow.width - (offset - left), 0, shadow.width, H)), (left, 0),
                        shadow.crop((shadow.width - (offset - left), 0, shadow.width, H)))
            ImageDraw.Draw(frame).rectangle((offset, 0, min(W, offset + 9), H), fill=style.accent)
        return frame
    offset = round(W * (1 - amount))
    frame = old.copy()
    _, top, _, bottom = page_area()
    if offset < W:
        frame.paste(new.crop((0, top, W - offset, bottom)), (offset, top))
    if offset >= 48:
        shadow = page_shadow(bottom - top + 10)
        frame.paste(shadow, (offset - 48, max(0, top - 5)), shadow)
    return frame


def mix(first, second, share):
    """A colour between two "#rrggbb" colours: share 0 gives the first, 1 the second."""
    a, b = (tuple(int(colour[i:i + 2], 16) for i in (1, 3, 5)) for colour in (first, second))
    return "#" + "".join(f"{round(x + (y - x) * share):02x}" for x, y in zip(a, b))


def reading_weight(char):
    """About how long a character takes to say, in morae: a kanji about two, a digit more, a comma a short pause."""
    if char in "「」『』（）()・ 　":
        return 0.0
    if char in "、，":
        return 1.6
    if char in "。．！？!?…":
        return 0.8
    if char.isdigit():
        return 2.6
    if "\u4e00" <= char <= "\u9fff" or char == "々":
        return 2.0
    if char in "ゃゅょっぁぃぅぇぉャュョッァィゥェォ":
        return 0.4
    return 1.0


SWEEP = 44   # width of the soft edge between the spoken and the unspoken part of a caption


@lru_cache(maxsize=1)
def sweep_edge(height):
    return Image.linear_gradient("L").rotate(-90).resize((SWEEP, height), Image.Resampling.BILINEAR)


@lru_cache(maxsize=8)
def caption_art(caption, key):
    """A caption drawn twice, paler (not yet spoken) and in full ink (spoken), with the x of every character edge
    and the reading weight of every character, line by line. `key`: what the drawing depends on besides the text."""
    is_mag = style.layout == "magazine"
    contents = [r.rstrip("。、，") or r for r in caption.splitlines()] if is_mag else caption.splitlines()
    f_sz = MAG_CAPTION_SIZE if is_mag else CAPTION_SIZE
    face = (face_of("Sans", JIDAI_CAPTION, True) if style.layout == "jidai" else font(f_sz))
    while is_mag and f_sz > 42 and any(face.getlength(r) > 724 for r in contents):
        f_sz -= 2
        face = font(f_sz)
    step = 86 if is_mag else 83
    height = step * len(contents) + 26
    cx = MAG_SAFE_CX if is_mag else W / 2
    bg_mix = style.caption_box or style.background
    palettes = [
        (style.caption_text, style.accent) if is_mag else (mix(style.caption_text, bg_mix, 0.55), mix(style.accent, bg_mix, 0.55)),
        (style.caption_text, style.accent),
    ]
    layers = []
    for colour, accent_col in palettes:
        layer = Image.new("RGBA", (W, height + 4), (0, 0, 0, 0))
        draw = ImageDraw.Draw(layer)
        for line_index, line in enumerate(contents):
            if style.layout in ("full", "jidai"):   # a dark outline: it reads on the picture, and stands out
                draw.text((cx, 21 + step * line_index), line, font=face, fill=colour, anchor="mt",
                          stroke_width=6, stroke_fill=OUTLINE)
            elif is_mag:
                _draw_magazine_row(draw, cx, 18 + step * line_index, line, face, colour, accent_col, stroke_w=1)
            else:
                draw.text((cx, 21 + step * line_index), line, font=face, fill=colour, anchor="mt",
                          stroke_width=1, stroke_fill=colour)
        layers.append(layer)
    edges = [[cx - face.getlength(line) / 2 + face.getlength(line[:count]) for count in range(len(line) + 1)]
             for line in contents]
    weights = [[reading_weight(char) for char in line] for line in contents]
    return layers, edges, weights, height


def read_share(marks, moment):
    """How much of a caption's text the voice has read at `moment` (a share of the caption's time), from its
    marks (voice.Caption.marks: (share of the text, share of the time), in the order of the text)."""
    before = marks[0]
    if moment <= before[1]:
        return before[0]
    for mark in marks[1:]:
        if moment < mark[1]:
            return before[0] + (mark[0] - before[0]) * (moment - before[1]) / (mark[1] - before[1])
        before = mark
    return before[0]


def draw_spoken_caption(image, caption, age, span, marks=()):
    """The caption of "fx": text: all of it is there from the start (paler), and it darkens to full ink from left
    to right as the voice reads it: with `marks` at the real moment of every character (a touch ahead of the
    voice), else at about the pace of the reading (an estimate by character)."""
    (pale, full), edges, weights, height = caption_art(caption, (style.caption_text, style.accent, tuple(KEYWORDS), DISPLAY_FONT, style.layout))
    centre = caption_centre()
    amount = ease(age / CAPTION_IN) if age < CAPTION_IN else 1.0
    top = centre - height // 2 + round(14 * (1 - amount))
    if style.caption_box:
        box = Image.new("RGBA", (W, height + 4), (0, 0, 0, 0))
        ImageDraw.Draw(box).rounded_rectangle((69, 0, 1011, height), radius=19, fill=style.caption_box)
        box = faded(box, amount) if amount < 1 else box
        image.paste(box, (0, top), box)
    if marks:   # one unit a character: the marks count characters
        weights = [[1.0] * len(row) for row in weights]
        done = sum(map(len, weights)) * read_share(marks, (age + 0.06) / span)
    else:
        done = sum(map(sum, weights)) * clamp((age + 0.1) / max(0.3, span - 0.12), 0.0, 1.0)
    spoken = Image.new("L", pale.size, 0)
    step = 86 if style.layout == "magazine" else 83
    for line_index, (row_edges, row_weights) in enumerate(zip(edges, weights)):
        band = (step * line_index, step * (line_index + 1) + (30 if line_index == len(edges) - 1 else 0))
        row_total = sum(row_weights)
        if done >= row_total:
            spoken.paste(255, (0, band[0], W, band[1]))
        elif done > 0:
            passed, x = 0.0, row_edges[0]
            for index, weight in enumerate(row_weights):
                if passed + weight >= done:
                    share = (done - passed) / weight if weight else 1.0
                    x = row_edges[index] + (row_edges[index + 1] - row_edges[index]) * share
                    break
                passed += weight
            x = round(x)
            spoken.paste(255, (0, band[0], max(0, x - SWEEP // 2), band[1]))
            spoken.paste(sweep_edge(band[1] - band[0]), (x - SWEEP // 2, band[0]))
        done -= row_total
    if style.layout != "full":   # "full": nothing before the voice reaches it, the words come as they are spoken
        pale_layer = faded(pale, amount) if amount < 1 else pale
        image.paste(pale_layer, (0, top), pale_layer)
    ink = ImageChops.multiply(full.getchannel("A"), spoken)
    image.paste(full, (0, top), ink.point(lambda level: round(level * amount)) if amount < 1 else ink)


def draw_goods_caption(image, caption, age=1.0):
    """The "goods" caption: the line spoken on a yellow bar at the foot, which pops in when the line starts."""
    face = goods_font(46)
    rows = caption.splitlines()
    height = 40 + 62 * len(rows)
    bar = Image.new("RGBA", (960, height), (0, 0, 0, 0))
    draw = ImageDraw.Draw(bar)
    draw.rounded_rectangle((0, 0, 959, height - 1), 26, fill=style.caption_box)
    for number, row in enumerate(rows):
        draw.text((480, 20 + 62 * number + 31), row, font=face, fill=style.caption_text, anchor="mm")
    grow = overshoot(age / 0.3) if age < 0.3 else 1.0
    width, tall = max(2, round(960 * (0.9 + 0.1 * grow))), max(2, round(height * (0.9 + 0.1 * grow)))
    if (width, tall) != bar.size:
        bar = bar.resize((width, tall), Image.Resampling.BICUBIC)
    image.paste(bar, ((W - width) // 2, GOODS_CAPTION_Y - tall // 2), bar)


def marked_spans(row):
    """The row cut where the story's keywords stand: [(text, is_keyword)]."""
    spans, rest = [], row
    while rest:
        hits = [(rest.find(word), word) for word in KEYWORDS if word in rest]
        if not hits:
            spans.append((rest, False))
            break
        at, word = min(hits, key=lambda hit: (hit[0], -len(hit[1])))
        if at:
            spans.append((rest[:at], False))
        spans.append((word, True))
        rest = rest[at + len(word):]
    return spans


DAGASHI_ORDINALS = ("1つ目は", "2つ目は", "3つ目は", "4つ目は", "5つ目は", "１つ目は", "２つ目は", "３つ目は", "４つ目は")


def draw_marked_row(draw, y, row, face, fill, mark_fill, stroke, stroke_fill):
    """One centred row with the keywords in `mark_fill` (the outline first, then the letters, so that the outline
    of a coloured word never covers its neighbour)."""
    x = W / 2 - face.getlength(row) / 2
    extra = DAGASHI_ORDINALS if style.dagashi else ()
    if extra:
        global KEYWORDS
        saved = KEYWORDS
        KEYWORDS = tuple(sorted({*KEYWORDS, *extra}, key=len, reverse=True))
        spans = marked_spans(row)
        KEYWORDS = saved
    else:
        spans = marked_spans(row)
    # Every piece stands on the row's own line: `y` is the top of the whole row (as anchor "lt" puts it), and each
    # piece is drawn from the font's ascender line below it. Drawn with "lt" on its own, a piece that is only a
    # comma or a full stop after a keyword (「2021年」+「、」) would put its own small top at `y` and float up
    # like a ` or a °.
    top = y - face.getbbox(row, anchor="la")[1]
    place = []
    for words, keyword in spans:
        place.append((x, words, keyword))
        x += face.getlength(words)
    for x, words, _ in place:
        draw.text((x, top), words, font=face, fill=stroke_fill, anchor="la", stroke_width=stroke, stroke_fill=stroke_fill)
    for x, words, keyword in place:
        draw.text((x, top), words, font=face, fill=mark_fill if keyword else fill, anchor="la")


@lru_cache(maxsize=64)
def _cached_plain_caption_layer(style_sig: tuple, keywords_key: tuple, display_key: str,
                                fx_face: bool, caption: str) -> tuple[Image.Image, int]:
    rows = caption.splitlines()
    if style.layout == "kami":
        face, step, stroke, mark = face_of("Serif", KAMI_CAPTION, True), KAMI_CAPTION + 20, 7, "#ffffff"
    elif style.retro:   # "showa": white gothic, a heavy black outline, the keywords in yellow
        face, step, stroke, mark = face_of("Sans", SHOWA_CAPTION, True), SHOWA_CAPTION + 22, 9, SHOWA_YELLOW
    elif style.uchu:   # "uchu" & specialized uncovered frames: Sans for kagaku/yasei/okane/shoku/tabi/jintai, Serif for mukashi/jinja/edo
        fam = style.family if (style.kagaku or style.yasei or style.okane or style.shoku or style.tabi or style.jintai) else "Serif"
        cap_face = (mincho_font(UCHU_CAPTION) if (style.edo or style.jinja)
                    else tabi_font(UCHU_CAPTION) if (style.kagaku or style.tabi or style.jintai)
                    else shoku_font(UCHU_CAPTION) if style.shoku else face_of(fam, UCHU_CAPTION, True))
        cap_stroke = 8 if (style.shoku or style.jinja or style.tabi or style.jintai) else (7 if (fam == "Sans" or style.edo) else 6)
        face, step, stroke, mark = cap_face, UCHU_CAPTION + 22, cap_stroke, uchu_mark()
    else:
        face, step, stroke, mark = face_of("Serif", NAZO_CAPTION, True), NAZO_CAPTION + 22, 5, NAZO_ORANGE
    height = step * len(rows) + 20
    layer = Image.new("RGBA", (W, height + 36), (0, 0, 0, 0))
    draw = ImageDraw.Draw(layer)
    for index, row in enumerate(rows):
        draw_marked_row(draw, 10 + step * index, row, face, "#ffffff", mark, stroke, "#050505")
    if style.edo or style.shoku or style.jinja or style.tabi or style.jintai:
        layer = shadowed(layer, spread=7, strength=0.80 if (style.shoku or style.jinja or style.tabi or style.jintai) else 0.78, drop=4)
    return layer, height


def draw_plain_caption(image, caption, age=1.0):
    """"kami" and "nazo": the whole caption is there at once (the shorts these frames follow print each line whole):
    "kami" white with a heavy black outline, "nazo" white with a dark outline and its keywords in orange."""
    sig = (style.layout, style.family, style.retro, style.uchu, style.kagaku, style.yasei,
           style.okane, style.shoku, style.jinja, style.edo, style.tabi, style.jintai, style.mukashi,
           uchu_mark() if style.uchu else "")
    layer, height = _cached_plain_caption_layer(
        sig, tuple(KEYWORDS), str(DISPLAY_FONT or ""), bool(FX.get("face")), caption
    )
    amount = ease(age / 0.18) if age < 0.18 else 1.0
    shown = faded(layer, amount) if amount < 1 else layer
    image.paste(shown, (0, caption_centre() - height // 2), shown)


def draw_mochi_text(image, text_str, size=56, age=1.0):
    """"mochi": crisp bold black gothic rows on the white page under the 1:1 square, with keywords in vivid red."""
    rows = text_str.splitlines()
    step = size + 20
    height = step * len(rows) + 16
    layer = Image.new("RGBA", (W, height + 20), (0, 0, 0, 0))
    draw = ImageDraw.Draw(layer)
    face = face_of("Sans", size, True)
    for index, row in enumerate(rows):
        draw_marked_row(draw, 8 + step * index, row, face, "#111111", "#d11f1f", 1, "#111111")
    amount = ease(age / 0.18) if age < 0.18 else 1.0
    layer = faded(layer, amount) if amount < 1 else layer
    image.paste(layer, (0, 1545 - height // 2), layer)


KAGAKU_AUTO_NUM_RE = re.compile(
    r"(?:N700S|NASA|JAXA|第[0-9０-９一二三四五]+(?:位|の謎)"
    r"|(?:マッハ|マグニチュード|マイナス|時速|秒速|光速の?)\s*[0-9０-９,]+(?:[.,][0-9０-９]+)?(?:億|万|千|百)?(?:キロメートル|キロ|km/s|km|m/s|メートル|m|センチ|cm|ミリ|mm|％|%)?"
    r"|(?:マイナス|-|−|\+)?[0-9０-９,]+(?:[.,][0-9０-９]+)?(?:億|万|千|百|兆)?(?:秒後|分後|時間後|日後|年後|秒間|秒|分間|分|時間|日間|年間|年|km/s|km|キロメートル|キロ|m|メートル|cm|センチ|mm|ミリ|倍|度|℃|％|%|パーセント|G|g|グラム|ギガトン|メガトン|トン|hPa|気圧|光年|光日|万人|億人|人|階建て|円|枚|錠|粒|割|選|つ目|席|kHz|Hz))"
)

_ZU_DIAGRAM_PHOTO_RE = re.compile(r"(?:^|/|:)(?:chizu|kazu|sunpou|kurashi|bukka|madori|jintai|map|zu)[-_]|\.zu\.", re.I)


def _is_zu_diagram_photo(photo) -> bool:
    """True only for pixel-exact diagram cards (`kiroku_zu` / `jintai_zu`), never for photorealistic `shot_XX.mp4` scenes."""
    for attr in ("page", "url", "title"):
        val = getattr(photo, attr, "")
        if isinstance(val, str) and _ZU_DIAGRAM_PHOTO_RE.search(val):
            return True
    for holder in (getattr(photo, "clip", None), getattr(photo, "footage", None)):
        if holder is not None:
            p = str(getattr(holder, "path", "") or getattr(holder, "file", ""))
            if _ZU_DIAGRAM_PHOTO_RE.search(p):
                return True
    return False


def draw_kagaku_hud(frame: Image.Image, cfg: dict, scene_age: float, scene_span: float, moment: float) -> Image.Image:
    """Python-rendered viral science HUD overlays for Channel 2 ('kagaku'), strictly inside TikTok Safe-Zone (x < 888):
    - Live millisecond timer & slow-mo pill (`@basuragnews` 3.4M benchmark: `timer: [t0, t1]`, `prefix`, `badge`, `tag`)
    - Neon circular audio-spectrum / planetary radio visualizer (`@toshi_dense2` / `@yamakan.space` benchmark: `mode: 'spectrum'`)
    - Dashed vector physics data callout (`@skeleton.teacher.543` benchmark: `callout`, `xy: [fx, fy]`)"""
    overlay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    draw = ImageDraw.Draw(overlay)
    f_small = tabi_font(26)
    f_badge = tabi_font(25)
    f_timer = tabi_font(56)
    f_call = tabi_font(28)
    progress = clamp(scene_age / max(0.2, scene_span), 0.0, 1.0)

    # 1. Neon Circular Audio-Spectrum Visualizer (for NASA space/planetary audio & deep-sea sonar mysteries)
    if cfg.get("mode") == "spectrum":
        cx, cy = KAGAKU_SAFE_CX, int(cfg.get("cy", 812))
        base_r = int(cfg.get("radius", 148))
        col_hex = str(cfg.get("color") or "#38bdf8")
        c_rgb = ImageColor.getrgb(col_hex)
        glow_layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        gdraw = ImageDraw.Draw(glow_layer)
        gdraw.ellipse((cx - base_r - 12, cy - base_r - 12, cx + base_r + 12, cy + base_r + 12),
                      outline=c_rgb + (90,), width=4)
        gdraw.ellipse((cx - base_r + 22, cy - base_r + 22, cx + base_r - 22, cy + base_r - 22),
                      outline=c_rgb + (135,), width=2)
        n_bars = 64
        for i in range(n_bars):
            ang = (2.0 * math.pi * i) / n_bars - math.pi / 2.0
            wave1 = 0.55 + 0.45 * math.sin(moment * 7.4 + i * 0.42)
            wave2 = 0.50 + 0.50 * math.cos(moment * 11.3 - i * 0.71)
            env = 0.45 + 0.55 * abs(math.sin(i * math.pi / (n_bars / 2.0)))
            bar_len = round(14 + 64 * wave1 * wave2 * env)
            r0 = base_r + 4
            r1 = r0 + bar_len
            x0, y0 = cx + math.cos(ang) * r0, cy + math.sin(ang) * r0
            x1, y1 = cx + math.cos(ang) * r1, cy + math.sin(ang) * r1
            gdraw.line((x0, y0, x1, y1), fill=c_rgb + (185,), width=6)
            draw.line((x0, y0, x1, y1), fill=(225, 250, 255, 240) if bar_len > 48 else c_rgb + (235,), width=4)
        overlay = Image.alpha_composite(glow_layer.filter(ImageFilter.GaussianBlur(7)), overlay)
        draw = ImageDraw.Draw(overlay)
        draw.ellipse((cx - base_r + 22, cy - base_r + 22, cx + base_r - 22, cy + base_r - 22),
                     fill=(3, 8, 22, 148), outline=c_rgb + (195,), width=2)
        freq_lbl = str(cfg.get("freq") or "NASA AUDIO // REC")
        draw.text((cx, cy - 14), "● AUDIO WAVE", font=f_badge, fill="#ffe14d", anchor="mm")
        draw.text((cx, cy + 20), freq_lbl, font=f_small, fill="#e0f2fe", anchor="mm")

    # 2. Live Millisecond Telemetry Clock + Slow-Mo Badge (@basuragnews 3.4M style, top-left of visual stage)
    timer_rng = cfg.get("timer")
    tag_txt = str(cfg.get("tag") or "").strip()
    badge_txt = str(cfg.get("badge") or "").strip()
    prefix_txt = str(cfg.get("prefix") or "").strip()
    hud_x, hud_y = 40, 416
    if isinstance(timer_rng, (list, tuple)) and len(timer_rng) == 2:
        t0, t1 = float(timer_rng[0]), float(timer_rng[1])
        cur_t = t0 + (t1 - t0) * progress
        mins = int(abs(cur_t)) // 60
        secs = abs(cur_t) - mins * 60
        clock_s = f"{'-' if cur_t < 0 else ''}{mins}:{secs:06.3f}"
        card_w = 456
        card_h = 128 if tag_txt else 98
        draw.rounded_rectangle((hud_x, hud_y, hud_x + card_w, hud_y + card_h), radius=16,
                               fill=(4, 10, 24, 186), outline=(56, 189, 248, 165), width=2)
        if prefix_txt:
            draw.text((hud_x + 18, hud_y + 12), prefix_txt, font=f_badge, fill="#7ef9ff", anchor="lt")
        if badge_txt:
            bw = round(f_badge.getlength(badge_txt)) + 26
            bx0 = hud_x + card_w - bw - 14
            draw.rounded_rectangle((bx0, hud_y + 10, bx0 + bw, hud_y + 42), radius=10,
                                   fill=(255, 225, 77, 228))
            draw.text((bx0 + bw // 2, hud_y + 26), badge_txt, font=f_badge, fill="#050811", anchor="mm")
        draw.text((hud_x + 18, hud_y + 38), clock_s, font=f_timer, fill="#ffffff", anchor="lt",
                  stroke_width=5, stroke_fill="#03050a")
        if tag_txt:
            t_fit, _ = fit(tag_txt, card_w - 32, 24, 1, smallest=19)
            draw.text((hud_x + 18, hud_y + 98), t_fit, font=tabi_font(22), fill="#ffe14d", anchor="lt")
    elif tag_txt:
        tw = min(560, round(f_small.getlength(tag_txt)) + 44)
        draw.rounded_rectangle((hud_x, hud_y, hud_x + tw, hud_y + 48), radius=13,
                               fill=(4, 10, 24, 192), outline=(56, 189, 248, 170), width=2)
        draw.ellipse((hud_x + 14, hud_y + 17, hud_x + 28, hud_y + 31), fill=(255, 225, 77, 240))
        t_fit, _ = fit(tag_txt, tw - 46, 26, 1, smallest=20)
        draw.text((hud_x + 36, hud_y + 24), t_fit, font=f_small, fill="#f8fafc", anchor="lm")

    # 3. Physics Vector Target Callout (@skeleton.teacher.543 / @basuragnews floating measurement tag)
    callout_txt = str(cfg.get("callout") or "").strip()
    if callout_txt:
        xy = cfg.get("xy") if isinstance(cfg.get("xy"), (list, tuple)) and len(cfg.get("xy")) == 2 else (0.48, 0.56)
        tx = int(clamp(float(xy[0]), 0.12, 0.76) * W)
        ty = int(clamp(float(xy[1]), 0.30, 0.62) * H)
        cw = min(440, round(f_call.getlength(callout_txt)) + 36)
        ch = 52
        bx0 = min(KAGAKU_SAFE_RIGHT - cw, max(44, tx + 34 if tx < 470 else tx - cw - 34))
        by0 = min(1140, max(565, ty - 68))
        anchor_x = bx0 if bx0 > tx else bx0 + cw
        anchor_y = by0 + ch // 2
        # Dashed telemetry leader line + target ring
        steps = 9
        for s_i in range(0, steps, 2):
            p0, p1 = s_i / steps, min(1.0, (s_i + 1) / steps)
            lx0, ly0 = tx + (anchor_x - tx) * p0, ty + (anchor_y - ty) * p0
            lx1, ly1 = tx + (anchor_x - tx) * p1, ty + (anchor_y - ty) * p1
            draw.line((lx0, ly0, lx1, ly1), fill=(255, 225, 77, 220), width=3)
        draw.ellipse((tx - 16, ty - 16, tx + 16, ty + 16), outline=(255, 225, 77, 235), width=3)
        draw.ellipse((tx - 5, ty - 5, tx + 5, ty + 5), fill=(56, 189, 248, 255))
        draw.rounded_rectangle((bx0, by0, bx0 + cw, by0 + ch), radius=13,
                               fill=(6, 14, 30, 214), outline=(255, 225, 77, 210), width=2)
        c_fit, _ = fit(callout_txt, cw - 24, 28, 1, smallest=21)
        draw.text((bx0 + cw // 2, by0 + ch // 2), c_fit, font=f_call, fill="#ffe14d", anchor="mm")

    out = frame.convert("RGBA")
    out.alpha_composite(overlay)
    return out.convert("RGB")


def _clean_2tier_palette():
    if getattr(style, "rekishi", False):
        from .rekishi import rekishi_caption_chunks
        return rekishi_caption_chunks(line)
    if style.jintai:
        return "jintai", (6, 18, 24, 198), (79, 240, 200, 145), (153, 246, 228, 170), "#4ff0c8"
    if style.tabi:
        return "tabi", (7, 15, 28, 198), (125, 211, 252, 145), (186, 230, 253, 170), "#ffd166"
    if style.shoku:
        return "shoku", (18, 11, 7, 202), (255, 183, 3, 155), (255, 224, 130, 170), "#ffb703"
    if style.jinja:
        return "jinja", (15, 9, 7, 202), (255, 207, 86, 155), (255, 228, 158, 170), "#ffcf56"
    if style.edo:
        return "edo", (14, 10, 8, 202), (242, 193, 78, 155), (245, 215, 142, 170), "#f2c14e"
    return "kagaku", (4, 9, 22, 196), (56, 189, 248, 138), (165, 243, 252, 175), "#ffe14d"


_SCENE_HAS_RIBBON = False


@lru_cache(maxsize=160)
def _kagaku_caption_layers(style_key: str, keywords_key: tuple, caption: str) -> tuple[Image.Image, Image.Image, Image.Image, list[list[float]], int]:
    """Pre-render Safe-Zone (backdrop_plate, pale_text, active_text, char_x_edges, box_height) (`cx = 486` on kagaku/jintai so `x < 888`)."""
    _, bg_rgba, border_rgba, shine_rgba, mark_hex = _clean_2tier_palette()
    is_k2 = style_key in ("kagaku", "jintai", "edo", "shoku", "jinja", "tabi")
    rows = [r for r in caption.splitlines() if r.strip()] or [""]
    cap_size = 60 if is_k2 else 56
    max_row_w = 692 if is_k2 else 736
    min_cap = 44 if is_k2 else 42
    face = _clean_2tier_font(cap_size)
    while cap_size > min_cap and any(face.getlength(r) > max_row_w for r in rows):
        cap_size -= 2
        face = _clean_2tier_font(cap_size)
    step = cap_size + 15
    pad_y = 16
    box_h = step * len(rows) + pad_y * 2 - 12
    max_w = max((round(face.getlength(r)) for r in rows), default=200)
    pill_cap = 750 if is_k2 else 792
    pill_w = min(pill_cap, max(310, max_w + (54 if is_k2 else 56)))
    box_cx = float(KAGAKU_SAFE_CX) if is_k2 else (W / 2.0)
    px0 = round(box_cx - pill_w / 2.0)

    plate = Image.new("RGBA", (W, box_h + 28), (0, 0, 0, 0))
    pdraw = ImageDraw.Draw(plate)
    pdraw.rounded_rectangle((px0, 8, px0 + pill_w, 8 + box_h), radius=22, fill=bg_rgba,
                            outline=border_rgba, width=2)
    pdraw.line((px0 + 24, 9, px0 + pill_w - 24, 9), fill=shine_rgba, width=2)
    plate = plate.filter(ImageFilter.GaussianBlur(0.35))

    auto_nums = tuple(m.group(0) for r in rows for m in KAGAKU_AUTO_NUM_RE.finditer(r))
    merged_kw = tuple(sorted({*keywords_key, *auto_nums}, key=len, reverse=True))

    pale = Image.new("RGBA", (W, box_h + 28), (0, 0, 0, 0))
    full = Image.new("RGBA", (W, box_h + 28), (0, 0, 0, 0))
    d_pale = ImageDraw.Draw(pale)
    d_full = ImageDraw.Draw(full)
    edges_all: list[list[float]] = []

    global KEYWORDS
    saved_kw = KEYWORDS
    KEYWORDS = merged_kw
    try:
        for idx, row in enumerate(rows):
            y = 8 + pad_y + idx * step
            x0 = box_cx - face.getlength(row) / 2.0
            char_edges = [x0]
            acc = ""
            for ch in row:
                acc += ch
                char_edges.append(x0 + face.getlength(acc))
            edges_all.append(char_edges)
            top = y - face.getbbox(row, anchor="la")[1]
            spans = marked_spans(row)
            cur_x = x0
            places = []
            for seg_w, is_kw in spans:
                places.append((cur_x, seg_w, is_kw))
                cur_x += face.getlength(seg_w)
            for sx, seg_w, _ in places:
                d_pale.text((sx, top), seg_w, font=face, fill="#03050a", anchor="la", stroke_width=8, stroke_fill="#03050a")
                d_full.text((sx, top), seg_w, font=face, fill="#03050a", anchor="la", stroke_width=8, stroke_fill="#03050a")
            for sx, seg_w, is_kw in places:
                d_pale.text((sx, top), seg_w, font=face, fill="#cbd5e1", anchor="la")
                d_full.text((sx, top), seg_w, font=face, fill=mark_hex if is_kw else "#ffffff", anchor="la")
    finally:
        KEYWORDS = saved_kw

    full = shadowed(full, spread=6, strength=0.72, drop=4)
    return plate, pale, full, edges_all, box_h


def draw_kagaku_caption(image, caption, age=1.0, span=None, marks=()):
    """Crisp centered glass-box HUD caption with mora-level karaoke sweep and automatic number/keyword highlights."""
    skey, *_ = _clean_2tier_palette()
    plate, pale, full, edges, box_h = _kagaku_caption_layers(skey, tuple(KEYWORDS), caption)
    amount = ease(age / 0.14) if age < 0.14 else 1.0
    cy_target = 1288 if _SCENE_HAS_RIBBON else KAGAKU_CAPTION_Y
    max_bot = 1380 if _SCENE_HAS_RIBBON else 1456
    top = min(max_bot - box_h, cy_target - (box_h + 16) // 2 + round(10 * (1.0 - amount)))

    p_layer = faded(plate, amount) if amount < 1.0 else plate
    image.paste(p_layer, (0, top), p_layer)

    if not span or not FX.get("text"):
        f_layer = faded(full, amount) if amount < 1.0 else full
        image.paste(f_layer, (0, top), f_layer)
        return

    pale_layer = faded(pale, amount) if amount < 1.0 else pale
    image.paste(pale_layer, (0, top), pale_layer)

    total_chars = sum(max(0, len(r) - 1) for r in edges)
    if total_chars <= 0:
        return
    if marks:
        done = total_chars * read_share(marks, (age + 0.06) / max(0.15, span))
    else:
        done = total_chars * clamp((age + 0.08) / max(0.25, span - 0.10), 0.0, 1.0)

    mask = Image.new("L", full.size, 0)
    band_step = 84
    for r_idx, row_edges in enumerate(edges):
        n_ch = max(0, len(row_edges) - 1)
        y0 = 0 if r_idx == 0 else (20 + r_idx * band_step)
        y1 = full.height if r_idx == len(edges) - 1 else (20 + (r_idx + 1) * band_step)
        if done >= n_ch:
            mask.paste(255, (0, y0, W, y1))
        elif done > 0 and n_ch > 0:
            whole = min(int(done), n_ch - 1)
            frac = done - whole
            x = round(row_edges[whole] + (row_edges[whole + 1] - row_edges[whole]) * frac)
            mask.paste(255, (0, y0, max(0, x - SWEEP // 2), y1))
            mask.paste(sweep_edge(y1 - y0), (x - SWEEP // 2, y0))
        done -= n_ch
    ink = ImageChops.multiply(full.getchannel("A"), mask)
    if amount < 1.0:
        ink = ink.point(lambda v: round(v * amount))
    image.paste(full, (0, top), ink)


_KAGAKU_EERIE_RE = re.compile(
    r"謎|異常|不自然|未解明|説明がつかない|偶然|空洞|鳴り響|釣鐘|鐘のよう|常識|消え|衝突|激突|崩壊|爆発|"
    r"恐怖|不気味|禁断|秘密|なぜ|どうして|まさか|永遠に|一度も|二度と|監視|人工物|？|\?"
)


@lru_cache(maxsize=256)
def _kagaku_v4_punch_layer(caption: str, keywords_key: tuple, force_eerie: bool = False) -> tuple[Image.Image, int]:
    """Pre-render minimalist center-stage punch typography (@holermen 5.4M benchmark):
    - No glass box, dead-centered `cx = 540` with `max_row_w <= 696` (`x = 192..888 < 920` TikTok Safe-Zone).
    - Eerie/Mystery beats: solid pitch-black core glyphs surrounded by an intense crimson-red neon outer glow.
    - Factual/Number beats: crisp pure white MPLUS1p-Black with heavy black stroke & cyber-gold `#ffe14d` numbers."""
    rows = [r.strip().rstrip("。、，") or r.strip() for r in caption.splitlines() if r.strip()] or [""]
    longest = max((len(r) for r in rows), default=1)
    size = 78 if longest <= 8 else (74 if longest <= 10 else 68)
    max_row_w = 668
    face = tabi_font(size)
    while size > 48 and any(face.getlength(r) > max_row_w for r in rows):
        size -= 2
        face = tabi_font(size)
    step = size + 22
    pad = 44
    box_h = step * len(rows) + pad * 2
    eerie = force_eerie or bool(_KAGAKU_EERIE_RE.search(caption))
    cx = W / 2.0

    if eerie:
        glow_wide = Image.new("RGBA", (W, box_h), (0, 0, 0, 0))
        glow_hot = Image.new("RGBA", (W, box_h), (0, 0, 0, 0))
        core = Image.new("RGBA", (W, box_h), (0, 0, 0, 0))
        dw = ImageDraw.Draw(glow_wide)
        dh = ImageDraw.Draw(glow_hot)
        dc = ImageDraw.Draw(core)
        for idx, row in enumerate(rows):
            ry = pad + idx * step
            dw.text((cx, ry), row, font=face, fill="#ff101e", anchor="mt", stroke_width=20, stroke_fill="#e60815")
            dh.text((cx, ry), row, font=face, fill="#ff424e", anchor="mt", stroke_width=9, stroke_fill="#ff2634")
            dc.text((cx, ry), row, font=face, fill="#050508", anchor="mt")
        aura = glow_wide.filter(ImageFilter.GaussianBlur(13))
        # Boost outer crimson aura so black glyphs read razor-sharp even over pitch-black deep space
        r_ch, g_ch, b_ch, a_ch = aura.split()
        aura = Image.merge("RGBA", (r_ch, g_ch, b_ch, a_ch.point(lambda v: min(255, round(v * 1.55)))))
        rim = glow_hot.filter(ImageFilter.GaussianBlur(1.5))
        out = Image.alpha_composite(aura, rim)
        out = Image.alpha_composite(out, core)
        return out, box_h

    auto_nums = tuple(m.group(0) for r in rows for m in KAGAKU_AUTO_NUM_RE.finditer(r))
    merged_kw = tuple(sorted({*keywords_key, *auto_nums}, key=len, reverse=True))
    layer = Image.new("RGBA", (W, box_h), (0, 0, 0, 0))
    draw = ImageDraw.Draw(layer)
    stroke_w = max(9, round(size * 0.145))
    global KEYWORDS
    saved_kw = KEYWORDS
    KEYWORDS = merged_kw
    try:
        for idx, row in enumerate(rows):
            ry = pad + idx * step
            rx0 = cx - face.getlength(row) / 2.0
            rtop = ry - face.getbbox(row, anchor="la")[1]
            spans = marked_spans(row)
            cur_x = rx0
            places = []
            for seg_w, is_kw in spans:
                places.append((cur_x, seg_w, is_kw))
                cur_x += face.getlength(seg_w)
            for sx, seg_w, _ in places:
                draw.text((sx, rtop), seg_w, font=face, fill="#000000", anchor="la",
                          stroke_width=stroke_w, stroke_fill="#000000")
            for sx, seg_w, is_kw in places:
                draw.text((sx, rtop), seg_w, font=face, fill="#ffe14d" if is_kw else "#ffffff", anchor="la")
    finally:
        KEYWORDS = saved_kw
    out = shadowed(layer, spread=9, strength=0.88, drop=5)
    return out, box_h


def draw_kagaku_v4_punch(image: Image.Image, caption: str, age: float = 1.0, span=None, hook: bool = False):
    """Draw a single centered high-impact punch beat on Channel 2 ('kagaku' v4.0), completely free of boxes or clutter."""
    text_clean = _kagaku_v4_wrap_beat(caption) if ("\n" not in caption and len(caption) > 12) else caption
    art, box_h = _kagaku_v4_punch_layer(text_clean, tuple(KEYWORDS), force_eerie=hook)
    cy = 1020
    if age < 0.075:
        u = clamp(age / 0.075, 0.0, 1.0)
        sc = 1.06 - 0.06 * ease(u)
        sw, sh = max(2, round(W * sc)), max(2, round(box_h * sc))
        scaled = art.resize((sw, sh), Image.Resampling.BILINEAR)
        if u < 0.85:
            scaled = faded(scaled, 0.55 + 0.45 * (u / 0.85))
        px = (W - sw) // 2
        py = round(cy - sh / 2)
        image.paste(scaled, (px, py), scaled)
        return
    top = round(cy - box_h / 2)
    image.paste(art, (0, top), art)


def draw_kagaku_v4_cover(base_frame: Image.Image, release, beats) -> Image.Image:
    """High-CTR Japanese TikTok Search/Profile Cover for Channel 2 ('kagaku' v4.0):
    Massive 2-3 row centered title (92-112px) with blazing crimson-red glow over a high-contrast cosmic backdrop."""
    cover = ImageEnhance.Contrast(ImageEnhance.Brightness(base_frame.convert("RGB")).enhance(0.84)).enhance(1.12)
    raw_title = (getattr(release, "masthead", "") or "").strip()
    if not raw_title:
        t_src = (getattr(release, "title", "") or (beats[0].value if beats else "")).strip()
        t_src = t_src.split("—")[0].strip()
        if "…" in t_src:
            parts = [p.strip() for p in t_src.split("…") if p.strip()]
            t_src = min(parts, key=lambda p: abs(len(p) - 20))
        words, _ = fit(t_src, 840, 96, 3, smallest=62)
        raw_title = words
    rows = [r.strip() for r in raw_title.splitlines() if r.strip()][:3]
    size = 104 if max((len(r) for r in rows), default=1) <= 7 else 92
    face = tabi_font(size)
    while size > 56 and any(face.getlength(r) > 736 for r in rows):
        size -= 2
        face = tabi_font(size)
    step = size + 26
    block_h = step * len(rows)
    y0 = round(900 - block_h / 2)
    cx = W / 2.0

    veil = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    vdraw = ImageDraw.Draw(veil)
    vdraw.ellipse((40, y0 - 130, W - 40, y0 + block_h + 130), fill=(2, 4, 12, 148))
    veil = veil.filter(ImageFilter.GaussianBlur(56))

    glow_w = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    glow_h = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    core = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    dw, dh, dc = ImageDraw.Draw(glow_w), ImageDraw.Draw(glow_h), ImageDraw.Draw(core)
    for idx, row in enumerate(rows):
        ry = y0 + idx * step
        is_gold_row = idx == len(rows) - 1 and bool(re.search(r"選|月|地球|太陽|NASA|[0-9０-９]", row))
        if is_gold_row:
            dw.text((cx, ry), row, font=face, fill="#ff1a24", anchor="mt", stroke_width=22, stroke_fill="#990008")
            dh.text((cx, ry), row, font=face, fill="#000000", anchor="mt", stroke_width=13, stroke_fill="#000000")
            dc.text((cx, ry), row, font=face, fill="#ffe14d", anchor="mt")
        else:
            dw.text((cx, ry), row, font=face, fill="#ff101e", anchor="mt", stroke_width=24, stroke_fill="#e60815")
            dh.text((cx, ry), row, font=face, fill="#ff424e", anchor="mt", stroke_width=10, stroke_fill="#ff2634")
            dc.text((cx, ry), row, font=face, fill="#050508", anchor="mt")
    aura = glow_w.filter(ImageFilter.GaussianBlur(16))
    r_c, g_c, b_c, a_c = aura.split()
    aura = Image.merge("RGBA", (r_c, g_c, b_c, a_c.point(lambda v: min(255, round(v * 1.6)))))
    out = cover.convert("RGBA")
    out.alpha_composite(veil)
    out.alpha_composite(aura)
    out.alpha_composite(glow_h.filter(ImageFilter.GaussianBlur(1.2)))
    out.alpha_composite(core)
    return out.convert("RGB")


_JINTAI_DANGER_RE = re.compile(
    r"強制終了|強制シャットダウン|気絶|危険|要注意|警告|異常|病気|限界|破壊|酸欠|麻痺|ブレーキ異常|負債|崩壊"
)


def _jintai_v4_hook_rows(release, beat=None) -> tuple[str, str]:
    """Extract 2-tier @buzzskeleton Curiosity Hook rows (Row 1 red symptom pill, Row 2 yellow mystery/diagnosis strip)."""
    mh = (getattr(release, "masthead", "") or "").strip()
    if mh and "\n" in mh:
        r_list = [r.strip() for r in mh.splitlines() if r.strip()]
        if len(r_list) >= 2:
            return r_list[0], r_list[1]
    src = mh or (getattr(release, "title", "") or (beat.value if beat else "")).strip()
    src = src.split("—")[0].strip()
    if "…" in src:
        p0, _, p1 = src.partition("…")
        if p0.strip() and p1.strip():
            return p0.strip()[:16], p1.strip()[:17]
    w, _ = fit(src, 680, 48, 2, smallest=34)
    rs = [r.strip() for r in w.splitlines() if r.strip()]
    return (rs[0], rs[1]) if len(rs) >= 2 else (rs[0] if rs else "体の不思議", "実は体内で起きているサイン")


def draw_jintai_v4_hook_banner(frame: Image.Image, release, beat=None, y_top: int = 198, alpha: float = 1.0) -> Image.Image:
    """Draw @buzzskeleton 1:1 high-impact 2-tier top hook banner:
    - Row 1: Sharp Vivid-Red rectangular block (#f2352b) with heavy Ink-Black Gothic text (tabi_font 74px)
    - Row 2: Wide Solid Dark-Navy rectangular bar spanning ~86-90% width with giant Vivid-Yellow #ffe02e Gothic text (72px)."""
    if alpha <= 0.01:
        return frame
    row1, row2 = _jintai_v4_hook_rows(release, beat)
    row1 = re.sub(r"[、，。]", "", row1).strip()
    row2 = re.sub(r"[、，。]", "", row2).strip()
    overlay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    cx = W // 2

    # Row 1: Sharp Vivid Red block (#f2352b) + Heavy Black Gothic text (#0b0d13), matching @buzzskeleton Column 1
    # Note: zero extra stroke on MPLUS1p-Black so dense Kanji (e.g. 寝/鬱/驚) stay razor-sharp instead of crushing into ink blobs.
    sz1 = 74
    f1 = tabi_font(sz1)
    while sz1 > 44 and f1.getlength(row1) > 820:
        sz1 -= 2
        f1 = tabi_font(sz1)
    w1 = round(f1.getlength(row1)) + 52
    h1 = sz1 + 32
    x1_0 = cx - w1 // 2

    # Row 2: Wide Solid Dark bar + Giant Vivid Yellow #ffe02e Gothic text (~83% of 1080px frame width, clean 92px side margins)
    sz2 = 72
    f2 = tabi_font(sz2)
    while sz2 > 44 and f2.getlength(row2) > 844:
        sz2 -= 2
        f2 = tabi_font(sz2)
    w2 = round(f2.getlength(row2)) + 52
    h2 = sz2 + 32
    y2 = y_top + h1 + 10
    x2_0 = cx - w2 // 2

    sh_layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    sdraw = ImageDraw.Draw(sh_layer)
    sdraw.rounded_rectangle((x1_0, y_top + 6, x1_0 + w1, y_top + h1 + 6), radius=5, fill=(0, 0, 0, 185))
    sdraw.rounded_rectangle((x2_0, y2 + 6, x2_0 + w2, y2 + h2 + 6), radius=5, fill=(0, 0, 0, 195))
    overlay = Image.alpha_composite(overlay, sh_layer.filter(ImageFilter.GaussianBlur(9)))
    draw = ImageDraw.Draw(overlay)

    draw.rounded_rectangle((x1_0, y_top, x1_0 + w1, y_top + h1), radius=5, fill=(242, 53, 43, 252))
    draw.text((cx, y_top + h1 // 2), row1, font=f1, fill="#0b0d13", anchor="mm")

    draw.rounded_rectangle((x2_0, y2, x2_0 + w2, y2 + h2), radius=5, fill=(6, 12, 24, 238))
    draw.text((cx, y2 + h2 // 2), row2, font=f2, fill="#ffe02e", anchor="mm", stroke_width=5, stroke_fill="#000000")

    if alpha < 0.999:
        overlay = faded(overlay, alpha)
    out = frame.convert("RGBA")
    out.alpha_composite(overlay)
    return out.convert("RGB")


@lru_cache(maxsize=256)
def _jintai_v4_sub_layer(caption: str, keywords_key: tuple) -> tuple[Image.Image, int]:
    """Pre-render @buzzskeleton 1-line giant sticker subtitle (MPLUSRounded1c-ExtraBold 74-84px, chunky 16-18px black sticker
    outline, punctuation stripped, cx = 540 Safe-Zone x < 918 including stroke+shadow, bio-yellow numbers/ratios & coral-red alert terms)."""
    cleaned = re.sub(r"[、，。]", "", caption).strip() or caption.strip()
    if "\n" not in cleaned and len(cleaned) > 14:
        cleaned = _kagaku_v4_wrap_beat(cleaned, max_px=674)
    rows = [r.strip() for r in cleaned.splitlines() if r.strip()] or [""]
    longest = max((len(r) for r in rows), default=1)
    if len(rows) == 1:
        size = 84 if longest <= 8 else (78 if longest <= 10 else (74 if longest <= 12 else 68))
    else:
        size = 68 if longest <= 10 else 62
    # Reserve ~33px per side for chunky 14-18px sticker stroke + 10px drop-shadow blur so outer bbox stays strictly < 918 (< 920 Share icon!)
    max_row_w = 674
    face = shoku_font(size)
    while size > 46 and any(face.getlength(r) > max_row_w for r in rows):
        size -= 2
        face = shoku_font(size)
    step = size + 20
    pad = 42
    box_h = step * len(rows) + pad * 2
    cx = W / 2.0

    auto_nums = tuple(m.group(0) for r in rows for m in KAGAKU_AUTO_NUM_RE.finditer(r))
    danger_hits = tuple(m.group(0) for r in rows for m in _JINTAI_DANGER_RE.finditer(r))
    merged_kw = tuple(sorted({*keywords_key, *auto_nums, *danger_hits}, key=len, reverse=True))

    layer = Image.new("RGBA", (W, box_h), (0, 0, 0, 0))
    draw = ImageDraw.Draw(layer)
    stroke_w = max(14, round(size * 0.21))
    global KEYWORDS
    saved_kw = KEYWORDS
    KEYWORDS = merged_kw
    try:
        for idx, row in enumerate(rows):
            ry = pad + idx * step
            rx0 = cx - face.getlength(row) / 2.0
            rtop = ry - face.getbbox(row, anchor="la")[1]
            spans = marked_spans(row)
            cur_x = rx0
            places = []
            for seg_w, is_kw in spans:
                places.append((cur_x, seg_w, is_kw))
                cur_x += face.getlength(seg_w)
            for sx, seg_w, _ in places:
                draw.text((sx, rtop), seg_w, font=face, fill="#000000", anchor="la",
                          stroke_width=stroke_w, stroke_fill="#000000")
            for sx, seg_w, is_kw in places:
                if is_kw and _JINTAI_DANGER_RE.search(seg_w):
                    col = "#ff4d5e"
                elif is_kw:
                    col = "#ffe02e"
                else:
                    col = "#ffffff"
                draw.text((sx, rtop), seg_w, font=face, fill=col, anchor="la")
    finally:
        KEYWORDS = saved_kw
    out = shadowed(layer, spread=10, strength=0.90, drop=5)
    return out, box_h


def draw_jintai_v4_subtitle(image: Image.Image, caption: str, age: float = 1.0):
    """Draw clean centered 1-line giant sticker subtitle for Channel 3 ('jintai' v4.1) at cy = 1382 (~72% height, matching @buzzskeleton 1:1 while staying < 1480 Safe-Zone and leaving 3D heart/organs completely clear)."""
    art, box_h = _jintai_v4_sub_layer(caption, tuple(KEYWORDS))
    cy = 1382
    if age < 0.07:
        u = clamp(age / 0.07, 0.0, 1.0)
        sc = 1.05 - 0.05 * ease(u)
        sw, sh = max(2, round(W * sc)), max(2, round(box_h * sc))
        scaled = art.resize((sw, sh), Image.Resampling.BILINEAR)
        image.paste(scaled, ((W - sw) // 2, round(cy - sh / 2)), scaled)
        return
    image.paste(art, (0, round(cy - box_h / 2)), art)


@lru_cache(maxsize=2)
def _jintai_v4_foot_veil() -> Image.Image:
    """Silky dark-slate (#040812) lower vignette (y = 1080..1920) for Channel 3 ('jintai' v4.2):
    leaves 100% of the upper/middle 3D organ stage (y = 0..1080) crystal-clear while softly dissolving lower torso/rib edges
    behind the cy = 1382 1-line sticker subtitle."""
    veil = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    px = veil.load()
    y0, y1 = 1080, 1360
    for y in range(y0, H):
        if y <= y1:
            u = (y - y0) / float(y1 - y0)
            a = round(188 * (u * u * (3.0 - 2.0 * u)))
        else:
            u2 = min(1.0, (y - y1) / float(H - y1))
            a = round(188 + 42 * u2)
        row_px = (4, 8, 18, a)
        for x in range(W):
            px[x, y] = row_px
    return veil


def draw_jintai_v4_cover(base_frame: Image.Image, release, beats) -> Image.Image:
    """High-CTR @buzzskeleton-style TikTok Cover for Channel 3 ('jintai' v4.1):
    Vivid close-up 3D Glass Anatomy focal frame + giant 2-tier Curiosity Hook Banner at top + 1-line sticker hook at bottom."""
    cov = ImageEnhance.Contrast(ImageEnhance.Color(base_frame.convert("RGB")).enhance(1.08)).enhance(1.06)
    veil = _jintai_v4_foot_veil()
    cov.paste(veil, (0, 0), veil)
    cov = draw_jintai_v4_hook_banner(cov, release, beats[0] if beats else None, y_top=198, alpha=1.0)
    if beats and beats[0].lines:
        first_c = caption_chunks(beats[0].lines[0])[0]
        draw_jintai_v4_subtitle(cov, first_c, age=1.0)
    return cov


_EDO_DANGER_RE = re.compile(
    r"重罪|死罪|処刑|命を落とす|禁止|猛毒|危険|地獄|極刑|罠|追放|島流し|獄門|打ち首|火あぶり|入墨|連座|火気厳禁|厳禁|切腹"
)


def draw_edo_v4_hook_banner(frame: Image.Image, release, beat=None, y_top: int = 198, alpha: float = 1.0) -> Image.Image:
    """Centered (cx=540, x < 914) Edo Woodblock Emaki Opening Header shown ONLY on cover.jpg & Scene 1 (0..~4s)."""
    if alpha <= 0.01:
        return frame
    mh = (getattr(release, "masthead", "") or "").strip()
    if mh and "\n" in mh:
        r_list = [r.strip().rstrip("。、") for r in mh.splitlines() if r.strip()]
        row1, row2 = r_list[0], r_list[1] if len(r_list) >= 2 else ""
    else:
        row1 = (getattr(release, "kicker", "") or "江戸の暮らし").strip()
        src = ((beat.value if beat and beat.value else "") or getattr(release, "title", "") or "江戸の裏知識").split("—")[0]
        if "…" in src:
            src = src.split("…")[-1].strip()
        row2 = src[:16].rstrip("。、")
    overlay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    draw = ImageDraw.Draw(overlay)
    cx = W // 2

    sz1 = 34
    f1 = mincho_font(sz1)
    while sz1 > 24 and f1.getlength(row1) > 636:
        sz1 -= 2
        f1 = mincho_font(sz1)
    w1 = min(684, round(f1.getlength(row1)) + 44)
    h1 = 52
    x1_0 = cx - w1 // 2
    draw.rounded_rectangle((x1_0, y_top, x1_0 + w1, y_top + h1), radius=10,
                           fill=(158, 27, 20, 244), outline=(246, 201, 76, 220), width=2)
    draw.text((cx, y_top + h1 // 2), row1, font=f1, fill="#fff8e7", anchor="mm")

    if row2:
        sz2 = 58
        f2 = mincho_font(sz2)
        while sz2 > 36 and f2.getlength(row2) > 660:
            sz2 -= 2
            f2 = mincho_font(sz2)
        y2 = y_top + h1 + 14 + sz2 // 2
        draw.text((cx, y2 + 4), row2, font=f2, fill=(0, 0, 0, 205), anchor="mm", stroke_width=11, stroke_fill=(0, 0, 0, 205))
        draw.text((cx, y2), row2, font=f2, fill="#f6c94c", anchor="mm", stroke_width=9, stroke_fill="#0d0704")

    if alpha < 0.999:
        overlay = faded(overlay, alpha)
    out = frame.convert("RGBA")
    out.alpha_composite(overlay)
    return out.convert("RGB")


@lru_cache(maxsize=256)
def _edo_v4_sub_layer(caption: str, keywords_key: tuple) -> tuple[Image.Image, int]:
    """Pre-render centered (cx=540, x < 914) floating Shippori Mincho subtitle (zero brown glass box, zero gray karaoke wipe)."""
    rows = [r.strip().rstrip("。、，") for r in caption.splitlines() if r.strip().rstrip("。、，")] or [caption.strip()]
    longest = max((len(r) for r in rows), default=1)
    size = 66 if (len(rows) == 1 and longest <= 10) else (62 if longest <= 12 else 56)
    max_row_w = 700
    face = mincho_font(size)
    while size > 40 and any(face.getlength(r) > max_row_w for r in rows):
        size -= 2
        face = mincho_font(size)
    step = size + 18
    pad = 36
    box_h = step * len(rows) + pad * 2
    cx = W / 2.0

    auto_nums = tuple(m.group(0) for r in rows for m in KAGAKU_AUTO_NUM_RE.finditer(r))
    edo_ranks = tuple(
        m.group(0) for r in rows
        for m in re.finditer(r"(?:一|二|三|四|五|[1-5１-５])つ目|第[1-5１-５一二三]位|[0-9０-９]+(?:文|両|分|朱|合|升|石|俵|貫|匁|里|畳(?:半)?)", r)
    )
    danger_hits = tuple(m.group(0) for r in rows for m in _EDO_DANGER_RE.finditer(r))
    merged_kw = tuple(sorted({*keywords_key, *auto_nums, *edo_ranks, *danger_hits}, key=len, reverse=True))

    layer = Image.new("RGBA", (W, box_h), (0, 0, 0, 0))
    draw = ImageDraw.Draw(layer)
    stroke_w = max(10, round(size * 0.17))
    global KEYWORDS
    saved_kw = KEYWORDS
    KEYWORDS = merged_kw
    try:
        for idx, row in enumerate(rows):
            ry = pad + idx * step
            rx0 = cx - face.getlength(row) / 2.0
            rtop = ry - face.getbbox(row, anchor="la")[1]
            spans = marked_spans(row)
            cur_x = rx0
            places = []
            for seg_w, is_kw in spans:
                places.append((cur_x, seg_w, is_kw))
                cur_x += face.getlength(seg_w)
            for sx, seg_w, _ in places:
                draw.text((sx, rtop), seg_w, font=face, fill="#0d0704", anchor="la",
                          stroke_width=stroke_w, stroke_fill="#0d0704")
            for sx, seg_w, is_kw in places:
                col = "#ef4444" if (is_kw and _EDO_DANGER_RE.search(seg_w)) else ("#f6c94c" if is_kw else "#fff9ed")
                draw.text((sx, rtop), seg_w, font=face, fill=col, anchor="la")
    finally:
        KEYWORDS = saved_kw
    return shadowed(layer, spread=8, strength=0.86, drop=4), box_h


def draw_edo_v4_subtitle(image: Image.Image, caption: str, age: float = 1.0):
    text_clean = _kagaku_v4_wrap_beat(caption) if ("\n" not in caption and len(caption) > 12) else caption
    art, box_h = _edo_v4_sub_layer(text_clean, tuple(KEYWORDS))
    cy = 1326
    if age < 0.08:
        u = clamp(age / 0.08, 0.0, 1.0)
        f_art = faded(art, 0.55 + 0.45 * ease(u))
        image.paste(f_art, (0, round(cy - box_h / 2 + 6 * (1.0 - ease(u)))), f_art)
        return
    image.paste(art, (0, round(cy - box_h / 2)), art)


def draw_edo_v4_cover(base_frame: Image.Image, release, beats) -> Image.Image:
    cov = ImageEnhance.Contrast(ImageEnhance.Color(base_frame.convert("RGB")).enhance(1.06)).enhance(1.05)
    cov = draw_edo_v4_hook_banner(cov, release, beats[0] if beats else None, y_top=198, alpha=1.0)
    if beats and beats[0].lines:
        first_c = caption_chunks(beats[0].lines[0])[0]
        draw_edo_v4_subtitle(cov, first_c, age=1.0)
    return cov


_SHOKU_DANGER_RE = re.compile(
    r"偽物|フェイク|添加物|危険|要注意|NG|ワースト|発色剤|亜硝酸|果糖ぶどう糖液糖|ショートニング|マーガリン|リン酸塩"
    r"|食中毒|毒素|ソラニン|ヒスタミン|ウェルシュ菌|芽胞|ボツリヌス|カンピロバクター|サルモネラ|アニサキス"
    r"|常温放置|一晩放置|植物油脂|水あめ|着色料|保存料|甘味料"
)


def draw_shoku_v4_hook_banner(frame: Image.Image, release, beat=None, y_top: int = 198, alpha: float = 1.0) -> Image.Image:
    """Centered (cx=540, x < 892) 2-Tier Food & Label Check Opening Banner shown ONLY on cover.jpg & Scene 1 (0..~4s)."""
    if alpha <= 0.01:
        return frame
    mh = (getattr(release, "masthead", "") or "").strip()
    if mh and "\n" in mh:
        r_list = [r.strip().rstrip("。、") for r in mh.splitlines() if r.strip()]
        row1, row2 = r_list[0], r_list[1] if len(r_list) >= 2 else ""
    else:
        row1 = "食と健康・裏面チェック"
        src = ((beat.value if beat and beat.value else "") or getattr(release, "title", "") or "食と健康の裏知識").split("—")[0]
        if "…" in src:
            src = src.split("…")[-1].strip()
        row2 = src[:15].rstrip("。、")
    overlay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    draw = ImageDraw.Draw(overlay)
    cx = W // 2

    sz1 = 40
    f1 = shoku_font(sz1)
    while sz1 > 28 and f1.getlength(row1) > 624:
        sz1 -= 2
        f1 = shoku_font(sz1)
    w1 = round(f1.getlength(row1)) + 48
    h1 = sz1 + 22
    x1_0 = cx - w1 // 2
    draw.rounded_rectangle((x1_0, y_top, x1_0 + w1, y_top + h1), radius=10, fill=(214, 34, 34, 248))
    draw.text((cx, y_top + h1 // 2 + 2), row1, font=f1, fill=(72, 6, 6, 185), anchor="mm")
    draw.text((cx, y_top + h1 // 2), row1, font=f1, fill="#ffffff", anchor="mm")

    if row2:
        sz2 = 58
        f2 = shoku_font(sz2)
        while sz2 > 36 and f2.getlength(row2) > 654:
            sz2 -= 2
            f2 = shoku_font(sz2)
        w2 = round(f2.getlength(row2)) + 46
        h2 = sz2 + 28
        y2 = y_top + h1 + 8
        x2_0 = cx - w2 // 2
        draw.rounded_rectangle((x2_0, y2, x2_0 + w2, y2 + h2), radius=12, fill=(16, 10, 6, 236))
        draw.text((cx, y2 + h2 // 2), row2, font=f2, fill="#ffc53d", anchor="mm", stroke_width=6, stroke_fill="#000000")

    if alpha < 0.999:
        overlay = faded(overlay, alpha)
    out = frame.convert("RGBA")
    out.alpha_composite(overlay)
    return out.convert("RGB")


@lru_cache(maxsize=256)
def _shoku_v4_sub_layer(caption: str, keywords_key: tuple) -> tuple[Image.Image, int]:
    """Pre-render centered (cx=540, x < 914) rounded MPLUSRounded1c-ExtraBold food/longevity subtitle (zero glass box, zero gray wipe)."""
    rows = [r.strip().rstrip("。、，") for r in caption.splitlines() if r.strip().rstrip("。、，")] or [caption.strip()]
    longest = max((len(r) for r in rows), default=1)
    size = 70 if (len(rows) == 1 and longest <= 10) else (64 if longest <= 12 else 58)
    max_row_w = 700
    face = shoku_font(size)
    while size > 42 and any(face.getlength(r) > max_row_w for r in rows):
        size -= 2
        face = shoku_font(size)
    step = size + 18
    pad = 38
    box_h = step * len(rows) + pad * 2
    cx = W / 2.0

    auto_nums = tuple(m.group(0) for r in rows for m in KAGAKU_AUTO_NUM_RE.finditer(r))
    label_hits = tuple(
        m.group(0) for r in rows
        for m in re.finditer(r"スラッシュ|／|[1-5１-５]つ目|第[1-5１-５一二三]位|裏面|無塩せき|純粋|名称|種類別|原材料名|保存容器|小分け|急冷|保冷剤|一汁三菜", r)
    )
    danger_hits = tuple(m.group(0) for r in rows for m in _SHOKU_DANGER_RE.finditer(r))
    merged_kw = tuple(sorted({*keywords_key, *auto_nums, *label_hits, *danger_hits}, key=len, reverse=True))

    layer = Image.new("RGBA", (W, box_h), (0, 0, 0, 0))
    draw = ImageDraw.Draw(layer)
    stroke_w = max(12, round(size * 0.18))
    global KEYWORDS
    saved_kw = KEYWORDS
    KEYWORDS = merged_kw
    try:
        for idx, row in enumerate(rows):
            ry = pad + idx * step
            rx0 = cx - face.getlength(row) / 2.0
            rtop = ry - face.getbbox(row, anchor="la")[1]
            spans = marked_spans(row)
            cur_x = rx0
            places = []
            for seg_w, is_kw in spans:
                places.append((cur_x, seg_w, is_kw))
                cur_x += face.getlength(seg_w)
            for sx, seg_w, _ in places:
                draw.text((sx, rtop), seg_w, font=face, fill="#0c0704", anchor="la",
                          stroke_width=stroke_w, stroke_fill="#0c0704")
            for sx, seg_w, is_kw in places:
                col = "#ff4d4f" if (is_kw and _SHOKU_DANGER_RE.search(seg_w)) else ("#ffc53d" if is_kw else "#ffffff")
                draw.text((sx, rtop), seg_w, font=face, fill=col, anchor="la")
    finally:
        KEYWORDS = saved_kw
    return shadowed(layer, spread=9, strength=0.88, drop=5), box_h


def draw_shoku_v4_subtitle(image: Image.Image, caption: str, age: float = 1.0):
    text_clean = _kagaku_v4_wrap_beat(caption) if ("\n" not in caption and len(caption) > 12) else caption
    art, box_h = _shoku_v4_sub_layer(text_clean, tuple(KEYWORDS))
    cy = 1328
    if age < 0.07:
        u = clamp(age / 0.07, 0.0, 1.0)
        sc = 1.04 - 0.04 * ease(u)
        sw, sh = max(2, round(W * sc)), max(2, round(box_h * sc))
        scaled = art.resize((sw, sh), Image.Resampling.BILINEAR)
        image.paste(scaled, ((W - sw) // 2, round(cy - sh / 2)), scaled)
        return
    image.paste(art, (0, round(cy - box_h / 2)), art)


def draw_shoku_v4_cover(base_frame: Image.Image, release, beats) -> Image.Image:
    cov = ImageEnhance.Contrast(ImageEnhance.Color(base_frame.convert("RGB")).enhance(1.07)).enhance(1.05)
    cov = draw_shoku_v4_hook_banner(cov, release, beats[0] if beats else None, y_top=198, alpha=1.0)
    if beats and beats[0].lines:
        first_c = caption_chunks(beats[0].lines[0])[0]
        draw_shoku_v4_subtitle(cov, first_c, age=1.0)
    return cov


_JINJA_TABOO_RE = re.compile(
    r"禁足地|怨霊|封印|禁忌|二度と|絶対|開かず|失礼|NG|祟り|呪い|立ち入り禁止|上陸禁止|撮影禁止|口外禁止|女人禁制|男子禁制|非公開|マナー違反|厳禁"
)


def draw_jinja_v4_hook_banner(frame: Image.Image, release, beat=None, y_top: int = 198, alpha: float = 1.0) -> Image.Image:
    """Centered (cx=540, x < 914) Sacred Shinto Opening Header shown ONLY on cover.jpg & Scene 1 (0..~4s)."""
    if alpha <= 0.01:
        return frame
    mh = (getattr(release, "masthead", "") or "").strip()
    if mh and "\n" in mh:
        r_list = [r.strip().rstrip("。、") for r in mh.splitlines() if r.strip()]
        row1, row2 = r_list[0], r_list[1] if len(r_list) >= 2 else ""
    else:
        row1 = (getattr(release, "kicker", "") or "聖域と禁足地").strip()
        src = ((beat.value if beat and beat.value else "") or getattr(release, "title", "") or "日本の聖域と禁忌").split("—")[0]
        if "…" in src:
            src = src.split("…")[-1].strip()
        row2 = src[:16].rstrip("。、")
    overlay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    draw = ImageDraw.Draw(overlay)
    cx = W // 2

    sz1 = 34
    f1 = mincho_font(sz1)
    while sz1 > 24 and f1.getlength(row1) > 636:
        sz1 -= 2
        f1 = mincho_font(sz1)
    w1 = min(684, round(f1.getlength(row1)) + 46)
    h1 = 52
    x1_0 = cx - w1 // 2
    draw.rounded_rectangle((x1_0, y_top, x1_0 + w1, y_top + h1), radius=10,
                           fill=(178, 26, 18, 246), outline=(255, 207, 86, 225), width=2)
    draw.text((cx, y_top + h1 // 2), row1, font=f1, fill="#fff8e7", anchor="mm")

    if row2:
        sz2 = 58
        f2 = mincho_font(sz2)
        while sz2 > 36 and f2.getlength(row2) > 660:
            sz2 -= 2
            f2 = mincho_font(sz2)
        y2 = y_top + h1 + 14 + sz2 // 2
        draw.text((cx, y2 + 4), row2, font=f2, fill=(0, 0, 0, 212), anchor="mm", stroke_width=11, stroke_fill=(0, 0, 0, 212))
        draw.text((cx, y2), row2, font=f2, fill="#ffcf56", anchor="mm", stroke_width=9, stroke_fill="#0b0604")

    if alpha < 0.999:
        overlay = faded(overlay, alpha)
    out = frame.convert("RGBA")
    out.alpha_composite(overlay)
    return out.convert("RGB")


@lru_cache(maxsize=256)
def _jinja_v4_sub_layer(caption: str, keywords_key: tuple) -> tuple[Image.Image, int]:
    """Pre-render centered (cx=540, x < 914) floating Shippori Mincho sacred subtitle (zero brown box, zero gray karaoke wipe)."""
    rows = [r.strip().rstrip("。、，") for r in caption.splitlines() if r.strip().rstrip("。、，")] or [caption.strip()]
    longest = max((len(r) for r in rows), default=1)
    size = 66 if (len(rows) == 1 and longest <= 10) else (62 if longest <= 12 else 56)
    max_row_w = 700
    face = mincho_font(size)
    while size > 40 and any(face.getlength(r) > max_row_w for r in rows):
        size -= 2
        face = mincho_font(size)
    step = size + 18
    pad = 36
    box_h = step * len(rows) + pad * 2
    cx = W / 2.0

    auto_nums = tuple(m.group(0) for r in rows for m in KAGAKU_AUTO_NUM_RE.finditer(r))
    sacred_ranks = tuple(
        m.group(0) for r in rows
        for m in re.finditer(r"[1-5１-５]つ目|第[1-5１-５一二三]位|御神体|心御柱|心の御柱|式年遷宮|国宝|世界遺産|磐座|注連縄|御霊前|御仏前|玉串料|初穂料|四十九日|薄墨|濃墨|袱紗", r)
    )
    taboo_hits = tuple(m.group(0) for r in rows for m in _JINJA_TABOO_RE.finditer(r))
    merged_kw = tuple(sorted({*keywords_key, *auto_nums, *sacred_ranks, *taboo_hits}, key=len, reverse=True))

    layer = Image.new("RGBA", (W, box_h), (0, 0, 0, 0))
    draw = ImageDraw.Draw(layer)
    stroke_w = max(10, round(size * 0.17))
    global KEYWORDS
    saved_kw = KEYWORDS
    KEYWORDS = merged_kw
    try:
        for idx, row in enumerate(rows):
            ry = pad + idx * step
            rx0 = cx - face.getlength(row) / 2.0
            rtop = ry - face.getbbox(row, anchor="la")[1]
            spans = marked_spans(row)
            cur_x = rx0
            places = []
            for seg_w, is_kw in spans:
                places.append((cur_x, seg_w, is_kw))
                cur_x += face.getlength(seg_w)
            for sx, seg_w, _ in places:
                draw.text((sx, rtop), seg_w, font=face, fill="#0b0604", anchor="la",
                          stroke_width=stroke_w, stroke_fill="#0b0604")
            for sx, seg_w, is_kw in places:
                col = "#f04438" if (is_kw and _JINJA_TABOO_RE.search(seg_w)) else ("#ffcf56" if is_kw else "#fff9ed")
                draw.text((sx, rtop), seg_w, font=face, fill=col, anchor="la")
    finally:
        KEYWORDS = saved_kw
    return shadowed(layer, spread=8, strength=0.88, drop=4), box_h


def draw_jinja_v4_subtitle(image: Image.Image, caption: str, age: float = 1.0):
    text_clean = _kagaku_v4_wrap_beat(caption) if ("\n" not in caption and len(caption) > 12) else caption
    art, box_h = _jinja_v4_sub_layer(text_clean, tuple(KEYWORDS))
    cy = 1326
    if age < 0.08:
        u = clamp(age / 0.08, 0.0, 1.0)
        f_art = faded(art, 0.55 + 0.45 * ease(u))
        image.paste(f_art, (0, round(cy - box_h / 2 + 6 * (1.0 - ease(u)))), f_art)
        return
    image.paste(art, (0, round(cy - box_h / 2)), art)


def draw_jinja_v4_cover(base_frame: Image.Image, release, beats) -> Image.Image:
    cov = ImageEnhance.Contrast(ImageEnhance.Color(base_frame.convert("RGB")).enhance(1.06)).enhance(1.05)
    cov = draw_jinja_v4_hook_banner(cov, release, beats[0] if beats else None, y_top=198, alpha=1.0)
    if beats and beats[0].lines:
        first_c = caption_chunks(beats[0].lines[0])[0]
        draw_jinja_v4_subtitle(cov, first_c, age=1.0)
    return cov


_TABI_DANGER_RE = re.compile(
    r"爆発|墜落|水没|禁止|罰金|危険|絶対|消える|緊急|脱線|崩壊|NG|逮捕|懲役|没収|拘束|違法|重罪|強制送還|搭乗拒否|破裂|沈下"
)


def draw_tabi_v4_hook_banner(frame: Image.Image, release, beat=None, y_top: int = 198, alpha: float = 1.0) -> Image.Image:
    """Centered (cx=540, x < 892) 2-Tier Aviation/Transit/World Opening Banner shown ONLY on cover.jpg & Scene 1 (0..~4s)."""
    if alpha <= 0.01:
        return frame
    mh = (getattr(release, "masthead", "") or "").strip()
    if mh and "\n" in mh:
        r_list = [r.strip().rstrip("。、") for r in mh.splitlines() if r.strip()]
        row1, row2 = r_list[0], r_list[1] if len(r_list) >= 2 else ""
    else:
        row1 = (getattr(release, "kicker", "") or "旅と乗り物の裏知識").strip()
        src = ((beat.value if beat and beat.value else "") or getattr(release, "title", "") or "乗り物の秘密").split("—")[0]
        if "…" in src:
            src = src.split("…")[-1].strip()
        row2 = src[:15].rstrip("。、")
    overlay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    draw = ImageDraw.Draw(overlay)
    cx = W // 2

    sz1 = 38
    f1 = tabi_font(sz1)
    while sz1 > 28 and f1.getlength(row1) > 624:
        sz1 -= 2
        f1 = tabi_font(sz1)
    w1 = round(f1.getlength(row1)) + 48
    h1 = sz1 + 22
    x1_0 = cx - w1 // 2
    draw.rounded_rectangle((x1_0, y_top, x1_0 + w1, y_top + h1), radius=8, fill=(14, 116, 178, 246))
    draw.text((cx, y_top + h1 // 2 + 2), row1, font=f1, fill=(4, 28, 48, 185), anchor="mm")
    draw.text((cx, y_top + h1 // 2), row1, font=f1, fill="#ffffff", anchor="mm")

    if row2:
        sz2 = 58
        f2 = tabi_font(sz2)
        while sz2 > 36 and f2.getlength(row2) > 654:
            sz2 -= 2
            f2 = tabi_font(sz2)
        w2 = round(f2.getlength(row2)) + 46
        h2 = sz2 + 28
        y2 = y_top + h1 + 8
        x2_0 = cx - w2 // 2
        draw.rounded_rectangle((x2_0, y2, x2_0 + w2, y2 + h2), radius=10, fill=(6, 13, 26, 236))
        draw.text((cx, y2 + h2 // 2), row2, font=f2, fill="#ffd166", anchor="mm", stroke_width=6, stroke_fill="#000000")

    if alpha < 0.999:
        overlay = faded(overlay, alpha)
    out = frame.convert("RGBA")
    out.alpha_composite(overlay)
    return out.convert("RGB")


@lru_cache(maxsize=256)
def _tabi_v4_sub_layer(caption: str, keywords_key: tuple) -> tuple[Image.Image, int]:
    """Pre-render centered (cx=540, x < 914) MPLUS1p-Black transit/world subtitle (zero glass box, zero gray karaoke wipe)."""
    rows = [r.strip().rstrip("。、，") for r in caption.splitlines() if r.strip().rstrip("。、，")] or [caption.strip()]
    longest = max((len(r) for r in rows), default=1)
    size = 68 if (len(rows) == 1 and longest <= 10) else (62 if longest <= 12 else 56)
    max_row_w = 700
    face = tabi_font(size)
    while size > 42 and any(face.getlength(r) > max_row_w for r in rows):
        size -= 2
        face = tabi_font(size)
    step = size + 18
    pad = 38
    box_h = step * len(rows) + pad * 2
    cx = W / 2.0

    auto_nums = tuple(m.group(0) for r in rows for m in KAGAKU_AUTO_NUM_RE.finditer(r))
    rank_hits = tuple(m.group(0) for r in rows for m in re.finditer(r"[1-5１-５]つ目|第[1-5１-５一二三]位", r))
    danger_hits = tuple(m.group(0) for r in rows for m in _TABI_DANGER_RE.finditer(r))
    merged_kw = tuple(sorted({*keywords_key, *auto_nums, *rank_hits, *danger_hits}, key=len, reverse=True))

    layer = Image.new("RGBA", (W, box_h), (0, 0, 0, 0))
    draw = ImageDraw.Draw(layer)
    stroke_w = max(12, round(size * 0.18))
    global KEYWORDS
    saved_kw = KEYWORDS
    KEYWORDS = merged_kw
    try:
        for idx, row in enumerate(rows):
            ry = pad + idx * step
            rx0 = cx - face.getlength(row) / 2.0
            rtop = ry - face.getbbox(row, anchor="la")[1]
            spans = marked_spans(row)
            cur_x = rx0
            places = []
            for seg_w, is_kw in spans:
                places.append((cur_x, seg_w, is_kw))
                cur_x += face.getlength(seg_w)
            for sx, seg_w, _ in places:
                draw.text((sx, rtop), seg_w, font=face, fill="#040812", anchor="la",
                          stroke_width=stroke_w, stroke_fill="#040812")
            for sx, seg_w, is_kw in places:
                col = "#ff4d4f" if (is_kw and _TABI_DANGER_RE.search(seg_w)) else ("#ffd166" if is_kw else "#ffffff")
                draw.text((sx, rtop), seg_w, font=face, fill=col, anchor="la")
    finally:
        KEYWORDS = saved_kw
    return shadowed(layer, spread=9, strength=0.88, drop=5), box_h


def draw_tabi_v4_subtitle(image: Image.Image, caption: str, age: float = 1.0):
    text_clean = _kagaku_v4_wrap_beat(caption) if ("\n" not in caption and len(caption) > 12) else caption
    art, box_h = _tabi_v4_sub_layer(text_clean, tuple(KEYWORDS))
    cy = 1328
    if age < 0.07:
        u = clamp(age / 0.07, 0.0, 1.0)
        sc = 1.04 - 0.04 * ease(u)
        sw, sh = max(2, round(W * sc)), max(2, round(box_h * sc))
        scaled = art.resize((sw, sh), Image.Resampling.BILINEAR)
        image.paste(scaled, ((W - sw) // 2, round(cy - sh / 2)), scaled)
        return
    image.paste(art, (0, round(cy - box_h / 2)), art)


def draw_tabi_v4_cover(base_frame: Image.Image, release, beats) -> Image.Image:
    cov = ImageEnhance.Contrast(ImageEnhance.Color(base_frame.convert("RGB")).enhance(1.07)).enhance(1.05)
    cov = draw_tabi_v4_hook_banner(cov, release, beats[0] if beats else None, y_top=198, alpha=1.0)
    if beats and beats[0].lines:
        first_c = caption_chunks(beats[0].lines[0])[0]
        draw_tabi_v4_subtitle(cov, first_c, age=1.0)
    return cov


def draw_captions(image, caption, age=1.0, span=None, marks=()):
    """`span`: how long the caption is spoken; with "fx": text it then darkens as it is read (`marks`: when the
    voice reaches which part of it, see voice.Caption)."""
    if style.kagaku:
        return draw_kagaku_v4_punch(image, caption, age=age, span=span)
    if getattr(style, "rekishi", False):
        from .rekishi import rekishi_caption_chunks
        return rekishi_caption_chunks(line)
    if style.jintai:
        return draw_jintai_v4_subtitle(image, caption, age=age)
    if style.edo:
        return draw_edo_v4_subtitle(image, caption, age=age)
    if style.shoku:
        return draw_shoku_v4_subtitle(image, caption, age=age)
    if style.jinja:
        return draw_jinja_v4_subtitle(image, caption, age=age)
    if style.tabi:
        return draw_tabi_v4_subtitle(image, caption, age=age)
    if is_clean_2tier_style():
        return draw_kagaku_caption(image, caption, age=age, span=span, marks=marks)
    if style.mochi:
        return draw_mochi_text(image, caption, size=58, age=age)
    if style.layout == "goods":
        return draw_goods_caption(image, caption, age)
    if style.kiroku:
        return draw_kiroku_caption(image, caption, age)
    if style.fushi:
        return draw_fushi_caption(image, caption, age)
    if style.layout in ("kami", "nazo"):
        return draw_plain_caption(image, caption, age)
    if span and FX.get("text"):
        return draw_spoken_caption(image, caption, age, span, marks)
    is_mag = style.layout == "magazine"
    contents = [r.rstrip("。、，") or r for r in caption.splitlines()] if is_mag else caption.splitlines()
    f_sz = MAG_CAPTION_SIZE if is_mag else CAPTION_SIZE
    face = (face_of("Sans", JIDAI_CAPTION, True) if style.layout == "jidai" else font(f_sz))
    while is_mag and f_sz > 42 and any(face.getlength(r) > 724 for r in contents):
        f_sz -= 2
        face = font(f_sz)
    step = 86 if is_mag else 83
    height = step * len(contents) + 26
    centre = caption_centre()
    amount = ease(age / CAPTION_IN) if age < CAPTION_IN else 1.0
    layer = Image.new("RGBA", (W, height + 4), (0, 0, 0, 0)) if amount < 1 else None
    draw = ImageDraw.Draw(layer if layer else image)
    top = 0 if layer else centre - height // 2
    if style.caption_box:
        draw.rounded_rectangle((69, top, 1011, top + height), radius=19, fill=style.caption_box)
    outline = (6, OUTLINE) if style.layout in ("full", "jidai") else (1, style.caption_text)
    cx = MAG_SAFE_CX if is_mag else W / 2
    for line_index, line in enumerate(contents):
        if is_mag:
            _draw_magazine_row(draw, cx, top + 18 + step * line_index, line, face, style.caption_text, style.accent, stroke_w=1)
        else:
            draw.text((cx, top + 21 + step * line_index), line,
                      font=face, fill=style.caption_text, anchor="mt", stroke_width=outline[0], stroke_fill=outline[1])
    if layer:
        layer = faded(layer, amount)
        image.paste(layer, (0, centre - height // 2 + round(14 * (1 - amount))), layer)


QUOTE_IN = 0.35


QUOTE_ROWS = 4     # the rows a quote may take (owner, 25/11/2026)
QUOTE_ON = False   # set by encode()/stills() while a quote is shown: the scene's own text waits meanwhile


@lru_cache(maxsize=8)
def quote_band(height):
    """A dark band, clear at its top and dense from about two fifths down, laid on the foot of the picture."""
    band = Image.new("RGBA", (W, height), (0, 0, 0, 0))
    draw = ImageDraw.Draw(band)
    solid = int(height * 0.42)
    for y in range(height):
        alpha = 215 * min(1.0, y / solid) ** 1.4
        draw.line((0, y, W, y), fill=(10, 7, 4, round(alpha)))
    return band


@lru_cache(maxsize=8)
def ink_quote_band(height):
    """The band of a quote on the "history" page: it darkens the picture behind the words and is gone at the foot,
    where the picture has already melted into the page."""
    band = quote_band(height).copy()
    fall = Image.new("L", (W, height), 255)
    draw = ImageDraw.Draw(fall)
    start = int(height * 0.45)
    for y in range(start, height):
        draw.line((0, y, W, y), fill=round(255 * (1 - ease((y - start) / (height - start - 30)))))
    band.putalpha(ImageChops.multiply(band.getchannel("A"), fall))
    return band


HOOK_SIZE = {"full": 124, "band": 124, "album": 108, "magazine": 80, "slide": 72, "jidai": 104}   # a short opening line, printed larger
# "slide": the hook smaller than the title of the battle (owner, 27/11/2026: "cho chữ hook nhỏ lại, chữ tên trận để to")


def draw_quote(image, line, age, hook=False):
    """A quote printed big while it is spoken. The picture stays bright: the main picture is what keeps the
    viewer (owner, 17/11/2026), so only the foot of the picture gets a soft dark band, the words stand on it
    between two short red rules, and the scene's headline waits (QUOTE_ON) so that nothing is drawn twice.
    `hook`: the opening line of the video. With "fx": text it is all there from the first frame, larger when it is
    short (owner, 25/11/2026, on the growth plan: the first two seconds decide whether a Short is watched)."""
    top, height = photo_box()
    if hook and (FX.get("text") or style.layout in ("nazo", "magazine")):
        age = max(age, 3.0)
    amount = ease(age / QUOTE_IN) if age < QUOTE_IN else 1.0
    if amount <= 0:
        return
    if style.mochi:
        words, size = fit(line, 940, 62, 3, smallest=44)
        return draw_mochi_text(image, words, size=size, age=age)
    if style.layout == "kami":
        return draw_kami_quote(image, line, age, hook)
    if style.kiroku:
        return draw_kiroku_quote(image, line, age)
    if style.layout == "nazo":
        return draw_nazo_quote(image, line, age, hook)
    # break where the captions break (after a comma, between phrases), each piece on its own line if it fits
    pieces = [row for chunk in caption_chunks(line) for row in chunk.splitlines()]
    # 4 rows at most (owner, 21/11/2026: 3 rows; 25/11/2026, after the three videos with the most views had hooks of
    # 44-48 characters on 4 rows: "Cho phép kể hết ý chứ k ép xuống 3 dòng"): more pieces are run together and wrapped
    joined = "\n".join(pieces) if len(pieces) <= QUOTE_ROWS else "".join(pieces)
    if style.layout in ("full", "band", "album", "magazine", "slide", "jidai"):   # as large as the rows allow
        largest = (96 if style.layout in ("full", "band", "jidai")
                   else 72 if style.layout == "slide"
                   else 74 if style.layout == "magazine" else 84)
        if hook and FX.get("text"):   # the opening line: larger when it is short enough
            largest = HOOK_SIZE[style.layout]
        if HOST and style.layout == "band":   # the narrator frame: the words sit between the picture and the character
            largest = 80
        elif style.square:   # under the square there is room for about 3 rows
            largest = 68
        q_width = 736 if style.layout == "magazine" else 960
        q_min = 44 if style.layout == "magazine" else 52
        if style.layout == "magazine":
            from .jp_wrap import split_balanced_rows
            raw_q = "".join(pieces).strip()
            n_q_rows = 1 if len(raw_q) <= 12 else (2 if len(raw_q) <= 24 else (3 if len(raw_q) <= 36 else 4))
            q_rows = split_balanced_rows(raw_q, max_rows=n_q_rows, max_chars_one=13, target_max_chars=12, strip_comma_at_break=False)
            words = "\n".join(r.strip() for r in q_rows if r.strip()) or raw_q
            size = min(largest, 68 if len(words.splitlines()) >= 3 else 74)
            while size > q_min and any(font(size).getlength(r) > 732 for r in words.splitlines()):
                size -= 2
            if any(font(size).getlength(r) > 744 for r in words.splitlines()):
                words, size = fit(raw_q, q_width, size, QUOTE_ROWS, smallest=q_min)
        else:
            words, size = fit("".join(pieces), q_width, largest, QUOTE_ROWS, smallest=q_min)
    else:
        words, size = fit(joined, 920, 104 if hook and FX.get("text") else 92, min(QUOTE_ROWS, max(len(pieces), 2)),
                          smallest=52)
    rows = words.splitlines()
    block = block_height(words, size, 22)
    if style.layout == "full":
        return draw_full_quote(image, rows, size, block, age)
    if style.layout == "band":
        return draw_band_quote(image, rows, size, block, age)
    if style.layout == "slide":
        return draw_slide_quote(image, rows, size, block, age)
    if style.layout == "jidai":
        return draw_jidai_quote(image, rows, size, block, age)
    if style.layout in ("album", "magazine"):
        return draw_page_quote(image, rows, size, block, age)
    band_height = min(height, block + 330)
    band = quote_band(band_height)
    if style.layout == "ink":
        band = ink_quote_band(band_height)
    band = faded(band, amount) if amount < 1 else band
    image.paste(band, (0, top + height - band_height), band)
    y = top + height - 80 - block - 40          # the text block ends 80 px above the foot of the picture
    draw = ImageDraw.Draw(image)
    half = round(60 * (ease(age / 0.5) if FX.get("text") else amount))
    rule = "#c23a26" if FX.get("text") else style.accent
    draw.rectangle((W // 2 - half, y, W // 2 + half, y + 5), fill=rule)
    draw.rectangle((W // 2 - half, y + block + 75, W // 2 + half, y + block + 80), fill=rule)
    for index, row in enumerate(rows):
        shown = ease((age - 0.08 - 0.22 * index) / 0.42) if FX.get("text") else amount
        if shown <= 0:
            continue
        strip = Image.new("RGBA", (W, size + 44), (0, 0, 0, 0))
        ImageDraw.Draw(strip).text((W // 2, 10), row, font=font(size), fill=STORY_TEXT, anchor="mt",
                                   stroke_width=3, stroke_fill=(12, 8, 4))
        strip = faded(strip, shown) if shown < 1 else strip
        image.paste(strip, (0, y + 30 + index * (size + 22) + round(22 * (1 - shown))), strip)


@lru_cache(maxsize=32)
def kami_title_row(row, size):
    """One row of the "kami" hook: yellow running into orange, a thick dark outline, a soft shadow."""
    face = face_of("Sans", size, True)
    width, tall, pad = round(face.getlength(row)) + 60, size + 70, 30
    ink = Image.new("RGBA", (width, tall), (0, 0, 0, 0))
    ImageDraw.Draw(ink).text((width // 2, pad), row, font=face, fill=KAMI_INK, anchor="mt", stroke_width=13,
                             stroke_fill=KAMI_INK)
    mask = Image.new("L", (width, tall), 0)
    ImageDraw.Draw(mask).text((width // 2, pad), row, font=face, fill=255, anchor="mt")
    top, bottom = ImageColor.getrgb(KAMI_YELLOW), ImageColor.getrgb(KAMI_ORANGE)
    fill = Image.new("RGBA", (width, tall))
    paint = ImageDraw.Draw(fill)
    for y in range(tall):
        share = clamp((y - pad - size * 0.15) / (size * 0.9), 0.0, 1.0)
        paint.line((0, y, width, y), fill=tuple(round(a + (b - a) * share) for a, b in zip(top, bottom)) + (255,))
    ink.paste(fill, (0, 0), mask)
    shadow = Image.new("RGBA", (width, tall), (0, 0, 0, 0))
    shadow.putalpha(ImageChops.offset(ink.getchannel("A"), 6, 8).filter(ImageFilter.GaussianBlur(6))
                    .point(lambda level: round(level * 0.55)))
    return Image.alpha_composite(shadow, ink)


def draw_kami_quote(image, line, age, hook):
    """"kami": the hook is the title stacked in big yellow-to-orange rows in the middle of the frame (every row there
    from the first frame); any other quote line is the product's name in a yellow box that pops in while it is said."""
    if hook:
        words, size = fit(line, 980, 116, 7, smallest=64)
        rows = words.splitlines()
        step = size + 16
        y = round(H * 0.44 - step * len(rows) / 2)
        for index, row in enumerate(rows):
            art = kami_title_row(row, size)
            image.paste(art, ((W - art.width) // 2, y + index * step - 30), art)
        return
    words, size = fit(line, 860, 78, 2, smallest=48)
    rows = words.splitlines()
    face = face_of("Sans", size, True)
    width = round(max(face.getlength(row) for row in rows)) + 90
    height = (size + 18) * len(rows) + 46
    box = Image.new("RGBA", (width, height), (0, 0, 0, 0))
    draw = ImageDraw.Draw(box)
    draw.rounded_rectangle((0, 0, width - 1, height - 1), radius=26, fill=KAMI_YELLOW)
    for index, row in enumerate(rows):
        draw.text((width // 2, 23 + index * (size + 18)), row, font=face, fill="#111111", anchor="mt")
    grow = overshoot(age / 0.3) if age < 0.3 else 1.0
    shown = (max(2, round(width * (0.88 + 0.12 * grow))), max(2, round(height * (0.88 + 0.12 * grow))))
    if shown != box.size:
        box = box.resize(shown, Image.Resampling.BICUBIC)
    image.paste(box, ((W - shown[0]) // 2, KAMI_NAME_Y - shown[1] // 2), box)


def draw_nazo_quote(image, line, age, hook):
    """"nazo": the hook in big white serif rows in the middle of the frame, its keywords in red (every row there from
    the first frame). Any other quote line draws nothing: it is the line of a chapter card, whose own text says it."""
    if not hook and not style.uchu:   # "uchu": any quote line stands big in the middle, as the hook does
        return
    if style.omotenashi:
        return draw_omotenashi_hook(image, line)
    if style.dagashi:
        return draw_dagashi_hook(image, line)
    if style.shinen:
        return draw_shinen_hook(image, line)
    if style.retro and not style.drama:
        return draw_showa_hook(image, line)
    if style.countdown:   # a hook that is the first part of a sentence does not end on its comma
        line = line.rstrip("、")
    if style.kagaku:
        first_beat = _kagaku_v4_punch_chunks(line)[0] if line.strip() else line
        return draw_kagaku_v4_punch(image, first_beat, age=age, hook=True)
    if getattr(style, "rekishi", False):
        from .rekishi import rekishi_caption_chunks
        return rekishi_caption_chunks(line)
    if style.jintai:
        first_beat = caption_chunks(line)[0] if line.strip() else line
        return draw_jintai_v4_subtitle(image, first_beat, age=age)
    if style.edo:
        first_beat = _kagaku_v4_punch_chunks(line)[0] if line.strip() else line
        return draw_edo_v4_subtitle(image, first_beat, age=age)
    if style.shoku:
        first_beat = _kagaku_v4_punch_chunks(line)[0] if line.strip() else line
        return draw_shoku_v4_subtitle(image, first_beat, age=age)
    if style.jinja:
        first_beat = _kagaku_v4_punch_chunks(line)[0] if line.strip() else line
        return draw_jinja_v4_subtitle(image, first_beat, age=age)
    if style.tabi:
        first_beat = _kagaku_v4_punch_chunks(line)[0] if line.strip() else line
        return draw_tabi_v4_subtitle(image, first_beat, age=age)
    if is_clean_2tier_style():
        _, bg_rgba, _, _, mark_hex = _clean_2tier_palette()
        is_k2 = bool(style.kagaku or style.jintai or style.edo or style.shoku or style.jinja or style.tabi)
        fit_w = 688 if is_k2 else 728
        max_row_w = 696 if is_k2 else 736
        words, size = fit(line, fit_w, 62 if is_k2 else 60, 3, smallest=44 if is_k2 else 42)
        rows = words.splitlines()
        face = _clean_2tier_font(size)
        while size > (42 if is_k2 else 40) and any(face.getlength(r) > max_row_w for r in rows):
            size -= 2
            face = _clean_2tier_font(size)
        step = size + 16
        box_h = step * len(rows) + 28
        max_w = max((round(face.getlength(r)) for r in rows), default=240)
        pill_w = min(750 if is_k2 else 792, max(340, max_w + (54 if is_k2 else 56)))
        box_cx = float(KAGAKU_SAFE_CX) if is_k2 else (W / 2.0)
        px0 = round(box_cx - pill_w / 2.0)
        cy_hook = 1286 if _SCENE_HAS_RIBBON else KAGAKU_HOOK_Y
        max_bot = 1380 if _SCENE_HAS_RIBBON else (1452 if is_k2 else 1456)
        top_y = min(max_bot - box_h, round(cy_hook - box_h / 2))
        plate = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        pdraw = ImageDraw.Draw(plate)
        hook_out = ImageColor.getrgb(mark_hex) + (175,)
        pdraw.rounded_rectangle((px0, top_y - 4, px0 + pill_w, top_y + box_h - 4), radius=24,
                                fill=bg_rgba, outline=hook_out, width=3)
        image.paste(plate, (0, 0), plate)
        layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        draw = ImageDraw.Draw(layer)
        auto_nums = tuple(m.group(0) for r in rows for m in KAGAKU_AUTO_NUM_RE.finditer(r))
        global KEYWORDS
        saved_kw = KEYWORDS
        KEYWORDS = tuple(sorted({*KEYWORDS, *auto_nums}, key=len, reverse=True))
        try:
            for idx, row in enumerate(rows):
                ry = top_y + 12 + idx * step
                rx0 = box_cx - face.getlength(row) / 2.0
                rtop = ry - face.getbbox(row, anchor="la")[1]
                spans = marked_spans(row)
                cur_x = rx0
                places = []
                for seg_w, is_kw in spans:
                    places.append((cur_x, seg_w, is_kw))
                    cur_x += face.getlength(seg_w)
                for sx, seg_w, _ in places:
                    draw.text((sx, rtop), seg_w, font=face, fill="#03050a", anchor="la", stroke_width=9, stroke_fill="#03050a")
                for sx, seg_w, is_kw in places:
                    draw.text((sx, rtop), seg_w, font=face, fill=mark_hex if is_kw else "#ffffff", anchor="la")
        finally:
            KEYWORDS = saved_kw
        layer = shadowed(layer, spread=8, strength=0.82, drop=5)
        image.paste(layer, (0, 0), layer)
        return
    center_staged = style.shoku or style.jinja or style.edo
    framed = style.ikimono or style.meiga or center_staged
    max_hook = 64 if center_staged else (IKIMONO_HOOK if framed else 112)
    min_hook = 48 if center_staged else 60
    words, size = fit(line, 1000, max_hook, 3 if framed else 4, smallest=min_hook)
    rows = words.splitlines()
    step = size + (20 if center_staged else 26)
    middle = (STAGE_CAPTION_Y if center_staged else IKIMONO_HOOK_Y if style.ikimono
              else MEIGA_HOOK_Y if style.meiga else H * (UCHU_HOOK if style.uchu else 0.47))
    y = round(middle - step * len(rows) / 2)
    sans_hook = style.drama or style.kagaku or style.yasei or style.okane or style.shoku or style.tabi or style.jintai
    face = (mincho_font(size) if (style.edo or style.jinja)
            else tabi_font(size) if (style.tabi or style.jintai)
            else shoku_font(size) if style.shoku else face_of("Sans" if sans_hook else "Serif", size, True))
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    draw = ImageDraw.Draw(layer)
    mark_colour = SHOWA_RED if style.drama else uchu_mark() if style.uchu else NAZO_RED
    stroke_w = 9 if (sans_hook or style.edo or style.jinja) else 8
    for index, row in enumerate(rows):
        draw_marked_row(draw, y + index * step, row, face, "#ffffff", mark_colour, stroke_w, "#050505")
    soft = ImageChops.offset(layer.getchannel("A"), 0, 6).filter(ImageFilter.GaussianBlur(9))
    shadow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    shadow.putalpha(soft.point(lambda level: round(level * (0.84 if (style.edo or style.shoku or style.jinja or style.tabi or style.jintai) else 0.6))))
    image.paste(shadow, (0, 0), shadow)
    image.paste(layer, (0, 0), layer)


def draw_shinen_hook(image, line):
    """"shinen": for a 「…3選」 list, white gothic rows with red keywords over a big golden 「3選」; for a single-mystery
    story without 「…選」, bold centered white gothic rows with red keywords."""
    words = line.strip().rstrip("。").strip()
    found = re.search(r"([0-9０-９]+選)$", words)
    if not found:
        body, size = fit(line, 1000, 112, 4, smallest=64)
        rows = body.splitlines()
        step = size + 26
        y = round(H * 0.46 - step * len(rows) / 2)
        face = face_of("Sans", size, True)
        layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        draw = ImageDraw.Draw(layer)
        for index, row in enumerate(rows):
            draw_marked_row(draw, y + index * step, row, face, "#ffffff", SHOWA_RED, 10, "#000000")
        soft = ImageChops.offset(layer.getchannel("A"), 0, 7).filter(ImageFilter.GaussianBlur(10))
        shadow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        shadow.putalpha(soft.point(lambda level: round(level * 0.65)))
        image.paste(shadow, (0, 0), shadow)
        image.paste(layer, (0, 0), layer)
        return
    count = found.group(1)
    head = words[:found.start()].rstrip("、").replace("、", "")
    wrapped, size = showa_rows(head, width=1000, largest=124) if head else ([], 100)
    heights = [*(size + 26 for _ in wrapped), 240]
    y = round(H * 0.43 - sum(heights) / 2)
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    draw = ImageDraw.Draw(layer)
    face = face_of("Sans", size, True)
    stroke_w = max(10, size // 10)
    for row in wrapped:
        draw_marked_row(draw, y, row, face, "#ffffff", SHOWA_RED, stroke_w, "#000000")
        y += size + 26
    draw.text((W // 2, y), count, font=face_of("Sans", 216, True), fill=SHOWA_YELLOW, anchor="mt",
              stroke_width=16, stroke_fill="#000000")
    soft = ImageChops.offset(layer.getchannel("A"), 0, 8).filter(ImageFilter.GaussianBlur(12))
    shadow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    shadow.putalpha(soft.point(lambda level: round(level * 0.7)))
    image.paste(shadow, (0, 0), shadow)
    image.paste(layer, (0, 0), layer)


def showa_rows(words, width=1000, largest=132):
    """The title broken between phrases into 1-3 rows of even length, at the largest size that fits."""
    parts = phrases(words) or [words]
    face = face_of("Sans", 100, True)
    best = ([words], 40)
    for count in range(1, min(3, len(parts)) + 1):
        # the cut points that make the widest row the narrowest
        candidates = [[]]
        for _ in range(count - 1):
            candidates = [cut + [point] for cut in candidates for point in range((cut[-1] if cut else 0) + 1, len(parts))]
        for cuts in candidates:
            edges = [0, *cuts, len(parts)]
            rows = ["".join(parts[a:b]) for a, b in zip(edges, edges[1:])]
            size = min(largest, int(width * 100 / max(face.getlength(row) for row in rows)))
            if size > best[1] + 6 or (size > best[1] and len(rows) <= len(best[0])):
                best = (rows, size)
    return best


def draw_showa_hook(image, line):
    """"showa": the title of the video stacked in big gothic rows, yellow and red in turn, with a heavy black
    outline, the count (「3選」) last, larger and white; all there from the first frame, a little above the middle."""
    words = line.strip().rstrip("。").strip()
    found = re.search(r"([0-9０-９]+選)$", words)
    count = found.group(1) if found else ""
    head = words[:found.start()].rstrip("、") if found else words
    head = head.replace("、", "")   # the title is read as one phrase on screen, as the model prints it
    rows = []
    if head:
        wrapped, size = showa_rows(head)
        rows += [(row, size, SHOWA_YELLOW if index % 2 == 0 else SHOWA_RED) for index, row in enumerate(wrapped)]
    if count:
        rows.append((count, 230, "#ffffff"))
    heights = [size + 30 for _, size, _ in rows]
    y = round(H * 0.43 - sum(heights) / 2)
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    draw = ImageDraw.Draw(layer)
    for (row, size, colour), height in zip(rows, heights):
        draw.text((W // 2, y), row, font=face_of("Sans", size, True), fill=colour, anchor="mt",
                  stroke_width=max(10, size // 11), stroke_fill="#000000")
        y += height
    soft = ImageChops.offset(layer.getchannel("A"), 0, 8).filter(ImageFilter.GaussianBlur(12))
    shadow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    shadow.putalpha(soft.point(lambda level: round(level * 0.7)))
    image.paste(shadow, (0, 0), shadow)
    image.paste(layer, (0, 0), layer)


def draw_dagashi_hook(image, line):
    """"dagashi": nostalgic Showa hook — lead phrase (e.g. 「今なら一発アウトな」) in vivid warm yellow above the theme
    and count (e.g. 「昭和の冬の学校4選」) in crisp white, both with thick black outline."""
    words = line.strip().rstrip("。").strip()
    if "、" in words:
        lead, tail = [part.strip() for part in words.split("、", 1)]
    elif "昭和" in words and not words.startswith("昭和"):
        cut = words.index("昭和")
        lead, tail = words[:cut].strip(), words[cut:].strip()
    else:
        lead, tail = "", words
    rows = []
    if lead:
        lead_rows, lead_size = showa_rows(lead.rstrip("な"), width=960, largest=112)
        rows += [(r, lead_size, SHOWA_YELLOW) for r in lead_rows]
    if tail:
        tail_rows, tail_size = showa_rows(tail.replace("、", ""), width=980, largest=118)
        rows += [(r, tail_size, "#ffffff") for r in tail_rows]
    heights = [sz + 26 for _, sz, _ in rows]
    y = round(H * 0.45 - sum(heights) / 2)
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    draw = ImageDraw.Draw(layer)
    for (row, sz, colour), h in zip(rows, heights):
        draw.text((W // 2, y), row, font=face_of("Sans", sz, True), fill=colour, anchor="mt",
                  stroke_width=max(10, sz // 10), stroke_fill="#000000")
        y += h
    soft = ImageChops.offset(layer.getchannel("A"), 0, 7).filter(ImageFilter.GaussianBlur(10))
    shadow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    shadow.putalpha(soft.point(lambda level: round(level * 0.65)))
    image.paste(shadow, (0, 0), shadow)
    image.paste(layer, (0, 0), layer)


def draw_omotenashi_hook(image, line):
    """"omotenashi": highlights any spoken quote inside 「…」 (even when wrapped across rows) and keywords in vivid red."""
    words, size = fit(line, 1000, 104, 5, smallest=60)
    rows = words.splitlines()
    in_quote = False
    row_pieces = []
    for row in rows:
        pieces = []
        for m in re.finditer(r"「[^」]*」|「[^」]*|[^「]*」", row):
            seg = m.group(0)
            if seg.startswith("「") and seg.endswith("」"):
                pieces.append(seg)
            elif seg.startswith("「"):
                pieces.append(seg)
                in_quote = True
            elif seg.endswith("」") and in_quote:
                pieces.append(seg)
                in_quote = False
        if not pieces and in_quote:
            pieces.append(row)
        row_pieces.extend(pieces)
    global KEYWORDS
    saved = KEYWORDS
    # Also match keywords split across rows if any full keyword is present on a row
    KEYWORDS = tuple(sorted({*KEYWORDS, *row_pieces}, key=len, reverse=True))
    try:
        step = size + 24
        y = round(H * 0.46 - step * len(rows) / 2)
        face = face_of("Sans", size, True)
        layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        draw = ImageDraw.Draw(layer)
        for index, row in enumerate(rows):
            draw_marked_row(draw, y + index * step, row, face, "#ffffff", SHOWA_RED, 10, "#000000")
    finally:
        KEYWORDS = saved
    soft = ImageChops.offset(layer.getchannel("A"), 0, 7).filter(ImageFilter.GaussianBlur(10))
    shadow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    shadow.putalpha(soft.point(lambda level: round(level * 0.65)))
    image.paste(shadow, (0, 0), shadow)
    image.paste(layer, (0, 0), layer)


def draw_full_quote(image, rows, size, block, age):
    """A quote in the "full" frame: no band, the words stand in the middle of the picture, white with a dark outline,
    row after row rising into place (owner, 21/11/2026: "không cần khoảng tối… để chữ ở giữa màn hình")."""
    y = min(FULL_TEXT_CENTRE - block // 2, FULL_TEXT_FOOT - block)
    for index, row in enumerate(rows):   # the picture is seen alone a moment first, then the words come
        shown = ease((age - 0.25 - 0.22 * index) / 0.42) if FX.get("text") else ease(age / QUOTE_IN)
        if shown <= 0:
            continue
        ink = Image.new("RGBA", (W, size + 60), (0, 0, 0, 0))
        outlined(ImageDraw.Draw(ink), W // 2, 24, row, size, style.text)
        soft = ImageChops.offset(ink.getchannel("A"), 0, 4).filter(ImageFilter.GaussianBlur(7))
        strip = Image.new("RGBA", ink.size, (10, 6, 2, 0))
        strip.putalpha(soft.point(lambda level: round(level * 0.6)))
        strip = Image.alpha_composite(strip, ink)
        strip = faded(strip, shown) if shown < 1 else strip
        image.paste(strip, (0, y - 24 + index * (size + 22) + round(30 * (1 - shown))), strip)


BAND_QUOTE_CENTRE = 1490


def draw_slide_quote(image, rows, size, block, age):
    """A quote in the "slide" frame: big and yellow above the card, in the place of the title."""
    y = min(370 - block // 2, SLIDE_CARD[1] - 30 - block)
    for index, row in enumerate(rows):
        shown = ease((age - 0.1 - 0.2 * index) / 0.4) if FX.get("text") else ease(age / QUOTE_IN)
        if shown <= 0:
            continue
        ink = Image.new("RGBA", (W, size + 60), (0, 0, 0, 0))
        ImageDraw.Draw(ink).text((W // 2, 24), row, font=font(size), fill=SLIDE_YELLOW, anchor="mt",
                                 stroke_width=7, stroke_fill="#141414")
        ink = faded(ink, shown) if shown < 1 else ink
        image.paste(ink, (0, y - 24 + index * (size + 22) + round(24 * (1 - shown))), ink)


def draw_jidai_quote(image, rows, size, block, age):
    """A quote in the "jidai" frame (the hook above all): big and yellow with a dark outline, its foot on the foot of
    the picture, where the headline stands at other times, row after row rising into place."""
    y = JIDAI_QUOTE_FOOT - block
    for index, row in enumerate(rows):
        shown = ease((age - 0.1 - 0.2 * index) / 0.4) if FX.get("text") else ease(age / QUOTE_IN)
        if shown <= 0:
            continue
        ink = Image.new("RGBA", (W, size + 60), (0, 0, 0, 0))
        outlined(ImageDraw.Draw(ink), W // 2, 24, row, size, SLIDE_YELLOW, stroke=9)
        ink = faded(ink, shown) if shown < 1 else ink
        image.paste(ink, (0, y - 24 + index * (size + 22) + round(24 * (1 - shown))), ink)


def draw_band_quote(image, rows, size, block, age):
    """A quote in the "band" frame: big and white under the picture, in the place of the headline and the
    captions, row after row rising into place."""
    y = BAND_QUOTE_CENTRE - block // 2
    for index, row in enumerate(rows):
        shown = ease((age - 0.1 - 0.22 * index) / 0.42) if FX.get("text") else ease(age / QUOTE_IN)
        if shown <= 0:
            continue
        ink = Image.new("RGBA", (W, size + 60), (0, 0, 0, 0))
        ImageDraw.Draw(ink).text((W // 2, 24), row, font=font(size), fill="#ffffff", anchor="mt",
                                 stroke_width=2, stroke_fill=(20, 14, 8))
        soft = ImageChops.offset(ink.getchannel("A"), 0, 5).filter(ImageFilter.GaussianBlur(8))
        strip = Image.new("RGBA", ink.size, (6, 4, 2, 0))
        strip.putalpha(soft.point(lambda level: round(level * 0.75)))
        strip = Image.alpha_composite(strip, ink)
        strip = faded(strip, shown) if shown < 1 else strip
        image.paste(strip, (0, y - 24 + index * (size + 22) + round(30 * (1 - shown))), strip)


PAGE_QUOTE_CENTRE = {"album": 1560, "magazine": 1264}


def draw_page_quote(image, rows, size, block, age):
    """A quote in the "album" and "magazine" frames: big, in the page's dark ink (with inline crimson #c8102e accents
    on "magazine", preserved seamlessly across multi-row wraps), under the picture in the place of the headline."""
    y = PAGE_QUOTE_CENTRE[style.layout] - block // 2
    is_mag = style.layout == "magazine"
    cx = MAG_SAFE_CX if is_mag else W // 2
    q_face = font(size)
    row_spans_list: list[list[tuple[str, bool]] | None] = [None] * len(rows)
    if is_mag and rows:
        joined_q = "".join(rows)
        char_mask = [flag for seg, flag in _magazine_highlight_spans(joined_q) for _ in seg]
        pos = 0
        for r_i, r_txt in enumerate(rows):
            r_len = len(r_txt)
            if r_len and pos + r_len <= len(char_mask):
                row_spans_list[r_i] = _spans_from_mask(r_txt, char_mask[pos:pos + r_len])
            pos += r_len
    for index, row in enumerate(rows):
        if is_mag:
            shown = 1.0
        else:
            shown = ease((age - 0.1 - 0.22 * index) / 0.42) if FX.get("text") else ease(age / QUOTE_IN)
        if shown <= 0:
            continue
        strip = Image.new("RGBA", (W, size + 64), (0, 0, 0, 0))
        sdraw = ImageDraw.Draw(strip)
        if is_mag:
            _draw_magazine_row(sdraw, cx, 24, row, q_face, style.text, style.accent, stroke_w=0,
                               precomputed_spans=row_spans_list[index])
        else:
            sdraw.text((cx, 24), row, font=q_face, fill=style.text, anchor="mt")
        strip = faded(strip, shown) if shown < 1 else strip
        y_off = 0 if is_mag else round(30 * (1 - shown))
        image.paste(strip, (0, y - 24 + index * (size + 22) + y_off), strip)


def quote_lines(beats, captions):
    """For each caption: (the whole quote line, when its first caption starts) when it belongs to a line marked
    "quote", else None. Captions are made line by line in order (voice.narration), so they follow the lines."""
    marks, number = [], 0
    for beat in beats:
        for index, line in enumerate(beat.lines):
            chunks = caption_chunks(line)
            first = captions[number].start if number < len(captions) else 0.0
            for _ in chunks:
                marks.append((line, first) if index in beat.quotes else None)
            number += len(chunks)
    return marks if len(marks) == len(captions) else [None] * len(captions)


def held_quotes(beats, captions, quotes):
    """The "full" frame: for each caption, the quote of its scene said before it (it stays in the middle of the
    picture, as the scene's headline, while the scene's next lines run under it), else None; and the scene of
    each caption."""
    owners = [index for index, beat in enumerate(beats) for line in beat.lines for _ in caption_chunks(line)]
    if len(owners) != len(captions):
        return [None] * len(captions), [-1] * len(captions)
    held, last = [], None
    for number, quote in enumerate(quotes):
        if number and owners[number] != owners[number - 1]:
            last = None
        last = quote or last
        held.append(None if quote or style.layout != "full" else last)
    return held, owners


class Grain:
    """Old film on the paper frame: moving grain and now and then a speck of dust or a thin scratch."""
    FRAMES = 6

    def __init__(self):
        import random
        self.random = random
        self.light, self.dark = [], []
        for seed in range(self.FRAMES):
            rng = random.Random(seed)
            for target in (self.light, self.dark):
                # soft, coarse grain that changes every other frame: it reads as film without making the video
                # too big to store (fine grain on every frame made a 70-second video 180 MB)
                small = Image.new("L", (W // 4, H // 4))
                small.putdata([max(0, rng.randint(-10, 7)) for _ in range(small.width * small.height)])
                target.append(small.resize((W, H), Image.Resampling.BILINEAR).convert("RGB"))

    def apply(self, frame, index):
        step = index // 2
        frame = ImageChops.subtract(ImageChops.add(frame, self.light[step % self.FRAMES]),
                                    self.dark[(step * 7 + 3) % self.FRAMES])
        rng = self.random.Random(index // 2)   # dust stays two frames
        draw = ImageDraw.Draw(frame)
        for _ in range(rng.choice((0, 0, 1, 2, 3))):
            x, y, r = rng.randrange(W), rng.randrange(H), rng.choice((1, 1, 2, 3))
            draw.ellipse((x - r, y - r, x + r, y + r), fill=(58, 44, 30))
        if rng.random() < 0.06:
            x = rng.randrange(80, W - 80)
            draw.line((x, rng.randrange(0, H // 2), x + rng.randint(-6, 6), rng.randrange(H // 2, H)),
                      fill=(214, 200, 168), width=1)
        return frame


def scenes_for(beats, release, photos, demo, intervals):
    use_kiroku_top(beats, release)
    scenes, start = [], 0.0
    for index, (beat, (_, end)) in enumerate(zip(beats, intervals, strict=True)):
        scenes.append(Scene(index, beat, release, photos.get(index), demo, start, end))
        start = end
    return scenes


def frame_at(scenes, number, moment):
    frame = scenes[number].render(moment)
    cut = scenes[number].cut
    staged_fast = style.shoku or style.jinja or style.kagaku or style.edo or kiroku_staged()
    if staged_fast:
        length = 0.20 if cut == "fade" else (CUT_SECONDS[cut] if cut else 0.18)
    else:
        length = CUT_SECONDS[cut] if cut else TRANSITION
    if number and moment - scenes[number].start < length:
        old = scenes[number - 1].render(moment)
        amount = (moment - scenes[number].start) / length
        frame = transition(old, frame, amount if cut in ("dip", "flash") else ease(amount), cut)
        if staged_fast and cut not in ("dip", "flash"):
            for kind, part, at, _ in scenes[number].parts:
                if kind == "fixed" and at[1] < 220:
                    frame.paste(part, at, part)
            if (KIROKU_TOP and scenes[number].title_amount(moment) <= 0
                    and scenes[number - 1].title_amount(moment) <= 0):
                top = kiroku_top_title(KIROKU_TOP, KEYWORDS)
                frame.paste(top, (0, 0), top)
    return frame


def video_kbps(duration, budget=SIZE_BUDGET):
    """The highest video bitrate (kbit/s) that keeps a video of `duration` seconds within `budget` bytes."""
    room = budget * 8 / 1000 / max(duration, 1.0) * 0.98 - AUDIO_KBPS   # 2 % for the container
    return max(300, min(MAX_VIDEO_KBPS, int(room)))


VOICE = 1.0   # "voice" of a story: how loud the finished sound is (1 = the usual -16 LUFS; 1.7 = 70 % louder)


def use_voice(volume):
    global VOICE
    VOICE = float(volume or 1.0)


def use_speaker(choice):
    """The voice credit printed on the frames: always VOICEVOX:青山龍星 (`voice.voice_name`: "speaker" is not read)."""
    global VOICE_CREDIT
    from .voice import voice_credit
    VOICE_CREDIT = voice_credit(choice)


def loudness():
    """Cinema v5.1 Broadcast Voice Chain (-14.5 LUFS, TP -1.5 dBTP, gentle safety limiter — zero +13.3dB noise pump).
    Applies NHK Broadcast Voice EQ (warm 145Hz chest + soft -2.4dB 4.2kHz TTS de-harsh) before EBU R128 normalization."""
    eq = "highpass=f=75,equalizer=f=145:t=q:w=1.1:g=1.8,equalizer=f=4200:t=q:w=1.8:g=-2.4,"
    chain = eq + "loudnorm=I=-14.5:TP=-1.5:LRA=6"
    # Keep slight intentional boost (+0.0..+1.0 dB) when story sets voice > 1.0, never +13.3 dB brickwall slam
    if VOICE > 1.05:
        trim = min(1.0, 0.85 * math.log10(max(1.0, VOICE)) * 2.5)
        if trim > 0.05:
            chain += f",volume={trim:.1f}dB"
    elif VOICE < 0.95:
        trim = max(-6.0, 12.0 * math.log10(max(0.3, VOICE)))
        if abs(trim) > 0.05:
            chain += f",volume={trim:.1f}dB"
    chain += ",alimiter=limit=0.95:attack=5:release=50:level=disabled"
    return chain


MUSIC_LUFS = -35.5   # Cinema v5.1: BGM sits 19-22 dB under normalized -14.5 LUFS voice (zero TikTok noise flag)


@lru_cache(maxsize=1)
def _has_nvenc() -> bool:
    """Return True when an NVIDIA GPU with working h264_nvenc hardware encoder is available on this machine."""
    if os.environ.get("NEWS_CPU_ENCODE") == "1":
        return False
    try:
        r = subprocess.run(
            ["ffmpeg", "-hide_banner", "-loglevel", "error", "-f", "lavfi", "-i", "color=c=black:s=256x256:d=0.04",
             "-frames:v", "1", "-c:v", "h264_nvenc", "-f", "null", "-"],
            capture_output=True, timeout=6,
        )
        return r.returncode == 0
    except Exception:
        return False


def codec_args(duration, mixed=False):
    """FFmpeg output options: H.264 at constant quality, capped so that the file fits the size budget.
    Automatically uses NVIDIA NVENC hardware encoding (~400+ fps on RTX GPUs) when present, falling back to libx264.
    """
    kbps = video_kbps(duration)
    if _has_nvenc():
        v_args = ["-c:v", "h264_nvenc", "-preset", "p6", "-tune", "hq", "-rc", "vbr", "-cq", "18",
                  "-maxrate", f"{kbps}k", "-bufsize", f"{2 * kbps}k", "-pix_fmt", "yuv420p"]
    else:
        preset = os.environ.get("NEWS_X264_PRESET") or "medium"
        crf = os.environ.get("NEWS_X264_CRF") or "18"
        v_args = ["-c:v", "libx264", "-preset", preset, "-crf", crf,
                  "-maxrate", f"{kbps}k", "-bufsize", f"{2 * kbps}k", "-pix_fmt", "yuv420p"]
    return [*v_args,
            "-c:a", "aac", "-b:a", f"{AUDIO_KBPS}k", *([] if mixed else ["-af", loudness()]),
            "-map_metadata", "-1", "-movflags", "+faststart", "-shortest"]


HIT = ("aevalsrc=exprs='0.9*sin(2*PI*(46*t+6*(1-exp(-t/0.08))))*exp(-7*t)+0.25*(2*random(0)-1)*exp(-45*t)'"
       ":s=44100:d=0.7")   # "showa": the deep hit of a chapter card, a falling low tone and a short burst of noise


def hit_graph(hits):
    """The hits mixed into the voice (input 1) at the given moments: the graph's first part, ending in [voice]."""
    if not hits:
        return "[1:a]aformat=sample_rates=44100:channel_layouts=mono[voice];"
    copies = "".join(f"[h{index}]" for index in range(len(hits)))
    graph = f"{HIT},aformat=sample_rates=44100:channel_layouts=mono,asplit={len(hits)}{copies};" if len(hits) > 1 \
        else f"{HIT},aformat=sample_rates=44100:channel_layouts=mono[h0];"
    for index, moment in enumerate(hits):
        graph += f"[h{index}]adelay={round(max(0.0, moment) * 1000)}:all=1[d{index}];"
    delayed = "".join(f"[d{index}]" for index in range(len(hits)))
    graph += (f"[1:a]aformat=sample_rates=44100:channel_layouts=mono[spoken];"
              f"[spoken]{delayed}amix=inputs={len(hits) + 1}:duration=first:normalize=0[voice];")
    return graph


def music_args(music, duration, hits=()):
    """Cinema v5.1 Broadcast Vocal-First Audio Mixer (100% FFmpeg 6.1+ safe):
    1. Applies NHK Voice EQ + zero-latency vocal compressor (+3 dB makeup at 44.1 kHz) BEFORE asplit/sidechain so
       voice enters amix near -15.5 LUFS with zero sample-rate mismatch or 3s loudnorm lookahead deadlock.
    2. Applies Vocal Pocket EQ (-3.5 dB @ 1.1 kHz, -2.5 dB @ 2.6 kHz, HPF 90 Hz, LPF 9.5 kHz) to BGM.
    3. Keeps BGM cleanly 20-25 dB below voice (-36.5 to -35.0 LUFS, hard-capped <= -32.5 LUFS) with smooth
       sidechain ducking (ratio 2.6, attack 35 ms, release 320 ms), followed by transparent -14.5 LUFS
       broadcast polish (~+1 dB trim, zero +13.3 dB brickwall noise pump)."""
    if style.misuteri:
        base_lufs = -36.5
    elif style.kotoba or style.otona or style.fushi:
        base_lufs = -35.5
    elif style.chiri or style.kagaku or style.rekishi:
        base_lufs = -35.0
    else:
        base_lufs = -35.0
    ref_vol = 0.20 if style.yasei else 0.28
    vol_ratio = max(0.40, min(1.50, float(music.volume or ref_vol) / ref_vol))
    level = min(-32.5, max(-40.0, base_lufs + 5.0 * math.log10(vol_ratio)))
    fade_out = max(0.0, duration - 2.4)
    start_sec = float(getattr(music, "start", 0) or 0.0)
    if start_sec <= 0.0 and "kagaku-scifi-tension" in str(getattr(music, "path", "")):
        start_sec = 7.8   # jump straight into the haunting dark piano motif at 0.0s instead of 8s of sub-bass
    voice_in = hit_graph(hits)
    voice_pre_eq = (
        "highpass=f=75,equalizer=f=145:t=q:w=1.1:g=1.8,equalizer=f=4200:t=q:w=1.8:g=-2.4,"
        "acompressor=threshold=-20dB:ratio=2.2:attack=15:release=180:makeup=3dB,"
        "aformat=sample_rates=44100:channel_layouts=mono"
    )
    bgm_pocket_eq = (
        "aformat=channel_layouts=mono,highpass=f=90,lowpass=f=9500,"
        "equalizer=f=1100:t=q:w=1.2:g=-3.5,equalizer=f=2600:t=q:w=1.4:g=-2.5"
    )
    graph = (
        f"{voice_in}[voice]{voice_pre_eq},asplit=2[v_main][sc];"
        f"[2:a]{bgm_pocket_eq},"
        f"loudnorm=I={level:.1f}:TP=-8:LRA=9,aresample=44100,aformat=sample_rates=44100:channel_layouts=mono,"
        f"afade=t=in:st=0:d=0.30,afade=t=out:st={fade_out:.2f}:d=2.4,atrim=0:{duration:.2f}[bgm_raw];"
        "[bgm_raw][sc]sidechaincompress=threshold=0.03:ratio=2.6:attack=35:release=320:makeup=1[music];"
        "[v_main][music]amix=inputs=2:duration=first:normalize=0,"
        "loudnorm=I=-14.5:TP=-1.5:LRA=6,alimiter=limit=0.95:attack=5:release=50:level=disabled,aresample=44100[mix]"
    )
    skip = ["-ss", f"{start_sec:.2f}"] if start_sec > 0 else []
    return [*skip, "-stream_loop", "-1", "-i", music.path], ["-filter_complex", graph, "-map", "0:v", "-map", "[mix]"]


def audio_cmd(wav: Path, release, duration: float, out_mp4: Path) -> list[str]:
    """Shared FFmpeg encode command for custom frame engines (yasei, ura, okane): 30fps H.264 + -9.3 dB loudness."""
    use_voice(getattr(release, "voice", 2.4) or 2.4)
    music = getattr(release, "music", None)
    inputs, mapping = music_args(music, duration) if music else ([], [])
    return [
        "ffmpeg", "-hide_banner", "-loglevel", "error", "-y",
        "-f", "rawvideo", "-pixel_format", "rgb24", "-video_size", f"{W}x{H}", "-framerate", str(FPS), "-i", "-",
        "-i", str(wav), *inputs, *mapping, *codec_args(duration, mixed=bool(music)),
        str(out_mp4),
    ]


CLOCK_RED, CLOCK_LAST = "#ff3b30", 10.0   # the clock turns red for its last seconds


def clock_plan(release, beats, captions, intervals):
    """"countdown": (when the clock starts, when it reaches zero, the seconds it counts). It waits while the hook
    (the first line) is read, then runs to the end of the video: the seconds shown are the story's "clock", spread
    over what is left of the video, so the last word falls on zero."""
    total = int((getattr(release, "extra", None) or {}).get("clock") or 60)
    first = len(caption_chunks(beats[0].lines[0])) if beats and beats[0].lines else 1
    start = captions[first].start if first < len(captions) else 0.0
    end = intervals[-1][1] - 0.4
    return (start, max(end, start + 1.0), total)


def clock_left(plan, moment):
    start, end, total = plan
    return total * (1 - clamp((moment - start) / (end - start), 0.0, 1.0))


@lru_cache(maxsize=2)
def clock_plate(last):
    """The dark plate of the clock (its rim red for the last seconds)."""
    plate = Image.new("RGBA", (W, 240), (0, 0, 0, 0))
    draw = ImageDraw.Draw(plate)
    draw.rounded_rectangle((250, 10, 830, 170), radius=40, fill=(8, 8, 10, 215),
                           outline=CLOCK_RED if last else "#ffffff", width=6)
    draw.rounded_rectangle((250, 190, 830, 206), radius=8, fill=(8, 8, 10, 215))
    return plate


def draw_clock(frame, left, total):
    """The clock at the top of the "countdown" frame: 「残り 47.3 秒」 on a dark plate and a bar that empties under it.
    Every digit stands in its own cell, so the number does not shake as it runs."""
    last = left <= CLOCK_LAST
    plate = clock_plate(last)
    frame.paste(plate, (0, 150), plate)
    draw = ImageDraw.Draw(frame)
    colour = CLOCK_RED if last else "#ffffff"
    draw.text((290, 240), "残り", font=face_of("Sans", 44, True), fill="#ffe14d", anchor="lm")
    digits = face_of("Sans", 112, True)
    cell = round(digits.getlength("0"))
    value = f"{max(0.0, left):.1f}"
    x = 700 - cell * (len(value) - 1) - round(digits.getlength("."))
    for char in value:
        width = round(digits.getlength(".")) if char == "." else cell
        draw.text((x + width / 2, 236), char, font=digits, fill=colour, anchor="mm")
        x += width
    draw.text((716, 250), "秒", font=face_of("Sans", 52, True), fill=colour, anchor="lm")
    share = clamp(left / max(1, total), 0.0, 1.0)
    if share > 0:
        draw.rounded_rectangle((254, 343, 254 + round(572 * share), 353), radius=5, fill=CLOCK_RED if last else "#ffe14d")


def encode(beats, release, photos, demo, intervals, captions, wav, out):
    if getattr(style, "rekishi", False):
        from . import rekishi
        return rekishi.encode_rekishi(beats, release, photos, demo, intervals, captions, wav, out)
    if style.koshitsu:
        from . import koshitsu
        return koshitsu.encode_koshitsu(beats, release, photos, demo, intervals, captions, wav, out)
    if style.misuteri:
        from . import misuteri
        return misuteri.encode_misuteri(beats, release, photos, demo, intervals, captions, wav, out)
    if style.chiri:
        from . import chiri
        return chiri.encode_chiri(beats, release, photos, demo, intervals, captions, wav, out)
    if style.neon:
        from . import neon
        return neon.encode_neon(beats, release, photos, demo, intervals, captions, wav, out)
    if style.ura:
        from . import ura
        return ura.encode_ura(beats, release, photos, demo, intervals, captions, wav, out)
    if style.yasei:
        from . import yasei
        return yasei.encode_yasei(beats, release, photos, demo, intervals, captions, wav, out)
    if style.okane:
        from . import okane
        return okane.encode_okane(beats, release, photos, demo, intervals, captions, wav, out)
    if style.fushi:
        from . import fushi
        return fushi.encode_fushi(beats, release, photos, demo, intervals, captions, wav, out)
    if style.kotoba or style.otona or style.showa_cinema:
        from . import kotoba
        return kotoba.encode_cinema_v3(beats, release, photos, demo, intervals, captions, wav, out)
    global QUOTE_ON, _SCENE_HAS_RIBBON
    board = None
    if style.talk:   # the board frames: where the board stands, before the scenes are laid out
        board = board_frame()
        board.setup(release, photos)
        photos = {} if style.talk == "xpost" else photos   # "xpost" draws its pictures itself, in its card
    scenes = scenes_for(beats, release, photos, demo, intervals)
    if (style.kiroku or style.layout == "magazine" or style.talk == "2ch" or style.meiga or style.kagaku or style.shoku or style.jinja or style.edo or style.tabi or style.jintai) and sum(len(caption_chunks(line)) for beat in beats for line in beat.lines) == len(captions):
        number = 0   # the summary's cards come in with their lines: when each line starts
        for scene, beat in zip(scenes, beats):
            scene.line_starts = []
            for line in beat.lines:
                scene.line_starts.append(captions[number].start)
                number += len(caption_chunks(line))
    grain = Grain() if style.grain else None
    quotes = quote_lines(beats, captions)
    clock = clock_plan(release, beats, captions, intervals) if style.countdown else None
    if board:   # every line is a post or the narrator's caption: no quote is printed over the page
        board.prepare(beats, release, captions, intervals)
        quotes = [None] * len(captions)
    if style.fushi:   # "fushi": the cover tells the hook; no line is printed as a quote
        quotes = [None] * len(captions)
    if style.kagaku or style.jintai or style.edo or style.shoku or style.jinja or style.tabi:  # v4.0: opening line plays as full-clause floating subtitles + dedicated high-CTR cover
        quotes = [None] * len(captions)
    QUOTE_ON = bool(quotes[0])
    cover = scenes[0].render(min(1.5, intervals[0][1] * 0.3))
    QUOTE_ON = False
    scenes[0].__dict__.pop("quiet_until", None)   # the cover must not hold back the first scene's text
    _SCENE_HAS_RIBBON = False
    if style.kagaku:
        cover = draw_kagaku_v4_cover(cover, release, beats)
    elif style.jintai:
        cover = draw_jintai_v4_cover(scenes[0].photos[0].image if scenes[0].photos else cover, release, beats)
    elif style.edo:
        cover = draw_edo_v4_cover(cover, release, beats)
    elif style.shoku:
        cover = draw_shoku_v4_cover(cover, release, beats)
    elif style.jinja:
        cover = draw_jinja_v4_cover(cover, release, beats)
    elif style.tabi:
        cover = draw_tabi_v4_cover(cover, release, beats)
    elif board:
        board.draw(cover, min(1.5, intervals[0][1] * 0.3), captions[0].text, 1.0, *board.BOARD.cues[0])
    elif quotes[0]:
        draw_quote(cover, quotes[0][0], 1.0, hook=True)
    elif not style.fushi:   # "fushi": the cover has no caption
        draw_captions(cover, captions[0].text)
    if clock:
        draw_clock(cover, clock[2], clock[2])
    cover.save(out / "cover.jpg", quality=92)

    duration = intervals[-1][1]
    music = getattr(release, "music", None)
    hits = []   # Cinema v3.0 permanent ban: 0% synthetic bass thud/hit SFX on any channel
    inputs, mapping = music_args(music, duration, hits) if music else ([], [])
    cmd = [
        "ffmpeg", "-hide_banner", "-loglevel", "error", "-y",
        "-f", "rawvideo", "-pixel_format", "rgb24", "-video_size", f"{W}x{H}", "-framerate", str(FPS), "-i", "-",
        "-i", str(wav), *inputs, *mapping, *codec_args(duration, mixed=bool(music)), str(out / "video.mp4"),
    ]
    cue = 0
    frame_index = 0
    held, owners = held_quotes(beats, captions, quotes)
    speaking = voice_levels(wav, math.ceil(duration * FPS) + 2) if HOST else []
    with subprocess.Popen(cmd, stdin=subprocess.PIPE) as process:
        try:
            for number, scene in enumerate(scenes):
                while frame_index < math.ceil(scene.end * FPS):
                    moment = frame_index / FPS
                    while cue + 1 < len(captions) and moment >= captions[cue].end:
                        cue += 1
                    # in the silence between two lines the last caption (or quote) stays until the next one starts
                    shown = cue - 1 if cue and moment < captions[cue].start else cue
                    kept = held[shown] if owners[shown] == number else None   # "full": the scene's quote stays
                    QUOTE_ON = bool(quotes[shown] or kept)
                    frame = frame_at(scenes, number, moment)
                    QUOTE_ON = False
                    _SCENE_HAS_RIBBON = bool(scene.beat.evidence and (style.shoku or style.jinja or style.tabi or style.edo))
                    if HOST and style.layout == "band":   # the narrator stands in front of the scene, under the words
                        draw_host(frame, number, moment - scene.start,
                                  speaking[frame_index] if frame_index < len(speaking) else False, frame_index)
                    # the opening line of the video (scene 1's quote) is there from the first frame
                    opening = quotes[0][0] if quotes[0] and number == 0 else None
                    if board:
                        board.draw(frame, moment, captions[shown].text, moment - captions[shown].start,
                                   *board.BOARD.cues[shown])
                    elif kept:
                        draw_quote(frame, kept[0], moment - kept[1], hook=kept[0] is opening)
                    if board:
                        pass
                    elif quotes[shown]:
                        draw_quote(frame, quotes[shown][0], moment - quotes[shown][1],
                                   hook=quotes[shown][0] is opening)
                    elif not (style.fushi and number == 0):   # "fushi": no caption under the cover
                        draw_captions(frame, captions[shown].text, moment - captions[shown].start,
                                      captions[shown].end - captions[shown].start,
                                      getattr(captions[shown], "marks", ()))
                    if clock:
                        draw_clock(frame, clock_left(clock, moment), clock[2])
                    if grain:
                        frame = grain.apply(frame, frame_index)
                    if style.layout in ("ink", "band", "jidai") or style.kiroku:   # out of the dark and back into it
                        # ("band", "kiroku": the hook is seen at once, the video only goes back into the dark at its end)
                        edge = (duration - moment) / 0.8 if style.layout in ("band", "jidai") or style.kiroku else min(moment / 0.5, (duration - moment) / 0.8)
                        if edge < 1:
                            frame = Image.blend(Image.new("RGB", (W, H), "#000000"), frame, ease(max(0.0, edge)))
                    process.stdin.write(frame.tobytes())
                    frame_index += 1
        finally:
            process.stdin.close()
            close_clips()
        if process.wait():
            raise RuntimeError("FFmpeg failed")


def stills(beats, release, photos, out):
    """One frame per picture, without the voice, to check pictures and text before rendering."""
    if getattr(style, "rekishi", False):
        from . import rekishi
        return rekishi.stills_rekishi(beats, release, photos, out)
    if style.koshitsu:
        from . import koshitsu
        return koshitsu.stills_koshitsu(beats, release, photos, out)
    if style.misuteri:
        from . import misuteri
        return misuteri.stills_misuteri(beats, release, photos, out)
    if style.chiri:
        from . import chiri
        return chiri.stills_chiri(beats, release, photos, out)
    if style.neon:
        from . import neon
        return neon.stills_neon(beats, release, photos, out)
    if style.ura:
        from . import ura
        return ura.stills_ura(beats, release, photos, out)
    if style.yasei:
        from . import yasei
        return yasei.stills_yasei(beats, release, photos, out)
    if style.okane:
        from . import okane
        return okane.stills_okane(beats, release, photos, out)
    if style.fushi:
        from . import fushi
        return fushi.stills_fushi(beats, release, photos, out)
    if style.kotoba or style.otona or style.showa_cinema:
        from . import kotoba
        return kotoba.stills_cinema_v3(beats, release, photos, out)
    global QUOTE_ON, _SCENE_HAS_RIBBON
    grain = Grain() if style.grain else None
    tiles = []
    CLIP_WARN[0] = False   # a still's scene lasts a made-up 10 seconds: no warning about the length of a clip
    board, order = None, {}
    if style.talk:
        board = board_frame()
        board.setup(release, photos)
        photos = {} if style.talk == "xpost" else photos   # "xpost" draws its pictures itself, in its card
        order = board.prepare_stills(beats, release)
    total = int((getattr(release, "extra", None) or {}).get("clock") or 60)
    use_kiroku_top(beats, release)
    for index, beat in enumerate(beats):
        scene = Scene(index, beat, release, photos.get(index), False, 0.0, 10.0)   # a 10-second scene
        count = max(1, len(scene.photos))
        if board:   # one still for every line of the scene: the board as it stands when the line has been read
            count = len(beat.lines)
        quoted = 0 in beat.quotes and not style.fushi and not style.kagaku and not style.jintai   # no multi-line quote box
        held = style.layout == "full" and quoted   # "full": the scene's quote stays over its pictures
        pic_lengths = scene.lengths() if (scene.photos and not board) else [10.0 / count] * count
        pic_starts = [sum(pic_lengths[:i]) for i in range(len(pic_lengths))]
        for number in range(count):
            QUOTE_ON = quoted and (number == 0 or held) and not board
            moment = pic_starts[number] + pic_lengths[number] * 0.5
            if scene.card and number == 0:   # "kiroku": the card of the scene, seen on its first picture
                moment = min(moment, KIROKU_CARD_SECONDS / 2)
            frame = scene.render(moment)
            QUOTE_ON = False
            _SCENE_HAS_RIBBON = bool(beat.evidence and (style.shoku or style.jinja or style.tabi or style.edo))
            if HOST and style.layout == "band":
                draw_host(frame, index, 0.5 if number == 0 else 9.0, number % 2 == 1, 0)
            if board:
                line = beat.lines[number]
                info = beat.posts[number] if beat.posts else None
                board.draw(frame, order[index, number] + 0.99, caption_chunks(line)[0], 1.0, line,
                           bool(info) and board.words_of(line, info)[1])
            elif quoted and (number == 0 or held):
                draw_quote(frame, beat.lines[0], 3.0, hook=index == 0)
            if board or (style.fushi and index == 0):   # "fushi": no caption under the cover
                pass
            elif held and number and len(beat.lines) > 1:   # under the quote, a line spoken while this picture is on
                draw_captions(frame, caption_chunks(beat.lines[min(number, len(beat.lines) - 1)])[0])
            elif not (quoted and (number == 0 or held)):
                if style.kagaku or style.jintai:
                    sc_chunks = [c for ln in beat.lines for c in caption_chunks(ln)] or [""]
                    c_pick = sc_chunks[min(len(sc_chunks) - 1, (number * len(sc_chunks)) // max(1, count))]
                    draw_captions(frame, c_pick, age=1.0)
                else:
                    draw_captions(frame, caption_chunks(beat.lines[0])[0])
            if style.countdown:
                draw_clock(frame, total * (1 - index / max(1, len(beats))), total)
            if grain:
                frame = grain.apply(frame, index * 10 + number)
            name = f"scene-{index + 1:02}" + (f"-{number + 1}" if count > 1 else "")
            frame.save(out / f"{name}.jpg", quality=88)
            tiles.append(frame.resize((405, 720), Image.Resampling.BICUBIC))
    columns = min(5, len(tiles))
    rows = math.ceil(len(tiles) / columns)
    sheet = Image.new("RGB", (columns * 415 + 10, rows * 730 + 10), "#000000")
    for index, tile in enumerate(tiles):
        sheet.paste(tile, (10 + index % columns * 415, 10 + index // columns * 730))
    close_clips()
    CLIP_WARN[0] = True
    sheet.save(out / "sheet.jpg", quality=85)
    # The list of edits, scene by scene: the owner answers with "cảnh 5 đổi sang kiểu …" (names: news/edits.py).
    lines = edit_list(beats, photos, "paper" if style.grain else "news")
    (out / "edits.md").write_text(
        "# Cách edit từng cảnh\n\n" + "\n".join(f"- {line}" for line in lines)
        + f"\n\nCác kiểu chuyển động của ảnh: {', '.join(MOVES)}.\nCác kiểu vào cảnh: {', '.join(CUTS)}.\n"
        "Muốn đổi: bình luận, ví dụ \"cảnh 5 đổi sang kiểu pull-back\".\n", encoding="utf-8")
    print("Edits (also in edits.md):")
    for line in lines:
        print(f"  {line}")
    first = min(photos) if photos else None
    for index in sorted(photos):
        for number, photo in enumerate(photos[index], 1):
            hook = index == first and number == 1
            height = FUSHI_COVER_HEIGHT if style.fushi and index == 0 else photo_box()[1]   # "fushi": the cover's band
            # "kiroku": the legacy title card stays about 5 seconds over the first two pictures when masthead is set
            titled = style.kiroku and bool(getattr(release, "masthead", "")) and index == first == 0 and number <= 2
            line = None
            check_photo = photo
            if kiroku_staged() and not titled and not (beats[index].points and index):
                height, line = KIROKU_STAGE_H, 1.01
                if photo.image.width < photo.image.height * 0.95 or photo.image.width > photo.image.height * 2.15:
                    check_photo = replace(photo, fit="contain")
            elif kiroku_window() and not titled and not (beats[index].points and index):   # in the 1:1 window
                height, line = W, KIROKU_WINDOW_LINE
            elif style.ikimono:   # in the 3:2 window
                height, line = IKIMONO_SHOT, 1.0
            elif style.shoku or style.jinja or (style.edo and edo_photo_is_horizontal(photo)):
                height, line = STAGE_4_3_H, 1.01
                if photo.image.width < photo.image.height * 0.95 or photo.image.width > photo.image.height * 2.15:
                    check_photo = replace(photo, fit="contain")
            elif style.edo:
                line = 1.01
            for warning in [move_warning(check_photo, height=height), *(hook_warnings(photo) if hook else []),
                            *face_warnings(check_photo, hook or titled, height=height, line=line)]:
                if warning:
                    print(f"warning: scene {index + 1}, picture {number}: {warning}")
    if photos and faces.find(Image.new("RGB", (64, 64))) is None:
        print(f"note: faces not checked ({faces.why_off()}): pip install opencv-python-headless numpy, then look "
              "at every face yourself all the same")


def srt_time(seconds):
    milliseconds = round(seconds * 1000)
    total_seconds, fraction = divmod(milliseconds, 1000)
    minutes, sec = divmod(total_seconds, 60)
    hours, minute = divmod(minutes, 60)
    return f"{hours:02}:{minute:02}:{sec:02},{fraction:03}"


def write_subtitles(captions, path: Path):
    entries = []
    for index, caption in enumerate(captions, 1):
        entries.append(f"{index}\n{srt_time(caption.start)} --> {srt_time(caption.end)}\n{caption.text}\n")
    path.write_text("\n".join(entries), encoding="utf-8")
