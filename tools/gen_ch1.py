"""Blackout, chapter 1: Day 2, "Two Survivors" (rooms 7-13, 35 points).

7 the gallery, third floor, first light (pic 7; the day's title card is pic
107, shown once). 3A is Mitchell's own door, 3B stands broken open -> 8.
The stairs (right edge) -> 9, but not before Murphy is with him.
8 apartment 3B: Eli on his rug, Murphy beside him. KNEEL, then CALL MURPHY:
he comes (murphy_with). GET BLANKET (the couch), COVER ELI. The door -> 7.
9 the street in front of the building: the crash on the crossing, a woman
hauling a cart, a man calling a name. The door -> 7, right edge -> 10.
10 the avenue: a tired cop (TALK), two men fighting over a cart (a warning,
then death_knife), the market's doors -> 11. Left edge -> 9.
11 the supermarket: ASK MURPHY TO SEARCH (the cans under the fallen shelf;
again: the dog food behind the pet shelf). The cans want the broom from 12.
The coolers: a warning, then death_poison. STAFF ONLY -> 12, bottom -> 10.
12 the staff room, dark (pic 12) until USE FLASHLIGHT (pic 112): the broom,
the open locker (chocolate), the drawer (spare batteries), the cupboard
(sealed water). The DOCK door -> 13 once all five things are in the pack.
13 film: evening on the loading dock. -> 14.

The chain (35 points):
  8: kneel +3, call murphy +5, get blanket +1, cover eli +4
  10: talk to cop +2
  11: ask murphy to search +2
  12: use flashlight +2, get broom +1
  11: use broom (the cans) +5; ask murphy to search again; get dog food +4
  12: open locker, get chocolate +2; open drawer, get batteries +2; open
      cupboard, get water +2; the DOCK door.
Objects: 7: o1 smoke. 8: o1 Murphy beside Eli, o2 the blanket. 9: o1 the
woman and her cart, o2 the caller, o3 smoke. 10: o1 the cop, o2 the fight.
11: o1 the cans, o2 the dog food. 12: o1 the broom, o2 the locker, o3 the
drawer, o4 the cupboard. 13: o1 Mitchell, o2 Murphy, o3-o5 smoke.
"""
import os
import sys

TOOLS = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [TOOLS, os.path.join(TOOLS, "..", "art")]
from genlib import *        # noqa: E402,F401,F403
import genlib               # noqa: E402

CH = 1
P = lambda key, n: pts(CH, key, n)      # noqa: E731

DEFINES = """
#define card_seen           f130  // the day's title card has been shown
#define eli_seen            f131  // Mitchell has been inside 3B
#define knelt               f132  // he is on one knee (room 8)
#define eli_covered         f133
#define blanket_got         f134  // he holds Eli's blanket
#define cop_talked          f135
#define fight_warned        f136
#define cans_found          f137  // Murphy has found the cans under the shelf
#define food_found          f138  // ... and the dog food behind the pet shelf
#define cool_warned         f139  // the coolers: Mitchell knows better now
#define light_on            f140  // the flashlight is on in the staff room
#define broom_got           f141
#define locker_open         f142
#define drawer_open         f143
#define cup_open            f144
#define seen9               f145  // first looks
#define seen10              f146
#define seen11              f147
#define seen12              f148
#define look_back           f149  // Murphy has looked back at Eli from the door
#define call_n              v130  // times Murphy was called standing up
#define seen7               v131
#define stairs_n            v132
#define cop_n               v133
#define sniff_n             v134
"""

WORDS = {
    0: "let spare canned him over good only",
    40: "tell",
    458: "boy",
    691: "body",
    701: "pulse",
    700: "kneel crouch squat",
    702: "blanket plaid quilt",
    703: "leash lead",
    704: "cop police policeman patrol",
    705: "fight fighters men knife",
    706: "cans tin beans",
    707: "reach sweep rake poke",
    708: "cooler coolers freezer",
    709: "milk carton",
    710: "meat cheese yoghurt yogurt dairy",
    711: "flashlight torch",
    712: "drawer drawers",
    713: "chocolate candy",
    714: "batteries battery",
    715: "truck trucks",
    716: "supermarket",
    717: "woman lady",
    718: "crossing crash accident corner",
    719: "microwave noodles",
    720: "rota",
    721: "sealed",
    722: "caller ruth",
    68: "gap",
    52: "rise",
    723: "bandana",
    724: "hydrant",
    725: "pharmacy",
    726: "tv television",
    727: "intercom bell",
    728: "checkout",
    729: "tap faucet",
    730: "splinters",
    731: "bookcase books",
    732: "extinguisher",
    733: "laundry",
    734: "padlock padlocks",
    735: "calendar",
    737: "pets",
    738: "sorry",
    739: "bury pray",
}

ITEMS = [
    (10, "canned food", "cans",
     "Four cans: beans, beans, peaches, and one whose label is gone. Dinner, and a "
     "small lottery."),
    (11, "dog food", "murphy food",
     "A bag of dry dog food, unopened. Murphy knows exactly which pocket it's in."),
    (12, "chocolate", "chocolate",
     "A big bar of chocolate from somebody's locker. For when things get worse."),
    (13, "spare batteries", "batteries",
     "Four batteries, still in their plastic. They were for the market's price scanners."),
    (14, "sealed water", "sealed|sealed water|sealed bottle",
     "A bottle of water, the cap still sealed. The safest thing you own."),
    (15, "broom", "broom",
     "A shop broom with a long wooden handle. Longer than your arm, which is the point."),
]

DEATHS = [
    (10, "death_knife",
     "You step in with both hands up and a reasonable voice. The man in red doesn't "
     "hear a voice. He sees a third person after his cart. It is over very quickly. "
     "You were right, for what that's worth."),
    (11, "death_poison",
     "It tastes almost all right. By evening you know better. By morning you can't "
     "stand, in a city with no doctors and no clean water. It takes four days. Murphy "
     "stays the whole time. The carton did say 'best before'."),
]

STOPS = [
    (7, ""),
    (8, "set(card_seen);\nseen7 = 1;"),
    (9, "set(eli_seen);\nset(murphy_with);\nset(blanket_got);\nset(eli_covered);\n"
        "score = 43;"),
    (10, "set(seen9);"),
    (11, "set(seen10);\nset(cop_talked);\nscore = 45;"),
    (12, 'set(seen11);\nset(cans_found);\nset(food_found);\nset(cool_warned);\n'
         'get("dog food");\nscore = 51;'),
    (13, 'set(seen12);\nset(light_on);\nset(broom_got);\nset(locker_open);\n'
         'set(drawer_open);\nset(cup_open);\nget("canned food");\nget("chocolate");\n'
         'get("spare batteries");\nget("sealed water");\nscore = 65;'),
]

DONE = "score = 65;"

ALL_FIVE = ('has("canned food") && has("dog food") && has("chocolate") && '
            'has("spare batteries") && has("sealed water")')

HINT = [
    ("!eli_seen",
     "Eli shouted for help last night and you stayed behind your door. His door stands "
     "open now. You have to go in."),
    ("!murphy_with && !knelt",
     "Murphy won't leave Eli, and to him you're a tall shape in a broken doorway. Get "
     "down to his level: kneel."),
    ("!murphy_with", "You're on one knee. Now call him, softly, by his name."),
    ("!eli_covered && room_no == 8",
     "There's nothing you can do for Eli. You could cover him, though. There's a "
     "blanket on the couch."),
    ("room_no == 9",
     "Water and food, before it's all gone. There's a market on the avenue: go right "
     "along the street."),
    ("room_no < 10",
     "Water and food, before it's all gone. Down the stairs, and right along the "
     "street: there's a market on the avenue."),
    ("room_no == 10 && !cop_talked",
     "That cop has been out here all night. Ask him what he knows."),
    ("room_no == 10",
     "The market's doors are open, one way or another. Go in. And keep away from the "
     "two men and their cart."),
    ("!cans_found",
     "To your eyes the shelves are bare. Murphy has a better nose than you have eyes: "
     "ask him to search."),
    ('!light_on && !has("canned food")',
     "The cans are too far under the fallen shelf for an arm. A shop like this has a "
     "broom somewhere: try the STAFF ONLY door. It's dark in there, and you packed a "
     "flashlight."),
    ("!light_on", "The staff room is pitch dark. You packed a flashlight: use it."),
    ('!broom_got && !has("canned food")',
     "A broom stands in the corner of the staff room. That handle is longer than your "
     "arm."),
    ('!has("canned food")',
     "Lie down at the low end of the fallen shelf and sweep the cans out with the "
     "broom."),
    ("!food_found",
     "Murphy keeps looking at the pet shelf. Ask him to search again."),
    ('!has("dog food")',
     "Murphy found a bag of dog food behind the bottom board of the pet shelf. Take it."),
    ('!has("chocolate")',
     "One of the lockers in the staff room was never shut properly. Open it."),
    ('!has("spare batteries")',
     "The counter in the staff room has drawers. Open one."),
    ('!has("sealed water")',
     "Look in the cupboard under the staff room's counter."),
]
HINT_LAST = ("That's everything worth carrying. The door marked DOCK, at the back of the "
             "staff room.")


def blk(code, ind="    "):
    return "".join(ind + l + "\n" for l in code.strip("\n").split("\n"))


def near(cond, far, body, ind="    "):
    """body when Mitchell stands where cond says, else the 'walk over' text."""
    return (f"{ind}if ({cond}) {{\n" + body + f"{ind}}}\n{ind}else {{\n"
            + pr(far, ind + "  ") + f"{ind}}}\n")


def first_in(flag):
    """In init: the room's first look comes a few cycles after the picture."""
    return f"  if (!{flag}) {{\n    cut_step = 90;\n    wait_timer = 5;\n  }}\n"


def first_do(flag, texts, extra=""):
    return ("if (cut_step == 90 && wait_timer == 0) {\n" + f"  set({flag});\n"
            + prs(texts, "  ") + extra + "  cut_step = 0;\n}\n")


SNIFF = [["murphy", "search"], ["talk", "murphy", "search"], ["follow", "murphy"],
         ["murphy", "sniff"], ["talk", "murphy", "sniff"], ["murphy", "search", "food"],
         ["talk", "murphy", "search", "food"], ["talk", "murphy", "search", "rol"],
         ["murphy", "search", "rol"], ["talk", "murphy", "sniff", "rol"],
         ["search", "murphy"], ["use", "murphy"], ["talk", "murphy", "food"],
         ["murphy", "food"], ["talk", "murphy", "get", "food"], ["murphy", "get", "food"]]

EAT_BAD = [["drink", "milk"], ["eat", "meat"], ["eat", "milk"], ["drink", "meat"],
           ["eat", "cooler"], ["drink", "cooler"], ["eat", "food", "cooler"],
           ["use", "milk"], ["use", "meat"]]

GLOBAL = (
    reply([["eat", "chocolate"], ["open", "chocolate"], ["use", "chocolate"]],
          "Not yet. That's for when things get worse. They will.",
          pre='has("chocolate") && ')
    + reply([["eat", "cans"], ["open", "cans"], ["use", "cans"], ["eat", "can"],
             ["open", "can"]],
            "No can opener. One problem at a time; you have a queue of them.",
            pre='has("canned food") && ')
    + reply([["give", "murphy", "food"], ["give", "food", "murphy"], ["food", "murphy"],
             ["give", "kibble"], ["open", "murphy", "food"], ["use", "murphy", "food"],
             ["give", "murphy", "food", "murphy"], ["eat", "murphy", "food"]],
            "You shake a handful into your palm. Murphy eats it politely, then checks the "
            "palm for more.",
            pre='has("dog food") && ')
    + reply([["drink", "sealed"], ["drink", "sealed", "water"], ["open", "sealed"],
             ["open", "sealed", "water"], ["open", "sealed", "bottle"],
             ["drink", "sealed", "bottle"]],
            "Not while the other bottle lasts. Sealed stays sealed.",
            pre='has("sealed water") && ')
    + reply([["use", "batteries"], ["put", "batteries", "rol"], ["open", "batteries"],
             ["use", "batteries", "rol"]],
            "The ones you have still work. These stay in their plastic until they're "
            "needed.",
            pre='has("spare batteries") && ')
    + reply(SNIFF, "Murphy sniffs the air, sneezes, and looks at you. Nothing here for a "
                   "nose.", pre="murphy_with && ")
)


def common():
    """Replies that work in the chapter's street rooms."""
    r = reply([["look", "sky"], ["look", "smoke"], ["look", "city"]],
              "Smoke stands over the city in three, four places. No sirens any more. "
              "Yesterday that would have been good news.")
    return r


# ------------------------------------------------------------ 7: the gallery
def logic7():
    import ch1
    a1, a2 = ch1.DOOR_3A
    b1, b2 = ch1.DOOR_3B
    fl = ch1.FL7
    sx, sy = ch1.SMOKE7
    setup = (enter(7, (26,)) + obj("smoke", 26, 1, sx, sy, pri=4, cycle=True, speed=7)
             + ego_in({8: (b1 + 2, fl + 4), 9: (136, fl + 10)}, (a1 + 2, fl + 4)))
    init = """  if (!card_seen) {
""" + blk(picture(107), "  ") + """    status.line.off();
    prevent.input();
    program.control();
    clear.lines(22, 24, 0);
    show.pic();
    cut_step = 100;
    wait_timer = 60;
  }
  else {
""" + blk(setup, "  ") + """    if (seen7 == 0) {
      cut_step = 90;
      wait_timer = 5;
    }
  }
"""
    cycle = """if (cut_step == 100 && !new_room && have.key()) {
  wait_timer = 0;
}
if (cut_step == 100 && wait_timer == 0) {
  set(card_seen);
""" + setup + """  cut_step = 90;
  wait_timer = 6;
}
if (cut_step == 90 && wait_timer == 0) {
  seen7 = 1;
""" + pr("First light. You pull your own door shut behind you, quietly, as if "
         "somebody were asleep.", "  ") \
        + pr("The gallery is empty. Next door, 3B stands open: the door hangs from one "
             "hinge and the frame is split at the lock.", "  ") + f"""  cut_step = 0;
}}
if (tx > {b1 - 4} && tx < {b2 - 8} && ty < {fl + 2} && cut_step == 0) {{
  new.room(8);
}}
if (tx > {a1 - 6} && tx < {a2 - 6} && ty < {fl + 2} && cut_step == 0) {{
  ty = {fl + 5};
  reposition.to.v(ego, tx, ty);
  ego_dir = stopped;
""" + pr("Your own door. Behind it: half a fried egg and a tap that has stopped "
         "trying. Nothing to go back for.", "  ") + """}
if (tx > 142 && cut_step == 0) {
  if (murphy_with) {
    new.room(9);
  }
  else {
    tx = 138;
    reposition.to.v(ego, tx, ty);
    ego_dir = stopped;
    if (eli_seen) {
""" + pr("Murphy is still in there, beside Eli. You get as far as the first step and "
         "can't.", "      ") + """    }
    else {
""" + pr("The stairs. But 3B stands open behind you, and last night is still in your "
         "ears. You can't just walk past it.", "      ") + """    }
  }
}
"""
    r = reply([["look"], ["look", "gallery"], ["look", "building"]],
              "The gallery of the third floor, in the first grey-pink light. Your own "
              "door, 3A. Eli's door, 3B, broken open. At the far end, the stairs down. "
              "Beyond the railing the city is very quiet.")
    r += reply([["look", "door"], ["look", "eli", "door"], ["look", "frame"],
                ["look", "splinters"], ["look", "lock"]],
               "3B. Somebody put a boot or a shoulder to it: the frame is torn out at "
               "the lock, pale new wood. The door hangs inwards. It's dark in there.")
    r += reply([["knock"], ["knock", "door"], ["knock", "rol"], ["use", "bell"],
                ["push", "bell"]],
               "You knock on what's left of the frame. It sounds very loud. Nobody "
               "answers.")
    r += reply([["talk", "eli"], ["shout", "eli"], ["shout"], ["eli"], ["hello"],
                ["talk", "murphy"], ["shout", "rol"]],
               "\"Eli?\" It comes out smaller than you meant. No answer. Somewhere "
               "inside, something moves, low to the floor.", pre="!murphy_with && ")
    r += reply([["look", "stairs"], ["use", "stairs"], ["go", "down"], ["down"],
                ["go", "stairs"], ["get", "stairs"],
                ["go", "down", "stairs"]],
               "The stairs are at the right-hand end of the gallery. The lift is next to "
               "them, and is now a cupboard.")
    r += reply([["kneel"], ["kneel", "down"], ["pet", "murphy"]],
               "Not out here. Whatever moved is inside 3B.", pre="!murphy_with && ")
    r += reply([["open", "door"], ["enter"], ["enter", "door"], ["enter", "rol"],
                ["go", "rol"], ["close", "door"]],
               "3B is open as far as it will ever be. Walk in, if you're going to. Your "
               "own door is shut and can stay shut.")
    r += reply([["look", "railing"], ["look", "down"], ["look", "street"]],
               "Three floors down the street is full of cars that aren't going anywhere. "
               "A few people, walking fast. Nobody looks up.")
    r += reply([["look", "window"], ["look", "kitchen"]],
               "Your kitchen window, and Eli's. Both dark. Every window you can see from "
               "here is dark.")
    r += reply([["look", "mat"], ["look", "floor"]],
               "Eli's doormat lies kicked aside, with splinters of his door frame on it.")
    r += reply([["look", "sign"], ["look", "lamp"], ["look", "bell"]],
               "A sign: STAIRS. A lamp that isn't lit. A doorbell that doesn't ring. "
               "The sign still works.")
    doc_ = ("Logic 7: the gallery (pic 7; the title card, pic 107, once: cut 100). o1 "
            "smoke over the city. 3B's door zone -> 8; 3A's door: a line; tx > 142 "
            "(the stairs) -> 9 once murphy_with.")
    return room(CH, 7, doc_, "#define smoke o1\n", init, cycle, r + common(),
                hint=(HINT, HINT_LAST))


# --------------------------------------------------------- 8: apartment 3B
def logic8():
    import ch1
    d1, d2 = ch1.DOOR8
    fl = ch1.FL8
    gx, gy = ch1.DOG_AT
    bx, by = ch1.BLANKET_AT
    cx, cy = ch1.COVER_AT
    ex, ey = ch1.ELI_AT
    c1, c2 = ch1.COUCH
    kx, ky = ch1.KNEEL_AT
    l1, l2 = ch1.LEASH
    init = enter(8, (20, 22, 72, 74)) + f"""  animate.obj(dog);
  set.view(dog, 20);
  set.loop(dog, 0);
  fix.loop(dog);
  ignore.objs(dog);
  ignore.blocks(dog);
  position(dog, {gx}, {gy});
  stop.cycling(dog);
  if (!murphy_with) {{
    draw(dog);
  }}
  animate.obj(blanket);
  set.view(blanket, 22);
  ignore.objs(blanket);
  ignore.blocks(blanket);
  ignore.horizon(blanket);
  if (eli_covered) {{
    set.loop(blanket, 1);
    set.priority(blanket, {12});
    position(blanket, {cx}, {cy});
    draw(blanket);
  }}
  else {{
    set.loop(blanket, 0);
    set.priority(blanket, 9);
    position(blanket, {bx}, {by});
    if (!blanket_got) {{
      draw(blanket);
    }}
  }}
  stop.cycling(blanket);
  reset(knelt);
  call_n = 0;
  v70 = 0;
""" + ego_in({}, (d1 + 1, fl + 5)) + first_in("eli_seen")

    def stand(ind="  "):
        return (f"{ind}ego_view_no = 1;\n{ind}set.view.v(ego, ego_view_no);\n"
                f"{ind}release.loop(ego);\n{ind}set.loop(ego, 0);\n"
                f"{ind}reset(knelt);\n")
    cycle = first_do("eli_seen", [
        "Eli's living room. Somebody has been through it: a chair on its side, a drawer "
        "emptied on the floor.",
        "Eli lies on the rug, on his side, as if he had sat down and then lain down. He "
        "is dead. You knew it on the gallery, really.",
        "Pressed against his shoulder sits Murphy. He looks at you. He doesn't move."]) \
        + f"""if (knelt && ego_dir != stopped && cut_step == 0) {{
{stand()}}}
if (tx > {d1 - 12} && tx < {d2 - 4} && ty < {fl + 2} && cut_step == 0) {{
  temp = 0;
  if (murphy_with && !eli_covered && !look_back) {{
    temp = 1;
  }}
  if (temp == 1) {{
    set(look_back);
    ty = {fl + 5};
    reposition.to.v(ego, tx, ty);
    ego_dir = stopped;
""" + pr("In the doorway Murphy stops and looks back at Eli, lying on his rug in the "
         "morning light. You stop too.", "    ") + f"""  }}
  else {{
    new.room(7);
  }}
}}
// ---- kneeling: Mitchell walks to his spot first
if (cut_step == 10) {{
  v70++;
  if (isset(move_done) || v70 > 90) {{
    stop.motion(ego);
    v71 = {kx};
    v72 = {ky};
    reposition.to.v(ego, v71, v72);
    ego_view_no = 72;
    set.view.v(ego, ego_view_no);
    set.loop(ego, 0);
    fix.loop(ego);
    set.cel(ego, 0);
    stop.cycling(ego);
    set.loop(dog, 1);
    set(knelt);
    {P("kneel", 3)}
    wait_timer = 5;
    cut_step = 11;
  }}
}}
if (cut_step == 11 && wait_timer == 0) {{
""" + pr("You go down on one knee, a few steps from them, and keep your hands where he "
         "can see them.", "  ") \
        + pr("Murphy watches you. He stays where he is.", "  ") + """  start.motion(ego);
  player.control();
  ego_dir = stopped;
  cut_step = 0;
}
// ---- Murphy comes
if (cut_step == 20 && wait_timer == 0) {
""" + pr("\"Murphy. Hey. It's me. From next door.\"", "  ") + """  set.loop(dog, 0);
  wait_timer = 22;
  cut_step = 21;
}
if (cut_step == 21 && wait_timer == 0) {
""" + pr("He looks at Eli. He waits, for something that isn't going to happen.", "  ") \
        + """  set.loop(dog, 1);
  wait_timer = 16;
  cut_step = 22;
}
if (cut_step == 22 && wait_timer == 0) {
  set.view(dog, 74);
  release.loop(dog);
  set.loop(dog, 1);
  anim_speed = 3;
  step.time(dog, anim_speed);
  start.cycling(dog);
  reset(move_done);
  get.posn(ego, tx, ty);
  v71 = tx;
  v71 += 18;
  v72 = ty;
  move.obj.v(dog, v71, v72, 1, move_done);
  v70 = 0;
  cut_step = 23;
}
if (cut_step == 23) {
  v70++;
  if (isset(move_done) || v70 > 120) {
    stop.cycling(dog);
    set.cel(ego, 1);
    wait_timer = 8;
    cut_step = 24;
  }
}
if (cut_step == 24 && wait_timer == 0) {
""" + pr("Then he gets up, slowly, crosses the rug, and pushes his head under your "
         "hand.", "  ") + stand() + """  wait_timer = 12;
  cut_step = 25;
}
if (cut_step == 25 && wait_timer == 0) {
""" + pr("You look at Eli one more time.", "  ") \
        + pr("\"Come on, buddy. I guess it's just you and me now.\"", "  ") + f"""  set(murphy_with);
  {P("murphy", 5)}
  get.posn(dog, v71, v72);
  erase(dog);
  position.v(murphy, v71, v72);
  set.view(murphy, 74);
  reset(murphy_hidden);
  draw(murphy);
  stop.cycling(murphy);
  set(murphy_done);
  reset(follow_off);
  player.control();
  accept.input();
  cut_step = 0;
}}
// ---- the blanket over Eli
if (cut_step == 30 && wait_timer == 0) {{
  if (murphy_with) {{
""" + pr("You spread the blanket over Eli and fold it back at the shoulder, the way you "
         "would for someone asleep. Murphy watches until it's done.", "    ") + """  }
  else {
""" + pr("You spread the blanket over Eli and fold it back at the shoulder, the way you "
         "would for someone asleep. Murphy lets you. He lies down against it.",
         "    ") + """  }
  cut_step = 0;
}
"""
    kneel = f"""    if (murphy_with) {{
""" + pr("No need. He's with you now.", "      ") + """    }
    else {
      if (knelt) {
""" + pr("You're down already. Now call him.", "        ") + f"""      }}
      else {{
        program.control();
        reset(move_done);
        v70 = 0;
        move.obj(ego, {kx}, {ky}, 1, move_done);
        cut_step = 10;
      }}
    }}
"""
    r = said_if([["kneel"], ["kneel", "down"], ["kneel", "rol"], ["sit"], ["sit", "down"],
                 ["sit", "floor"], ["get", "down"], ["down"], ["go", "down"],
                 ["sit", "rol"]], kneel)
    call = """    if (knelt) {
      prevent.input();
      program.control();
      set(follow_off);
      set.loop(dog, 1);
      wait_timer = 14;
      cut_step = 20;
    }
    else {
      call_n++;
      if (call_n == 1) {
""" + pr("\"Murphy?\" His ears turn. He stays pressed against Eli. You're standing "
         "over him, tall, in a broken doorway.", "        ") + """      }
      else {
""" + pr("He won't come to somebody who stands over him. Get down to his level.",
         "        ") + "      }\n    }\n"
    r += said_if([["talk", "murphy"], ["murphy"], ["say", "murphy"], ["say", "name"],
                  ["whistle"], ["follow", "murphy"], ["talk", "murphy", "rol"],
                  ["shout", "murphy"], ["murphy", "follow"], ["say", "murphy", "rol"],
                  ["talk", "name"], ["murphy", "rol"], ["follow"], ["talk"]], call,
                 pre="!murphy_with && ")
    r += said_if([["pet", "murphy"], ["get", "murphy"], ["hug", "murphy"],
                  ["carry", "murphy"], ["join", "murphy"], ["pull", "murphy"],
                  ["give", "rol"], ["feed", "murphy"]],
                 """    if (knelt) {
""" + pr("You hold out your hand, palm down, and leave it there. He looks at it. He's "
         "waiting to hear his name.", "      ") + """    }
    else {
""" + pr("You take a step. Murphy flattens himself against Eli and shows a little of "
         "his teeth. Not like this.", "      ") + "    }\n", pre="!murphy_with && ")
    r += reply([["look", "murphy"]],
               "Murphy: small, wire-haired, black and tan, a red bandana Eli tied on "
               "him. Six years of sniffing your shoes on the gallery. He sits against "
               "Eli's shoulder and he isn't leaving.", pre="!murphy_with && ")
    r += said_if([["stand"], ["stand", "rol"]],
                 """    if (knelt) {
""" + stand("      ") + pr("You get up.", "      ") + """    }
    else {
""" + pr("You're standing.", "      ") + "    }\n")
    r += said_if([["get", "blanket"], ["get", "blanket", "couch"], ["get", "cover"]],
                 """    if (blanket_got) {
      if (eli_covered) {
""" + pr("It stays where it is.", "        ") + """      }
      else {
""" + pr("You have it over your arm.", "        ") + """      }
    }
    else {
""" + near(f"tx > {c1 - 32} && tx < {c2 + 6} && ty < {fl + 26}",
           "The blanket lies folded on the arm of the couch. Go over to it.",
           f"""        set(blanket_got);
        erase(blanket);
        {P("blanket", 1)}
""" + pr("You take the blanket from the couch. Blue checks, worn soft. It smells of "
         "dog and of pipe tobacco.", "        "), "      ") + "    }\n")
    cover = """    if (eli_covered) {
""" + pr("He is covered.", "      ") + """    }
    else {
      if (!blanket_got) {
""" + pr("With what? Your jacket won't do. There's a blanket on the couch.",
         "        ") + """      }
      else {
""" + near(f"tx > {ex - 30} && tx < {ex + 34} && ty > {ey - 22}",
           "Go to him first.",
           f"""          set(eli_covered);
          {P("cover", 4)}
          set.loop(blanket, 1);
          set.priority(blanket, 12);
          position(blanket, {cx}, {cy});
          draw(blanket);
          stop.cycling(blanket);
          wait_timer = 4;
          cut_step = 30;
""", "        ") + "      }\n    }\n"
    r += said_if([["cover", "eli"], ["cover", "eli", "blanket"], ["put", "blanket", "eli"],
                  ["use", "blanket"], ["use", "blanket", "eli"], ["put", "blanket"],
                  ["give", "blanket", "eli"], ["cover"], ["drop", "blanket"],
                  ["put", "blanket", "rol"], ["cover", "rol"], ["bury", "eli"],
                  ["bury"], ["drop", "blanket", "rol"]], cover)
    r += reply([["look", "eli"], ["look", "floor"]],
               "Eli. Seventy-something, a cardigan, his slippers still on. He lies on "
               "his side on the rug and there is nothing to be done for him. Six years "
               "of good mornings on the gallery.", pre="!eli_covered && ")
    r += reply([["look", "eli"], ["look", "floor"]],
               "Eli, under his blue checked blanket. Only the shape of him now.",
               pre="eli_covered && ")
    r += reply([["talk", "eli"], ["talk", "eli", "rol"], ["sorry"], ["sorry", "rol"],
                ["say", "sorry"], ["say", "sorry", "rol"], ["goodbye"], ["goodbye", "rol"],
                ["say", "goodbye"], ["say", "goodbye", "rol"], ["wake", "eli"]],
               "\"I heard you, Eli. I'm sorry. I should have opened my door.\" The room "
               "doesn't answer. Murphy's ears move at the name.")
    r += reply([["search", "eli"], ["get", "eli"], ["search", "eli", "rol"],
                ["join", "eli"], ["carry", "eli"], ["push", "eli"], ["pull", "eli"]],
               "No. Whoever did this already went through his pockets. You won't.")
    r += said_if([["look"], ["look", "room"], ["look", "apartment"]],
                 pr("Eli's living room, the mirror image of yours and twice as tidy, "
                    "until last night. A couch, a bookcase, a photograph on the wall. A "
                    "chair on its side, a drawer on the floor. The rug, and Eli.")
                 + """    if (!murphy_with) {
""" + pr("And Murphy, against Eli's shoulder.", "      ") + "    }\n")
    r += said_if([["look", "blanket"], ["look", "couch"]],
                 """    if (blanket_got) {
""" + pr("Eli's couch, with a dent at one end where Eli sat and a smaller dent where "
         "Murphy did.", "      ") + """    }
    else {
""" + pr("Eli's couch. A blanket lies folded on its arm: blue checks, covered in short "
         "black and tan hairs.", "      ") + "    }\n")
    r += said_if([["get", "leash"], ["use", "leash"], ["put", "leash", "rol"],
                  ["put", "leash"], ["get", "leash", "rol"]],
                 """    if (murphy_with) {
""" + pr("You take the leash down. Murphy looks at it, then at you. You hang it back. "
         "He isn't going anywhere you aren't.", "      ") + """    }
    else {
""" + pr("Not like that. He isn't a thing to be fetched.", "      ") + "    }\n")
    r += looks({
        "leash|hook|coat": "Coat hooks by the door: Eli's grey raincoat, and Murphy's "
                           "leash, red, with a worn loop for the hand.",
        "photo|frame|mill|wheel":
            "A framed photograph: a water wheel on an old mill, among trees. Somewhere "
            "green and a long way from here. It hangs perfectly straight.",
        "window|curtain": "The curtains are drawn. Between them, the gallery and the "
                          "first light.",
        "door": "The front door, hanging in. The frame gave before the lock did. You "
                "heard it give, last night, through your wall.",
        "bookcase|book": "Eli's books. The top shelves are as he left them. The lower "
                         "ones were swept out by somebody looking for something better "
                         "than books.",
        "chair": "A kitchen chair, on its side.",
        "drawer|paper": "A drawer pulled out and tipped over: papers, a spectacle case, "
                        "a few coins nobody bothered with.",
        "rug": "A blue rug with a pale border. Murphy's rug as much as Eli's, by the "
               "look of the corner.",
        "lamp|wall|light": "The ceiling lamp is dead. The wallpaper is older than you "
                           "are.",
        "bandana": "Red, faded, tied by somebody with patient fingers.",
    })
    r += reply([["bury", "rol"], ["close", "eyes"], ["close", "eli", "eyes"]],
               "You stand a moment with your head down. You don't know the words. You "
               "stand there anyway.")
    r += reply([["close", "door"]], "It won't close again. Not this door.")
    r += reply([["leave"], ["exit"], ["go", "back"], ["go", "door"], ["open", "door"],
                ["go", "rol"]],
               "The way out is the door you came in by, in the back wall. Walk up to it.",
               pre="")
    r += reply([["look", "pulse"], ["search", "pulse"]],
               "You don't need to. He's been gone for hours.")
    r += reply([["get", "photo"]], "It stays on Eli's wall. It's his.")
    r += reply([["search", "drawer"], ["search", "room"], ["search"], ["search", "apartment"],
                ["look", "papers"]],
               "Whoever was here last night has been through it all. What's left was Eli's, "
               "and it can stay Eli's.")
    r += reply([["look", "books"]],
               "Westerns, gardening, a road atlas with soft corners.")
    r += reply([["look", "kitchen"]],
               "His kitchen is cleared out, cupboards open. Somebody was hungry.")
    doc_ = ("Logic 8: apartment 3B (pic 8). o1 Murphy beside Eli (view 20), o2 the "
            "blanket (view 22: folded on the couch, or over Eli). kneel: Mitchell walks "
            "to KNEEL_AT (cut 10/11, view 21) +3; call murphy while knelt: cut 20-25, "
            "he comes, murphy_with +5 (o1 becomes o12). get blanket +1, cover eli +4 "
            "(cut 30). The door zone -> 7 (Murphy looks back once if Eli lies "
            "uncovered).")
    return room(CH, 8, doc_, "#define dog o1\n#define blanket o2\n", init, cycle, r,
                solids=[("!murphy_with", gx, 14, gy)], hint=(HINT, HINT_LAST))


# ------------------------------------------------------------ 9: the street
def logic9():
    import ch1
    d1, d2 = ch1.DOOR9
    fl = ch1.FL9
    cx, cy = ch1.CALLER_AT
    sx, sy = ch1.SMOKE9
    init = enter(9, (23, 26)) \
        + obj("woman", 23, 0, 118, ch1.CART_Y, cycle=True, speed=3) \
        + obj("caller", 23, 1, cx, cy, cycle=True, speed=9) \
        + obj("smoke", 26, 1, sx, sy, pri=4, cycle=True, speed=7) + """  anim_speed = 2;
  step.time(woman, anim_speed);
  reset(move2_done);
  move.obj(woman, 0, """ + str(ch1.CART_Y) + """, 1, move2_done);
  v70 = 0;
""" + ego_in({10: (138, 132)}, (d1 + 3, fl + 4)) + first_in("seen9")
    cycle = first_do("seen9", [
        "The street. You've lived here six years and you need a moment to recognise it.",
        "Two cars have met on the crossing and been left there. A woman hauls a loaded "
        "shopping cart along the gutter. On the corner a man is calling a name, over "
        "and over."]) + f"""if (isset(move2_done) && v70 == 0) {{
  v70 = 1;
  erase(woman);
}}
if (tx > {d1 - 4} && tx < {d2 - 6} && ty < {fl + 1} && cut_step == 0) {{
  new.room(7);
}}
if (ego_edge_code == right_edge && cut_step == 0) {{
  new.room(10);
}}
if (ego_edge_code == left_edge && cut_step == 0) {{
  tx = 4;
  reposition.to.v(ego, tx, ty);
  ego_dir = stopped;
""" + pr("That way is the old print shop, or what the fire left of it. The smoke comes "
         "down the street like weather. Not that way.", "  ") + "}\n"
    r = reply([["look"], ["look", "street"]],
              "Your street. Your building behind you, a shuttered laundry next door. A "
              "car left at the kerb, two more crashed on the crossing. A man on the "
              "corner, calling. The avenue and its shops are to the right.")
    r += reply([["look", "crash"], ["look", "car"], ["look", "wreck"],
                ["look", "glass"]],
               "One car has gone into the side of another, at the speed of somebody who "
               "believed the lights would come back on. Both doors stand open. Nobody "
               "stayed to exchange details.")
    r += reply([["search", "car"], ["open", "car"], ["enter", "car"], ["drive", "car"],
                ["drive"], ["get", "car"], ["use", "car"], ["start", "car"],
                ["drive", "rol"]],
               "No keys, the fuel cap hangs open, and every crossing in the city looks "
               "like this one. Somebody has siphoned the tank already. People are a day "
               "ahead of you.")
    r += said_if([["look", "woman"], ["look", "cart"]],
                 """    if (v70 == 0) {
""" + pr("A woman in a long coat, hauling a cart piled with boxes and bottles. She "
         "watches everybody's hands.", "      ") + """    }
    else {
""" + pr("She has gone round the corner, cart and all.", "      ") + "    }\n")
    r += said_if([["talk", "woman"], ["talk", "woman", "rol"], ["get", "cart"],
                  ["help", "woman"], ["search", "cart"]],
                 """    if (v70 == 0) {
""" + pr("\"Don't,\" she says, before you have said anything, and pulls the cart closer. "
         "Fair enough.", "      ") + """    }
    else {
""" + pr("She's gone.", "      ") + "    }\n")
    r += reply([["look", "man"], ["look", "caller"]],
               "A man in a green sweater, his hands cupped at his mouth. \"RUTH!\" He "
               "listens. \"RUTH!\" He has been at it since before you came down, by "
               "the sound of his voice.")
    r += reply([["talk", "man"], ["talk", "man", "rol"], ["talk", "caller"],
                ["help", "man"], ["talk", "caller", "rol"], ["search", "ruth"],
                ["look", "ruth"]],
               ["\"Have you seen my wife? Ruth. Grey coat. She went for water "
                "yesterday.\" You haven't. You say you'll look.",
                "He nods, and he is already calling again before you've turned away."])
    r += reply([["look", "building"], ["look", "door"], ["look", "apartment"],
                ["look", "window"], ["look", "intercom"]],
               "Your building. Forty apartments, forty dark windows. The intercom is "
               "dead and the front door has been wedged open with a phone book.")
    r += reply([["look", "tree"], ["climb", "tree"]],
               "The street tree. Its first leaves are turning. It, at least, is on "
               "schedule.")
    r += reply([["look", "hydrant"], ["open", "hydrant"], ["use", "hydrant"],
                ["turn", "hydrant"]],
               "A fire hydrant. It takes a wrench you don't own. Somebody will think of "
               "it soon, and then it'll be a fight.")
    r += reply([["look", "lights"], ["look", "traffic"], ["look", "signal"],
                ["look", "crossing"]],
               "The traffic light hangs dead over the crossing. Three black circles. "
               "The crash underneath it is the rest of that story.")
    r += reply([["look", "laundry"], ["look", "shutter"], ["open", "shutter"]],
               "The laundry's shutter is down and padlocked. Nobody has bothered it. "
               "Nobody is that worried about shirts.")
    r += reply([["shout"], ["shout", "rol"], ["shout", "ruth"]],
               "You'd only be one more voice. There are enough of those.")
    r += reply([["go", "supermarket"], ["go", "market"], ["go", "store"],
                ["look", "supermarket"]],
               "The market is on the avenue: walk off to the right.")
    r += reply([["look", "store"], ["look", "shop"], ["look", "fire"]],
               "Your street's shops are shuttered. The old print shop, off to the left, "
               "is still smoking.")
    doc_ = ("Logic 9: the street (pic 9). o1 the woman with her cart (walks off once), "
            "o2 the man who calls, o3 smoke. The door zone -> 7, right edge -> 10, left "
            "edge: a line.")
    return room(CH, 9, doc_, "#define woman o1\n#define caller o2\n#define smoke o3\n",
                init, cycle, r + common(), solids=[(None, cx, 11, cy)],
                hint=(HINT, HINT_LAST))


# ----------------------------------------------------------- 10: the avenue
def logic10():
    import ch1
    m1, m2 = ch1.MARKET
    mid = (m1 + m2) // 2
    fl = ch1.FL10
    cx, cy = ch1.COP_AT
    fx, fy = ch1.FIGHT_AT
    init = enter(10, (24,)) \
        + obj("cop", 24, 0, cx, cy, cycle=True, speed=8) \
        + obj("fight", 24, 2, fx, fy, cycle=True, speed=5) \
        + ego_in({11: (mid + 3, fl + 4)}, (4, 132)) + first_in("seen10")
    cycle = first_do("seen10", [
        "The avenue. Every shop front has been opened the hard way. A patrol car "
        "stands dead in the road, with a cop leaning on it who looks as if he's been "
        "awake since yesterday.",
        "Further along, two men are fighting over one shopping cart. The market's "
        "doors stand open in between."]) + f"""if (ego_edge_code == left_edge && cut_step == 0) {{
  new.room(9);
}}
if (tx > {m1 - 4} && tx < {m2 - 6} && ty < {fl + 1} && cut_step == 0) {{
  new.room(11);
}}
if (tx > {ch1.WARN_X} && cut_step == 0) {{
  temp = 0;
  if (tour_on) {{
    temp = 1;
  }}
  if (!fight_warned) {{
    temp = 1;
  }}
  if (temp == 1) {{
    set(fight_warned);
    tx = {ch1.WARN_X - 6};
    reposition.to.v(ego, tx, ty);
    ego_dir = stopped;
""" + pr("You stop. Two men, one cart, and neither will let go. The one in red has a "
         "kitchen knife in his other hand. They haven't noticed you. Keep it that "
         "way.", "    ") + f"""  }}
  else {{
    if (tx > {ch1.DEAD_X}) {{
      stop.motion(ego);
{die("death_knife", "      ")}    }}
  }}
}}
if (cut_step == 10 && wait_timer == 0) {{
  set.loop(cop, 0);
  cop_n++;
  if (cop_n == 1) {{
    {P("cop", 2)}
""" + pr("\"Officer, my neighbour...\" He is nodding before you finish. \"Shot, "
         "stabbed or robbed?\" He writes nothing down. \"Radio's dead. Phones are "
         "dead. I'm what's left of the precinct on this block.\"", "    ") \
        + pr("\"If it's food you want, the market's been open since last night. Not the "
             "way the owner meant.\" He looks at the two men with the cart. \"And stay "
             "clear of that. I have six rounds, and I'm keeping them.\"", "    ") + """    set(cop_talked);
  }
  else {
""" + pr("\"Go home,\" he says. Then, after a while: \"No. Don't. Get what you can "
         "carry, and get out of the city.\"", "    ") + """  }
  cut_step = 0;
}
"""
    r = reply([["look"], ["look", "street"], ["look", "store"]],
              "The avenue: a TV and radio shop with its window in, the FOOD MARKET with "
              "its doors forced, a pharmacy with the shutter torn up. A dead patrol car "
              "and its cop. Two men and a cart, further along. Your street is back to "
              "the left.")
    r += said_if([["talk", "cop"], ["talk", "cop", "rol"], ["talk", "officer"],
                  ["talk", "officer", "rol"], ["help", "cop"], ["talk", "man"],
                  ["give", "anyword", "cop"], ["talk", "eli", "cop"], ["talk", "cop", "eli"],
                  ["talk", "gun"], ["talk", "help"], ["talk", "cop", "gun"]],
                 near(f"tx < {cx + 40} && ty > {cy - 24}",
                      "He's over by the patrol car. Go a little closer.",
                      """      set.loop(cop, 1);
      wait_timer = 6;
      cut_step = 10;
"""))
    r += reply([["get", "gun"], ["get", "cop", "gun"]],
               "He has six rounds and a very clear idea of who gets them. No.")
    r += reply([["look", "cop", "car"], ["look", "tv", "store"], ["look", "store", "tv"]],
               "A dead patrol car, and behind it what's left of the TV and radio shop.")
    r += reply([["look", "fight"], ["look", "man"], ["look", "knife"], ["look", "cart"]],
               "Two men, one cart piled with tins and toilet paper, and a kitchen knife "
               "in the hand of the one in red. Stay well clear.",
               pre="fight_warned && ")
    r += reply([["go", "market"], ["go", "supermarket"], ["go", "store"]],
               "Walk in through the open half of the doors.")
    r += reply([["look", "cop"], ["look", "officer"]],
               "A city cop, forty-odd, his cap pushed back. He leans on his dead car "
               "and watches the avenue the way you'd watch weather: closely, and with "
               "no plans to stop it.")
    r += reply([["look", "car"], ["search", "car"], ["open", "car"], ["drive", "car"],
                ["enter", "car"], ["use", "radio"], ["drive", "rol"]],
               "A patrol car, out of fuel in the middle of the road, the light bar "
               "dark. The radio in it hisses to itself.")
    fight = """    if (fight_warned) {
""" + pr("The cop with the gun is staying out of it. Take the hint.", "      ") + """    }
    else {
      set(fight_warned);
""" + pr("Two men and one loaded cart. The one in red has a kitchen knife in his other "
         "hand. Nothing you could say would sound like anything but a third claim on "
         "the cart. Stay well away from them.", "      ") + "    }\n"
    r += said_if([["look", "fight"], ["look", "cart"], ["talk", "fight"],
                  ["talk", "fight", "rol"], ["stop", "fight"], ["help", "fight"],
                  ["get", "cart"], ["join", "fight"], ["attack", "fight"],
                  ["get", "knife"], ["look", "man"], ["stop", "rol"],
                  ["attack", "rol"], ["push", "man"], ["push", "fight"], ["push", "rol"]], fight)
    r += reply([["look", "supermarket"], ["look", "market"], ["look", "door"],
                ["enter", "market"], ["enter", "supermarket"], ["enter", "store"],
                ["enter"], ["open", "door"]],
               "FOOD MARKET. One sliding door is cracked from top to bottom; the other "
               "is simply gone. It's dark inside. Walk in through the open half.")
    r += reply([["look", "tv"], ["look", "window"], ["look", "glass"],
                ["enter", "tv"], ["get", "tv"], ["look", "radio"]],
               "TV + RADIO. The window is in, the stands are bare. One television is "
               "left. Even looters work out, in the end, what's worth carrying.")
    r += reply([["look", "pharmacy"], ["look", "shutter"], ["enter", "pharmacy"],
                ["open", "shutter"], ["search", "pharmacy"]],
               "The pharmacy went first, by the look of it. The shutter is bent up like "
               "a tin lid, and the shelves behind are bare to the brackets. Somebody "
               "came with a list.")
    r += reply([["look", "trolley"], ["get", "trolley"]],
               "An empty cart by the market's door. You'd have to fill it first.")
    doc_ = ("Logic 10: the avenue (pic 10). o1 the cop (view 24 loops 0/1), o2 the two "
            "men and the cart (loop 2). talk cop +2 (cut 10). tx > WARN_X: the warning "
            "(pushed back; always while tour_on); after it tx > DEAD_X: death_knife. "
            "The market's open half -> 11, left edge -> 9.")
    return room(CH, 10, doc_, "#define cop o1\n#define fight o2\n", init, cycle,
                r + common(), solids=[(None, cx, 11, cy)], hint=(HINT, HINT_LAST))


# ------------------------------------------------------ 11: the supermarket
def logic11():
    import ch1
    s1, s2 = ch1.STAFF
    fl = ch1.FL11
    ax, ay = ch1.CANS_AT
    bx, by = ch1.FOOD_AT
    sx, sy = ch1.CANS_SNIFF
    px, py = ch1.PET_SNIFF
    f1, f2 = ch1.FALLEN
    p1, p2 = ch1.PETS
    init = enter(11, (25,)) \
        + obj("cans", 25, 0, ax, ay, pri=13, draw=False) \
        + obj("bag", 25, 1, bx, by, pri=band11(ch1.PET_BASE), draw=False) + """  if (cans_found && !has("canned food")) {
    draw(cans);
  }
  if (food_found && !has("dog food")) {
    draw(bag);
  }
  v70 = 0;
""" + ego_in({12: (s1 + 8, fl + 4)}, (78, 158)) + first_in("seen11")
    cycle = first_do("seen11", [
        "The market, by what daylight gets in through the doors. Shelf after shelf of "
        "nothing. One whole unit has been pulled over and lies propped against its "
        "neighbour.",
        "The coolers along the back wall are dark. A door beside them says STAFF ONLY. "
        "Murphy's nose is already working."]) + f"""if (ego_edge_code == bottom_edge && cut_step == 0) {{
  new.room(10);
}}
if (tx > {s1 - 9} && tx < {s2 - 4} && ty < {fl + 1} && cut_step == 0) {{
  new.room(12);
}}
// ---- Murphy finds the cans (cut 10) and the dog food (cut 20)
if (cut_step == 10 || cut_step == 20) {{
  v70++;
  if (isset(move2_done) || v70 > 80) {{
    stop.cycling(murphy);
    wait_timer = 6;
    cut_step++;
  }}
}}
if (cut_step == 11 && wait_timer == 0) {{
  set(cans_found);
  draw(cans);
  stop.cycling(cans);
  {P("sniff", 2)}
""" + pr("Murphy trots down the aisle with his nose low and stops at the fallen shelf. "
         "He pushes his nose under its edge. His tail starts going.", "  ") \
        + pr("You get down and look. Far in under the steel, where the looters' arms "
             "didn't reach: cans.", "  ") + """  reset(follow_off);
  set(murphy_done);
  player.control();
  cut_step = 0;
}
if (cut_step == 21 && wait_timer == 0) {
  set(food_found);
  draw(bag);
  stop.cycling(bag);
""" + pr("Murphy goes straight to the pet shelf, as if he'd been saving it. He "
         "scratches at the bottom board, looks round at you, and barks once.", "  ") \
        + pr("Behind the board, where it slid when the shelves were stripped: the "
             "corner of a bag.", "  ") + """  reset(follow_off);
  set(murphy_done);
  player.control();
  cut_step = 0;
}
"""
    def go(x, y, step, ind):
        return blk(f"""set(follow_off);
program.control();
stop.motion(ego);
reset(move2_done);
start.cycling(murphy);
move.obj(murphy, {x}, {y}, 1, move2_done);
v70 = 0;
cut_step = {step};""", ind)
    r = said_if(SNIFF + [["search"], ["search", "food"], ["search", "store"],
                         ["search", "shelf"], ["search", "cans"]],
                """    if (!cans_found) {
""" + go(sx, sy, 10, "      ") + """    }
    else {
      if (!food_found) {
""" + go(px, py, 20, "        ") + """      }
      else {
""" + pr("Murphy makes one more round of the aisles and comes back with dust on his "
         "nose. That was all there is.", "        ") + "      }\n    }\n")
    nearc = f"tx > {f1 - 34} && tx < {f1 + 40} && ty > {ch1.FALLEN_BASE - 20}"
    cans = """    if (has("canned food")) {
""" + pr("You have them: four cans. There are no more under there. Murphy checked.",
         "      ") + """    }
    else {
      if (!cans_found) {
""" + pr("The shelf marked CANS has been swept clean. If anything is left in this "
         "store, it's somewhere eyes don't reach.", "        ") + """      }
      else {
""" + near(nearc, "Go to the low end of the fallen shelf, where Murphy was sniffing.",
           """          if (!has("broom")) {
""" + pr("You lie down and reach in to the shoulder. Your fingertips touch a can and "
         "roll it further in. You need something longer than an arm.", "            ")
           + f"""          }}
          else {{
            get("canned food");
            drop("broom");
            erase(cans);
            {P("cans", 5)}
""" + pr("You lie flat and fish with the broom. One by one they roll out into the "
         "daylight: beans, beans, peaches, and one with no label. Four cans.",
         "            ") + pr("You lean the broom against the shelf. It has done its "
                              "bit.", "            ") + "          }\n", "        ") \
        + "      }\n    }\n"
    r += said_if([["get", "cans"], ["get", "can"], ["reach", "cans"], ["reach"],
                  ["use", "broom"], ["use", "broom", "cans"], ["use", "broom", "shelf"],
                  ["reach", "cans", "broom"], ["get", "cans", "broom"],
                  ["put", "broom", "shelf"], ["push", "cans", "broom"], ["push", "cans"],
                  ["reach", "rol"], ["use", "broom", "rol"], ["get", "cans", "rol"],
                  ["put", "broom", "rol"], ["pull", "cans"], ["pull", "cans", "rol"],
                  ["push", "cans", "rol"]], cans)
    r += reply([["lift", "shelf"], ["push", "shelf"], ["pull", "shelf"], ["go", "shelf"],
                ["lift", "rol"], ["push", "rol"], ["pull", "rol"], ["carry", "shelf"]],
               "You get a shoulder under the edge and heave. It's steel, and it has all "
               "day. Nothing moves except something in your back.")
    r += reply([["crawl"], ["crawl", "rol"], ["enter", "shelf"]],
               "The gap is a hand high at this end. You are not.")
    r += reply([["murphy", "get", "cans"], ["talk", "murphy", "get", "cans"],
                ["talk", "murphy", "get", "rol"], ["murphy", "get", "rol"],
                ["talk", "murphy", "crawl", "rol"], ["murphy", "crawl", "rol"],
                ["talk", "murphy", "crawl"], ["murphy", "crawl"]],
               "Murphy wriggles in, licks a can, and wriggles out again, pleased with "
               "himself. Finding is his department. Fetching is yours.",
               pre="cans_found && ")
    nearp = f"tx > {p2 - 28} && tx < {p2 + 14} && ty > {ch1.PET_BASE - 4}"
    food = """    if (has("dog food")) {
""" + pr("It's in your pack. Murphy knows which pocket.", "      ") + """    }
    else {
      if (!food_found) {
""" + pr("The pet shelf has been stripped to the price tags. To your eyes, anyway.",
         "        ") + """      }
      else {
""" + near(nearp, "It's at the right-hand end of the pet shelf, low down.",
           f"""          get("dog food");
          erase(bag);
          {P("dogfood", 4)}
""" + pr("You work the bottom board loose. Behind it lies a whole bag of dry dog food, "
         "unopened. Murphy sits down, very correctly.", "          "), "        ") \
        + "      }\n    }\n"
    r += said_if([["get", "murphy", "food"], ["get", "food"], ["get", "bag"],
                  ["get", "murphy", "food", "rol"], ["get", "food", "rol"],
                  ["open", "board"], ["pull", "board"], ["search", "pets"],
                  ["search", "pets", "shelf"], ["get", "bag", "rol"],
                  ["search", "pet", "shelf"]], food)
    warn = pr("Thirty hours without power. The cartons have swollen tight and the meat "
              "has turned a colour meat shouldn't. Whatever you do today: nothing from "
              "in there.", "    ")
    r += said_if([["look", "cooler"], ["look", "milk"], ["look", "meat"],
                  ["search", "cooler"], ["look", "fridge"]],
                 "    set(cool_warned);\n" + warn)
    r += said_if([["open", "cooler"], ["open", "fridge"], ["open", "door"]],
                 "    set(cool_warned);\n"
                 + pr("You open one glass door an inch. The smell comes out to meet you. "
                      "You shut it again.", "    "))
    r += said_if(EAT_BAD + [["drink"], ["eat"]],
                 """    temp = 0;
    if (tour_on) {
      temp = 1;
    }
    if (!cool_warned) {
      temp = 1;
    }
    if (temp == 1) {
      set(cool_warned);
""" + pr("You have something from the cooler in your hand before you've thought. It is "
         "swollen and as warm as a hand: thirty hours without power. You put it back, "
         "carefully, like something that might go off. It has.", "      ") + """    }
    else {
""" + die("death_poison", "      ") + "    }\n")
    r += reply([["eat", "food"]],
               "There's nothing on these shelves to eat. The coolers have food in them, "
               "which isn't the same thing.", pre='!has("canned food") && ')
    r += reply([["go", "staff"], ["go", "staff", "room"], ["enter", "staff", "room"],
                ["enter", "staff"], ["open", "staff"], ["open", "staff", "door"]],
               "The STAFF ONLY door stands open, at the back on the right. Walk up to it.")
    r += reply([["get", "milk"], ["get", "meat"], ["get", "milk", "rol"],
                ["get", "meat", "rol"], ["get", "food", "cooler"]],
               "Carry that around in your pack, with the crackers? No.")
    r += reply([["look"], ["look", "store"], ["look", "supermarket"], ["look", "market"]],
               "The market. A shelf marked PETS, still standing; a shelf marked CANS, "
               "swept bare, with its neighbour toppled against it. Dark coolers along "
               "the back, a STAFF ONLY door, a checkout by the entrance. The avenue is "
               "behind you.")
    r += said_if([["look", "shelf"], ["look", "cans"], ["look", "gap"]],
                 """    if (cans_found && !has("canned food")) {
""" + pr("Under the fallen shelf, far in at the low end, a few cans lie where they "
         "rolled when it went over. An arm's length and a half away.", "      ") + """    }
    else {
""" + pr("Steel shelves, four boards high, bare. One unit was pulled over in the rush "
         "and lies against the next, with a dark gap under it.", "      ") + "    }\n")
    r += said_if([["look", "pets"], ["look", "pets", "shelf"], ["look", "board"],
                  ["look", "bag"], ["look", "pet", "shelf"], ["look", "murphy", "food"]],
                 """    if (food_found && !has("dog food")) {
""" + pr("Behind the bottom board at the right-hand end, the corner of a bag shows: "
         "yellow, with a dog on it.", "      ") + """    }
    else {
""" + pr("PETS. A chewed rubber bone, one cat collar, a few tins of fish food. People "
         "took the pet food early. People aren't stupid.", "      ") + "    }\n")
    r += looks({
        "checkout|register": "The checkout. The cash drawer stands open and empty. The "
                             "one thing in here nobody will need again, and it went "
                             "first.",
        "sign": "DAIRY, MEAT, FISH. PETS. CANS. And on the floor: CAUTION, WET FLOOR. "
                "The only thing in the store still doing its job.",
        "cart|trolley": "A cart on its side. The last one that didn't make it out.",
        "extinguisher": "A fire extinguisher, still on its bracket. Nobody loots "
                        "those. Not yet.",
        "notice|paper": "OPENING HOURS. They've been extended.",
        "lights|lamp": "Strip lights, all dead. You notice you've stopped looking for "
                       "switches.",
        "floor": "Grit, flattened boxes, one shoe.",
        "door": "STAFF ONLY. It stands open. You're as much staff as anybody is now.",
    })
    r += reply([["open", "register"], ["search", "register"], ["get", "cash"],
                ["search", "checkout"]],
               "Open already. Empty already.")
    doc_ = ("Logic 11: the supermarket (pic 11). o1 the cans under the fallen shelf, o2 "
            "the dog food behind the pet shelf (view 25 loops 0/1). ask murphy to "
            "search: he goes to CANS_SNIFF (cut 10/11, cans_found +2), the next time to "
            "PET_SNIFF (cut 20/21, food_found). use broom at the fallen shelf's low end "
            "+5 (the broom is left); get dog food at the pet shelf's right end +4. "
            "eat/drink from the coolers: a warning, then death_poison. STAFF -> 12, "
            "bottom edge -> 10.")
    return room(CH, 11, doc_, "#define cans o1\n#define bag o2\n", init, cycle, r,
                hint=(HINT, HINT_LAST))


def band11(y):
    return 4 if y < 48 else min(14, (y - 48) // 12 + 5)


# ------------------------------------------------------- 12: the staff room
def logic12():
    import ch1
    fl = ch1.FL12
    l1, l2 = ch1.LOCKERS
    lx, ly = ch1.LOCKER_AT
    c1, c2 = ch1.COUNTER
    dx, dy = ch1.DRAWER_AT
    ux, uy = ch1.CUP_AT
    k1, k2 = ch1.DOCK
    bx, by = ch1.BROOM_AT
    objs = f"""  if (!broom_got) {{
    draw(broom);
    stop.cycling(broom);
  }}
  if (locker_open) {{
    draw(locker);
    stop.cycling(locker);
  }}
  if (drawer_open) {{
    draw(drawer);
    stop.cycling(drawer);
  }}
  if (cup_open) {{
    draw(cup);
    stop.cycling(cup);
  }}
"""
    init = """  if (light_on) {
""" + blk(picture(112), "  ") + """  }
  else {
""" + blk(picture(12), "  ") + "  }\n" + loads((25,), (5,)) \
        + obj("broom", 25, 2, bx, by, draw=False) \
        + obj("locker", 25, 3, lx, ly, cel=0, pri=4, draw=False) \
        + obj("drawer", 25, 4, dx, dy, pri=4, draw=False) \
        + obj("cup", 25, 5, ux, uy, cel=0, pri=4, draw=False) + """  if (has("chocolate")) {
    set.cel(locker, 1);
  }
  if (has("sealed water")) {
    set.cel(cup, 1);
  }
  if (light_on) {
""" + blk(objs, "  ") + "  }\n" + ego_in({13: (k1 + 2, fl + 4)}, (76, 160)) + """  if (!seen12) {
    cut_step = 90;
    wait_timer = 5;
  }
"""
    cycle = first_do("seen12", [
        "You step through the door and the daylight stays behind. Black. A grey smear "
        "of floor at your feet, and the smell of old coffee."]) \
        + f"""if (ego_edge_code == bottom_edge && cut_step == 0) {{
  new.room(11);
}}
if (tx > {k1 - 4} && tx < {k2 - 6} && ty < {fl + 1} && cut_step == 0) {{
  if ({ALL_FIVE}) {{
    new.room(13);
  }}
  else {{
    ty = {fl + 4};
    reposition.to.v(ego, tx, ty);
    ego_dir = stopped;
""" + pr("Your hand is on the push bar. Not yet: there is still something in this "
         "place you'll wish you had taken. Think.", "    ") + f"""  }}
}}
if (cut_step == 10 && wait_timer == 0) {{
  {P("light", 2)}
""" + pr("You thumb the flashlight on. A staff room jumps out of the dark: lockers, a "
         "notice board, a counter with a sink and a microwave, a table and two chairs.",
         "  ") \
        + pr("A broom and a bucket in the corner. And at the back, a door marked DOCK.",
             "  ") + """  cut_step = 0;
}
"""
    r = said_if([["use", "flashlight"], ["turn", "flashlight"], ["flashlight"],
                 ["use", "flashlight", "rol"], ["turn", "flashlight", "rol"],
                 ["get", "flashlight"], ["switch", "flashlight"], ["open", "flashlight"],
                 ["light", "flashlight"]],
                """    if (light_on) {
""" + pr("It's on. You keep the beam low and try not to think about the batteries.",
         "      ") + """    }
    else {
      set(light_on);
""" + repic(112, "      ") + blk(objs, "    ") + """      wait_timer = 3;
      cut_step = 10;
    }
""", pre='has("flashlight") && ')
    r += reply([["turn", "light"], ["use", "light"], ["use", "switch"], ["push", "switch"],
                ["turn", "lights"], ["turn", "switch"]],
               "You find the wall switch by habit and flick it. Nothing, of course. A "
               "day and a half, and your hand still does that.")
    r += hints(HINT, HINT_LAST)
    dark = [["look"], ["look", "rol"], ["get", "rol"], ["open", "rol"], ["search"],
            ["search", "rol"], ["use", "rol"], ["push", "rol"], ["pull", "rol"],
            ["read", "rol"], ["sit"], ["sit", "rol"]]
    r += reply(dark, "Black. A grey smear of daylight on the floor at your feet, and "
                     "the shapes of furniture, maybe. You can't see your own hands. You "
                     "did pack a flashlight.", pre="!light_on && ")
    # ---- by flashlight
    r += said_if([["get", "broom"], ["get", "broom", "rol"]],
                 """    if (broom_got) {
""" + pr("You've had the broom. One per customer.", "      ") + """    }
    else {
""" + near("tx < 34 && ty > 116",
           "The broom stands in the left-hand corner, by the bucket. Go and get it.",
           f"""        set(broom_got);
        get("broom");
        erase(broom);
        {P("broom", 1)}
""" + pr("You take the broom. A long wooden handle, a red head. The bucket can stay.",
         "        "), "      ") + "    }\n")
    nearl = f"tx < {l2 + 4} && ty < {fl + 46}"
    r += said_if([["open", "locker"], ["search", "locker"], ["look", "locker"],
                  ["open", "locker", "rol"], ["push", "locker"], ["pull", "locker"]],
                 near(nearl, "The lockers are along the back wall, on the left. Go "
                             "over to them.",
                      """      if (locker_open) {
        if (has("chocolate")) {
""" + pr("A work apron and a paperback with a bus ticket for a bookmark. You leave "
         "them.", "          ") + """        }
        else {
""" + pr("A work apron, a paperback, and on the shelf a big bar of chocolate.",
         "          ") + """        }
      }
      else {
        set(locker_open);
        draw(locker);
        stop.cycling(locker);
        sound(5, sound_done);
""" + pr("Five lockers are padlocked. The sixth was never shut properly, and opens "
         "with a shove: a work apron, a paperback, and on the shelf somebody's "
         "emergency supply. A big bar of chocolate.", "        ") + "      }\n"))
    r += said_if([["get", "chocolate"], ["get", "chocolate", "rol"]],
                 """    if (has("chocolate")) {
""" + pr("You have it.", "      ") + """    }
    else {
      if (!locker_open) {
""" + pr("You don't see any. Yet.", "        ") + """      }
      else {
""" + near(nearl, "It's in the open locker.",
           f"""          get("chocolate");
          set.cel(locker, 1);
          {P("chocolate", 2)}
""" + pr("You take the chocolate and leave the paperback. Whoever it belongs to might "
         "come back for it. You'd like to think so.", "          "), "        ")
                 + "      }\n    }\n")
    r += reply([["open", "padlock"], ["break", "padlock"], ["break", "locker"],
                ["look", "padlock"], ["kick", "locker"], ["break", "rol"]],
               "They are good padlocks, and you are a bad burglar.")
    nearc = f"tx > {c1 - 12} && tx < {c2 + 2} && ty < {fl + 28}"
    r += said_if([["open", "drawer"], ["search", "drawer"], ["look", "drawer"],
                  ["pull", "drawer"], ["open", "drawer", "rol"], ["search", "counter"]],
                 near(nearc, "The counter is against the back wall. Go over to it.",
                      """      if (drawer_open) {
        if (has("spare batteries")) {
""" + pr("Takeaway menus, rubber bands, a dead lighter.", "          ") + """        }
        else {
""" + pr("Takeaway menus, rubber bands, a dead lighter, and a pack of four "
         "batteries.", "          ") + """        }
      }
      else {
        set(drawer_open);
        draw(drawer);
        stop.cycling(drawer);
""" + pr("Takeaway menus, rubber bands, a dead lighter. And a pack of batteries for "
         "the price scanners: four, still in their plastic.", "        ")
                      + "      }\n"))
    r += said_if([["get", "batteries"], ["get", "batteries", "rol"]],
                 """    if (has("spare batteries")) {
""" + pr("You have them.", "      ") + """    }
    else {
      if (!drawer_open) {
""" + pr("You don't see any. Yet.", "        ") + """      }
      else {
""" + near(nearc, "They're in the open drawer.",
           f"""          get("spare batteries");
          {P("batteries", 2)}
""" + pr("Yesterday morning these were worth four dollars. You put them in the inside "
         "pocket, with the zip.", "          "), "        ") + "      }\n    }\n")
    r += said_if([["open", "cupboard"], ["search", "cupboard"], ["look", "cupboard"],
                  ["open", "cupboard", "rol"], ["open", "door"], ["look", "sink"]],
                 near(nearc, "The cupboard is under the counter. Go over to it.",
                      """      if (cup_open) {
        if (has("sealed water")) {
""" + pr("Bleach and bin bags.", "          ") + """        }
        else {
""" + pr("Bleach, bin bags, and at the back one bottle of water.", "          ") + """        }
      }
      else {
        set(cup_open);
        draw(cup);
        stop.cycling(cup);
""" + pr("Bleach, bin bags, and at the back one bottle of water with the cap still "
         "sealed. Somebody's lunch, that never happened.", "        ") + "      }\n"))
    r += said_if([["get", "water"], ["get", "bottle"], ["get", "sealed", "water"],
                  ["get", "sealed", "bottle"], ["get", "water", "bottle"],
                  ["get", "sealed"], ["get", "water", "rol"], ["get", "bottle", "rol"]],
                 """    if (has("sealed water")) {
""" + pr("You have it.", "      ") + """    }
    else {
      if (!cup_open) {
""" + pr("You don't see any. The tap gives a cough when you try it, and that's all.",
         "        ") + """      }
      else {
""" + near(nearc, "It's in the open cupboard.",
           f"""          get("sealed water");
          set.cel(cup, 1);
          {P("water", 2)}
""" + pr("A sealed bottle. You check the cap twice, like a man checking a lottery "
         "ticket, and pack it deep.", "          "), "        ") + "      }\n    }\n")
    r += reply([["look"], ["look", "room"]],
               "The staff room, in the beam of your flashlight: a row of lockers, a "
               "notice board, a counter with a sink, a microwave, drawers and a "
               "cupboard. A table and two chairs. A broom corner. At the back, the "
               "door to the DOCK; the shop is behind you.")
    r += reply([["open", "microwave"], ["look", "microwave"], ["search", "microwave"],
                ["use", "microwave"], ["eat", "microwave"], ["get", "microwave"]],
               "In the microwave: one cup of noodles, started yesterday at about 06:11. "
               "You close the door on it.")
    r += reply([["use", "tap"], ["turn", "tap"], ["open", "tap"], ["use", "sink"],
                ["look", "tap"], ["drink"], ["drink", "rol"]],
               "The tap coughs once and gives you nothing.")
    r += reply([["look", "notice", "board"]],
               "The week's rota. Somebody called D. has Thursday underlined twice. "
               "Nobody is coming in on Thursday.", pre="light_on && ")
    r += looks({
        "notice|rota|paper|board": "The week's rota. Somebody called D. has Thursday "
                             "underlined twice. Nobody is coming in on Thursday.",
        "clock": "A wall clock on the mains. It stopped at 06:12, like every one of "
                 "its kind in the city.",
        "calendar": "A calendar from a wholesaler. Yesterday has a dentist in it.",
        "table|mug|magazine": "A table, a mug with a brown ring, a magazine open at "
                              "the crossword. Seven across is still blank.",
        "chair": "Plastic chairs, the kind nobody ever chose.",
        "bucket": "A mop bucket. Dry.",
        "broom": "A shop broom: a long wooden handle and a red head.",
        "counter|kitchen": "A short kitchen counter: a sink, a microwave, two drawers, "
                           "a cupboard underneath.",
        "dock|door|sign": "A steel door with a push bar. The sign above it says DOCK, "
                          "and used to light up.",
        "floor|wall|lamp|lights": "Lino, pale paint, a dead strip light. Somebody's "
                                  "whole working day happened in here.",
    })
    r += reply([["sit"], ["sit", "rol"]],
               "You sit for one minute on a plastic chair, in the beam of your own "
               "flashlight. Murphy puts his chin on your shoe. Then you get up, because "
               "nobody else is going to.")
    r += reply([["open", "dock"], ["enter", "dock"], ["use", "dock"], ["push", "bar"],
                ["leave"], ["exit"], ["go", "dock"]],
               "The door to the dock is in the back wall, on the right. Walk up to it.")
    doc_ = ("Logic 12: the staff room (pic 12 dark: a barrier at DARK_Y; pic 112 by "
            "flashlight). o1 the broom, o2 the open locker (cel 1: the chocolate "
            "gone), o3 the open drawer, o4 the open cupboard (cel 1: the bottle gone). "
            "use flashlight +2 (cut 10); get broom +1; open locker, get chocolate +2; "
            "open drawer, get batteries +2; open cupboard, get water +2. The DOCK door "
            "-> 13 with all five things; bottom edge -> 11.")
    return room(CH, 12, doc_, "#define broom o1\n#define locker o2\n#define drawer o3\n"
                              "#define cup o4\n", init, cycle, r)


# ------------------------------------------------------ 13: the dock (film)
def logic13():
    import ch1
    mx, my = ch1.M13
    dx, dy = ch1.D13
    init = film_in(13, (1, 74, 26)) \
        + obj("mitch", 1, 3, mx, my, cel=0, pri=14) \
        + obj("dog", 74, 3, dx, dy, cel=0, pri=14)
    for k, (x, y) in enumerate(ch1.SMOKE13):
        init += obj(f"smoke{k + 1}", 26, 0, x, y, pri=4, cycle=True, speed=6 + k)
    lst = [
        do("  wait_timer = 20;"),
        sub("", "Evening. The loading dock behind the market."),
        sub("", "Four bays, numbered. No trucks."),
        sub("MITCHELL", "Nobody's coming to fill those shelves, Murph."),
        sub("", "What is left in this city is all there is ever going to be."),
        sub("", "And a few hundred thousand people have just worked that out."),
        sub("MITCHELL", "This place can't keep us alive."),
        do("  wait_timer = 14;"),
        sub("", "Murphy leans against your leg."),
        sub("MITCHELL", "Tomorrow we find a way out."),
        do("  clear.lines(22, 24, 0);\n  wait_timer = 14;"),
    ]
    return film(CH, 13, "Logic 13: the film on the loading dock at dusk (pic 13). o1 "
                        "Mitchell and o2 Murphy from behind, o3-o5 smoke over the city. "
                        "-> 14.",
                "#define mitch o1\n#define dog o2\n#define smoke1 o3\n#define smoke2 o4\n"
                "#define smoke3 o5\n", init, lst, nxt=14)


def logics():
    return {7: logic7(), 8: logic8(), 9: logic9(), 10: logic10(), 11: logic11(),
            12: logic12(), 13: logic13()}
