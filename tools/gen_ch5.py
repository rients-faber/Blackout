"""Blackout, chapter 5: Day 6, "What Comes After Tomorrow?" (rooms 34-39,
35 points). The quiet chapter: no deaths, no hurry.

34 the road down the valley (the title card first: pic 134). Left: back
up the hill (refused); right edge -> 35.
35 the gate of the allotments and the board "Take a share. Plant two."
Left -> 34; through the open gate -> 36; right edge -> 38 (only with the
seeds and the tin's contents: Murphy sits down and looks back).
36 the plots: the shed (not locked), the rain barrel, three beds. Bottom
edge -> 35, right edge -> 37.
37 the corner under the old apple tree: Murphy scratches at the crates.
Left edge -> 36.
38 the stream: the footbridge is gone, a plank lies in the grass; the
farm beyond. Left -> 35, right edge (over the plank) -> 39.
39 film: the afternoon's walk (pic 39), towards evening the mill comes
in sight (pic 139) -> 40.

The chain (35 points):
  34: listen                                   +2
      read sign                                +1
  35: read board                               +2
      open gate                                +1
  36: open shed                                +2
      get seeds                                +3
      get trowel                               +1
      get vegetables (a share, once)           +1
      plant seeds (needs seeds and trowel)     +5
      water seeds                              +2
  37: move crates                              +3
      dig (needs the trowel)                   +4
      open tin (oats, wooden cog, note)        +5
  38: put plank across stream                  +3
      (wave at the farm: a wave back, no points)
Needed to go on: the seeds and the tin. The trowel stays on the gate.
Objects: 34: o1 birds. 36: o1 the shed's open door, o2 the vegetable bed,
o3 the planted bed. 37: o1 the crates, o2 the patch/hole/tin, o3 flying
dirt. 38: o1 the plank in the grass, o2 chimney smoke, o3 the far figure.
39: o1 Mitchell, o2 Murphy, o3 birds.
Scratch: v70 a room's little state, v71 a countdown, v72 another.
"""
import os
import sys

TOOLS = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [TOOLS, os.path.join(TOOLS, "..", "art")] + [
    os.path.join(TOOLS, "..", "art", d) for d in ("deel1", "deel2", "deel3")]
from genlib import *        # noqa: E402,F401,F403
import genlib               # noqa: E402

CH = 5
P = lambda key, n: pts(CH, key, n)      # noqa: E731

DEFINES = """
#define ch5_card_seen           f200  // the day's title card has been shown
#define listened            f201
#define ch5_sign_read           f202
#define board_read          f203
#define ch5_gate_open           f204
#define shed_open           f205
#define seeds_got           f206
#define trowel_got          f207
#define share_taken         f208
#define planted             f209
#define watered             f210
#define crates_moved        f211
#define dug                 f212
#define tin_open            f213
#define plank_down          f214
#define waved               f215
#define seen35              f216  // first looks
#define seen36              f217
#define seen37              f218
#define seen38              f219
#define car_n               v170  // how often the car has been searched
#define crossed_n           v171  // times over the plank
"""

WORDS = {
    0: "watering rain dried wooden storage garden two",
    64: "plants",
    460: "posts",
    809: "berries blackberries",
    850: "ridge country landscape",
    159: "hear",
    276: "fields stubble",
    287: "beds",
    560: "poles",
    496: "stones",
    418: "lane footpath",
    498: "pit",
    326: "",
    860: "signpost",
    861: "bird birds flock crow crows",
    862: "river",
    863: "tractor",
    864: "valley hill hills",
    865: "seeds seed packets packet sachets",
    866: "trowel spade shovel",
    867: "vegetables vegetable carrot carrots chard veg greens",
    868: "vines beanpoles teepee",
    869: "pumpkin pumpkins",
    870: "sunflower sunflowers",
    871: "wheelbarrow barrow",
    872: "rhubarb",
    873: "apple apples windfall windfalls",
    874: "tin",
    875: "oats",
    876: "cog cogwheel gear part pinion",
    877: "compost",
    878: "fork pitchfork",
    879: "bathtub tub bath herbs",
    880: "brambles bramble blackberry",
    881: "stream brook creek",
    882: "farm farmhouse barn silo porch",
    883: "scarecrow",
    884: "heron",
    885: "wave",
    886: "barrel butt rainwater",
    887: "gardens allotment allotments plot plots",
    888: "share",
    889: "everything",
    890: "latch loop",
    891: "silence quiet",
    892: "plane planes airplane airplanes",
    893: "farmer person figure woman somebody someone",
    894: "sow",
    895: "soil dirt",
    896: "cloth",
    897: "chimney",
    898: "drag lay",
    899: "seedheads line",
}

NOTE = ("In pencil, in a steady hand: \"For Alder Mill. The pit wheel's pinion is going "
        "and this is its spare: apple wood, the old way. If I don't get down the valley "
        "myself, whoever you are: take it. The oats are for your trouble. Plant "
        "something.\"")

ITEMS = [
    (32, "seeds", "seeds",
     "Paper seed packets from the shed, saved and labelled by hand: runner beans, winter "
     "kale, carrots, squash. Next spring, if somebody is there to see it."),
    (33, "oats", "oats|bag",
     "A cloth bag of dried oats, stencilled by hand. A couple of pounds, dry as the day "
     "it went into the tin."),
    (34, "wooden cog", "cog",
     "A cog cut from apple wood, a square eye in the middle, the teeth rubbed with "
     "grease. It was made for one machine and it has been waiting for it."),
    (35, "note", "note", NOTE),
    (36, "trowel", "trowel",
     "A garden trowel, the handle worn to the shape of somebody else's hand."),
]

DEATHS = []

START = ("set(murphy_with);\nset(whistle_known);\nreset(murphy_hurt);\nreset(murphy_carried);\n"
         "reset(pajamas_on);")

STOPS = [
    (34, START),
    (35, "set(ch5_card_seen);\nset(listened);\nset(ch5_sign_read);\nscore = 178;"),
    (36, "set(seen35);\nset(board_read);\nset(ch5_gate_open);\nscore = 181;"),
    (37, 'set(seen36);\nset(shed_open);\nset(seeds_got);\nget("seeds");\nset(trowel_got);\n'
         'get("trowel");\nset(share_taken);\nset(planted);\nset(watered);\nscore = 195;'),
    (38, 'set(seen37);\nset(crates_moved);\nset(dug);\nset(tin_open);\nget("oats");\n'
         'get("wooden cog");\nget("note");\ndrop("trowel");\nscore = 207;'),
    (39, "set(seen38);\nset(plank_down);\nscore = 210;"),
]

DONE = "score = 210;"

# Mitchell's own next thought, for every room of the gardens
HINT = [
    ("!ch5_gate_open", "The board all but asks you in. Open the gate."),
    ("!shed_open", "The shed in the gardens might hold something. Open it."),
    ("!seeds_got", "The seed packets in the shed. Take them."),
    ("!trowel_got", "You'll want something to dig with. There was a trowel in the shed."),
    ("!planted", "Take a share, plant two. Plant seeds in the empty bed, by the shed."),
    ("!watered", "Seeds want water. There's a rain barrel and a watering can by the shed."),
    ("!crates_moved", "Murphy is after something in the far corner of the gardens, under "
                      "the apple crates. Move them."),
    ("!dug", "The earth under the crates has been turned before. Dig there."),
    ("!tin_open", "Open the tin."),
    ("!share_taken", "The board said take a share. There are a few carrots left in the "
                     "bed by the shed. A share, mind."),
]
HINT_LAST = "Nothing more to do here. The road goes on down the valley, past the gate."


def blk(code, ind="    "):
    return "".join(ind + l + "\n" for l in code.strip("\n").split("\n"))


def near(cond, far, body, ind="    "):
    """body when Mitchell stands where cond says, else the 'walk over' text."""
    return (f"{ind}if ({cond}) {{\n" + body + f"{ind}}}\n{ind}else {{\n"
            + pr(far, ind + "  ") + f"{ind}}}\n")


def first(flag, text, ind="  "):
    """The room's first look."""
    msgs = [text] if isinstance(text, str) else text
    return f"{ind}if (!{flag}) {{\n{ind}  set({flag});\n" + prs(msgs, ind + "  ") + f"{ind}}}\n"


def push(x=None, y=None, ind="  "):
    """Put Mitchell back a step and stop him."""
    s = ""
    if x is not None:
        s += f"{ind}tx = {x};\n"
    if y is not None:
        s += f"{ind}ty = {y};\n"
    return s + f"{ind}reposition.to.v(ego, tx, ty);\n{ind}ego_dir = stopped;\n"


def common():
    """Replies that work in every playable room of the day."""
    r = reply([["eat", "oats"]],
              "Dry, they'd take you a week. They want water and a fire and a pot, in that "
              "order.", pre='has("oats") && ')
    r += reply([["eat", "seeds"]],
               "You are not that hungry. Nobody should ever be that hungry.",
               pre='has("seeds") && ')
    r += reply([["use", "cog"], ["look", "mill"], ["use", "key"]],
               "Alder Mill is down the valley. Whatever needs fitting or unlocking is "
               "there, not here.")
    r += reply([["talk", "murphy", "search"], ["murphy", "search"], ["talk", "murphy", "smell"],
                ["murphy", "smell"], ["follow", "murphy"]],
               "Murphy sniffs the wind, sneezes, and looks at you. Nothing here worth a "
               "dog's time.")
    r += reply([["talk", "murphy"], ["talk", "murphy", "rol"]],
               "Murphy tilts his head. He's a good listener. He has to be.",
               pre="murphy_with && ")
    r += reply([["look", "sky"], ["look", "cloud"]],
               "Fair-weather clouds and not one white line drawn across the blue. You "
               "hadn't known how much of the sky was aircraft.")
    r += reply([["look", "plane"], ["listen", "plane"]],
               "There are none. That is the point.")
    return r


def listen_reply(text):
    return reply([["listen"], ["listen", "rol"], ["look", "silence"], ["listen", "silence"]],
                 text)


# ------------------------------------------------------------ 34: the road
def logic34():
    import ch5
    bx, by = 118, 24
    init = """  if (ch5_card_seen) {
""" + blk(picture(34)) + """  }
  else {
""" + blk(picture(134)) + "  }\n" + loads((130,), (45,)) \
        + obj("birds", 130, 0, bx, by, pri=4, cycle=True, speed=3) + """  anim_speed = 4;
  step.time(birds, anim_speed);
  reset(move_done);
  move.obj(birds, 58, 8, 1, move_done);
""" + ego_in({35: (138, 142)}, (6, 142)) + """  if (!ch5_card_seen) {
    set(ch5_card_seen);
    prevent.input();
    program.control();
    cut_step = 90;
    wait_timer = 50;
  }
"""
    cycle = """if (cut_step == 90 && !new_room && have.key()) {
  wait_timer = 0;
}
if (cut_step == 90 && wait_timer == 0) {
""" + repic(34) + """  accept.input();
  player.control();
  cut_step = 91;
  wait_timer = 4;
}
if (cut_step == 91 && wait_timer == 0) {
  cut_step = 0;
""" + pr("The road runs down off the hill into a wide valley. Fields, hedges, a river "
         "like a dropped ribbon. Murphy trots beside you on four good legs.", "  ") \
        + pr("It takes you a while to work out what is wrong with it. Nothing is. It's "
             "only very quiet.", "  ") + """}
if (isset(move_done)) {
  reset(move_done);
  erase(birds);
}
if (ego_edge_code == left_edge && cut_step == 0) {
""" + push(x=3) + pr("Back up the hill are the practice, the rails, the river and the "
                     "city, in that order. You've done all of those. Down the valley, "
                     "then.", "  ") + """}
if (ego_edge_code == right_edge && cut_step == 0) {
  new.room(35);
}
"""
    r = reply([["look"], ["look", "road"], ["look", "valley"]],
              "A country road going down into the valley, past a line of utility poles. "
              "A car stands abandoned on the verge by a signpost. Beyond the fence: "
              "fields, a tractor, the river. The road goes on to the right.")
    r += said_if([["listen"], ["listen", "rol"], ["look", "silence"], ["listen", "silence"],
                  ["wait"]],
                 """    stop.motion(ego);
    sound(45, sound_done);
    if (!listened) {
      set(listened);
      """ + P("listen", 2) + """
    }
""" + pr("You stop, and so does the only noise for a mile: your own shoes. No planes. No "
         "engines. No traffic, not even far off.")
                 + pr("Wind in the dead wires. Birds, a lot of birds. Murphy's nails on "
                      "the road. That is the whole list.") + "    start.motion(ego);\n")
    r += said_if([["read", "sign"], ["look", "sign"], ["read", "signpost"],
                  ["look", "signpost"], ["read", "post"]],
                 """    if (!ch5_sign_read) {
      set(ch5_sign_read);
      """ + P("sign", 1) + """
    }
""" + pr("Two arms, both pointing on down the road: ALDER MILL, and under it GARDENS. "
         "Somebody has scratched the miles off. Miles were for cars."))
    r += said_if([["search", "car"], ["open", "car"], ["look", "car"], ["enter", "car"],
                  ["look", "car", "door"], ["open", "car", "door"], ["search", "seat"]],
                 """    car_n++;
    if (car_n == 1) {
""" + pr("A blue sedan with its door open, dust on the roof, leaves on the hood. It "
         "stopped here six days ago with everything else and somebody simply got out "
         "and walked.", "      ") + """    }
    if (car_n == 2) {
""" + pr("You lean in over the fence. A road map, a child's seat in the back, a parking "
         "stub from the city. Nothing to take. You push the door shut; it seemed "
         "polite.", "      ") + """    }
    if (car_n > 2) {
      car_n = 2;
""" + pr("It's a car. It was a very good idea for about a hundred years.", "      ")
                 + "    }\n")
    r += reply([["drive", "car"], ["start", "car"], ["use", "car"], ["drive"],
                ["start", "engine"], ["use", "key"], ["get", "car"]],
               "The key is still in it. You turn it anyway. Not a click, not a light. "
               "Murphy watches you do it, kindly.")
    r += reply([["push", "car"]],
               "Pushed where? Downhill is where you're going anyway, and you weigh less.")
    r += looks({
        "poles|wire|pole": "Utility poles marching down the valley, the wires slack. One "
                           "has come down. The birds don't care what used to run through "
                           "them.",
        "bird": "Starlings on the wires, in a row, like notes on a stave. They have the "
                "wires to themselves now, and they sound as if they know it.",
        "grass|river": "Stubble, plough, pasture, hedges between. And the river: where it "
                       "goes, the mill must be.",
        "tractor": "A red tractor in the stubble, a long way off, stopped in the middle "
                   "of a row. The field got finished by nobody.",
        "hill": "Hills, blue with distance. From up here it all looks exactly as it "
                "always did. That's the strange part.",
        "tree": "A big old tree by the road, going yellow from the top down. Autumn "
                "is on time. Good to know something is.",
        "fence": "A post-and-rail fence along the verge. Still doing its job. No "
                 "electricity needed.",
        "leaves": "The first leaves are down. Nobody will blow them off this road with a "
                  "machine.",
    })
    r += reply([["talk", "bird"], ["get", "bird"], ["whistle", "bird"]],
               "The starlings rise all together, turn once, and settle again two poles "
               "further on. You weren't the important thing in their day.")
    r += reply([["climb", "fence"], ["climb", "poles"], ["climb", "tree"], ["jump", "fence"]],
               "You could. The road already goes where you're going.")
    r += common()
    hint = [("!listened", "Something about this place. Stand still a moment and listen."),
            ("!ch5_sign_read", "There's a signpost by the car. It might say how far."),
            ]
    return room(CH, 34, "Logic 34: the road down the valley. The day's title card "
                        "(pic 134, priority 15 everywhere: it hides Mitchell and Murphy) "
                        "comes first, once. Birds (o1) cross the sky. Right edge -> 35.",
                "#define birds o1\n", init, cycle, r,
                hint=(hint, "The road goes on down the valley, to the right."))


# ------------------------------------------------------------ 35: the gate
def logic35():
    import ch5
    g1, g2 = ch5.GATE35
    fl = ch5.ROAD35
    at_gate = f"tx > {g1 - 24} && tx < {g2 + 8}"
    init = """  if (ch5_gate_open) {
""" + blk(picture(135)) + """  }
  else {
""" + blk(picture(35)) + "  }\n" + loads((), (5,)) \
        + ego_in({34: (4, 142), 36: (g1 + 4, fl + 5), 38: (136, 142)}, (4, 142)) \
        + first("seen35", "A hedge, a gate, and behind them garden plots: sheds, bean "
                          "poles, an apple tree. Allotments. Beside the gate stands a "
                          "big hand-painted board.")
    cycle = f"""if (ego_edge_code == left_edge && cut_step == 0) {{
  new.room(34);
}}
if (ch5_gate_open && tx > {g1 - 14} && tx < {g2 + 2} && ty < {fl + 2} && cut_step == 0) {{
  new.room(36);
}}
if (ego_edge_code == right_edge && cut_step == 0) {{
  temp = 0;
  if (seeds_got && tin_open) {{
    temp = 1;
  }}
  if (temp == 1) {{
    if (has("trowel")) {{
      drop("trowel");
""" + pr("You hang the trowel on the gate post on your way past, for whoever comes "
         "next. Murphy is already ten yards down the road.", "      ") + """    }
    new.room(38);
  }
  else {
""" + push(x=134, ind="    ") + """    if (!seen36) {
""" + pr("The road goes on down the valley. But your pack is light, the board says "
         "TAKE A SHARE, and you have learned not to walk past food. The gardens "
         "first.", "      ") + """    }
    else {
      if (!tin_open) {
""" + pr("Murphy sits down in the middle of the road and looks back at the gardens. "
         "There is something in there he isn't done with: the corner with the apple "
         "tree.", "        ") + """      }
      else {
""" + pr("Plant two, the board said, and somebody has to be able to do it again next "
         "year. The seed packets are still in the shed. You turn back.", "        ") + """      }
    }
  }
}
if (cut_step == 10 && wait_timer == 0) {
  cut_step = 0;
""" + pr("You lift the loop of wire off the post. The gate swings in on its own "
         "weight, with a long dry creak that says: come in, then.", "  ") + """  start.motion(ego);
}
"""
    r = reply([["look"], ["look", "gardens"], ["look", "road"]],
              "The road goes on past a hedge with a gate in it. Behind the hedge: "
              "allotment gardens, sheds, bean poles, sunflowers, an old apple tree. A "
              "big board stands beside the gate. The road runs on to the right, down the "
              "valley.")
    r += said_if([["read", "board"], ["look", "board"], ["read", "sign"], ["look", "sign"],
                  ["read"], ["read", "rol"]],
                 """    if (!board_read) {
      set(board_read);
      """ + P("board", 2) + """
    }
""" + pr("Brush letters on an old door: TAKE A SHARE. And under it, in red: PLANT TWO.")
                 + pr("No name, no rules, no lock. Somebody did the sums for a whole "
                      "valley and fitted them on a plank. You read it twice."))
    open_gate = near(at_gate, "The gate is in the hedge, right of the board. Walk over to "
                              "it.",
                     """      if (ch5_gate_open) {
""" + pr("It stands open.", "        ") + """      }
      else {
        set(ch5_gate_open);
        """ + P("gate", 1) + """
        stop.motion(ego);
        sound(5, sound_done);
""" + repic(135, "        ") + """        wait_timer = 3;
        cut_step = 10;
      }
""")
    r += said_if(
                 [["open", "gate"], ["get", "loop"], ["use", "loop"], ["unlock", "gate"],
                  ["push", "gate"], ["pull", "gate"], ["open", "loop"], ["pull", "loop"]],
                 open_gate)
    r += said_if([["enter", "gate"], ["enter", "gardens"], ["go", "gate"], ["go", "gardens"],
                  ["enter"]],
                 """    if (ch5_gate_open) {
""" + pr("The gate is open. Walk on through.", "      ") + """    }
    else {
""" + pr("The gate is shut: a loop of wire over the post holds it.", "      ") + "    }\n")
    r += reply([["climb", "gate"], ["jump", "gate"], ["climb", "bush"], ["kick", "gate"],
                ["break", "gate"]],
               "No need. It is held by a loop of wire and nothing else. Nobody here "
               "locked anything: that seems to be the idea.")
    r += reply([["close", "gate"]],
               "You leave it as it is. A shut gate says keep out, and the board says "
               "the opposite.")
    r += said_if([["look", "gate"], ["look", "loop"]],
                 """    if (ch5_gate_open) {
""" + pr("A wooden field gate, standing open now. The gravel path beyond it leads in "
         "between the plots.", "      ") + """    }
    else {
""" + pr("A wooden five-bar gate, shut. No lock: only a loop of wire dropped over the "
         "post.", "      ") + "    }\n")
    r += looks({
        "bush": "A hedge as high as your chest, trimmed until about a week ago.",
        "apple|tree": "An old apple tree inside the gardens, a few red apples left high "
                      "up where nobody could reach.",
        "shed": "Garden sheds, every one knocked together from something else. A "
                "hundred weekends of work, each.",
        "sunflower": "Sunflowers gone to seed, heads hanging. The birds have started on "
                     "them.",
        "beans|bean poles|vines": "Bean poles tied into teepees, the vines drying on them.",
        "grass|hill": "The valley goes on beyond the gardens, green and yellow, quiet as "
                      "a photograph.",
        "leaves": "Leaves on the road. Nobody will drive them flat.",
    })
    r += listen_reply("Leaves. A gate hinge ticking in the wind. Bees, still at work in "
                      "somebody's late flowers. No radio from any of the sheds.")
    r += common()
    return room(CH, 35, "Logic 35: the gate of the allotments and the board. Pic 35 the "
                        "gate shut, 135 open. Left -> 34, the open gate -> 36, right edge "
                        "-> 38 once the seeds and the tin's contents are in the pack.",
                "", init, cycle, r,
                hint=(HINT, "That's the gardens done. On down the road, to the right."))


# ----------------------------------------------------------- 36: the plots
def logic36():
    import ch5
    sp = ch5.spots()
    fl = ch5.FL36
    s1, s2 = ch5.SHED36
    v1, v2 = ch5.VEG36
    b1, b2 = ch5.BED36
    k1, k2 = ch5.BARREL36
    at_shed = f"tx > {s1 - 14} && tx < {s2 + 2}"
    at_veg = f"tx > {v1 - 16} && tx < {v2 + 4}"
    at_bed = f"tx > {b1 - 16} && tx < {b2 + 4}"
    init = enter(36, (131,), (5, 45)) \
        + obj("door", 131, 0, *sp["door"], cel=0, pri=4, draw=False) \
        + obj("veg", 131, 1, *sp["veg"], cel=0, pri=4) \
        + obj("bed", 131, 2, *sp["bed"], cel=0, pri=4, draw=False) + """  if (share_taken) {
    set.cel(veg, 1);
  }
  if (shed_open) {
    draw(door);
    stop.cycling(door);
    v70 = 0;
    if (seeds_got) {
      v70 += 1;
    }
    if (trowel_got) {
      v70 += 2;
    }
    set.cel.v(door, v70);
  }
  if (planted) {
    draw(bed);
    stop.cycling(bed);
    if (watered) {
      set.cel(bed, 1);
    }
  }
""" + ego_in({35: (74, 156), 37: (138, 142)}, (74, 156)) \
        + first("seen36", ["Inside the gate the plots lie side by side, each with its "
                           "path and its shed. Most beds are bare: dug over by hands in a "
                           "hurry. People came through here before you.",
                           "Nobody trampled anything, though. Nobody broke a pane. It "
                           "seems the board was read."])
    cycle = """if (ego_edge_code == bottom_edge && cut_step == 0) {
  new.room(35);
}
if (ego_edge_code == right_edge && cut_step == 0) {
  new.room(37);
}
if (cut_step == 10 && wait_timer == 0) {
  cut_step = 0;
""" + pr("The door isn't locked: it isn't even latched. Inside it smells of earth and "
         "string. Flower pots, a sack, a trowel on a nail, and on the shelf a biscuit "
         "tin full of seed packets.", "  ") + """  start.motion(ego);
}
if (cut_step == 20 && wait_timer == 0) {
  cut_step = 0;
""" + pr("You break the ground with the trowel, two rows, and open two packets: runner "
         "beans that won't see this winter out, and kale that might. A finger deep, a "
         "hand apart. The empty packets go on sticks so the next one knows.", "  ") \
        + pr("It's the first thing you've done in six days that is about later than "
             "tonight.", "  ") + """  start.motion(ego);
}
if (cut_step == 30 && wait_timer == 0) {
  cut_step = 0;
""" + pr("You fill the can at the rain barrel and walk it down both rows, slowly, the "
         "way you've seen it done. The earth goes dark. Murphy drinks what runs off.",
         "  ") + """  start.motion(ego);
}
"""
    r = reply([["look"], ["look", "gardens"]],
              "Garden plots. Left, a shed with a rain barrel and a watering can. In "
              "front of you three beds: one with a few last vegetables, one empty, one "
              "with bean poles. Further back: more beds, sunflowers, a wheelbarrow, "
              "pumpkins. The gate is behind you; a path leads right, to the corner with "
              "the apple tree.")
    r += said_if([["open", "shed"], ["open", "door"], ["enter", "shed"], ["push", "door"],
                  ["pull", "door"], ["unlock", "shed"], ["unlock", "door"], ["use", "key"],
                  ["knock", "door"], ["knock", "shed"], ["knock"]],
                 near(at_shed, "The shed stands on the left. Walk over to its door.",
                      """      if (shed_open) {
""" + pr("It's open. A step inside is all the inside there is.", "        ") + """      }
      else {
        set(shed_open);
        """ + P("shed", 2) + """
        stop.motion(ego);
        sound(5, sound_done);
        set.cel(door, 0);
        draw(door);
        stop.cycling(door);
        wait_timer = 3;
        cut_step = 10;
      }
"""))
    shed_look = """    if (!shed_open) {
""" + pr("A garden shed, built of planks from three other things, with a felt roof and "
         "a little window. The door is shut.", "      ") + """    }
    else {
      if (!seeds_got) {
""" + pr("On the shelf stands a biscuit tin full of seed packets, each labelled by "
         "hand.", "        ") + """      }
      if (!trowel_got) {
""" + pr("A trowel hangs on a nail by the door.", "        ") + """      }
""" + pr("Flower pots, a sack of something gone hard, string, a calendar with the moon's "
         "phases ringed in pencil. Somebody's whole quiet system.", "      ") + "    }\n"
    r += said_if([["look", "shed"], ["search", "shed"], ["look", "door"], ["look", "shelf"],
                  ["look", "window"], ["search", "shelf"], ["look", "pot"]], shed_look)
    # "beans" is the same word as "tin" (chapter 1): at the bean poles, or with
    # the shed still shut, LOOK BEANS means the plants
    r += reply([["look", "beans"]],
               "Bean poles, the vines dry and rattling. Every pod has been picked.",
               pre="(!shed_open || tx > 90) && ")
    r += said_if([["get", "seeds"], ["get", "tin"], ["search", "tin"], ["open", "tin"],
                  ["look", "seeds"], ["look", "tin"], ["get", "pot"], ["get", "seeds", "seeds"],
                  ["look", "seeds", "seeds"]],
                 """    if (seeds_got) {
""" + pr("You have the packets. The biscuit tin is back on the shelf, with two "
         "packets left in it for the next visitor. It felt wrong to take them all.",
         "      ") + """    }
    else {
      if (!shed_open) {
""" + pr("You don't see any. A shed would be the place.", "        ") + """      }
      else {
""" + near(at_shed, "They're in the shed. Step over to the door.",
           """          set(seeds_got);
          get("seeds");
          """ + P("seeds", 3) + """
          v70 = 1;
          if (trowel_got) {
            v70 = 3;
          }
          set.cel.v(door, v70);
""" + pr("Paper packets, folded from old envelopes, labelled in pencil: RUNNER BEANS. "
         "WINTER KALE. CARROTS. SQUASH. You take them. Somebody saved these, year on "
         "year, long before it mattered.", "          ")
           + pr("Until now food was whatever you found next. These are next spring. You "
                "put them in the inside pocket.", "          "), "        ") + "      }\n    }\n")
    r += said_if([["get", "trowel"], ["look", "trowel"], ["get", "tool"]],
                 """    if (trowel_got) {
""" + pr("You have it.", "      ") + """    }
    else {
      if (!shed_open) {
""" + pr("You don't see one. A shed would be the place.", "        ") + """      }
      else {
""" + near(at_shed, "It hangs in the shed. Step over to the door.",
           """          set(trowel_got);
          get("trowel");
          """ + P("trowel", 1) + """
          v70 = 2;
          if (seeds_got) {
            v70 = 3;
          }
          set.cel.v(door, v70);
""" + pr("You take the trowel off its nail. Borrowed, you tell the shed.", "          "),
           "        ") + "      }\n    }\n")
    r += reply([["give", "vegetables", "murphy"], ["feed", "murphy"]],
               "Murphy has had his carrot. He is looking at yours.",
               pre="share_taken && ")
    r += reply([["close", "shed"], ["close", "door"]],
               "You leave it the way the board would: open.")
    r += said_if([["get", "vegetables"], ["eat", "vegetables"], ["get", "share"],
                  ["pull", "vegetables"], ["get", "food"], ["dig", "vegetables"],
                  ["get", "everything"], ["get", "vegetables", "everything"]],
                 near(at_veg, "The last vegetables stand in the bed right of the rain "
                              "barrel. Walk over.",
                      """      if (share_taken) {
""" + pr("You look at what is left. Take a share, it said. It did not say: take the "
         "rest. Somebody comes down this road after you, maybe somebody with children. "
         "You leave it.", "        ") + """      }
      else {
        set(share_taken);
        """ + P("share", 1) + """
        set.cel(veg, 1);
""" + pr("You pull three carrots and cut a handful of chard: a share, not a harvest. "
         "One carrot is Murphy's. He carries it about like a prize, then eats it like "
         "a dog.", "        ") + "      }\n"))
    plant = near(at_bed, "The empty bed is the middle one. Walk over to it.",
                 """      if (planted) {
""" + pr("Two rows, the board said. Two rows are in. The other packets are for a place "
         "of your own, if there is going to be one.", "        ") + """      }
      else {
        if (!has("seeds")) {
""" + pr("Plant what? You have no seeds. A gardener keeps them somewhere dry: try the "
         "shed.", "          ") + """        }
        else {
          if (!has("trowel")) {
""" + pr("The bed has been walked hard as a road. Not with your fingers. There was a "
         "trowel in the shed.", "            ") + """          }
          else {
            set(planted);
            """ + P("plant", 5) + """
            stop.motion(ego);
            sound(47, sound_done);
            draw(bed);
            stop.cycling(bed);
            wait_timer = 3;
            cut_step = 20;
          }
        }
      }
""")
    r += said_if([["plant", "seeds"], ["plant"], ["sow", "seeds"], ["sow"],
                  ["put", "seeds", "bed"], ["put", "seeds", "soil"], ["put", "seeds", "ground"],
                  ["use", "seeds"], ["plant", "seeds", "bed"], ["use", "seeds", "bed"],
                  ["plant", "rol"], ["dig", "bed"], ["dig"], ["use", "trowel"],
                  ["use", "trowel", "bed"], ["put", "seeds"], ["sow", "rol"],
                  ["plant", "seeds", "seeds"]], plant)
    r += said_if([["water", "seeds"], ["water", "bed"], ["water"], ["water", "rol"],
                  ["use", "can"], ["get", "can"], ["fill", "can"], ["use", "barrel"],
                  ["use", "water"], ["put", "water", "bed"], ["put", "water", "seeds"],
                  ["use", "can", "bed"], ["use", "can", "seeds"], ["get", "water"],
                  ["water", "plant"], ["water", "vegetables"]],
                 """    if (!planted) {
""" + pr("The watering can stands by the shed, the barrel is full. But there is "
         "nothing in the empty bed to water yet, and the weeds are managing.", "      ") + """    }
    else {
      if (watered) {
""" + pr("They've had their water. The rest is weather, and patience. You are short of "
         "one of those.", "        ") + """      }
      else {
        set(watered);
        """ + P("water", 2) + """
        stop.motion(ego);
        set.cel(bed, 1);
        wait_timer = 3;
        cut_step = 30;
      }
    }
""")
    r += reply([["drink", "water"], ["drink", "barrel"], ["drink"], ["fill", "bottle"]],
               "Roof water, a week standing, with things swimming in it. Fine for beans. "
               "You have learned what water can do, and Vale's well water is still in "
               "the bottle.")
    r += said_if([["look", "bed"], ["look", "soil"], ["look", "ground"]],
                 """    if (planted) {
""" + pr("Two short rows, a packet on a stick at the head of each. It doesn't look like "
         "much. It looks like the most optimistic thing in the county.", "      ") + """    }
    else {
""" + pr("Three raised beds along the path. The left one has a few last carrots and some "
         "chard. The middle one is empty, the earth walked hard. The right one is bean "
         "poles.", "      ") + "    }\n")
    r += said_if([["look", "vegetables"]],
                 """    if (share_taken) {
""" + pr("A few carrot tops and some chard, left standing for the next one down the "
         "road.", "      ") + """    }
    else {
""" + pr("Carrot tops and red-stemmed chard: what is left when a whole valley has taken "
         "a share and nobody took the rest.", "      ") + "    }\n")
    r += looks({
        "barrel|can": "A blue rain barrel under the shed's gutter, full to the brim, and a "
                      "dented watering can beside the shed.",
        "beans|bean poles|vines": "Bean poles, the vines dry and rattling. Every pod has been "
                            "picked.",
        "sunflower": "Sunflowers with their heads down, like a row of people reading the "
                     "ground.",
        "pumpkin": "Two pumpkins, left to finish ripening. Somebody trusted that they'd "
                   "be allowed to.",
        "wheelbarrow": "A wheelbarrow, parked mid-job.",
        "rhubarb": "Rhubarb, big as umbrellas, gone leathery. Rhubarb will outlive us "
                   "all.",
        "seedheads": "Seed heads hung up on a line to dry, between two poles. Somebody "
                     "was thinking a year ahead before anybody had to.",
        "tree|bush": "A hedge round the whole of it, and trees beyond, turning.",
        "path|gate": "The gravel path goes back to the gate. Another path leads right, "
                     "to the corner with the old apple tree.",
        "leaves": "Leaves on the grass. Good for the compost, somebody here would say.",
    })
    r += reply([["get", "pumpkin"], ["eat", "pumpkin"]],
               "It's the size of Murphy and not ripe, and somebody is coming back for "
               "it. Or somebody else is. Either way it isn't your share.")
    r += reply([["get", "sunflower"], ["get", "beans"], ["get", "rhubarb"], ["eat", "rhubarb"],
                ["get", "wheelbarrow"], ["get", "seedheads"], ["use", "wheelbarrow"]],
               "You leave it where its owner did.")
    r += listen_reply("Dry bean vines rattling. A sparrow in the sunflowers. Your own "
                      "breathing. A week ago you'd have called this nothing.")
    r += common()
    return room(CH, 36, "Logic 36: the plots. o1 the shed's open door (cel = seeds taken "
                        "+ 2 x trowel taken), o2 the vegetable bed, o3 the planted bed. "
                        "Bottom edge -> 35, right edge -> 37.",
                "#define door o1\n#define veg o2\n#define bed o3\n", init, cycle, r,
                hint=(HINT, HINT_LAST))


# ---------------------------------------------------------- 37: the corner
def logic37():
    import ch5
    sp = ch5.spots()
    fl = ch5.FL37
    c1, c2 = ch5.CRATES37
    mx, my = ch5.MURPHY37
    dx, dy = sp["dirt"]
    at = f"tx > {c1 - 34} && tx < {c2 + 8}"
    init = enter(37, (132,), (5, 47)) \
        + obj("crates", 132, 0, *sp["crates"], cel=0, pri=4) \
        + obj("patch", 132, 1, *sp["patch"], cel=0, pri=4, draw=False) \
        + obj("dirt", 132, 2, dx + 6, dy, pri=4, cycle=True, speed=2, draw=False) + """  if (crates_moved) {
    set.cel(crates, 1);
    draw(patch);
    stop.cycling(patch);
    if (dug) {
      set.cel(patch, 1);
    }
    if (tin_open) {
      set.cel(patch, 2);
    }
  }
  v70 = 0;
  v71 = 0;
""" + ego_in({36: (4, 142)}, (4, 142))
    cycle = f"""if (ego_edge_code == left_edge && cut_step == 0) {{
  new.room(36);
}}
// Murphy goes to the crates and scratches at them (until the tin is open)
if (v70 == 0 && !new_room && murphy_with && !tin_open) {{
  v70 = 1;
  v71 = 70;
  set(follow_off);
  reset(move2_done);
  start.cycling(murphy);
  move.obj(murphy, {mx}, {my}, 1, move2_done);
}}
if (v70 == 1) {{
  v71--;
  if (v71 == 0) {{
    set(move2_done);
  }}
  if (isset(move2_done)) {{
    v70 = 2;
    v71 = 6;
    stop.motion(murphy);
    reposition.to(murphy, {mx}, {my});
    stop.cycling(murphy);
    set.loop(murphy, 0);
    if (!dug) {{
      draw(dirt);
    }}
  }}
}}
if (v70 == 2 && cut_step == 0) {{
  if (v71 > 0) {{
    v71--;
  }}
  if (v71 == 0) {{
    v70 = 3;
    if (!seen37) {{
      set(seen37);
""" + pr("The far corner of the gardens: an old apple tree, a compost bay, a bathtub "
         "full of herbs. Murphy goes straight past all of it to a stack of apple crates "
         "against the hedge and starts to scratch.", "      ") \
        + pr("He looks round at you once, the way he did on the bridge. Then he goes "
             "back to it.", "      ") + """    }
  }
}
if (cut_step == 10 && wait_timer == 0) {
  cut_step = 0;
""" + pr("You drag the crates aside. Old apple crates, empty, dry as paper. Under them "
         "the ground is different: a round patch of turned earth, stamped flat. "
         "Somebody dug here, and not long ago.", "  ") \
        + pr("Murphy puts his whole nose in it.", "  ") + """  start.motion(ego);
}
if (cut_step == 20 && wait_timer == 0) {
  cut_step = 0;
""" + pr("You dig. Murphy digs, mostly onto you. A foot down the trowel rings on metal: "
         "a square storage tin, the lid sealed all round with tape.", "  ") + """  start.motion(ego);
}
if (cut_step == 30 && wait_timer == 0) {
  cut_step = 31;
""" + pr("The tape comes off in one long strip. Inside, dry as the day they went in: a "
         "cloth bag of oats. Something heavy in an oiled rag: a wooden cog, cut by "
         "hand. And a folded note.", "  ") + pr(NOTE, "  ") \
        + pr("You read it twice, like the board. Then you take what it says to take: "
             "the oats, the cog and the note. The tin goes back in the ground, for "
             "whoever has something to leave.", "  ") + """  get("oats");
  get("wooden cog");
  get("note");
""" + repic(37) + """  set.cel(patch, 2);
  wait_timer = 4;
}
if (cut_step == 31 && wait_timer == 0) {
  cut_step = 0;
  reset(follow_off);
  set(murphy_done);
  player.control();
""" + pr("Murphy sits back, earth to the eyebrows, and looks from the hole to you. He "
         "isn't surprised. You'd swear he is not surprised.", "  ") + "}\n"
    r = reply([["look"], ["look", "gardens"]],
              "A quiet corner where two hedges meet. An old apple tree with a ladder "
              "against it, a compost bay with a fork in it, a bathtub planted with "
              "herbs, brambles, and a stack of apple crates at the foot of the hedge. "
              "The plots are back to the left.")
    r += said_if([["look", "murphy"], ["follow", "murphy"], ["talk", "murphy", "search"],
                  ["murphy", "search"], ["murphy", "smell"], ["talk", "murphy"],
                  ["talk", "murphy", "rol"], ["pet", "murphy"]],
                 """    if (tin_open) {
""" + pr("Murphy has earth on his nose and the look of a dog whose point has been "
         "proved.", "      ") + """    }
    else {
      if (dug) {
""" + pr("Murphy stands over the tin in the hole, tail going, waiting for you to do "
         "the part that needs thumbs.", "        ") + """      }
      else {
        if (crates_moved) {
""" + pr("Murphy digs at the patch of turned earth with both front paws. He is more "
         "willing than able. It wants a tool.", "          ") + """        }
        else {
""" + pr("Murphy is nose down at the apple crates, tail stiff, scratching at the "
         "bottom one. There is something under there, and he'd like the crates moved.",
         "          ") + "        }\n      }\n    }\n", pre="murphy_with && ")
    r += said_if([["look", "crate"], ["look", "apple", "crate"]],
                 """    if (crates_moved) {
""" + pr("Three old apple crates, pulled aside. Empty. They were only ever there to "
         "sit on something.", "      ") + """    }
    else {
""" + pr("A stack of old apple crates against the hedge, left of the tree. Murphy is "
         "very interested in what's underneath.", "      ") + "    }\n")
    r += said_if([["go", "crate"], ["push", "crate"], ["pull", "crate"], ["get", "crate"],
                  ["lift", "crate"], ["search", "crate"],
                  ["drag", "crate"], ["open", "crate"], ["drop", "crate"],
                  ["go", "apple", "crate"],
                  ["get", "apple", "crate"], ["search", "apple", "crate"],
                  ["push", "apple", "crate"], ["pull", "apple", "crate"]],
                 """    if (crates_moved) {
""" + pr("Three old apple crates, pulled aside. Empty. They were only ever there to "
         "sit on something.", "      ") + """    }
    else {
""" + near(at, "The crates stand at the foot of the hedge, left of the tree. Walk over "
               "to them.",
           """        set(crates_moved);
        """ + P("crates", 3) + """
        stop.motion(ego);
        erase(dirt);
        set.cel(crates, 1);
        set.cel(patch, 0);
        draw(patch);
        stop.cycling(patch);
        wait_timer = 3;
        cut_step = 10;
""", "      ") + "    }\n")
    dig = """    if (!crates_moved) {
""" + pr("Dig where? The grass here has never been turned. Murphy has an opinion, "
         "though: he's at the apple crates.", "      ") + """    }
    else {
      if (dug) {
""" + pr("The hole is deep enough. The tin is right there.", "        ") + """      }
      else {
""" + near(at, "The patch of turned earth is where the crates stood. Walk over.",
           """          if (!has("trowel")) {
""" + pr("You try with your hands and get as far as Murphy did: clay under the nails, "
         "nothing else. This wants a tool. A garden like this has a shed, and a shed "
         "has a trowel.", "            ") + """          }
          else {
            set(dug);
            """ + P("dig", 4) + """
            stop.motion(ego);
            sound(47, sound_done);
            set.cel(patch, 1);
            wait_timer = 4;
            cut_step = 20;
          }
""", "        ") + "      }\n    }\n"
    r += said_if([["dig"], ["dig", "rol"], ["use", "trowel"], ["use", "trowel", "rol"],
                  ["search", "ground"], ["search", "patch"], ["search", "soil"],
                  ["open", "ground"], ["open", "patch"]], dig)
    opn = """    if (!dug) {
""" + pr("What tin?", "      ") + """    }
    else {
      if (tin_open) {
""" + pr("You've taken what the note said to take. The tin is shut again, in its "
         "hole.", "        ") + """      }
      else {
""" + near(at, "The tin lies in the hole where the crates stood. Walk over.",
           """          set(tin_open);
          """ + P("tin", 5) + """
          stop.motion(ego);
          program.control();
          erase(dirt);
""" + repic(137, "          ") + """          wait_timer = 8;
          cut_step = 30;
""", "        ") + "      }\n    }\n"
    r += said_if([["open", "tin"], ["open", "lid"], ["get", "lid"], ["get", "tape"],
                  ["pull", "tape"], ["search", "tin"], ["look", "tin"], ["get", "tin"],
                  ["use", "trowel", "tin"], ["open"], ["get", "oats"], ["get", "cog"],
                  ["get", "note"], ["lift", "tin"], ["pull", "tin"], ["look", "hole"],
                  ["search", "hole"], ["look", "tin", "rol"], ["unlock", "tin"]], opn)
    r += said_if([["look", "patch"], ["look", "ground"], ["look", "soil"]],
                 """    if (!crates_moved) {
""" + pr("Grass, leaves, windfalls. Nothing odd, except what Murphy thinks of the "
         "crates.", "      ") + """    }
    else {
""" + pr("A round patch of earth where the crates stood: dug once, filled in, stamped "
         "flat. Not by a gardener. Gardeners don't hide their digging.", "      ") + "    }\n")
    r += reply([["get", "apple"], ["eat", "apple"], ["look", "apple"], ["search", "apple"]],
               "The good ones went weeks ago. You find a windfall the wasps left half "
               "of, and eat the other half. Sour enough to make your ears ring. "
               "Wonderful.")
    r += reply([["climb", "ladder"], ["climb", "tree"], ["use", "ladder"], ["get", "ladder"]],
               "The ladder has two sound rungs and they aren't next to each other. The "
               "apples up there are for the birds.")
    r += reply([["get", "fork"], ["use", "fork"], ["dig", "fork"], ["pull", "fork"]],
               "The compost fork has a split shaft and two bent tines: it has turned "
               "its last heap. For a small hole you'd want a trowel anyway.")
    r += reply([["eat", "brambles"], ["get", "brambles"]],
               "The last blackberries of the year. Small, sweet, a little dusty. Murphy "
               "declines.")
    r += reply([["get", "bathtub"], ["get", "bathtub", "rol"],
                ["eat", "bathtub"], ["smell", "bathtub"]],
               "You rub a leaf between your fingers. Mint, or its tougher cousin. The "
               "smell of somebody's Sunday.")
    r += looks({
        "tree": "An apple tree old enough to have opinions, propped under its heaviest "
                "bough. A few red apples left at the top, yellow leaves coming down one "
                "at a time.",
        "ladder": "A wooden orchard ladder against the tree. It has seen more harvests "
                  "than you have had birthdays.",
        "compost|sack|fork": "A compost bay knocked up from pallets, a fork left "
                             "standing in the heap. Everything here went back into "
                             "the ground on purpose.",
        "bathtub": "A cast-iron bathtub sunk in the grass and planted with herbs. "
                   "Nobody throws anything away on an allotment.",
        "brambles": "Brambles close off the corner on the right, with a few late "
                    "blackberries.",
        "bush": "Tall hedges on two sides. From the road you'd never know this corner "
                "was here.",
        "leaves|grass": "Leaves and windfalls in the grass. It smells of cider and "
                        "earth.",
    })
    r += listen_reply("An apple lets go somewhere and hits the grass. Wasps. Murphy, "
                      "breathing hard through a noseful of earth.")
    r += common()
    return room(CH, 37, "Logic 37: the corner under the apple tree. Murphy goes to the "
                        "crates (o1) and scratches (o3 dirt) until the tin is open; o2 "
                        "the patch / the hole with the tin / the tin open. OPEN TIN "
                        "shows pic 137 (priority 15: it hides everybody). Left -> 36.",
                "#define crates o1\n#define patch o2\n#define dirt o3\n", init, cycle, r,
                hint=(HINT, HINT_LAST))


# ---------------------------------------------------------- 38: the stream
def logic38():
    import ch5
    sp = ch5.spots()
    fl = ch5.FL38
    aL, bR = ch5.BANK_L, ch5.BANK_R
    py = ch5.PLANK_Y
    fx, fy = sp["figure"]
    lx = aL - 20           # where Mitchell stands before / after crossing
    rx = bR + 8
    init = """  if (plank_down) {
""" + blk(picture(138)) + """  }
  else {
""" + blk(picture(38)) + "  }\n" + loads((133,), (5, 45)) \
        + obj("plank", 133, 0, *sp["plank"], pri=4, draw=False) \
        + obj("smoke", 133, 1, *sp["smoke"], pri=4, cycle=True, speed=6) \
        + obj("figure", 133, 2, fx, fy, cel=0, pri=4, draw=False) + """  if (!plank_down) {
    draw(plank);
    stop.cycling(plank);
  }
  v70 = 0;
  v71 = 0;
  v72 = 0;
""" + ego_in({35: (4, py)}, (4, py)) \
        + first("seen38", ["Past the gardens the road becomes a path, and the path comes "
                           "to a stream. There was a footbridge here. Four posts and "
                           "one hanging beam are left of it.",
                           "On the far side: a stubble field with a scarecrow, a farm, "
                           "smoke from its chimney. Somebody is home."])
    walk = lambda o, x, flag: (f"  reset({flag});\n  start.cycling({o});\n"      # noqa: E731
                               f"  move.obj({o}, {x}, {py}, 1, {flag});\n")
    cycle = f"""if (ego_edge_code == left_edge && cut_step == 0) {{
  new.room(35);
}}
if (ego_edge_code == right_edge && cut_step == 0) {{
  new.room(39);
}}
if (v72 > 0) {{
  v72--;
}}
// over the plank: Murphy first, then Mitchell (scripted, both ways)
if (plank_down && cut_step == 0 && ty > {py - 5} && ty < {py + 5}) {{
  if (tx > {aL - 17} && tx < {aL - 4}) {{
    cut_step = 40;
  }}
  if (tx > {bR - 6} && tx < {bR + 4}) {{
    cut_step = 50;
  }}
  if (cut_step > 0) {{
    stop.motion(ego);
    program.control();
    set(follow_off);
    v72 = 60;
  }}
}}
if (cut_step == 40) {{
""" + walk("murphy", aL - 22, "move2_done") + f"""  reset(move_done);
  move.obj(ego, {aL - 18}, {py}, 1, move_done);
  cut_step = 41;
}}
if (cut_step == 41) {{
  if (v72 == 0) {{
    set(move_done);
    set(move2_done);
    reposition.to(murphy, {aL - 22}, {py});
  }}
  if (isset(move_done) && isset(move2_done)) {{
""" + walk("murphy", bR + 30, "move2_done").replace("  ", "    ") + f"""    v72 = 70;
    cut_step = 42;
  }}
}}
if (cut_step == 42) {{
  if (v72 == 0) {{
    set(move2_done);
    reposition.to(murphy, {bR + 30}, {py});
  }}
  if (isset(move2_done)) {{
    stop.cycling(murphy);
    reset(move_done);
    move.obj(ego, {rx}, {py}, 1, move_done);
    cut_step = 43;
  }}
}}
if (cut_step == 43 && isset(move_done)) {{
  cut_step = 0;
  reset(follow_off);
  set(murphy_done);
  player.control();
  ego_dir = stopped;
  crossed_n++;
  if (crossed_n == 1) {{
""" + pr("Murphy goes first, of course, without looking down. The plank bows under "
         "you, says something in wood, and holds.", "    ") + f"""  }}
  if (crossed_n > 200) {{
    crossed_n = 2;
  }}
}}
if (cut_step == 50) {{
""" + walk("murphy", bR + 12, "move2_done") + f"""  reset(move_done);
  move.obj(ego, {bR + 4}, {py}, 1, move_done);
  cut_step = 51;
}}
if (cut_step == 51) {{
  if (v72 == 0) {{
    set(move_done);
    set(move2_done);
    reposition.to(murphy, {bR + 12}, {py});
  }}
  if (isset(move_done) && isset(move2_done)) {{
""" + walk("murphy", aL - 44, "move2_done").replace("  ", "    ") + f"""    v72 = 70;
    cut_step = 52;
  }}
}}
if (cut_step == 52) {{
  if (v72 == 0) {{
    set(move2_done);
    reposition.to(murphy, {aL - 44}, {py});
  }}
  if (isset(move2_done)) {{
    stop.cycling(murphy);
    reset(move_done);
    move.obj(ego, {lx}, {py}, 1, move_done);
    cut_step = 53;
  }}
}}
if (cut_step == 53 && isset(move_done)) {{
  cut_step = 0;
  reset(follow_off);
  set(murphy_done);
  player.control();
  ego_dir = stopped;
}}
if (cut_step == 10 && wait_timer == 0) {{
  cut_step = 0;
""" + pr("It's a scaffold board, twice your length and heavier than it looks. You "
         "walk it upright to the water's edge, aim, and let it fall. It lands across "
         "the old posts with a bang that sends the heron up.", "  ") \
        + pr("A bridge. You built a bridge. It's one plank, but still.", "  ") + """  start.motion(ego);
}
// a wave at the farm: somebody waves back
if (cut_step == 20 && wait_timer == 0) {
  draw(figure);
  stop.cycling(figure);
  wait_timer = 14;
  cut_step = 21;
}
if (cut_step == 21 && wait_timer == 0) {
  set.cel(figure, 1);
  wait_timer = 12;
  cut_step = 22;
}
if (cut_step == 22 && wait_timer == 0) {
  cut_step = 0;
  v71 = 120;
  accept.input();
""" + pr("For a while, nothing. Then the door opens and somebody steps out on the "
         "porch, small with distance, an apron, a hand shading the eyes. The hand goes "
         "up.", "  ") + pr("Nobody comes any closer. Nobody needs to. It's the first "
                           "wave you've had since the city.", "  ") + """  start.motion(ego);
}
if (v71 > 0) {
  v71--;
  if (v71 == 60) {
    set.cel(figure, 0);
  }
  if (v71 == 0) {
    erase(figure);
  }
}
"""
    place = """    if (plank_down) {
""" + pr("The plank lies across the stream. Walk over it.", "      ") + """    }
    else {
""" + near(f"tx < {aL - 8}", "The plank lies in the grass on the other bank, where you "
                             "came from.",
           """        set(plank_down);
        """ + P("plank", 3) + """
        stop.motion(ego);
        erase(plank);
        sound(5, sound_done);
""" + repic(138, "        ") + """        wait_timer = 4;
        cut_step = 10;
""", "      ") + "    }\n"
    r = reply([["look"], ["look", "valley"]],
              "A stream crosses the path, quick and clear. Of the footbridge only the "
              "posts are left. In the grass on this side lies a long plank. Beyond the "
              "water: a field with a scarecrow, a white farmhouse, a red barn. The path "
              "goes on to the right.")
    r += said_if(
                 [["put", "plank"], ["put", "plank", "rol"], ["use", "plank"],
                  ["use", "plank", "rol"], ["get", "plank"], ["go", "plank"],
                  ["push", "plank"], ["pull", "plank"], ["drag", "plank"],
                  ["drag", "plank", "rol"], ["drop", "plank"], ["drop", "plank", "rol"],
                  ["lift", "plank"], ["go", "plank", "rol"], ["get", "plank", "rol"],
                  ["fix", "bridge"], ["make", "bridge"]], place)
    r += said_if([["cross", "stream"], ["cross"], ["cross", "rol"], ["wade"],
                  ["wade", "rol"], ["jump", "stream"], ["jump"], ["go", "stream"],
                  ["enter", "stream"], ["jump", "rol"], ["enter", "water"]],
                 """    if (plank_down) {
""" + pr("There is a plank now. Walk over it: Murphy will show you how.", "      ") + """    }
    else {
""" + pr("It isn't wide, but it's fast, and deep in the middle, and everything you own "
         "is on your back, including next spring. Murphy looks at the water, then at "
         "you: no. Something to walk on would do it.", "      ") + "    }\n")
    r += said_if([["look", "plank"]],
                 """    if (plank_down) {
""" + pr("One scaffold board across four old posts. Not much of a bridge. All of a "
         "bridge.", "      ") + """    }
    else {
""" + pr("A long scaffold board in the grass: a plank from the old bridge, or the "
         "start of the new one that nobody got round to.", "      ") + "    }\n")
    r += said_if([["wave"], ["wave", "rol"], ["shout"], ["shout", "rol"], ["hello"],
                  ["talk", "farmer"], ["talk", "farm"], ["talk", "farmer", "rol"],
                  ["hello", "rol"], ["whistle", "farm"], ["knock", "farm"], ["knock"]],
                 """    if (waved) {
""" + pr("The porch is empty again. Once was enough: you both know the other is "
         "there.", "      ") + """    }
    else {
      set(waved);
      stop.motion(ego);
      prevent.input();
      wait_timer = 10;
      cut_step = 20;
""" + pr("You stop and raise an arm towards the farm, high, the way you'd hail a boat.",
         "      ") + "    }\n")
    r += reply([["drink", "water"], ["drink", "stream"], ["drink"], ["fill", "bottle"],
                ["get", "water"]],
               "It looks clean. So did the river in the city, from far enough. You've "
               "seen what water can do, and Vale's well water is still in the bottle.")
    r += looks({
        "stream|water": "Clear, quick water over stones, straight off the hills. Too "
                        "wide to step, too cold to like.",
        "farm|farmer|barn": "A white farmhouse with a porch, a red barn, a silo. Smoke from "
                       "the chimney: a wood stove, lit. Whoever lives there is still "
                       "living there, and keeping their distance.",
        "smoke|chimney": "A fair-weather sky without one white line in it, and one thin "
                         "thread of woodsmoke from the farm chimney: the best thing "
                         "you've seen today.",
        "scarecrow": "A scarecrow in the stubble with three crows sitting on it. It's "
                     "doing about as well as the rest of us.",
        "heron": "A heron in the shallows, grey and white, perfectly still. Fishing. "
                 "It was doing this before the lights and it's doing it after.",
        "bird": "Crows on the scarecrow. A heron in the stream.",
        "grass": "Stubble on the far side; on this side a meadow nobody has mown.",
        "pole|gate|post|bridge": "Four oak posts, two on each bank, and one beam hanging by a bolt. "
                     "The floods took the rest, some other year.",
        "reeds": "Reeds at the water's edge.",
        "stones": "Stones in the stream, round and slick. Not stepping stones. "
                  "Slipping stones.",
        "tree|bush": "Alders and willows along the water, hedges between the fields.",
        "path": "The path picks up again on the far bank and goes on down the valley, "
                "to the right.",
        "hill": "The valley narrows ahead. The stream is in a hurry to get there.",
    })
    r += reply([["get", "heron"], ["talk", "heron"], ["get", "scarecrow"], ["talk", "scarecrow"],
                ["get", "stones"], ["get", "reeds"]],
               "You leave it be. Everything out here is busy with something.")
    r += listen_reply("Water over stones, loud once you notice it. Crows. Far off, "
                      "from the farm, an axe: somebody splitting wood for the winter.")
    r += common()
    hint = [("!plank_down", "The bridge is gone, but a plank lies in the grass. Lay it "
                            "across the stream."),
            ]
    return room(CH, 38, "Logic 38: the stream. Pic 38, 138 with the plank across (a gap "
                        "in the banks' control lines on the plank's rows). Crossing is "
                        "scripted, Murphy first (cut_step 40-43 left to right, 50-53 "
                        "back; v72 a time limit). o1 the plank in the grass, o2 chimney "
                        "smoke, o3 the figure on the porch (WAVE). Left -> 35, right "
                        "edge -> 39.",
                "#define plank o1\n#define smoke o2\n#define figure o3\n", init, cycle, r,
                hint=(hint, "Over the plank, and on down the path to the right."))


# ---------------------------------------------------------------- 39: film
def logic39():
    init = film_in(39, (1, 74, 130), (46,), wait=6) \
        + obj("man", 1, 0, 2, 153, cycle=True, speed=1) \
        + obj("dog", 74, 0, 24, 153, cycle=True, speed=1) \
        + obj("birds", 130, 0, 100, 34, pri=4, cycle=True, speed=3) + """  anim_speed = 2;
  step.time(man, anim_speed);
  step.time(dog, anim_speed);
  anim_speed = 4;
  step.time(birds, anim_speed);
  reset(move_done);
  reset(move2_done);
  move.obj(man, 118, 153, 1, move_done);
  move.obj(dog, 140, 153, 1, move2_done);
  move.obj(birds, 30, 14, 1, anim_done);
  sound(46, sound_done);
"""
    to_mill = do(CLEAR_SUB + "\n" + picture(139) + """  show.pic();
  erase(man);
  erase(dog);
  erase(birds);
  set.loop(man, 3);
  set.cel(man, 0);
  position(man, 66, 160);
  draw(man);
  stop.cycling(man);
  set.loop(dog, 3);
  set.cel(dog, 0);
  position(dog, 86, 162);
  draw(dog);
  stop.cycling(dog);
""", wait=12)
    run = do("""  anim_speed = 1;
  step.time(dog, anim_speed);
  start.cycling(dog);
  reset(move2_done);
  move.obj(dog, 78, 146, 1, move2_done);
""", wait=6)
    lst = [
        sub("", "The afternoon goes by at walking speed."),
        sub("", "No planes. No engines. No traffic."),
        sub("", "Only the wind, the birds, and the sound of your own footsteps."),
        sub("MITCHELL", "Six days ago my long-term planning was lunch."),
        sub("", "Now there is next winter to think about. Next spring. The year after."),
        (to_mill, "isset(move_done)"),
        sub("", "Towards evening the valley opens."),
        sub("", "A river. Alders. A steep roof with a hole in it, and a water wheel "
                "standing still."),
        sub("MITCHELL", "That has to be it. Alder Mill."),
        run,
        sub("", "Murphy lifts his nose, and is off down the track before the sentence "
                "is finished."),
        sub("MITCHELL", "Hey! Wait up!"),
    ]
    return film(CH, 39, "Logic 39: the film. Pic 39 the road along the river towards "
                        "evening (Mitchell o1 and Murphy o2 walk across, birds o3), pic "
                        "139 the mill in sight (both from behind; Murphy runs ahead). "
                        "-> 40.",
                "#define man o1\n#define dog o2\n#define birds o3\n", init, lst, nxt=40,
                after="""if (isset(move2_done) && cut_step < 6) {
  stop.cycling(dog);
}
if (isset(move_done) && cut_step < 6) {
  stop.cycling(man);
}
if (isset(move2_done) && cut_step > 9) {
  stop.cycling(dog);
}
""")


def logics():
    return {34: logic34(), 35: logic35(), 36: logic36(), 37: logic37(), 38: logic38(),
            39: logic39()}
