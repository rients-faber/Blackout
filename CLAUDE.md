# BLACKOUT, starring Mitchell and Murphy

An original adventure game in AGI (played in ScummVM), 1989 style, after
the author's own story (Rients, 22-12-2026): the power goes out for good,
everywhere; Mitchell (35, apartment 3A, no hero) and his dead neighbour's
terrier Murphy get out of the city in seven days and start again at an old
water mill. Realistic and human, with dry, small humour. Talk to the
author in Dutch; game text is English.

- docs/BLACKOUT-verhaal.md: the author's story, verbatim. It is the law.
- docs/BLACKOUT-ontwerp.md: the design: tone, the people, seven chapters
  (= the story's days) with rooms and puzzles, the contract between
  chapters (items, flags, the state at each hand-over).
- docs/BLACKOUT-chapter-brief.md: how a chapter is built and tested.

The toolchain comes from the author's Galaxy Gone Wrong games (art/deel1,
deel2, deel3 hold their drawing modules: importable helpers and examples
of how to draw in AGI, NOT content for this game: nothing of those games'
characters, names, places or jokes may appear in Blackout).

## Rules of this game

- Mitchell: messy brown hair, light stubble, a little clumsy. View 0 the
  morning of day 1 (purple T-shirt, checked pajama pants, yellow
  slippers), view 1 his day clothes with the backpack, view 2 carrying
  Murphy in the sling (day 4-5), view 72 poses. Murphy: a small
  wire-haired terrier, black and tan, red bandana: view 74 walking (he
  follows from day 2, logic 81), view 73 poses. All in art/heroes.py:
  don't change them, paste them (art/kit.py mitchell_cel, murphy_cel,
  murphy_pose).
- Tone: see the design. Serious world, small dry humour (one light line a
  message at most, none in the heavy moments), no gore, no brand names,
  no real places or people. Deaths are few, realistic, fair (one warning
  first), sober with one dry line; never while tour_on is set.
- Texts: short. 1-3 sentences a message. The player is "you".
- The author plays without reading a manual: accept every phrasing a
  player would try (synonyms, "use X on Y", "put X in Y", "give X to Y"),
  give LOOK an answer for every thing a room's description names, and let
  HINT / THINK always name the next step (Mitchell's own thought).
- No dead ends, ever.
- Pictures: the best AGI can do. Clean flat shapes with black outlines,
  no speckle noise, dither only on colour seams, floors and ground in ONE
  colour (a shadow strip under a wall), light with a direction, things at
  the right scale next to each other (Mitchell is about 11 wide and 33
  high, Murphy about 14 wide and 9 high), AGI pixels are twice as wide as
  tall (a round thing needs ry about 1.7 x rx). Figures are drawn by hand
  in rows of characters (art/deel3/figs3.py put(), folk3_sprites.py),
  never built from rectangles. Everything that stands in a walking area
  is solid (a priority-0 footprint in the picture, or genlib.solid()).
  The city: an ordinary American city of today (brick and concrete
  apartment blocks, a street grid, signs without brands); after the
  blackout: no lit window anywhere, smoke, abandoned cars, daylight
  scenes in natural colours, nights really dark (black and blues, a fire
  glow). The country: green and quiet, big skies, autumn coming.

## Build and play

```
tools/setup.sh              # fresh container: agikit (+ local .agikit copy), numpy, ScummVM, Xvfb, xdotool, ImageMagick
./build.sh                  # art -> src/pic|view|sound; chapters -> scripts; agikit -> build/
tools/words.py WORD...      # is a word in the dictionary, in which group? (after a build)
tools/package.sh 0.1 OUTDIR # "Blackout 0.1.zip" for the author
XDISP=101 tools/runshot.sh build /tmp/out/prefix script.txt   # play headless
```

build.sh runs tools/genassets.py (build() of every module directly in
art/), tools/gen_all.py (the chapters -> scripts/, words, items, deaths,
tour), tools/genlogic.py (scripts -> src/logic, joins split strings) and
agikit. "Build OK" at the end, or the error.

Hand-written, shared: scripts/0 (main), 81 (Murphy follows), 91 (init),
92/93 (help), 95, 98, 99 (debug), defines.base, 90.base, 94.base;
tools/genlib.py, tools/gen_all.py, art/kit.py, art/heroes.py. GENERATED
(never edit): scripts/defines.agilogic, 77, 89, 90, 94, every room logic,
src/words.txt, src/object.json. src/words.base.txt is the dictionary the
toolchain came with (most everyday words; harmless extras).

## How a chapter is built

The game is seven chapters. Chapter N owns art/chN.py (pictures, views,
sounds; helper modules art/chN_*.py without a build() are fine) and
tools/gen_chN.py (everything else). tools/gen_all.py's docstring lists
what a chapter module exports (DEFINES, WORDS, ITEMS, DEATHS, STOPS, DONE,
GLOBAL, logics()); tools/genlib.py is the library (read its docstrings).

| ch | rooms | views | flags | vars | items | word groups | deaths | sounds | points |
|----|-------|-------|-------|------|-------|-------------|--------|--------|--------|
| 0 | 1-6   | 10-19 | f113-129 | v120-129 | 1-9 | 660-699 | 2-9 | 20-24 | 30 |
| 1 | 7-13  | 20-39 | f130-149 | v130-139 | 10-15 | 700-739 | 10-19 | 25-29 | 35 |
| 2 | 14-21 | 40-59 | f150-169 | v140-149 | 16-21 | 740-779 | 20-29 | 30-34 | 45 |
| 3 | 22-27 | 90-109 | f170-184 | v150-159 | 22-26 | 780-819 | 30-39 | 35-39 | 30 |
| 4 | 28-33 | 110-129 | f185-199 | v160-169 | 27-31 | 820-859 | 40-49 | 40-44 | 35 |
| 5 | 34-39 | 130-149 | f200-219 | v170-179 | 32-36 | 860-899 | 50-59 | 45-49 | 35 |
| 6 | 40-49 | 150-169 | f220-239 | v180-189 | 37-41 | 900-939 | 60-69 | 50-54 | 45 |

- A picture has its room's number (variants +100 and +200). Views 0, 1,
  2, 72, 73, 74 the heroes, 85 the death picture (art/heroes.py). Sounds
  1 (title tune), 4 hiss, 5 clunk, 6 beep, 10 explosion are shared
  (art/sounds.py).
- Shared flags: murphy_with f50, murphy_carried f51, pajamas_on f52,
  whistle_known f53, murphy_hurt f54; move_done f43, anim_done f44,
  sound_done f45, murphy_done f46, follow_off f47, murphy_hidden f48,
  move2_done f49, tour_on f112. Shared vars: wait_timer v41, anim_speed
  v45, temp v47, tx/ty v53/54, cut_step v55, safe_x/y v56/57, temp2 v68,
  idle_t v69; v70-v99 are scratch for a room (set them on entry).
- Objects: o1..o10 the room's, o12 Murphy (logic 81), o15 the death
  picture. Max 16.
- Points: every award is `pts(CH, "key", n)` (genlib): gen_all adds them
  up and prints what a chapter must total. 255 in all.
- Words: tools/words.py first. A new word goes in WORDS in the chapter's
  group range; more synonyms for an existing group: WORDS[that group]. A
  word another chapter already defined stays in its first group (gen_all
  prints a note); gen_all stops on a said() word that isn't in the
  dictionary and on a group-0 word in a said().
- A room: genlib.room() (walking, Murphy follows), closeup() (a picture
  you type at), film() (subtitles: sub(), do(), steps). Helpers: enter,
  ego_in (dresses Mitchell: pajamas_on -> view 0, murphy_carried -> view
  2), obj, move, reply, said_if, looks, hints, cascade, solid, die, repic.
- STOPS: every room once, in game order, with the state on arrival (the
  CTRL-P tour and ALT-N/"warp" use it: logic 77). DONE: the rest of the
  chapter's winnings and `score = <running total>;`.
- Spots (where things stand) are constants in art/chN.py; gen_chN.py
  imports them, so picture and logic can't drift apart.
- Subtitle speakers: genlib.COL["NAME"] = colour (name at most 8 letters).
- Murphy: logic 81 draws and moves him when murphy_with is set and
  neither murphy_hidden nor murphy_carried. A room where he does
  something (sniffs at a spot, goes through a gap) sets follow_off, moves
  o12 itself (view 73 for a pose, back to view 74) and gives him back
  with genlib.FOLLOW_ON.

## Testing headless

`XDISP=<number> tools/runshot.sh build <outprefix> <script>`: Xvfb +
ScummVM + xdotool (give every parallel run its own XDISP). Script lines:
`wait N`, `key KEYS`, `type TEXT`, `shot NAME`. Messages eat keystrokes:
put `key Return` and `wait 1` after every command that prints. Entering a
room stops Mitchell: press an arrow key again in each room. `key ctrl+p`
steps the tour to the next room with the state of that point (it also
switches hazards off: to test a death, walk there without the tour, or
use ScummVM's debugger: ctrl+alt+d, `setflag 112 0`, `room N`, `exit`).
Look at every screenshot you take. A chapter is done when its whole chain
has been played by typing, every exit walked, every death seen, and a
death followed by RESTORE works.

## AGI / agikit gotchas (learned the hard way in part 1)

- `said()` marks the input as parsed when it matches, even if the rest of
  the `if` fails: put non-said tests first (`if (has("x") && said(...))`).
- Group-0 words (up, with, on, to, the...) can't be used in `said()`.
- Duplicate words across groups break the dictionary; check before adding.
- No `<=` in agikit (use `< n+1`); a label needs a statement after it.
- AGI conditions are ANDs of OR-groups of single tests: `(a && b) || (c &&
  d)` compiles without an error but does the wrong thing. Use separate ifs.
- Variables are 8 bits: nothing above 255 (max_score is 255).
- `%` in a message is a format code (%v3 etc.): don't write "40%".
- v16 (ego_view_no) is synced by the interpreter: when changing Mitchell's
  view do `set.view.v(ego, ego_view_no)` too.
- Shift+F5 is the same key as F5 in ScummVM; ALT-N is `set.key(0, 49, ...)`.
- Priority: band(y) = 4 if y<48 else min(14, (y-48)//12+5). Control colour 0
  blocks; objects are blocked with priority-0 footprints; pixels with a
  higher priority hide objects. AGI always blocks control colour 0, even
  with ignore.blocks: leave a gap where a scripted walk has to pass.
- Moving ego down through a floor: manual `reposition.to.v` per cycle.
- `print.at(msg, row, col, width)` exists. Max ~16 animated objects per
  room: reuse object slots. new.room ends the logic at once.
- Free-standing furniture: draw it on its own layer, give only its own
  pixels its priority, plus a priority-0 footprint; never a priority
  rectangle (Mitchell vanishes behind thin air). Wall things priority 8.
- A barrier line drawn early gets broken by things drawn later: draw
  barriers again at the very end.
- Moving scenery that runs across the area Mitchell stands in gets pushed
  aside by the interpreter: keep it out of his way.
- A print() shows before the objects changed in the same cycle are
  redrawn: change the objects, wait a cycle or two, then print. position()
  does nothing to an object that is drawn: use reposition.to.
- The key that ends a room is still in v19 in the next room's first
  cycle: a film skips lines with `if (!new_room && have.key())`. A
  display() less than 2 cycles before a draw.pic of another picture or a
  new.room makes ScummVM wait 2 s first (to let the text be read).

Learned in GGW 2 (the second Galaxy Gone Wrong game):
- load.pic/draw.pic take a VARIABLE: load.pic(15) loads pic v15! Use
  temp = 15; load.pic(temp). The same for cycle.time / step.time:
  `anim_speed = N; cycle.time(obj, anim_speed);`.
- Flag f14 (menu_enabled) must be set after submit.menu or Esc opens no
  menu (done in logic 0).
- prevent.input() also blocks the arrow keys. Every playable room does
  accept.input() + player.control() on entry; Alt+N gives control back.
- A view with five loops doesn't turn with the direction: walkers need
  exactly four loops (Murphy walks with view 74, his poses are view 73).
- ego_view_no is overwritten by the interpreter across new.room: rooms
  where Mitchell wears something else set the view themselves.
- Coming out of a door, place Mitchell outside the door's trigger zone.
- Followers: restart follow.ego when it finishes; only cycle legs when the
  position changed; let a follower ignore objects so it isn't in the way.
- Group-0 words found the hard way: box, about, nicely/politely/kindly,
  colour and size adjectives.
- The author plays without reading the commands: accept the phrasings a
  player would try (synonyms, "use X on Y", "put X in Y"), give `look`
  and `hint` answers that help, and a LOOK answer for every thing a room
  description names .

## Lessons that bit hardest in the earlier games

- A print() shows BEFORE the objects changed in the same cycle are
  redrawn: change the objects, wait a cycle or two (wait_timer), print.
- position() does nothing to an object that is drawn: reposition.to().
- Films skip a line with `if (!new_room && have.key())` (genlib does it);
  a display() less than 2 cycles before a draw.pic of another picture or a
  new.room makes ScummVM wait 2 s: clear rows 22-24 first.
- set.priority(ego, 15) makes ScummVM ignore every control line: logic 0
  releases it on every new room.
- A view with more than four loops doesn't turn with the direction, and a
  view with 2-4 loops DOES (fix.loop a film object: genlib.obj() does).
- A footprint (priority 0) also stops scripted walks: leave a gap.
- Coming out of a door, place Mitchell outside the door's trigger zone.
- An edge exit: test ego_edge_code or a zone well inside the screen (ego's
  x is his left side: he can't get past about x 146).

## Status

22-12-2026: the framework (this file, the design, placeholders for the
seven chapters and for the heroes). Nothing playable yet.
