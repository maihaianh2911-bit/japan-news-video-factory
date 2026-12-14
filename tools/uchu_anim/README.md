# tools/uchu_anim — the clips drawn in code for channel 4 (`uchu`)

Short clips (Remotion, 1080 × 1920, 30 frames a second, 5 seconds at most, no sound) that a channel-4 story shows
like pictures: a search `file:stories/media/<story>/<clip>.mp4`, a pick with a `note` and `"move": "hold"`, and a
`<clip>.credit.txt` beside the clip (first line: what it is drawn from and its licence, then 「コードで描いた動き
（Remotion）」; the find stage credits the clip by it).

The rules of channel 4 are in `CLAUDE.md` (the block "`uchu` — channel 4"). This page is the how-to.

## The model: `2026-12-11-thu-uchu-taiyo-nashi` (owner, 11/12/2026: "lấy video vừa làm làm video mẫu")

"What if the Earth lost the Sun", 67.6 s, 25 pictures: 16 clips of the composition `taiyo` and 9 real photographs.
Its story is `stories/2026-12-11-thu-uchu-taiyo-nashi.json`, its clips and their credits
`stories/media/2026-12-11-thu-uchu-taiyo-nashi/`, the recipe of each clip
`tools/uchu_anim/clips/2026-12-11-thu-uchu-taiyo-nashi.json`.

## A new video, step by step

1. Once in a session: `bash tools/setup_session.sh` (the typeface), `bash tools/voicevox_session.sh` (the voice
   engine), `cd tools/uchu_anim && npm install`, then `python tools/uchu_anim/prep_earth.py` (the Earth's maps kept
   in this folder go to `public/`; `prep.py <picture>` for a planet cut out of an agency's drawing).
2. Lay the story out: one picture for each thing the words say, 2–3.5 seconds each. Write the `file:…mp4` searches
   and the picks of the clips **before the clips exist**, and their recipes in `tools/uchu_anim/clips/<story>.json`
   (`{"<clip>": {"composition": "taiyo", "props": {"shot": "kieru"}}}`; `"crf": 24` for a clip heavy with grain).
   Not under `stories/`: the workflow takes every `.json` there for a story.
3. `python tools/uchu_anim/clips.py stories/<story>.json` reads the story with the real voice and prints, for every
   picture, when it comes and how long it stays, and for every clip the length it needs: **its time on screen plus
   half a second** (the next picture fades in over it for that long; a shorter clip is slowed down by the frame).
4. `… clips.py stories/<story>.json --stills [clip …]`: three moments of each clip on one sheet
   (`out/stills/<clip>.jpg`: first frame, middle, the last frame seen whole). Look at them, change the code, again.
5. `… clips.py stories/<story>.json --render [clip …]`: the clips, into `stories/media/<story>/`, each at its length
   (about 40 seconds a clip). Write each clip's `<clip>.credit.txt`.
6. Push with the story at `"stage": "find"` (the machine registers the clips beside the photographs it finds), pick,
   preview, review, `"stage": "render"`, as for every video.
7. **When a line of the story changes, the times change**: run step 3 again; it says which clips must be rendered
   again (`<-- the file is … s: render it again`).

## What a clip must keep to (learned on the model's two versions)

- **Where things stand.** The frame draws over a clip: the tag (y 196), the label (y 318–430; a note of 9 characters
  or more takes two rows), the captions (y 1210–1330), and over the first scene the hook, big, from y 975. So what
  matters of a clip stays between y 430 and y 1200; under a hook, above y 960.
- **The last half second is only seen under the next picture.** What the clip tells is over by `T - TAIL`
  (`TAIL = 0.5`). Words and figures drawn in a clip fade in after 0.2 s and out before `T - TAIL` (`shown(t, T)`),
  or they show through the next picture as a ghost.
- **A figure that runs reaches its value when the voice says it** (the temperature of `kooru`), not at the end.
- **The first clip moves from its first frame** (`hajime`: the event itself inside the first second), and a long hook
  is cut in two `"quote"` lines at a comma, each with its own clip.
- **After an event, everything looks like it**: once the Sun is gone the Earth is drawn `cold` (dim, blue, only the
  ice pale), never lit like day again.
- **The same thing is not shown twice from the same place**: the frozen globe is seen whole once, then from its limb
  (`taiki`), drawing back (`koori`), cut open (`naka`), small among the stars (`samayou`, `ginga`).
- **A real photograph between two clips** wherever the words name something of the real world (drift ice, a frozen
  forest, Pluto's nitrogen ice, a vent on the sea floor): the video must not look like one long drawing.
- A clip before a hard cut still needs its half second (the frame slows a shorter clip whatever the cut).

## The composition `taiyo`: one clip a `shot`

`--props='{"shot": "<name>", "seconds": <n>}'` (`"photo": true` for `ginga`: it lies on `public/ginga.jpg`).
The Earth is `src/earth.ts`: a lit sphere drawn for every frame from three maps (day, city lights, clouds), turned by
`lon`, changed by its `Look`.

| Shot | What is seen | The words it went with in the model |
| --- | --- | --- |
| `hajime` | the Earth comes off its orbit: a ring of light, the Sun and the dashed orbit shrink away behind it | the hook, first half |
| `tobidasu` | from far: the Earth flies off along a straight line, the orbit stays empty | the hook, second half |
| `hikari` | the Sun at the left, a front of light crossing to the Earth, a counter running to 8分19秒 | sunlight takes 8 minutes |
| `kieru` | the sunlight snaps off: a black Earth with its city lights, the stars come out | 8 minutes later, black sky |
| `countdown` | the dark Earth over a line of four steps (8分, 1週間, 1年, 数百年) lighting up in turn | the countdown starts |
| `kooru1` | the cold Earth, ice coming down from the poles, the temperature running 15 → −1 度 | a week later, under 0 度 |
| `kooru2` | the ice reaches the tropics, the city lights go out, −1 → −70 度 | a year later, −70 度 |
| `kooru3` | the whole globe white, −70 → −200 度 | centuries later, −200 度 |
| `ten` | a frozen plain, the Sun one small point of light in a sky of stars | the Sun is a point of light |
| `taiki` | the limb of the Earth from close: the blue rim of air sinks onto the ice as white dust | the air itself freezes |
| `yuki` | snow falling on frozen ground under the stars | nitrogen and oxygen fall as snow |
| `koori` | the white globe without its rim of air, the view drawing back fast | a ball of ice without air |
| `naka` | the frozen Earth cut open: ice, sea, and a glowing centre | not all life disappears |
| `netsu` | under the ice and the black sea: heat rising through a vent on the sea floor | heat from the centre of the Earth |
| `samayou` | the small frozen Earth drifting across the stars | the Earth that lost the Sun |
| `ginga` | the tiny Earth drifting across a real photograph of the Milky Way, into black | for ever through the dark galaxy |

A new shot is a new component in `src/Taiyo.tsx` and one more branch in `Taiyo`; a clip for another subject is a new
composition in `src/` and `Root.tsx`. What can be reused as it is: `Earth` with a `Look`, `Sun`, `Stars`, `Temp` (the
running temperature), `Ground`, `shown`, and of `common.tsx` the sky, the planet disc and a seeded random.

### The `Look` of the Earth (`src/earth.ts`)

`lon` (the longitude in the middle), `sun` (1 to 0: sunlight), `fill` (the faint light it is seen by once the Sun is
gone), `lights` (city lights), `ice` (0: today's caps, 1: ice to the equator, 1.12: all of it), `clouds`, `atmo` (the
blue rim of air), `haze`, `cold` (1: land and sea as starlight shows them, dim and blue). A change over a clip is a
`mix(a, b, ease(seg(t, from, to)))` on one of them.

### The maps kept here

`earth_day.jpg` (Blue Marble: Next Generation + topography + bathymetry, Reto Stöckli, NASA Earth Observatory) and
`earth_lights.jpg` (Earth's City Lights by DMSP, 1994-1995, NASA GSFC / NOAA NGDC), public domain, from Wikimedia
Commons, 1920 × 960; `earth_clouds.jpg` (the sample texture of three.js, MIT License); `milky_way.jpg` (the centre of
the Milky Way, 2MASS/G. Kopan, R. Hurt, public domain, from Commons). The credit of a clip drawn from them: the
model's `hajime.credit.txt` and `ginga.credit.txt`.

## The composition `mokusei` (issue #207, 13/12/2026: "What if you jumped into Jupiter in a spacesuit")

Twenty shots in `src/Mokusei.tsx`, one thing running through them as the Earth runs through `taiyo`: **an astronaut
falling into Jupiter**, cut out of NASA's photograph of Bruce McCandless II (1984), through a planet drawn from the
Cassini map (`src/jupiter.ts`: `drawJupiter` with a `JLook`, as `earth.ts` draws the Earth). Run
`python tools/uchu_anim/prep_jupiter.py` once (no argument: the map and the cut-out kept in this folder,
`jupiter_map.jpg` and `astronaut.png`; it also makes the two clouds of noise `fog1.png`, `fog2.png`). The shots, in
the order of the story: `tobikomu` (the dive at the planet), `jikan` (a stopwatch that ends on 「？分」), `eien` (∞
over an endless fall), `kumo` (into the cloud tops of the map), `kurayami` (the light from above going out), `sumi`
(ink poured over everything), `inazuma` and `kyodai` (one flash; then the whole deck lit, stroke after stroke),
`gyakuten` (blue cold turned to a red heat, the astronaut turning over), `ondo` (a thermometer from −150度),
`atsuryoku` (arrows closing in), `sakaime` (気体／液体, the line melting), `kiri` (a fog of hot hydrogen), `nimankm`
(the planet cut open to 2万km), `kyokugen` (counters to 200万倍 and 1万度), `oshitsubusu` and `kinzoku` (hydrogen
molecules crushed, then a pool of liquid metal with sparks), `oshikaesu` (pushed back by the sea of metal),
`tadayou` (floating deep inside), `kyojin` (the planet seen from close, drawing back, into black). Reusable for any
fall into a gas giant or a star: `Astro` (the cut-out at a place, size and angle; its head points up at `rot` −40),
`Fog`, `Glow`, `Bolt` (lightning), `Streaks`, `Molecules`, `Sea`. The clip credits: `stories/media/2026-12-13-
mokusei-dive/*.credit.txt`.

## The composition `jiten` (issue #216, 14/12/2026: "What if the Earth stopped turning")

Sixteen shots of the Earth (and a seventeenth of a photograph) in `src/Jiten.tsx`, the Earth drawn by `src/world.ts`: the lit sphere of `earth.ts`, seen from any
latitude (`WLook`: `lat`, `tilt`, `sunDir`), with two things more. **`cloudShift`** slides the clouds east over the
ground (the air that goes on when the ground has stopped), and **`level`** (0 to 1) moves the sea from today's to
where it settles without the spin: an equatorial continent all the way round between two polar oceans. Run
`python3 -I tools/uchu_anim/prep_jiten.py <folder>` once: it downloads the Terrain Tiles of Mapzen (AWS Open Data, zoom
3, 64 tiles, 5 MB, into `<folder>`), and writes `earth_elev.png` (the height of the ground and of the sea floor,
metres + 11000 in the red and green bytes), `earth_seabed.jpg` (the bare sea floor, hillshaded sand) and
`earth_tomaru.jpg` (the end state, only to look at), here and in `public/`. The sea of the model is Esri's (2010,
Witold Fraczek): the rock keeps its bulge of 21.4 km and the sea becomes a sphere of the same volume, −9.7 km at the
equator, +11.7 km at the poles (the docstring of `prep_jiten.py` says why this and not the stricter 11 km).

The shots: `kaiten` and `tomaru` (the hook: the Earth turning fast in a ring of arrows; ピタリ, 0.62 s into `tomaru`, it
stops dead, jolts, a ring of shock runs out, the arrows turn red; both above y 960), `tokyo` (close on Japan, Tokyo
carried east on its parallel), `kansei` (the ground stops, the clouds race on, 「地面は停止」), `kuuki` (winds round the
still Earth), `shizuka` (the storm thinning, the day line fixed), `ichinen` (the Earth once round the Sun, a marked
place in daylight once: 「1日＝24時間」 struck out for 「1年」), `nishi` and `yokogiru` (a dry plain facing south: the Sun up
in the west, then over the sky to the east as 1–6か月 counts), `fukurami1` (the globe spinning, its bulge drawn far too
large), `fukurami2` and `nagareru1` (the Earth cut pole to pole, out of scale: the sea gathers at the equator; the
turning stops and the sea goes round, the rock standing out of it at the equator), `nagareru2` (on the globe, the sea
leaving the equator for the poles), `tairiku` (the continent, a gold ring round it), `futatsu` (the view from over the
north to under the south: the two seas), `saigo` (night on the plain, the Sun peeping up in the west, into black).
A seventeenth, `nagedasu`, is a real photograph thrown east: it stands still (a slow push-in) until `nage.from`
seconds, shakes, then is smeared and flung to the right faster and faster, white streaks racing across (`nage.iw`,
`ih`, `ox`, `oy` place the photograph; a foot above the frame's is faded to black). #216 uses a street of houses and a
car (`stories/media/2026-12-14-jiten-teishi/nagedasu-street.jpg`, enlarged with `python3 tools/upscale.py <it>
tools/uchu_anim/public/jiten_street.jpg --long 3600`), thrown as the voice reaches 「すべてが音より速く」.
Reusable: `Globe` (a `WLook` at a place and size), `pt`, `parallel`, `runs` and `Head` (a parallel or a meridian on the
globe as a line with an arrowhead, its hidden part left out), `Section` (the cut Earth), `Plain` (a plain in perspective,
drawn row by row from a map), `SkyGrad`, `SunDisc`, `Compass` (東 and 西 on the horizon). The clip credits:
`stories/media/2026-12-14-jiten-teishi/*.credit.txt`.

## The older compositions (issue #199, a planet of another star)

`kidou` (the camera draws back from the planet to its star and the orbit), `katagawa` (one face always to the star),
`kaze` (wind streaks across the planet), `ame` (molten glass driving sideways through a blue sky). They draw on
`public/planet.png`, cut out of the story's own agency picture by `python tools/uchu_anim/prep.py <picture>`, and are
rendered one by one with `bash tools/uchu_anim/render.sh <composition> <out.mp4> --props='{"seconds": 3.6}'`
(`CRF=24` before it for a smaller file) or through `clips.py` with a recipe.
