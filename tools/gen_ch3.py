"""Blackout, chapter 3: Day 4 "The Other Side" (rooms 22-27, 30 points).

The first day on the far bank, and the first time Mitchell puts somebody
else first. West to east, one screen after the other:

22 the bank at first light (the day's title card, pic 122, comes first).
   The crackers were stolen in the night (dropped here), Murphy limps
   (murphy_hurt). Right edge -> 23.
23 the low road, under flood water. The cars standing in it are the dry
   way: CLIMB CAR; Murphy can't jump with his paw: LIFT MURPHY and they go
   over (a scripted walk along WAY23). Left -> 22, right -> 24.
24 the abandoned ambulance: OPEN DOORS, GET BLANKET, READ LOG (the pump
   in Pump Lane is making a whole street ill). Left -> 23, right -> 25.
25 Pump Lane: chalk crosses on the doors, the pump, an old man at an
   upstairs window. TALK MAN (with the log read, Mitchell warns him; a jug
   comes down on a line), GIVE WATER; GET CHALK, WRITE WARNING ON PUMP.
   All of it is optional (points only). Left -> 24, right -> 26.
26 the old railway line: Murphy lies down and can't go on. MAKE SLING (the
   emergency blanket): murphy_carried, ego view 2. READ SIGN (chalk on the
   freight car: medical help in the village on the hill). Left -> 25,
   right -> 27 once he is carried.
27 film: the whole night along the rails (pics 27, 127, 227) -> 28.

The chain (30 points):
  22: look footprints                          +2
      look paw (anywhere before the sling)     +2
  23: climb car, lift murphy: over the cars    +5
  24: open doors, get blanket                  +3
      read log                                 +3
  25: talk man, give water                     +4
      get chalk, write warning on pump         +4
  26: read sign                                +2
      make sling                               +5

Deaths: death_flood (30: WADE through the flood twice; walking into it
only stops you), death_pump (31: DRINK from the pump twice). Never on the
tour.

Objects: 24: o1 the ambulance's rear door. 25: o1 the old man, o2 the jug
on its line, o3 the chalk warning, o4 the stub of chalk. 27: o1 the walker.
"""
import os
import sys

TOOLS = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [TOOLS, os.path.join(TOOLS, "..", "art")] + [
    os.path.join(TOOLS, "..", "art", d) for d in ("deel1", "deel2", "deel3")]
from genlib import *        # noqa: E402,F401,F403
import genlib               # noqa: E402
from agi import band        # noqa: E402

CH = 3
P = lambda key, n: pts(CH, key, n)      # noqa: E731

DEFINES = """
#define day4_card           f170  // the title card of day 4 has been shown
#define prints_seen         f171
#define paw_seen            f172
#define flood_warned        f173
#define car_tried           f174  // Murphy could not jump onto the car
#define cars_ok             f175  // they have been over the cars once
#define amb_open            f176
#define log_read            f177
#define pump_warned         f178
#define man_met             f179
#define man_warned          f180  // Mitchell told him about the pump (the jug is down)
#define man_water           f181
#define pump_marked         f182
#define sign_read           f183
#define chalk_got           f184
#define seen23              v150  // first looks (0/1)
#define seen24              v151
#define seen25              v152
#define seen26              v153
#define kit_n               v154
"""

WORDS = {
    0: "rear dead emergency silver flooded abandoned freight chalked upstairs bad",
    21: "hold",
    74: "lower",
    178: "share spare",
    541: "prints footprint bootprints",
    421: "rails railway railroad sleepers siding",
    278: "sedan",
    556: "flood floodwater puddle",
    45: "rear",
    30: "sash",
    94: "notice writing",
    445: "mark crosses tallies number numbers",
    252: "handle lever",
    160: "chimney chimneys",
    260: "wave",
    780: "crackers",
    781: "ambulance",
    782: "blanket foil packet",
    783: "sling",
    784: "log logbook clipboard",
    785: "chalk stub",
    786: "river",
    787: "paw thorn pad limp",
    788: "bandage dress gauze",
    789: "truck pickup",
    790: "roof bonnet trunk",
    791: "drain manhole",
    792: "jug pitcher",
    793: "write scrawl draw",
    794: "warn warning",
    795: "trough tap",
    796: "wagon boxcar",
    797: "hill hilltop",
    798: "gravel ballast cinders",
    799: "wrap tie knot fold",
    800: "houses brick bricks terrace",
    801: "pavement sidewalk kerb",
    802: "stretcher",
    803: "thief",
    804: "kneel crouch",
    805: "cone",
    806: "skid",
    807: "oar oars",
    808: "post milepost",
    809: "brambles",
    810: "hopscotch game grid",
    811: "wife",
    812: "cab keys",
    813: "glove gloves",
    814: "leaves",
    815: "weeds",
    816: "boards planks",
    817: "row paddle",
    818: "backpack pack rucksack",
    819: "lane",
}

ITEMS = [
    (22, "emergency blanket", "blanket",
     "An emergency blanket: a square of silver foil that unfolds to the size of a bed "
     "sheet and weighs nothing. It crackles. It would hold more than warmth."),
    (23, "chalk", "chalk",
     "A stub of white chalk, the kind somebody has been marking doors with."),
]

DEATHS = [
    (30, "death_flood",
     "Four steps in, the road isn't there: a storm drain with its cover floated off. The "
     "brown water closes over you without a sound. Murphy barked. For the record."),
    (31, "death_pump",
     "The water is cold and tastes of nothing at all. That's the trouble with it. Three "
     "days later there is one more chalk cross in Pump Lane. The log book did say."),
]

STOPS = [
    (22, ""),
    (23, 'set(day4_card);\ndrop("crackers");\nset(murphy_hurt);\nset(prints_seen);\n'
         'set(paw_seen);\nscore = 114;'),
    (24, 'set(car_tried);\nset(cars_ok);\nscore = 119;'),
    (25, 'set(amb_open);\nset(log_read);\nget("emergency blanket");\nscore = 125;'),
    (26, 'set(man_met);\nset(man_warned);\nset(man_water);\nset(chalk_got);\n'
         'set(pump_marked);\nscore = 133;'),
    (27, 'set(sign_read);\nset(murphy_carried);\ndrop("emergency blanket");\nscore = 140;'),
]

DONE = 'drop("chalk");\nscore = 140;'


def blk(code, ind="    "):
    return "".join(ind + l + "\n" for l in code.strip("\n").split("\n"))


def near(cond, far, body, ind="    "):
    """body when Mitchell stands where cond says, else the 'walk over' text."""
    return (f"{ind}if ({cond}) {{\n" + body + f"{ind}}}\n{ind}else {{\n"
            + pr(far, ind + "  ") + f"{ind}}}\n")


def once(var, texts, ind="  "):
    """The room's first look."""
    texts = [texts] if isinstance(texts, str) else texts
    return (f"{ind}if ({var} == 0) {{\n{ind}  {var} = 1;\n" + prs(texts, ind + "  ")
            + f"{ind}}}\n")


EDGES = """if (ego_edge_code == left_edge && cut_step == 0) {{
  new.room({l});
}}
if (ego_edge_code == right_edge && cut_step == 0) {{
  new.room({r});
}}
"""

MURPHY = [["murphy"], ["murphy", "rol"]]


KNEEL_START = """        stop.motion(ego);
        program.control();
        if (tx > 124) {
          tx = 124;
          reposition.to.v(ego, tx, ty);
        }
        set(follow_off);
        normal.motion(murphy);
        stop.motion(murphy);
        temp = tx;
        temp += 18;
        reposition.to.v(murphy, temp, ty);
        set.loop(murphy, 1);
        set.cel(murphy, 0);
        stop.cycling(murphy);
        set.view(ego, 72);
        set.loop(ego, 0);
        set.cel(ego, 0);
        stop.cycling(ego);
        cut_step = 200;
        wait_timer = 8;
"""

PAW_TEXT = ["You kneel and take his left forepaw. He lets you, which says a lot. The pad is "
         "hot and swollen round something dark, buried deep. You can't get hold of it.",
            "It needs tweezers, light and steadier hands than yours. Murphy licks your "
         "wrist, to show there are no hard feelings."]

PLAIN_PAW = prs(PAW_TEXT, "        ")

LIMP = """if (new_room && murphy_with && murphy_hurt && !murphy_carried) {
  set.view(murphy, 93);
}
"""

# cut 200: Mitchell kneels by Murphy (view 72 loop 0) and looks at the paw
KNEEL = """if (cut_step == 200 && wait_timer == 0) {
""" + prs(PAW_TEXT, "  ") + """  ego_view_no = 1;
  set.view.v(ego, ego_view_no);
  set.loop(ego, 0);
  set.cel(ego, 0);
  force.update(ego);
  reset(follow_off);
  set(murphy_done);
  player.control();
  cut_step = 0;
}
"""


def kits(forms):
    """"first aid kit" reaches the parser as "kit kit" (first is skipped)."""
    out = list(forms)
    for f in forms:
        if "kit" in f:
            i = f.index("kit")
            out.append(f[:i + 1] + ["kit"] + f[i + 1:])
    return out


def common(carry=True, kneel=True):
    """Replies that work in every walking room of the day."""
    r = said_if([["look", "paw"], ["look", "murphy", "paw"], ["look", "leg"],
                 ["look", "murphy", "leg"], ["look", "foot"], ["look", "murphy"],
                 ["search", "paw"], ["get", "paw"], ["search", "murphy"],
                 ["look", "paw", "murphy"], ["kneel"], ["kneel", "murphy"]],
                """    if (murphy_carried) {
""" + pr("Murphy rides in the sling against your chest, the bad paw tucked up. He is "
         "warm, and heavier every mile. He hasn't complained once. You have.", "      ")
                + """    }
    else {
      if (!paw_seen) {
        set(paw_seen);
        """ + P("paw", 2) + """
""" + (KNEEL_START if kneel else PLAIN_PAW)
                + """      }
      else {
""" + pr("He walks on three legs and holds the fourth up as if it were a matter of taste. "
         "Something is deep in the pad. It wants somebody who knows what they're doing.",
         "        ") + "      }\n    }\n", pre="murphy_with && ")
    r += said_if(kits([["bandage", "paw"], ["bandage", "murphy"], ["use", "kit"],
                  ["use", "kit", "murphy"], ["use", "kit", "paw"], ["bandage"],
                  ["put", "bandage", "paw"], ["put", "bandage", "murphy"],
                  ["open", "kit"], ["get", "thorn"], ["pull", "thorn"], ["pull", "paw"],
                  ["wrap", "paw"]]),
                 """    kit_n++;
    if (kit_n == 1) {
""" + pr("You wind gauze round the paw. Murphy watches with interest, removes it in four "
         "seconds and hands it back. Whatever is in there has to come out first.",
         "      ") + """    }
    else {
""" + pr("A bandage over it won't help, and you'd only waste the gauze. He needs "
         "somebody who can get it out.", "      ") + "    }\n",
                 pre='has("first aid kit") && ')
    r += reply([["food", "murphy"], ["give", "food", "murphy"], ["give", "murphy", "food"],
                ["give", "food"], ["use", "food"], ["open", "food"],
                ["give", "murphy", "murphy", "food"], ["give", "murphy", "food", "murphy"],
                ["feed", "murphy", "food"], ["eat", "murphy", "food"],
                ["use", "murphy", "food"], ["open", "murphy", "food"]],
               "You shake a handful of dog food into your palm. Murphy eats it politely, "
               "one piece at a time, and checks the palm afterwards.",
               pre='has("dog food") && ')
    r += reply([["eat", "food"], ["eat"]],
               "The crackers are gone, and you are not yet hungry enough for dog food. "
               "Ask again tomorrow.")
    r += reply([["give", "water", "murphy"], ["give", "murphy", "water"],
                ["give", "bottle", "murphy"], ["put", "water", "murphy"]],
               "You pour a little water into your cupped hand. Murphy drinks, sneezes, "
               "and looks better for it.", pre='has("water bottle") && ')
    r += reply([["drink", "bottle"], ["drink", "water", "bottle"], ["use", "bottle"],
                ["open", "bottle"]],
               "One mouthful from the bottle. You screw the cap back on: there are two "
               "of you, and one bottle.", pre='has("water bottle") && ')
    r += reply([["look", "crackers"], ["eat", "crackers"], ["get", "crackers"],
                ["search", "crackers"]],
               "Gone. Somebody ate them for breakfast, a long way from here by now.")
    r += reply([["use", "phone"], ["look", "phone"]],
               "No bars. No network. It tells you the time, which is no longer "
               "anybody's business.", pre='has("phone") && ')
    r += reply([["use", "radio"]],
               "Static from end to end of the dial. Even the emergency broadcast has "
               "gone quiet on this side of the river.", pre='has("radio") && ')
    if carry:
        r += said_if([["make", "sling"], ["make", "sling", "rol"], ["use", "blanket"],
                      ["use", "blanket", "rol"], ["wrap", "murphy"],
                      ["wrap", "murphy", "rol"], ["wear", "blanket"],
                      ["wrap", "blanket"], ["wrap", "blanket", "rol"],
                      ["put", "murphy", "blanket"], ["put", "blanket", "murphy"],
                      ["open", "blanket"]],
                     pr("Not yet. He's limping, but he's walking, and he would rather. "
                        "Keep it for when he can't."),
                     pre='has("emergency blanket") && ')
        r += reply([["carry"] + m for m in MURPHY] + [["get"] + m for m in MURPHY]
                   + [["lift"] + m for m in MURPHY],
                   "You pick Murphy up. He allows it for ten steps, then wriggles until "
                   "you put him down: he is limping, but he is walking, thank you.",
                   pre="murphy_with && !murphy_carried && ")
    return r


# ------------------------------------------------------------- 22: the bank
def logic22():
    import ch3
    x1, x2, base = ch3.BOAT22
    init = enter(22, (72, 93), ()) + ego_in({23: (132, 142)}, (x2 + 8, base + 10)) + """  if (!day4_card) {
""" + blk(picture(122), "  ") + """    show.pic();
    erase(ego);
    set(murphy_hidden);
    status.line.off();
    prevent.input();
    program.control();
    cut_step = 100;
    wait_timer = 70;
  }
"""
    cycle = LIMP + KNEEL + """if (cut_step == 100 && !new_room && have.key()) {
  wait_timer = 0;
}
if (cut_step == 100 && wait_timer == 0) {
  set(day4_card);
""" + repic(22) + """  draw(ego);
  if (murphy_with) {
    reset(murphy_hidden);
    set.view(murphy, 93);
    draw(murphy);
  }
  status.line.on();
  accept.input();
  player.control();
  cut_step = 101;
  wait_timer = 8;
}
if (cut_step == 101 && wait_timer == 0) {
  drop("crackers");
  set(murphy_hurt);
""" + pr("Grey light. You crawl out from under the upturned boat, stiff as a plank. "
         "Across the river the city is still there, and still smoking.", "  ") \
        + pr("Your backpack lies open in the grass. Everything is in it except the "
             "crackers. There are footprints that aren't yours.", "  ") \
        + pr("Murphy comes out after you, stretches, and walks to you on three legs.",
             "  ") + """  cut_step = 0;
}
if (ego_edge_code == right_edge && cut_step == 0) {
  new.room(23);
}
"""
    r = reply([["look"], ["look", "shore"], ["look", "mud"]],
              "The far bank, at first light: grass, mud, reeds, the rowing boat keel up "
              "where you slept under it. Footprints in the mud. Brambles shut the bank to "
              "the west; a track leads east, away from the river.")
    r += said_if([["look", "footprints"], ["follow", "footprints"],
                  ["search", "footprints"], ["look", "thief"], ["search", "thief"],
                  ["look", "track"], ["smell", "footprints"]],
                 """    if (!prints_seen) {
      set(prints_seen);
      """ + P("prints", 2) + """
""" + pr("Boot prints, a size bigger than yours: from the track to the boat, and back "
         "again. Somebody stood over you while you slept, took the crackers, and left "
         "the radio, the flashlight and the dog food.", "      ")
                 + pr("A thief with a conscience, or a small appetite. Murphy sniffs "
                      "the prints and growls, a day late.", "      ") + """    }
    else {
""" + pr("In from the track, out by the track: east. Whoever it was is hours ahead, "
         "and welcome to them.", "      ") + "    }\n")
    r += reply([["look", "backpack"], ["search", "backpack"], ["open", "backpack"]],
               "Open, and gone through with some care. Water bottle, flashlight, phone, "
               "first aid kit, radio, dog food: all there. The crackers: not.")
    r += reply([["look", "boat"], ["search", "boat"], ["look", "boat", "rol"]],
               "The rowing boat, keel up, your patch still holding. As a boat it got you "
               "across. As a roof it leaked less than you expected.")
    r += reply([["use", "boat"], ["enter", "boat"], ["get", "boat"], ["push", "boat"],
                ["row"], ["row", "rol"], ["pull", "boat"], ["lift", "boat"]],
               "Back across? There is nothing over there you want. Somebody else may "
               "need a boat more than you need this one. You leave it.")
    r += reply([["look", "river"], ["look", "water"]],
               "Wide, brown and quick, with things in it you'd rather not name. "
               "Yesterday it was the way out. Today it is behind you.")
    r += reply([["drink", "river"], ["drink", "water"], ["drink"], ["fill", "bottle"],
                ["fill", "bottle", "rol"], ["wade"], ["wade", "rol"], ["enter", "river"],
                ["enter", "water"], ["get", "water"]],
               "You saw what runs into that river. You don't drink it, you don't bottle "
               "it and you don't go back into it.")
    r += reply([["look", "city"], ["look", "smoke"], ["look", "fire"]],
               "The city, across the water. Three columns of smoke lean with the wind. "
               "Not one window is lit. From here it looks almost peaceful, which is the "
               "distance talking.")
    r += reply([["look", "oar"], ["get", "oar"]],
               "One oar, in the grass where you dropped it. You won't be rowing where "
               "you're going. It stays with the boat.")
    r += looks({
        "reeds": "Reeds at the water's edge, brown heads nodding. Nothing has trodden "
                 "them down: the thief came by the track.",
        "tree|leaves": "A tree by the track, turning red and yellow. Autumn is coming, "
                       "blackout or not.",
        "brambles|bush": "Brambles, shoulder high, all along the bank to the west. "
                         "Nobody goes that way.",
        "post|rope": "An old mooring post with a frayed end of rope on it. Boats tied "
                     "up here once, on purpose.",
        "path": "A dirt track, leading east from the bank. The footprints use it. So "
                "will you.",
        "sky|sun": "First light: the night still overhead, a cold pink over the city.",
        "grass": "Wet grass, flattened where the two of you crawled out.",
    })
    r += reply([["sleep"], ["enter", "boat"], ["hide"]],
               "One night under a boat is enough for anybody. East.")
    hint = [("!paw_seen", "Murphy is walking on three legs. I should take a look at "
                          "that paw."),
            ("!prints_seen", "Somebody was here in the night. Look at the footprints.")]
    return room(CH, 22, "Logic 22: the bank at first light (pic 22; the title card, pic "
                        "122, first: cut 100, then the opening text, cut 101, which "
                        "drops the crackers and sets murphy_hurt). look footprints +2, "
                        "look paw +2 (common). Right edge -> 23.",
                "", init, cycle, r + common(),
                hint=(hint, "Nothing to stay for. The track leads east, away from the "
                            "river."))


# --------------------------------------------------------- 23: the low road
def logic23():
    import ch3
    way = ch3.WAY23
    fl, fr = ch3.FLOOD_L, ch3.FLOOD_R
    init = enter(23, (72, 93), ()) + ego_in({22: (6, 146), 24: (136, 146)}, (6, 146)) + """  v70 = 0;
""" + once("seen23", "The track joins a road, and the road dips, and the dip is full of "
                     "brown water from kerb to kerb. Cars stand in it where their "
                     "drivers left them. A sign says DIP.")

    def crossing(first, pts_way, to_x):
        """Steps first.. : the walk over the cars along pts_way."""
        s = ""
        for i, (x, y) in enumerate(pts_way[1:]):
            s += f"""if (cut_step == {first + i} && isset(move_done)) {{
  reset(move_done);
  move.obj(ego, {x}, {y}, 2, move_done);
  cut_step = {first + i + 1};
}}
"""
        last = first + len(pts_way) - 1
        s += f"""if (cut_step == {last} && isset(move_done)) {{
  release.priority(ego);
  observe.blocks(ego);
  stop.motion(ego);
  if (murphy_with && !murphy_carried) {{
    position(murphy, {to_x}, {ch3.BASE23});
    set.view(murphy, 93);
    draw(murphy);
  }}
  reset(follow_off);
  set(murphy_done);
  cut_step = 90;
  wait_timer = 3;
}}
"""
        return s

    cycle = LIMP + KNEEL + EDGES.format(l=22, r=24) + f"""if (cut_step == 0 && tx > {fl} && tx < {fr}) {{
  if (tx < 80) {{
    tx = {fl};
  }}
  else {{
    tx = {fr};
  }}
  reposition.to.v(ego, tx, ty);
  ego_dir = stopped;
  if (v70 == 0) {{
    v70 = 1;
""" + pr("You stop at the edge. The water is brown, it stinks of drains and petrol, and "
         "you can't see the road under it. The cars, though, stand well clear of it.",
         "    ") + """  }
}
if (cut_step == 10 && wait_timer == 0) {
  program.control();
  set(follow_off);
  if (murphy_with && !murphy_carried) {
    erase(murphy);
  }
  ignore.blocks(ego);
  set.priority(ego, 15);
  reset(move_done);
  if (tx < 80) {
""" + f"    move.obj(ego, {way[0][0]}, {way[0][1]}, 2, move_done);\n    cut_step = 11;\n" + """  }
  else {
""" + f"    move.obj(ego, {way[-1][0]}, {way[-1][1]}, 2, move_done);\n    cut_step = 41;\n" + """  }
}
""" + crossing(11, way, way[-1][0] - 2) + crossing(41, way[::-1], way[0][0] - 14) + """if (cut_step == 90 && wait_timer == 0) {
  accept.input();
  player.control();
  if (!cars_ok) {
    set(cars_ok);
    """ + P("cars", 5) + """
""" + pr("You tuck Murphy under your arm like a football with opinions and go over: "
         "trunk, roof, hood, truck bed, cab. The metal booms under your shoes. Nobody "
         "comes out to complain.", "    ") \
        + pr("On the far side you set him down. He shakes himself, sneezes, and limps "
             "on up the road as if it had been his idea.", "    ") + """  }
  cut_step = 0;
}
"""
    climb = [["climb", "car"], ["climb"], ["climb", "truck"], ["climb", "roof"],
             ["cross"], ["cross", "car"], ["cross", "road"], ["cross", "water"],
             ["use", "car"], ["walk", "car"], ["jump", "car"], ["climb", "car", "rol"],
             ["walk", "roof"], ["enter", "car"], ["jump", "truck"], ["use", "truck"],
             ["walk", "truck"], ["cross", "truck"], ["jump"], ["climb", "roof", "rol"],
             ["walk", "car", "rol"], ["cross", "rol"], ["get", "car"], ["get", "truck"],
             ["get", "roof"]]
    r = said_if([["wade"], ["wade", "rol"], ["enter", "water"], ["walk", "water"],
                 ["walk", "water", "rol"], ["jump", "water"], ["enter", "water", "rol"]],
                """    if (tour_on || !flood_warned) {
      set(flood_warned);
""" + pr("Through that? You can't see the road, and where a road floods the drain "
         "covers float off. One step into an open drain under brown water and that's "
         "that. Murphy has backed away from the edge. Take the hint.", "      ")
                + """    }
    else {
""" + die("death_flood", "      ") + "    }\n")
    r += said_if(climb, """    if (murphy_carried || cars_ok || !murphy_with) {
      stop.motion(ego);
      cut_step = 10;
      wait_timer = 1;
    }
    else {
      if (!car_tried) {
        set(car_tried);
""" + pr("You get a knee on the trunk of the nearest car: it holds, and from its roof "
         "you could step to the pickup and down the other side. Dry all the way.",
         "        ")
                 + pr("Murphy gathers himself to jump after you, lands on three legs, "
                      "yelps and sits down hard. He can't. You climb back down.",
                      "        ") + """      }
      else {
""" + pr("Not without Murphy, and he can't jump with that paw. He'll have to be "
         "lifted.", "        ") + "      }\n    }\n")
    r += said_if([["lift"] + m for m in MURPHY] + [["carry"] + m for m in MURPHY]
                 + [["get"] + m for m in MURPHY]
                 + [["help", "murphy"], ["help", "murphy", "rol"],
                    ["put", "murphy", "car"], ["lift", "murphy", "car"],
                    ["carry", "murphy", "car"], ["put", "murphy", "roof"]],
                 """    stop.motion(ego);
    cut_step = 10;
    wait_timer = 1;
""", pre="murphy_with && !murphy_carried && ")
    r += reply([["look"], ["look", "road"], ["look", "street"]],
               "A country road that dips under a sheet of brown flood water. Two cars and "
               "a pickup stand in it nose to tail, another two behind. A guard rail, a "
               "sign, fields. The road climbs out again to the east.")
    r += reply([["look", "water"], ["look", "drain"], ["smell", "water"]],
               "Brown, still, with a rainbow of fuel on it and a paper cup going "
               "nowhere. The pumps that kept this dip dry stopped four days ago. You "
               "can't see the road, or what is missing from it.")
    r += reply([["look", "car"], ["look", "truck"], ["search", "car"], ["search", "truck"],
                ["open", "car"], ["look", "roof"], ["open", "truck"]],
               "A red sedan and a white pickup, bumper to bumper across the water, left "
               "when their engines drowned. Stripped already: glove boxes open, nothing "
               "in them. Their roofs are dry.")
    r += reply([["drive", "car"], ["start", "car"], ["drive"], ["drive", "rol"],
                ["start", "truck"], ["push", "car"], ["push", "truck"]],
               "They drove into two feet of water and stopped for good. So would you.")
    r += reply([["drink", "water"], ["drink"], ["fill", "bottle"], ["fill", "bottle", "rol"],
                ["get", "water"]],
               "No. Not to drink, not to wash in, not in the bottle.")
    r += looks({
        "sign": "A yellow sign: DIP. Somebody knew.",
        "rail": "A steel guard rail along the back of the road. It runs down into the "
                "water with everything else.",
        "grass|tree": "Fields and a wooded ridge beyond the rail: stubble, green, trees "
                      "turning. From here the country looks as if nothing had happened.",
        "cup": "A paper cup, turning slowly on the flood. Somebody's last takeaway "
               "coffee. You look at it longer than it deserves.",
        "sky": "High cloud, a pale morning. Good walking weather, if you had the choice.",
        "door": "The blue car's door hangs open. Whoever sat there got out in a hurry "
                "and waded.",
    })
    hint = [("!car_tried && !cars_ok && !murphy_carried",
             "Not through that water. But the cars stand dry above it: I could climb "
             "over them."),
            ("!cars_ok && !murphy_carried",
             "Murphy can't jump with that paw. I'll have to lift him and carry him "
             "over the cars.")]
    return room(CH, 23, "Logic 23: the low road, flooded (pic 23). Mitchell's x may not "
                        f"be between {fl} and {fr} (he is put back at the edge). climb "
                        "car: Murphy can't (car_tried); lift murphy: the walk over the "
                        "cars, cut 10, then 11.. eastwards or 41.. westwards along "
                        "ch3.WAY23, cut 90 the text and +5. wade: a warning, then "
                        "death_flood. Left -> 22, right -> 24.",
                "", init, cycle, r + common(carry=False),
                hint=(hint, "Over the cars is the way across. Then on up the road, "
                            "east."))


# -------------------------------------------------------- 24: the ambulance
def logic24():
    import ch3
    dx, dy = ch3.DOOR24
    ax, ab = ch3.AMB24
    rear = f"tx < {ch3.REAR24}"
    far = "Walk round to the back of the ambulance first."
    init = enter(24, (72, 91, 93), (5,)) + obj("door", 91, 0, dx, dy, cel=0, pri=band(ab)) + """  if (amb_open) {
    set.cel(door, 1);
  }
""" + ego_in({23: (6, 142), 25: (136, 142)}, (6, 142)) \
        + once("seen24", "The road climbs out of the dip between fields. An ambulance "
                         "stands half on the verge, at the end of two black skid marks, "
                         "its light bar dead. The poles march on up the road with "
                         "their wires; one wire is down.")
    cycle = LIMP + KNEEL + EDGES.format(l=23, r=25) + """if (cut_step == 1 && wait_timer == 0) {
""" + pr("The rear doors aren't locked. Somebody has been through here before you: "
         "drawers pulled out, shelves bare, the stretcher shoved sideways.", "  ") \
        + pr("What they left: a flat silver packet wedged behind the stretcher, and the "
             "crew's log book on its clipboard.", "  ") + """  cut_step = 0;
}
"""
    r = said_if([["open", "door"], ["open", "ambulance"], ["open", "door", "rol"],
                 ["open", "ambulance", "rol"], ["enter", "ambulance"], ["pull", "door"],
                 ["search", "ambulance"], ["use", "door"], ["go", "ambulance"],
                 ["get", "ambulance"]],
                """    if (amb_open) {
""" + cascade([('!has("emergency blanket") && !murphy_carried && !log_read',
                "The back of the ambulance, stripped. A silver packet behind the "
                "stretcher; the log book on its clipboard."),
               ('!has("emergency blanket") && !murphy_carried',
                "The back of the ambulance, stripped. A silver packet is still wedged "
                "behind the stretcher."),
               ("!log_read",
                "The back of the ambulance, stripped. The log book lies on its "
                "clipboard.")],
              "The back of the ambulance. You have taken what was worth taking, and "
              "read what was worth reading.", "      ") + """    }
    else {
""" + near(rear, far, """        set.cel(door, 1);
        force.update(door);
        sound(5, sound_done);
        set(amb_open);
        cut_step = 1;
        wait_timer = 4;
""", "      ") + "    }\n")
    r += reply([["look", "blanket"], ["look", "stretcher"], ["look", "packet"]],
               "The stretcher, shoved sideways, and wedged behind it a flat silver "
               "packet, still sealed.",
               pre='amb_open && !has("emergency blanket") && !murphy_carried && ')
    r += said_if([["get", "blanket"], ["get", "blanket", "rol"], ["open", "blanket"],
                  ["search", "stretcher"], ["get", "packet"], ["get", "foil"]],
                 """    if (!amb_open) {
""" + pr("You can't see anything like that from out here. The ambulance's rear doors "
         "are shut.", "      ") + """    }
    else {
      if (has("emergency blanket") || murphy_carried) {
""" + pr("You have the blanket. The stretcher is just a stretcher.", "        ") + """      }
      else {
""" + near(rear, far, """          get("emergency blanket");
          """ + P("blanket", 3) + """
""" + pr("An emergency blanket, still sealed: silver foil, folded to the size of a "
         "sandwich, that claims to be a blanket. The looters took the drugs and left "
         "this. You take it.", "          "), "        ") + "      }\n    }\n")
    r += said_if([["read", "log"], ["look", "log"], ["get", "log"], ["open", "log"],
                  ["read", "book"], ["look", "book"], ["get", "book"], ["read"],
                  ["read", "log", "rol"], ["search", "log"]],
                 """    if (!amb_open) {
""" + pr("There's nothing to read out here but AMBULANCE, and you've read that.",
         "      ") + """    }
    else {
""" + near(rear, far, """        if (!log_read) {
          set(log_read);
          """ + P("log", 3) + """
        }
""" + pr("The crew's log. Day one: fourteen calls. Day two: thirty-one, the radio "
         "dead, the calls coming on foot. After that one address fills the pages: PUMP "
         "LANE. Six patients, then nine. All gravely ill. All one street.", "        ")
           + pr("In the margin, underlined twice: THE PUMP? TELL THEM NOT TO DRINK IT. "
                "The last entry stops in the middle of a word. You put the book back "
                "where the next person will find it.", "        "), "      ")
                 + "    }\n")
    r += reply([["look"], ["look", "road"], ["look", "street"]],
               "A road between fields, climbing east. An ambulance half on the verge, "
               "skid marks, a traffic cone on its side. Utility poles and their dead "
               "wires. The flooded dip lies back to the west.")
    r += said_if([["look", "ambulance"], ["look", "door"]], """    if (amb_open) {
""" + pr("A white ambulance with a red stripe, rear doors open, light bar dark. It ran "
         "until it couldn't.", "      ") + """    }
    else {
""" + pr("A white ambulance with a red stripe, stopped half on the grass. The light "
         "bar is dark. The rear doors are shut.", "      ") + "    }\n")
    r += reply([["look", "cab"], ["drive", "ambulance"], ["start", "ambulance"],
                ["drive"], ["drive", "rol"], ["use", "cab"], ["start", "engine"],
                ["enter", "cab"], ["get", "cab"], ["open", "cab"], ["use", "ambulance"]],
               "The keys are in it. You turn them anyway: nothing. The fuel cap hangs "
               "open and there is a length of hose in the grass. Somebody needed the "
               "diesel more.")
    r += reply([["close", "door"], ["close", "ambulance"]],
               "You leave the doors as they are. The next one along should see there "
               "is something to find.")
    r += reply([["use", "light"], ["push", "light"], ["look", "light"],
                ["look", "light", "bar"]],
               "The light bar on the roof: blue, white, red, and dark. You never "
               "thought you'd miss the sound of a siren.")
    r += looks({
        "skid|marks|skid marks": "Two black skid marks from the middle of the road to the verge. "
                      "Whatever stopped this ambulance, it stopped it all at once.",
        "cone": "A traffic cone on its side in the road. It warns nobody of anything.",
        "pole|wires": "Utility poles all the way up the road, the wires sagging between "
                      "them. One has come down. It lies in the grass as harmless as "
                      "string, which still takes some believing.",
        "grass|hill": "Stubble and green in strips, hedges, hills behind. Nobody on the "
                      "land this morning.",
        "tree|leaves": "One tree by the road, in full autumn colour, doing its best.",
        "glove|gloves": "A thin blue glove on the road, and a dressing pack trodden "
                        "flat. Somebody was working on somebody, right here.",
        "sky": "Big sky, slow clouds. No vapour trails: you keep looking for them.",
        "hose": "A length of garden hose by the fuel tank. That's where the diesel went.",
    })
    hint = [("!amb_open", "An ambulance carries things I could use. Its rear doors "
                          "aren't locked: open them."),
            ('!has("emergency blanket") && !murphy_carried',
             "There's a silver packet behind the stretcher. Take the blanket."),
            ("!log_read", "The crew left their log book. It might say what is going on "
                          "on this side of the river. Read it.")]
    return room(CH, 24, "Logic 24: the abandoned ambulance (pic 24). o1 the rear door "
                        "(view 91 loop 0: shut, open). open doors (at the rear), get "
                        "blanket +3, read log +3 (log_read). Left -> 23, right -> 25.",
                "#define door o1\n", init, cycle, r + common(),
                hint=(hint, "Nothing more here. On up the road, east."))


# --------------------------------------------------------- 25: Pump Lane
def logic25():
    import ch3
    px, pb = ch3.PUMP25
    mx, my = ch3.MAN25
    jx, jy = ch3.JUG25
    jt = jy - 22
    sx, sy = ch3.STEP25
    wx, wy = ch3.WARN25
    at_pump = f"tx > {px - 22} && tx < {px + 32}"
    at_jug = f"tx > {jx - 30} && tx < {jx + 16}"
    at_step = f"tx > {sx - 18} && tx < {sx + 14}"
    init = enter(25, (72, 90, 91, 93), (5,)) \
        + obj("man", 90, 0, mx, my, cel=0, pri=4) \
        + obj("jug", 91, 1, jx, jt, pri=5, draw=False) \
        + obj("warn", 91, 2, wx, wy, pri=band(pb), draw=False) \
        + obj("chalk", 91, 3, sx, sy, pri=5, draw=False) + """  if (man_met) {
    set.loop(man, 1);
    set.cel(man, 0);
    force.update(man);
  }
  if (man_warned && !man_water) {
""" + f"    position(jug, {jx}, {jy});\n" + """    draw(jug);
    stop.cycling(jug);
  }
  if (pump_marked) {
    draw(warn);
    stop.cycling(warn);
  }
  if (!chalk_got) {
    draw(chalk);
    stop.cycling(chalk);
  }
""" + ego_in({24: (6, 142), 26: (136, 142)}, (6, 142)) \
        + once("seen25", ["A lane of brick row houses: PUMP LN, says the sign. On every "
                          "door but one, a chalk cross and a tally under it. An old "
                          "iron pump stands on the pavement, its trough brim full.",
                          "Nobody is in the street. Murphy stops, sniffs the air and "
                          "stays close to your leg."])

    warn_talk = (pr("\"It's the pump,\" you say. \"The ambulance crew worked it out. "
                    "Everybody who got sick drank from it.\"", "  ")
                 + pr("He looks down at the pump for a long time. \"Sixty years I've "
                      "drunk from that pump,\" he says. Then: \"My wife's had nothing "
                      "since yesterday. If you've a mouthful of anything clean...\"",
                      "  "))
    cycle = LIMP + KNEEL + EDGES.format(l=24, r=26) + """if (cut_step == 1 && wait_timer == 0) {
""" + pr("The shape at the upstairs window of number 14 moves, and an old man leans "
         "out: white hair, a cardigan buttoned wrong.", "  ") \
        + pr("\"That's near enough, son. Don't touch the doors. We've got it in here. "
             "The whole lane's got it.\"", "  ") + """  set(man_met);
  if (log_read) {
    cut_step = 2;
  }
  else {
""" + pr("\"Three days. The ambulance took two from number 10 and said they'd be "
         "back. Sat in that van writing in their book, they did, and never came.\" He "
         "nods at the pump. \"At least we've water.\"", "    ") + """    stop.cycling(man);
    cut_step = 0;
  }
}
if (cut_step == 2 && wait_timer == 0) {
""" + warn_talk + """  set(man_warned);
  stop.cycling(man);
""" + f"  position(jug, {jx}, {jt});\n  draw(jug);\n  stop.cycling(jug);\n" \
        + f"  reset(move_done);\n  move.obj(jug, {jx}, {jy}, 1, move_done);\n" + """  cut_step = 3;
}
if (cut_step == 3 && isset(move_done)) {
""" + pr("A blue jug comes down the brickwork on a length of washing line, and stops "
         "at the height of your chest. He doesn't ask twice.", "  ") + """  cut_step = 0;
}
if (cut_step == 5 && wait_timer == 0) {
""" + pr("You have one bottle, a day's walk ahead of you and a dog to water. You pour "
         "half of it into the jug. It is the least sensible thing you have done all "
         "week.", "  ") + f"  reset(move_done);\n  move.obj(jug, {jx}, {jt}, 1, move_done);\n" \
        + """  cut_step = 6;
}
if (cut_step == 6 && isset(move_done)) {
  erase(jug);
  set(man_water);
  """ + P("water", 4) + """
  start.cycling(man);
  wait_timer = 6;
  cut_step = 7;
}
if (cut_step == 7 && wait_timer == 0) {
""" + pr("The jug goes up hand over hand. \"What's the dog called?\" \"Murphy.\" \"Then "
         "look after Murphy. He's lame.\"", "  ") \
        + pr("\"The old railway, end of the lane: somebody's chalked it up. They say "
             "there's a doctor of sorts in the village on the hill.\" The window "
             "stays open. He has gone to her.", "  ") + """  stop.cycling(man);
  start.motion(ego);
  player.control();
  cut_step = 0;
}
if (cut_step == 8 && wait_timer == 0) {
""" + pr("You kneel at the trough and write on the stone, in capitals, pressing hard: "
         "BAD WATER. DO NOT DRINK. Then again on the pavement, bigger.", "  ") \
        + pr("It took an ambulance crew two days to work that out. The next thirsty "
             "person gets it in two seconds. The chalk is down to a crumb; you leave "
             "it on the trough.", "  ") + """  start.motion(ego);
  player.control();
  cut_step = 0;
}
"""
    r = said_if([["talk", "man"], ["talk"], ["talk", "man", "rol"], ["hello"],
                 ["knock", "window"], ["talk", "window"], ["warn", "man"],
                 ["warn", "man", "rol"], ["warn"], ["show", "log"], ["talk", "pump"],
                 ["talk", "man", "pump"], ["talk", "water"], ["wave"],
                 ["call", "man"], ["shout"], ["talk", "wife"]],
                """    if (!man_met) {
      set.loop(man, 1);
      set.cel(man, 0);
      anim_speed = 4;
      cycle.time(man, anim_speed);
      start.cycling(man);
      cut_step = 1;
      wait_timer = 6;
    }
    else {
      if (!man_warned) {
        if (log_read) {
          start.cycling(man);
          cut_step = 2;
          wait_timer = 2;
        }
        else {
""" + pr("\"Nothing you can do here, son. Unless you know what those ambulance people "
         "were writing in their book. They wouldn't tell us.\"", "          ") + """        }
      }
      else {
        if (!man_water) {
""" + pr("\"Anything clean you can spare,\" he says, and looks at the jug, not at "
         "you. He isn't a man who is used to asking.", "          ") + """        }
        else {
""" + pr("Nobody comes to the window now. Inside, very faintly, a spoon rings against "
         "a cup.", "          ") + "        }\n      }\n    }\n")
    give = [["give", "water"], ["give", "water", "rol"], ["give", "bottle"],
            ["give", "bottle", "rol"], ["put", "water", "jug"], ["fill", "jug"],
            ["fill", "jug", "rol"], ["put", "water"], ["use", "bottle", "jug"],
            ["give", "man", "water"], ["put", "bottle", "jug"], ["use", "jug"],
            ["give", "drink"], ["give", "drink", "rol"], ["use", "water", "jug"],
            ["empty", "bottle", "jug"]]
    r += said_if(give, """    if (man_water) {
""" + pr("You gave him half. The other half has to get two of you up a hill.",
         "      ") + """    }
    else {
      if (!man_warned) {
""" + pr("Give it to whom? The doors are shut, and for all this street knows it has "
         "water enough: a whole trough of it.", "        ") + """      }
      else {
""" + near(at_jug, "The jug hangs under his window, at number 14. Walk over to it.",
           """          stop.motion(ego);
          cut_step = 5;
          wait_timer = 2;
""", "        ") + "      }\n    }\n", pre='has("water bottle") && ')
    r += reply(kits([["give", "food"], ["give", "food", "rol"], ["put", "food", "jug"],
                     ["give", "kit"], ["give", "kit", "rol"], ["put", "kit", "jug"]]),
               "\"Keep it, son,\" he says. \"She can't hold anything down but water, "
               "and I'm not hungry. You've a dog to feed.\"", pre="man_met && ")
    r += said_if([["get", "chalk"], ["get", "chalk", "rol"]],
                 """    if (chalk_got) {
""" + pr("You took it already.", "      ") + """    }
    else {
""" + near(at_step, "The chalk lies on the doorstep of number 12, the blue door.",
           """        erase(chalk);
        set(chalk_got);
        get("chalk");
""" + pr("A stub of white chalk on the step of number 12, where whoever marks the "
         "doors put it down. You take it.", "        "), "      ") + "    }\n")
    write = [["write"], ["write", "rol"], ["warn", "pump"], ["put", "warning", "pump"],
             ["use", "chalk"], ["use", "chalk", "rol"], ["put", "chalk", "pump"],
             ["put", "sign", "pump"], ["put", "warning"], ["put", "cross", "pump"],
             ["write", "warning", "rol"], ["put", "chalk", "trough"],
             ["make", "sign"], ["make", "warning"], ["put", "mark", "pump"]]
    r += said_if(write, """    if (pump_marked) {
""" + pr("It's written twice already, in letters a hand high. If they can read, they "
         "know.", "      ") + """    }
    else {
      if (!log_read) {
""" + pr("And write what? You don't know anything this street doesn't know.",
         "        ") + """      }
      else {
        if (!has("chalk")) {
""" + pr("A warning on the pump: yes. With what? Somebody in this lane has been "
         "writing on doors.", "          ") + """        }
        else {
""" + near(at_pump, "Walk over to the pump first.", """            drop("chalk");
            set(pump_marked);
            """ + P("mark", 4) + """
            stop.motion(ego);
            draw(warn);
            stop.cycling(warn);
            cut_step = 8;
            wait_timer = 4;
""", "          ") + "        }\n      }\n    }\n")
    r += said_if([["drink", "pump"], ["drink", "water"], ["drink"], ["drink", "trough"],
                  ["drink", "water", "rol"], ["drink", "pump", "rol"]],
                 """    if (tour_on || !pump_warned) {
      set(pump_warned);
      if (log_read) {
""" + pr("Your hand is on the handle before you remember the log book: THE PUMP? TELL "
         "THEM NOT TO DRINK IT. You take the hand away and wipe it on your jeans.",
         "        ") + """      }
      else {
""" + pr("You reach for the handle. Murphy growls: at the pump, not at you. He has "
         "never growled at anything. A whole street of thirsty people, and a full "
         "trough nobody has touched? You take your hand away.", "        ") + """      }
    }
    else {
""" + die("death_pump", "      ") + "    }\n")
    r += reply([["fill", "bottle"], ["fill", "bottle", "rol"], ["get", "water"],
                ["get", "water", "rol"], ["give", "murphy", "drink"],
                ["murphy", "drink"], ["put", "bottle", "pump"], ["put", "bottle", "trough"]],
               "Not in your bottle, not in your hands and not in the dog. Murphy won't "
               "go within a yard of that trough anyway.")
    r += reply([["use", "pump"], ["push", "pump"], ["pull", "pump"], ["pump"],
                ["pump", "water"], ["pull", "handle"], ["push", "handle"],
                ["use", "handle"]],
               "You work the handle once. It squeals, and water gushes into the trough, "
               "clear as glass. That is the trouble with it: it looks perfect.")
    r += reply([["look"], ["look", "street"], ["look", "lane"], ["look", "houses"]],
               "Pump Lane: four brick houses in a row, numbers 10 to 16. Chalk crosses "
               "and tallies on three doors; number 16 is boarded up. The pump and its "
               "trough on the pavement. A hopscotch grid in the road. An upstairs "
               "window at 14 stands open.")
    r += said_if([["look", "pump"], ["look", "trough"], ["look", "water"]],
                 """    if (pump_marked) {
""" + pr("The old pump, and your capitals on the trough: BAD WATER. DO NOT DRINK. "
         "It's not much. It's what you had.", "      ") + """    }
    else {
""" + pr("A cast-iron pump, older than the houses, with a long handle and a stone "
         "trough, brim full and clear. Nobody has trodden the damp patch round it "
         "today.", "      ") + "    }\n")
    r += reply([["look", "marks"], ["look", "cross"], ["look", "door"], ["read", "marks"],
                ["look", "chalk"], ["read", "door"], ["look", "number"]],
               "A chalk cross on each door, and a tally under it: two at number 10, one "
               "at 12, three at 14. It takes you a moment to understand that you are "
               "counting people.")
    r += said_if([["look", "man"], ["look", "window"]], """    if (!man_met) {
""" + pr("The upstairs sash at number 14 is up. Behind it, back from the light, "
         "somebody stands watching you. Perhaps he would talk.", "      ") + """    }
    else {
""" + pr("An old man, white hair, a cardigan buttoned wrong, at the upstairs window of "
         "number 14. He keeps a careful floor's distance between you and his door.",
         "      ") + "    }\n")
    r += reply([["look", "jug"], ["get", "jug"]],
               "A blue enamel jug on a length of washing line, hanging under his "
               "window. Empty.", pre="man_warned && !man_water && ")
    r += reply([["knock"], ["knock", "door"], ["knock", "rol"], ["open", "door"],
                ["enter", "door"], ["enter", "houses"], ["open", "door", "rol"]],
               "You knock at number 10. Nothing. At number 12, a cough, and then "
               "nothing. You don't try the handles: the crosses mean what you think "
               "they mean.")
    r += looks({
        "sign": "PUMP LN. The pump was here first; they named the lane after it.",
        "hopscotch": "A hopscotch grid in chalk, half washed away. The same chalk as "
                     "the doors.",
        "pavement|steps": "Stone slabs, a kerb, a step at every door. On the step of "
                          "number 12 something small and white.",
        "drain": "A drain in the gutter. Dry: nothing has run down this street for "
                 "days.",
        "sky|chimney": "A flat grey sky over four chimneys. No smoke from any of them.",
        "boards": "Planks nailed across the door of number 16, from the outside. They "
                  "left while leaving was still something you did.",
    })
    hint = [("!log_read", "Something is badly wrong in this street, and I don't know "
                          "what. The ambulance down the road had a log book."),
            ("!man_met", "Somebody is watching from the upstairs window of number 14. "
                         "Talk to him."),
            ("!man_warned", "He doesn't know about the pump. Talk to him again: tell "
                            "him."),
            ("!man_water", "He asked for clean water, and lowered a jug. I have half a "
                           "bottle. Give him water."),
            ("!chalk_got && !pump_marked",
             "The next thirsty stranger will drink from that pump. Somebody left "
             "chalk on the step of number 12."),
            ("!pump_marked", "Write a warning on the pump with the chalk.")]
    return room(CH, 25, "Logic 25: Pump Lane (pic 25). o1 the old man (view 90: 0 a "
                        "shape behind the window, 1 at the window, talking), o2 the jug "
                        "on its line (view 91 loop 1; the wall above the window has "
                        "priority 6 and hides the line), o3 the chalk warning, o4 the "
                        "stub of chalk. talk man (cut 1; with log_read cut 2-3: he is "
                        "warned, the jug comes down), give water +4 (cut 5-7), get "
                        "chalk, write warning +4 (cut 8). drink: a warning, then "
                        "death_pump. Left -> 24, right -> 26.",
                "#define man o1\n#define jug o2\n#define warn o3\n#define chalk o4\n",
                init, cycle, r + common(),
                hint=(hint, "Nothing more I can do for this street. East, to the end of "
                            "the lane."))


# ------------------------------------------------------- 26: the railway
def logic26():
    import ch3
    c1, c2 = ch3.CAR26
    init = enter(26, (73, 93), ()) + ego_in({25: (6, 148)}, (6, 148)) + """  v70 = 0;
  if (murphy_with && !murphy_carried) {
    set(follow_off);
    cut_step = 1;
    wait_timer = 14;
  }
  else {
""" + once("seen26", "The old railway line, in the last of the afternoon.", "    ") + """  }
"""
    cycle = LIMP + """if (cut_step == 1 && wait_timer == 0) {
  set.view(murphy, 73);
  set.loop(murphy, 3);
  set.cel(murphy, 0);
  stop.cycling(murphy);
  force.update(murphy);
  cut_step = 2;
  wait_timer = 6;
}
if (cut_step == 2 && wait_timer == 0) {
  seen26 = 1;
  v70 = 1;
""" + pr("The lane ends at an old railway line: rust, weeds, a freight car forgotten on "
         "a siding, a signal with its arm hanging. East, the rails run towards the "
         "hills.", "  ") \
        + pr("Murphy takes three more steps on the cinders and sits down, his head "
             "low. He doesn't get up. His tail thumps the ground, once: sorry.", "  ") + """  cut_step = 0;
}
if (ego_edge_code == left_edge && cut_step == 0) {
  if (!murphy_carried && murphy_with) {
""" + pr("You're not leaving him. You gather Murphy up in both arms and carry him "
         "back down the lane, and your arms last exactly that far.", "    ") + """  }
  reset(follow_off);
  new.room(25);
}
if (ego_edge_code == right_edge && cut_step == 0) {
  if (murphy_carried || !murphy_with) {
    new.room(27);
  }
  else {
    tx = 136;
    reposition.to.v(ego, tx, ty);
    ego_dir = stopped;
""" + pr("You get twenty yards along the line and look back. Murphy hasn't moved. He "
         "is watching you go. You go back.", "    ") + """  }
}
if (cut_step == 10 && wait_timer == 0) {
  erase(murphy);
  set(murphy_carried);
  ego_view_no = 2;
  load.view.v(ego_view_no);
  set.view.v(ego, ego_view_no);
  force.update(ego);
  drop("emergency blanket");
  reset(follow_off);
  """ + P("sling", 5) + """
  cut_step = 11;
  wait_timer = 6;
}
if (cut_step == 11 && wait_timer == 0) {
""" + pr("You shake the silver blanket out, fold it corner to corner, knot it over one "
         "shoulder and lift Murphy in. He weighs nothing at all, for about a minute. "
         "The backpack drags the other way. The foil crackles at every breath.", "  ") \
        + pr("\"I've got you,\" you say. It surprises both of you.", "  ") + """  start.motion(ego);
  player.control();
  cut_step = 0;
}
"""
    sling = ([["make", "sling"], ["make", "sling", "rol"], ["use", "blanket"],
              ["use", "blanket", "rol"], ["wrap", "murphy"], ["wrap", "murphy", "rol"],
              ["wear", "blanket"], ["wrap", "blanket"], ["wrap", "blanket", "rol"],
              ["put", "murphy", "blanket"], ["put", "blanket", "murphy"],
              ["open", "blanket"], ["help", "murphy"], ["put", "murphy", "sling"],
              ["wear", "sling"], ["use", "sling"], ["put", "murphy", "backpack"]]
             + [["carry"] + m for m in MURPHY] + [["get"] + m for m in MURPHY]
             + [["lift"] + m for m in MURPHY])
    r = said_if(sling, """    if (murphy_carried) {
""" + pr("He is in the sling already, chin on the knot, watching the rails go by.",
         "      ") + """    }
    else {
      if (!has("emergency blanket")) {
""" + pr("You lift him. He is a small dog and, after fifty yards, a very heavy one: "
         "your arms won't do it, not up a hill, not all night. You need something to "
         "tie him to you. A sheet. A blanket. You put him down again, gently.",
         "        ") + """      }
      else {
        distance(murphy, ego, temp);
        if (temp > 34) {
""" + pr("Murphy sits where he stopped, back along the path. Go to him.", "          ")
                + """        }
        else {
          stop.motion(ego);
          cut_step = 10;
          wait_timer = 2;
        }
      }
    }
""", pre="murphy_with && ")
    r += reply([["put", "murphy"], ["drop", "murphy"], ["put", "murphy", "rol"],
                ["remove", "sling"], ["drop", "sling"]],
               "No. He stays where he is.", pre="murphy_carried && ")
    r += said_if([["read", "sign"], ["look", "sign"], ["read", "chalk"], ["look", "chalk"],
                  ["read", "wagon"], ["look", "wagon"], ["look", "arrow"], ["read"],
                  ["look", "door"], ["read", "door"], ["look", "car"], ["look", "cross"],
                  ["read", "sign", "rol"], ["follow", "arrow"]],
                 """    if (!sign_read) {
      set(sign_read);
      """ + P("sign", 2) + """
    }
""" + pr("On the door of the freight car, in chalk, in a careful hand: MEDIC. HELP - "
         "HILLTOP, a small red cross, and an arrow pointing east along the rails.")
                 + pr("It says medical help. It doesn't say for whom. You decide not "
                      "to ask until you get there."))
    r += reply([["look"], ["look", "tracks"], ["look", "gravel"], ["look", "rails"]],
               "A single railway line on its bed of ballast, running east to the "
               "hills; weeds between the sleepers. A freight car on a siding with "
               "something chalked on its door. A signal, telegraph poles, a milepost. "
               "A cinder path runs beside the rails.")
    r += reply([["open", "wagon"], ["enter", "wagon"], ["search", "wagon"],
                ["open", "door"], ["climb", "wagon"]],
               "The door is open a hand's width and rusted there. Inside: dark, dust, "
               "and a smell of grain and mice that would have made Murphy's day, "
               "yesterday.")
    r += looks({
        "signal": "A semaphore signal, the arm hanging, the lamp dark. It stopped "
                  "telling trains what to do long before the blackout. A fashion that "
                  "has caught on.",
        "hill|city": "On the highest of the hills to the east: a handful of white "
                     "houses and a little tower. A long way, and all of it uphill.",
        "pole|wires": "Telegraph poles beside the line, wires sagging from one to the "
                      "next, carrying nothing to nobody.",
        "post|milepost": "A white milepost with a 7 on it. Seven miles from somewhere, or to "
                "somewhere. It doesn't say.",
        "weeds|grass": "Weeds between the rails, knee high. No train has come this way "
                       "in years.",
        "path": "A cinder path beside the rails, easier on the feet than the "
                "sleepers.",
        "sky|sun": "The sun is low behind you and the light has gone yellow. It will "
                   "be dark long before that hill.",
        "tree": "Hedges, fields, a few trees. No smoke from any chimney you can see.",
    })
    r += reply([["wait"], ["sit"], ["sleep"], ["wait", "rol"]],
               "You could sit down beside him and wait for the paw to mend by itself. "
               "It won't.", pre="!murphy_carried && ")
    r += reply([["whistle"], ["whistle", "rol"], ["call", "murphy"]],
               "Two short notes. Murphy's ears go up; his tail thumps the cinders; he "
               "tries to stand, and doesn't. You wish you hadn't.",
               pre="!murphy_carried && murphy_with && ")
    hint = [('!murphy_carried && !has("emergency blanket")',
             "He can't walk and I can't carry him in my arms all night. I need "
             "something to tie him to me. That ambulance, back down the road, was "
             "worth a look."),
            ("!murphy_carried", "The emergency blanket would hold him. Make a sling of "
                                "it and carry him."),
            ("!sign_read", "Somebody chalked a sign on that freight car. Read it.")]
    return room(CH, 26, "Logic 26: the old railway line (pic 26). On entry Murphy lies "
                        "down (cut 1: follow_off, he stays where he is). make sling "
                        "with the emergency blanket +5 (cut 10-11: murphy_carried, ego "
                        "view 2, the blanket dropped). read sign +2. Left -> 25 (he "
                        "carries Murphy back in his arms), right -> 27 only with "
                        "Murphy in the sling.",
                "", init, cycle,
                r + reply([["look", "murphy"], ["look", "paw"], ["look", "murphy", "paw"],
                           ["look", "leg"], ["look", "foot"]],
                          "He lies on the cinders with his head on the good paw. The bad "
                          "one is hot and swollen. He isn't walking anywhere tonight.",
                          pre="paw_seen && murphy_with && !murphy_carried && ")
                + common(carry=False, kneel=False),
                hint=(hint, "East along the rails, to the village on the hill. It will "
                            "take all night."))


# ----------------------------------------------------------- 27: the film
def logic27():
    import ch3
    wy = ch3.WALK27
    hx, hy = ch3.HILL227

    def walk(x1, x2, y2=None):
        return (f"  position(walker, {x1}, {wy});\n  draw(walker);\n  start.cycling(walker);\n"
                f"  reset(move_done);\n  move.obj(walker, {x2}, {y2 or wy}, 1, move_done);\n")

    init = film_in(27, (92,), ()) + obj("walker", 92, 0, 4, wy, pri=15, cycle=True,
                                        speed=5, draw=False) + """  anim_speed = 4;
  step.time(walker, anim_speed);
  if (has("chalk")) {
    drop("chalk");
  }
""" + walk(4, 150)

    def to_pic(n, x1, x2, y2=None):
        return do("  erase(walker);\n" + picture(n) + "  show.pic();\n" + walk(x1, x2, y2),
                  wait=10)

    lst = [
        sub("", "The rails run east. So do you."),
        sub("MITCHELL", "You're heavier than you look. You know that?"),
        sub("", "Murphy says nothing. He never does. It helps."),
        do(CLEAR_SUB, wait=4),
        to_pic(127, 10, 150),
        sub("", "Night. Not a window, not a plane, not a glow on any horizon. You never "
                "knew how dark dark was."),
        sub("", "The foil crackles at every step. Murphy sleeps against your chest."),
        sub("", "Your shoulder burns. Your back aches. You don't put him down."),
        sub("MITCHELL", "A week ago I took the lift to the third floor."),
        do(CLEAR_SUB, wait=4),
        to_pic(227, 8, hx - 34, ch3.bank_line(hx - 34 + 4, 2) - 1),
        sub("", "First light. A hill. A few roofs, one window with a candle in it, and "
                "a sign with a cross."),
        sub("MITCHELL", "Nearly there, Murph. Tell nobody I carried you."),
        do(CLEAR_SUB, wait=4),
    ]
    return film(CH, 27, "Logic 27: the film of the night along the rails. Pic 27 dusk, "
                        "127 the night, 227 first light under the hill; o1 the walker "
                        "(view 92, in silhouette). -> 28.",
                "#define walker o1\n", init, lst, nxt=28)


def logics():
    return {22: logic22(), 23: logic23(), 24: logic24(), 25: logic25(), 26: logic26(),
            27: logic27()}
