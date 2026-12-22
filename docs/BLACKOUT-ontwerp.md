# BLACKOUT: the design

An AGI adventure (ScummVM) after the author's story (docs/BLACKOUT-verhaal.md,
his text verbatim: READ IT FIRST, it is the law; this file only turns it
into rooms and puzzles). Present day, a fictional American city (never
named: "the city") and the country round it. The power goes out for good;
the cause stays a mystery. Mitchell (35, apartment 3A, no hero) and Murphy
(his neighbour Eli's terrier) get out of the city in seven days and start
again at an old water mill.

## Tone

Realistic and human. The disaster is serious: people die, off screen or
quietly on screen (Eli lies on his floor; nobody is shown being shot). No
gore, no zombies, no villains with speeches. The humour is Mitchell's own:
dry, self-mocking, small ("Well, at least one of us has health
insurance."). One light line per message at most, none at all in the
heavy moments (Eli, the family on the bridge, the photo). The warmth is
Murphy: he never talks, never does anything a small dog couldn't, and
gets the last word in most scenes anyway.

The player is addressed as "you" (you are Mitchell). Texts are short: 1-3
sentences a message. Films (subtitles) for the moments the story tells as
film: the prologue, the nights, the crossings, the endings.

No brand names, no real places, no real people. Nothing from the Galaxy
Gone Wrong games (no Stanley, Binny, Plum, no in-jokes from them).

## The people

- MITCHELL: warrig brown hair, light stubble, a little clumsy. Day 1
  morning: purple T-shirt, checked pajama pants, yellow slippers (view 0).
  From the evening of day 1: jeans, a grey-green jacket, sneakers, the old
  backpack (view 1). Day 4-5: Murphy in a sling of silver emergency
  blanket on his chest (view 2).
- MURPHY: small wire-haired terrier, black and tan, red bandana. View 74
  walking (follows Mitchell from day 2), view 73 poses.
- ELI (3B, the neighbour; dies in the night of day 1), ANA (nurse, north
  harbour, day 3; comes back in ending B and the epilogue), DOCTOR VALE
  (vet on the hill, day 5; Eli's... the photo: Vale, Eli and puppy Murphy
  at the mill: Eli was a friend of the family; don't explain more than the
  story does), Vale's BROTHER (owner of Alder Mill, gone to the city to
  help: never seen).
- Everybody else is nameless: "a woman with a shopping cart", "a tired
  cop", "the man at the gate".

## How it plays

- Type commands, walk with the arrows. HINT (or THINK, HELP) gives
  Mitchell's own next thought, always naming the next step.
- From day 2 Murphy follows. He helps the way a dog can: he smells things
  (the room says "Murphy sniffs at ..." when you LOOK; `follow murphy`,
  `murphy search`, `ask murphy to find/sniff`), he fits through gaps, he
  comes to the whistle (from day 3: `whistle`).
- Things in the backpack travel with you from chapter to chapter (see the
  contract below). Food and water are the story's clock, not a meter: no
  hunger bar, no dying because you forgot to eat.
- Deaths are few, realistic and fair: one warning first, never a random
  one, never a walking dead end. What kills in this world: bad water,
  spoiled food, armed people, a river, panic. The death text is sober
  with one dry line. A reviewer on the CTRL-P tour never dies.
- No dead ends: nothing you need can be lost for good; a later chapter
  never needs something an earlier chapter let you miss (the chapter that
  owns an item makes sure you leave with it).

## Seven chapters = the story's days (255 points)

| ch | story | rooms | points |
|----|-------|-------|--------|
| 0 | Prologue "The Last Morning" + Day 1 "It'll Be Back Soon" | 1-6 | 30 |
| 1 | Day 2 "Two Survivors" | 7-13 | 35 |
| 2 | Day 3 "No Way Out" | 14-21 | 45 |
| 3 | Day 4 "The Other Side" | 22-27 | 30 |
| 4 | Day 5 "A Little Kindness" | 28-33 | 35 |
| 5 | Day 6 "What Comes After Tomorrow?" | 34-39 | 35 |
| 6 | Day 7 "Alder Mill", the two endings, the epilogue Day 90 | 40-49 | 45 |

Every chapter opens with a title card in its first room or film: "DAY 3 -
NO WAY OUT" (the story's own titles).

The room lists below are the plan. The builder of a chapter may move a
puzzle to another room of the chapter, add small steps, and choose the
exact commands, but keeps: the story beats, the room numbers, the points
total, the hand-over state at the end.

### Chapter 0: The Last Morning / It'll Be Back Soon (rooms 1-6, 30 points)

- 1-2 the intro film, after the author's own description (the addition at
  the end of the story file): the game opens straight into it. The Earth
  from far away, lit everywhere; a slow zoom in steps: the Earth closer,
  the city at night, the street, the lit window of 3A, the kitchen. 06:12,
  still dark outside; the light is on, the coffee bubbles, the toaster
  glows, an egg on the electric hot plate, Mitchell in pajamas. All power
  goes out. The same steps back out, dark; on the Earth the lights go out
  piece by piece until the planet is black. Then BLACKOUT: every letter a
  lamp that falters before it holds, until the whole title stands. The
  builder divides this over rooms 1 and 2.
- 3 apartment 3A, kitchen and living room in one screen (walking, pajamas):
  the dead light, the coffee machine, the half-fried egg, the fridge, the
  tap, the desk with the game PC and the wireless mouse, the couch, the
  window, the front door (chain on), a door to 4.
- 4 bedroom and bathroom: bed, closet (clothes, the old backpack), the
  bathroom cabinet (first aid kit), a shelf (the old portable radio).
- 5 the window, a close-up you type at: the street by day (traffic jam,
  dead lights), later by evening (sirens, a glow: the old print shop a
  block away burns).
- 6 film, the night: Mitchell behind his locked door; Eli next door in 3B
  shouts for help; two bangs; silence. He does not dare go out. First
  light: almost no water or food. He has to go out. -> 7.
- The day moves by what you do (morning -> afternoon -> evening), not by a
  clock. Beats, in a free order where it makes sense: try the light /
  fridge / coffee (it'll be back soon); the phone: bars, then "network
  busy", then nothing; wait (the first times it just passes time: an hour
  becomes a morning); the tap runs weaker each time: fill the water bottle
  while it still runs (if you miss it: the kettle still holds water, so no
  dead end); the fridge warms up (eat the yoghurt in the morning: fine;
  the leftover takeaway in the evening: Mitchell refuses after a sniff, no
  death here); find the backpack; pack: water bottle, crackers,
  flashlight, phone, first aid kit, radio; the radio is dead: take the
  batteries out of the wireless mouse; the emergency broadcast (much
  bigger than thought, several countries, nobody knows when); look out of
  the window in the evening; get dressed (pajamas_on off); try the door at
  night: the chain stays on, Mitchell won't (the shouting outside) -> the
  night film starts once the pack is complete, the broadcast heard and he
  is dressed, when he tries the door or goes to bed.
- Deaths: none needed; at most one (leaning far out of the window to see
  the fire? no). This chapter is safe: the dread is outside.
- Items: 1 backpack, 2 water bottle, 3 crackers, 4 flashlight, 5 phone,
  6 first aid kit, 7 radio, 8 mouse batteries (used up in the radio).

### Chapter 1: Two Survivors (rooms 7-13, 35 points)

- 7 the gallery, third floor, first light: 3B's door broken open.
- 8 apartment 3B: Eli on the floor (say it plainly and kindly), Murphy
  beside him, won't leave. Kneel / call Murphy / say his name: he comes
  after a moment. "Come on, buddy. I guess it's just you and me now."
  (set murphy_with). Cover Eli with a blanket from the couch: points, no
  joke. Murphy's leash hangs by the door (not needed later, flavour).
- 9 the street in front of the building: crashed cars on the crossing,
  people dragging shopping carts, somebody calling a name over and over.
- 10 the avenue: a tired cop who can't help, a broken shop front; the way
  to the supermarket. A fight over a cart: walk into it after the warning
  = death (a knife, told soberly).
- 11 the supermarket: shelves nearly empty. Murphy finds what people
  missed: cans kicked under a toppled shelf (lift/push the shelf or reach
  with something), dog food. The coolers: spoiled (drink the milk / eat
  the meat after the warning = death, food poisoning).
- 12 the staff room at the back (dark: the flashlight): chocolate, spare
  batteries, a sealed bottle of water.
- 13 film, evening on the loading dock: nothing here gets refilled; no
  trucks are coming; the city can't keep them alive. They have to get
  out. -> 14.
- Items: 10 canned food, 11 dog food, 12 chocolate, 13 spare batteries,
  14 sealed water.

### Chapter 2: No Way Out (rooms 14-21, 45 points)

- 14 the north harbour: volunteers hand out drinking water, the queues,
  the quarrels. ANA with a portable radio that is dying: the hospitals
  are running out. Give her the spare batteries -> she gets Mitchell to
  one of the last tankers: fill the water bottle.
- 15 the quay: the sewage pumps have stopped, the river is fouled (drink
  from the river after the warning = death). Share your water with
  Murphy; teach him the signal: two short notes (whistle_known).
- 16 the great bridge at dusk: an armed group has taken it and robs
  whoever leaves. A family hands over its last food. A shot (heard, not
  seen). Walking onto the bridge after the warning = death. Give the
  family the chocolate on their way back: points, no reward.
- 17 under the bridge: a narrow service passage, a locked gate; Murphy
  fits through a gap; whistle: he pulls the strap that lifts the latch.
- 18 the abandoned boathouse: the ferry is laid up; a damaged rowing
  boat. Repair it with what lies there (the builder designs 3-4 honest
  steps: a patch, something to seal it, oars).
- 19 a close-up of the boat for the repair, if the builder wants one.
- 20 the crossing: Murphy in the bow, the city behind them burning in
  places. A film, or a short typed crossing (row / steer round wreckage);
  falling in = death once, after a warning.
- 21 film, night on the far bank, under the upturned boat. -> 22.
- Leaves with: the canned food and the chocolate are gone (eaten / given
  away), the spare batteries are Ana's, the sealed water is drunk.

### Chapter 3: The Other Side (rooms 22-27, 30 points)

- 22 the bank at first light: somebody stole the crackers in the night
  (footprints); Murphy limps (murphy_hurt).
- 23 the low road, flooded, blocked by abandoned cars: find a dry way
  (the flood water is foul: wading after the warning = death, or just a
  refusal if that reads better).
- 24 an abandoned ambulance: the emergency blanket; the log book: several
  people gravely ill in one street (the water).
- 25 that street: chalk marks on doors, a pump or a tap nobody should use
  (drink = death after the log's warning), somebody at a window. A small
  human moment, the builder's choice.
- 26 the old railway line: Murphy can't go on. Make a sling of the
  blanket and carry him (murphy_carried, ego view 2). A chalk sign:
  medical help in the village on the hill, with an arrow.
- 27 film, the whole night along the rails. -> 28.

### Chapter 4: A Little Kindness (rooms 28-33, 35 points)

- 28 the practice on the hill at sunrise. It is a vet's. "Well, at least
  one of us has health insurance."
- 29 the treatment room: DOCTOR VALE takes the thorn out of Murphy's paw
  (murphy_carried and murphy_hurt off; Murphy sleeps on Mitchell's jacket
  the rest of the chapter: murphy_hidden in the other rooms, or drawn
  asleep). Give her part of the first aid kit.
- 30 the yard: the hand pump (the builder makes drawing water a small
  honest puzzle: prime it, the bucket), carry water.
- 31 the kennels and the stable: water and feed the animals (two or three
  small tasks; a frightened animal to calm).
- 32 the kitchen: bread and dog food as thanks; Vale tells about ALDER
  MILL down the valley, her brother's, standing still; it can run on
  water; she gives the key.
- 33 film, they leave in the morning. -> 34.
- Items: 27 mill key, 28 bread.

### Chapter 5: What Comes After Tomorrow? (rooms 34-39, 35 points)

- 34 the road down the valley: no planes, no engines; wind, birds,
  footsteps.
- 35 the allotments: the board "Take a share. Plant two."
- 36 the plots and a shed: the last vegetables are nearly all gone; seed
  packets. Take a share and plant two (planting gives the points; taking
  everything gives none and a line from Mitchell's conscience).
- 37 the corner with old apple crates: Murphy smells something; under the
  crates, in the ground: a sealed storage tin with dried oats, a note,
  and a wooden part meant for the mill.
- 38 the valley further on: a stream to cross, a wary farmer or an empty
  farm, the builder's choice; quiet.
- 39 film, towards evening the mill comes in sight. -> 40.
- Items: 32 seeds, 33 oats, 34 wooden cog (the mill part), 35 note.

### Chapter 6: Alder Mill, the endings, Day 90 (rooms 40-49, 45 points)

- 40 the mill among the trees by the river: the wheel stands still, the
  roof needs work. Murphy runs ahead: he knows the place.
- 41 inside the mill: the gears; the damaged drive; the notes left
  behind; fit the wooden cog.
- 42 the mill race and the sluice: clear it, let the water in, carefully.
  The wheel creaks and turns. (The heart of the game: make it a moment.)
- 43 the miller's house: the enamel dog bowl in the cupboard; the photo
  falls out (Vale, Eli, a puppy at the wheel). "So that's how you knew
  the way." Cook the oats with the last clean water; make Murphy a bed of
  a basket and a blanket. Vale's message on the table: "Can you mill for
  the families downriver?"
- 44 film: Murphy lays one piece of his food on Mitchell's shoe. Safe,
  for the first time in seven days. The empty chairs.
- 45 the choice, at the table (typed; both are right, same points):
  ending A "A Place Called Home" (keep the mill, grind for trade) or
  ending B "A Seat at the Table" (a common kitchen with Vale and Ana).
- 46 film, ending A. 47 film, ending B (Vale brings the first sack, Ana
  twelve bowls; by winter twenty chairs).
- 48 film, the epilogue, Day 90: the wheel turns, smoke, bread, people;
  Mitchell with a beard and rough hands, Murphy beside him. Two short
  notes. "Come on, Murph. We've got work to do."
- 49 the end card: "The grid never came back. / The mill did. /
  BLACKOUT", the score, thanks.
- Items: 37 photo, 38 dog bowl (and what the builder needs).

## The contract between chapters

Shared flags (scripts/defines.base): murphy_with f50, murphy_carried f51,
pajamas_on f52, whistle_known f53, murphy_hurt f54. Shared views: 0, 1, 2
Mitchell, 72 Mitchell's poses, 73 Murphy's poses, 74 Murphy walking, 85
the death picture (art/heroes.py).

Item numbers and names are fixed here (the owner chapter defines them in
its ITEMS; other chapters use the exact name in has()/drop()):
1 backpack, 2 water bottle, 3 crackers, 4 flashlight, 5 phone, 6 first
aid kit, 7 radio, 8 mouse batteries | 10 canned food, 11 dog food, 12
chocolate, 13 spare batteries, 14 sealed water | 16-21 chapter 2's own |
22 emergency blanket (+ 23-26 chapter 3's own) | 27 mill key, 28 bread
(+ 29-31) | 32 seeds, 33 oats, 34 wooden cog, 35 note | 37 photo, 38 dog
bowl (+ 39-41).

State when a chapter STARTS (the chapter before ends in exactly this; its
DONE and the next chapter's first room agree):

| start of | score | carries | flags |
|----------|-------|---------|-------|
| ch1, room 7 | 30 | backpack, water bottle, crackers, flashlight, phone, first aid kit, radio | pajamas_on off |
| ch2, room 14 | 65 | + canned food, dog food, chocolate, spare batteries, sealed water | murphy_with |
| ch3, room 22 | 110 | backpack, water bottle, flashlight, phone, first aid kit, radio, dog food (crackers are dropped by ch3's opening: the theft) | murphy_with, whistle_known |
| ch4, room 28 | 140 | the same without crackers; the emergency blanket is the sling (dropped) | murphy_with, murphy_hurt, murphy_carried, whistle_known |
| ch5, room 34 | 175 | + mill key, bread | murphy_with, whistle_known (hurt and carried off) |
| ch6, room 40 | 210 | + seeds, oats, wooden cog, note | the same |

A chapter may only need things from this table. Chapter 3 drops
"crackers" itself in room 22.
