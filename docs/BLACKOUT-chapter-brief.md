# Building one chapter of BLACKOUT

You build ONE chapter of an AGI adventure game, complete: pictures, views,
sounds, logic, texts, tests. Other builders build the other chapters at
the same time; the heroes (Mitchell, Murphy) are drawn by another builder.

Read first, in this order:
1. docs/BLACKOUT-verhaal.md (Dutch): the author's story. It is the law.
2. docs/BLACKOUT-ontwerp.md: tone, people, YOUR chapter's rooms and
   puzzles, and the contract (items, flags, the state at your start and
   at your end). Keep the contract exactly.
3. CLAUDE.md: the rules of this game, the number ranges of your chapter,
   how to build and test, and the AGI gotchas (every one of them cost
   somebody a day: read them all).
4. tools/genlib.py and tools/gen_all.py (docstrings), art/kit.py.
5. For how good AGI pictures and hand-drawn figures are made, and for
   complete worked chapters in exactly this framework, look at the
   author's earlier project at /home/user/ggw4 (READ ONLY): art/ch1.py,
   art/ch1_figs.py, art/ch5.py with tools/gen_ch1.py, tools/gen_ch5.py
   are good examples (a walking room, a close-up, a film, a death, hints,
   the tour STOPS). Its story, names and jokes are NOT for this game.
   Here Binny became Murphy (binny_hidden -> murphy_hidden etc.), and the
   help line is Mitchell's own thought (genlib.hints: plain sentences, no
   speaker), and there is no space suit.

Your files, and only these: art/chN.py, art/chN_*.py, tools/gen_chN.py
(N = your chapter), in YOUR OWN working copy (given to you). Don't touch
shared files; if you need a shared change (a word in the base dictionary,
a helper in genlib, a pose of Mitchell or Murphy that art/heroes.py lacks),
do the smallest thing that works inside your own files (e.g. draw the
extra pose in your own view range, built from kit.mitchell_cel /
kit.murphy_cel) and say so in your report.

The heroes: art/heroes.py in your copy may still be a PLACEHOLDER (the
old games' figures). The real one appears at
/home/user/blackout-heroes/art/heroes.py when it is ready: copy it (and
death.py from there) over yours whenever you build, and use only
kit.mitchell_cel / murphy_cel / murphy_pose and heroes' documented
functions. Until then, lay out your scenes with the placeholders: the
sizes are about the same (Mitchell 11x33, Murphy about 14x9).

What "done" means:
- ./build.sh says "Build OK" and your chapter's points are exactly its
  budget.
- Every picture is as good as AGI allows (see CLAUDE.md "Pictures"): look
  at every picture you draw, in the game, at 2x, and redraw what looks
  flat, empty, crooked or out of scale. Each room should have something
  worth looking at and a clear place to walk.
- The whole chain of the chapter has been played by typing in ScummVM
  (tools/runshot.sh), from your first room (reach it with CTRL-P, then
  switch the tour's protection off) to the hand-over into the next
  chapter's first room (a placeholder in your copy), with every point
  collected; every exit walked; every death seen, and RESTORE after a
  death works; HINT at every stage names the next step; LOOK works for
  everything a room's description names; the phrasings a player would try
  are accepted.
- STOPS and DONE give the tour the right state for every room, and DONE
  ends in exactly the contract's state for the next chapter.
- The chapter's first room or film shows the day's title card.

Usage limits can stop you mid-work: save often (your files are your
memory), and when you are resumed, look at what exists and go on.

Report at the end (short): what you built (rooms, puzzles, deaths,
points), the exact winning command chain, what you tested and how, what
is fragile or unfinished, every shared change you would like, and the
names/poses of anything other chapters might reuse (e.g. Ana, Doctor
Vale, the mill: which function draws them).
