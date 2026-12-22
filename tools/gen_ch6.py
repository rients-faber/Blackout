"""Blackout, chapter 6: Day 7 "Alder Mill", the two endings, the epilogue
"Day 90" and the end card (rooms 40-49, 45 points, ends the game).

40 the mill among the trees (pic 240 the card DAY 7 - ALDER MILL, then pic
   40; o1 the water wheel view 150, o2/o3 its water view 151 once it
   turns). Murphy runs ahead to the mill door: he knows the place. unlock
   door (mill key) +2 -> 41. The miller's house -> 43, only once the wheel
   turns (there is light for one job). Right -> 42.
41 inside the mill (pic 41; o1 the pit wheel view 152, o2 the cog's seat,
   o3 the lantern gear, o4 the brake lever, o5 the mallet, o6 the pot of
   grease: view 153): read notes +2, get mallet, get grease, remove the
   broken cog (mallet) +3, fit the wooden cog +5, release the brake +2.
42 the wheel, the race, the sluice (pic 42; view 151): clear the race +3,
   grease the sluice +2, open the sluice: the water comes down the race,
   the wheel creaks, shudders, turns +8 (wheel_turns). The river along the
   bottom: a warning, then ch6_death_river.
43 the miller's kitchen (pic 43; view 154): open cupboard (the photograph
   falls out), get bowl +2, look photo +5 (the close-up, view 155), get
   matches, light stove +2, cook oats +3, make Murphy's bed +3, read
   message, feed murphy -> 44.
44 film (pic 44, lamplight): the meal; Murphy lays one piece of his food
   on Mitchell's shoe; the empty chairs -> 45.
45 the choice, typed, at the table (pic 44): TRADE (ending A) or SHARE
   (ending B): +3 either way -> 46 / 47.
46 film, ending A "A Place Called Home" (pics 246, 46, 146) -> 48.
47 film, ending B "A Seat at the Table" (pics 247, 47, 147) -> 48.
48 film, the epilogue "Day 90" (pics 248, 48, 148) -> 49.
49 the end card (pic 49): the wheel turning in the dark, the score. The
   game stays there.

Points: 2 + (2 + 3 + 5 + 2) + (3 + 2 + 8) + (2 + 5 + 2 + 3 + 3) + 3 = 45.
Death 60 ch6_death_river.

Other chapters' items are used by NUMBER (27 mill key, 33 oats, 34 wooden
cog: the contract's numbers), so this chapter also builds while their
owners are still placeholders.
"""
import textwrap
import os
import sys

TOOLS = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [TOOLS, os.path.join(TOOLS, "..", "art")] + [
    os.path.join(TOOLS, "..", "art", d) for d in ("deel1", "deel2", "deel3")]
from genlib import *        # noqa: E402,F401,F403
import genlib               # noqa: E402
import ch6                  # noqa: E402
import ch6_figs             # noqa: E402

CH = 6
P = lambda key, n: pts(CH, key, n)      # noqa: E731

genlib.COL["VALE"] = 2
genlib.COL["ANA"] = 11

DEFINES = """
#define mill_seen           f220  // the card, the arrival, Murphy ran ahead
#define mill_open           f221  // the mill's door unlocked
#define notes_read          f222
#define cog_out             f223  // the broken cog knocked out of the pit wheel
#define cog_fitted          f224  // the wooden cog from the allotments is in
#define brake_off           f225
#define race_clear          f226  // the branches are out of the race
#define sluice_free         f227  // the sluice screw greased
#define wheel_turns         f228  // the heart of it
#define ch6_river_warned        f229
#define ch6_cup_open            f230  // the cupboard: the photograph fell out
#define photo_seen          f231
#define stove_lit           f232
#define oats_cooked         f233
#define ch6_bed_made            f234
#define murphy_fed          f235
#define message_read        f236
#define ending_b            f237  // A Seat at the Table (else A Place Called Home)
#define chosen              f238
#define inside_seen         f239
#define race_seen           v180
#define house_seen          v181
#define brake_tried         v182
#define door_told           v183
#define turn_n              v184
"""

WORDS = {
    266: "jars",
    0: "choose carefully slowly gently again more further bit broken new wooden enamel rusty dry last him its own small large full hot cold warm dirty",
    900: "cog tooth peg cogs stub",
    901: "gear gears machinery mechanism pitwheel works",
    902: "sluice sluicegate floodgate",
    903: "crank winch screw windlass",
    904: "race trough millrace channel flume launder",
    905: "branches debris driftwood twigs sticks",
    906: "mallet",
    907: "grease tallow lard oil",
    908: "stove cooker range",
    909: "oats porridge oatmeal supper dinner meal",
    910: "matches match matchbox",
    911: "blanket",
    912: "message",
    913: "dam",
    914: "river stream",
    915: "roof slates slate",
    916: "cook boil simmer stir prepare",
    917: "fit mount install",
    918: "grind",
    919: "keep",
    920: "share invite",
    921: "vale",
    922: "doctor vet",
    923: "ana nurse",
    924: "eli neighbour neighbor",
    925: "cottage",
    926: "stones millstones millstone",
    927: "firewood logs kindling",
    928: "chest",
    929: "shoe shoes sneaker sneakers",
    930: "home",
    931: "families neighbours neighbors everyone everybody",
    932: "chimney",
    933: "axle shaft",
    934: "pit",
    935: "flour",
    936: "ivy",
    937: "bread loaf",
    938: "seeds",
    939: "chute hopper",
    61: "chairs",
    500: "",
}
WORDS = {k: v for k, v in WORDS.items() if v}

ITEMS = [
    (37, "photo", "photo",
     "A photograph gone soft at the corners. The water wheel; Doctor Vale, younger; your "
     "neighbour Eli; and a puppy that is all ears and feet. Murphy."),
    (38, "dog bowl", "bowl",
     "An enamel dog bowl, white with a blue rim, chipped where it has been pushed round a "
     "kitchen floor. It was waiting in the cupboard."),
    (39, "mallet", "mallet|hammer",
     "A miller's wooden mallet. The head is worn round on both faces. It has only ever hit "
     "wood."),
    (40, "pot of grease", "grease|pot",
     "A tin pot of tallow, yellow and stiff. It smells of sheep and of things that turn."),
    (41, "matches", "matches",
     "A box of kitchen matches, kept dry on a shelf by somebody who meant to come back."),
]

DEATHS = [
    (60, "ch6_death_river",
     "The bank is undercut. It goes, and you go with it. The river is cold, fast and not "
     "interested, and a backpack is a poor swimmer. Seven days, and it was the water after "
     "all."),
]

STOPS = [
    (40, ""),
    (41, 'set(mill_seen);\nset(mill_open);\nscore = 212;'),
    (42, 'set(inside_seen);\nset(notes_read);\nget("mallet");\nget("pot of grease");\n'
         'set(cog_out);\nset(cog_fitted);\ndrop(34);\nset(brake_off);\nscore = 224;'),
    (43, 'race_seen = 1;\nset(race_clear);\nset(sluice_free);\ndrop("pot of grease");\n'
         'set(wheel_turns);\nscore = 237;'),
    (44, 'house_seen = 1;\nset(ch6_cup_open);\nget("dog bowl");\nget("photo");\nset(photo_seen);\n'
         'get("matches");\nset(stove_lit);\nset(oats_cooked);\ndrop(33);\nset(ch6_bed_made);\n'
         'set(message_read);\nset(murphy_fed);\nscore = 252;'),
    (45, ""),
    (46, 'set(chosen);\nreset(ending_b);\nscore = 255;'),
    (47, 'set(ending_b);'),
    (48, ""),
    (49, ""),
]

DONE = 'score = 255;'

W40 = ch6.wheel_spot(ch6.WHEEL40)
W42 = ch6.wheel_spot(ch6.WHEEL42)
_, WS = ch6_figs.view_water()
_, PWS = ch6_figs.view_pitwheel()
_, MS = ch6_figs.view_millthings()
_, KS = ch6_figs.view_kitchen()


def seq(lst, start):
    """A cut scene inside a room: steps start.., then cut_step back to 0."""
    return steps(lst, start) + f"if (cut_step == {start + len(lst)}) {{\n  cut_step = 0;\n}}\n"


def pat(s):
    """A message low on the screen, so the wheel stays in sight. A box that
    reaches below the picture (row 21) is left behind on screen, so the longer
    the text, the higher it starts."""
    row = min(16, 19 - len(textwrap.wrap(s, 36)))
    return f"  print.at({wrap(s)}, {row}, 2, 36);"


def wheel_obj(spot, name="wheel"):
    return obj(name, 150, 0, spot[0], spot[1], cel=0) + f"""  if (wheel_turns) {{
    anim_speed = 3;
    cycle.time({name}, anim_speed);
    start.cycling({name});
  }}
"""


def pushback(y, ind="  "):
    return f"{ind}temp = {y};\n{ind}reposition.to.v(ego, tx, temp);\n{ind}ego_dir = stopped;\n"


# ------------------------------------------------------------------ 40
def logic40():
    mx, my = ch6.MURPHY40
    md1, md2 = ch6.MILL_DOOR
    hd1, hd2 = ch6.HOUSE_DOOR
    init = (picture(40) + loads((150, 151, 156, 74), (5, 50))
            + wheel_obj(W40)
            + obj("race", 151, 8, *WS["race40"], pri=10, cycle=True, speed=2, draw=False)
            + obj("pitw", 151, 9, *WS["pit40"], pri=11, cycle=True, speed=3, draw=False)
            + """  if (wheel_turns) {
    draw(race);
    draw(pitw);
  }
""" + ego_in({41: (md1 - 1, 128), 43: (hd1 - 1, 128), 42: (134, 132)}, (67, 158))
            + f"""  if (!mill_seen) {{
    // the day's card first: nothing of the room shows yet
    erase(ego);
    erase(wheel);
    set(murphy_hidden);
    temp = 240;
    load.pic(temp);
    draw.pic(temp);
    discard.pic(temp);
    show.pic();
    status.line.off();
    prevent.input();
    program.control();
    cut_step = 1;
    wait_timer = 55;
  }}
""")
    cycle = f"""if (cut_step == 1 && !new_room && have.key()) {{
  wait_timer = 0;
}}
if (cut_step == 1 && wait_timer == 0) {{
  temp = 40;
  load.pic(temp);
  draw.pic(temp);
  discard.pic(temp);
  draw(ego);
  draw(wheel);
  stop.cycling(wheel);
  temp = 96;
  temp2 = 158;
  position.v(murphy, temp, temp2);
  if (murphy_with) {{
    reset(murphy_hidden);
    draw(murphy);
  }}
  set(follow_off);
  show.pic();
  status.line.on();
  cut_step = 2;
  wait_timer = 8;
}}
if (cut_step == 2 && wait_timer == 0) {{
""" + pr("Towards evening the valley narrows, the trees close in, and there it is: an old "
         "water mill by the river, and the miller's house beside it. Nobody home. The roof "
         "wants work. The wheel stands still.") + f"""  if (murphy_with) {{
    reset(move_done);
    start.cycling(murphy);
    move.obj(murphy, {mx}, {my}, 3, move_done);
    cut_step = 3;
  }}
  else {{
    cut_step = 5;
  }}
}}
if (cut_step == 3 && isset(move_done)) {{
  stop.cycling(murphy);
  load.view(156);
  set.view(murphy, 156);
  set.loop(murphy, 0);
  fix.loop(murphy);
  set.cel(murphy, 0);
  cut_step = 4;
  wait_timer = 6;
}}
if (cut_step == 4 && wait_timer == 0) {{
""" + pr("Murphy is acting strangely. He is off before you can say his name: nose down, "
         "across the yard, straight to the mill door, and there he sits, looking back at "
         "you. As if he knows exactly where he is.") + f"""  cut_step = 5;
}}
if (cut_step == 5) {{
  set(mill_seen);
  accept.input();
  player.control();
  cut_step = 0;
}}
// Murphy waits at the door until Mitchell is near, then follows again
if (isset(follow_off) && cut_step == 0 && mill_seen && murphy_with) {{
  distance(murphy, ego, temp);
  if (temp < 24) {{
    release.loop(murphy);
    set.view(murphy, 74);
    reset(follow_off);
    set(murphy_done);
  }}
}}
if (cut_step == 0 && ty < 126 && tx > {md1 - 5} && tx < {md2 - 5}) {{
  if (mill_open) {{
    new.room(41);
  }}
  else {{
{pushback(128, "    ")}    if (door_told == 0) {{
      door_told = 1;
""" + pr("The mill door: old oak, a new padlock. Locked. Murphy scratches at it once, "
         "politely.", "      ") + f"""    }}
  }}
}}
if (cut_step == 0 && ty < 126 && tx > {hd1 - 5} && tx < {hd2 - 5}) {{
  if (wheel_turns) {{
    new.room(43);
  }}
  else {{
{pushback(128, "    ")}""" + pr("The miller's house. The door isn't even locked. But there is an hour of "
                                 "light left, and the mill is what you came for: first the wheel.",
                                 "    ") + f"""  }}
}}
if (cut_step == 0 && tx > 142) {{
  new.room(42);
}}
if (cut_step == 0 && ty > 163) {{
{pushback(160)}""" + pr("Back up the valley? There is nothing behind you that you want.") + """}
if (cut_step == 0 && tx < 2) {
  temp = 4;
  reposition.to.v(ego, temp, ty);
  ego_dir = stopped;
""" + pr("Only trees that way, and the dark coming up under them.") + "}\n"

    r = said_if([["look"], ["look", "mill"], ["look", "building"]], """    if (wheel_turns) {
""" + pr("Alder Mill, with its wheel turning. Water down the race, over the buckets, out "
         "through the pit. It sounds like slow applause.", "      ") + """    }
    else {
""" + pr("Alder Mill: stone below, boards above, slates on top with holes you could post a "
         "cat through. The big wheel on the end wall stands still. On the left the "
         "miller's house; a path goes right, round to the mill race.", "      ") + "    }\n")
    r += reply([["talk", "murphy"], ["talk", "murphy", "rol"]],
               "Murphy tilts his head. He's a good listener. He has to be.",
               pre="murphy_with && ")
    r += said_if([["look", "helm"], ["look", "water", "helm"], ["turn", "helm"],
                  ["push", "helm"], ["pull", "helm"], ["start", "helm"]], """    if (wheel_turns) {
""" + pr("It turns. You did that. You keep checking.", "      ") + """    }
    else {
""" + pr("A wooden water wheel, twice your height, dry as a bone. Water would come along "
         "that trough at the top, from the right. No water comes. Pushing it by hand does "
         "what you would expect.", "      ") + "    }\n")
    r += looks({
        "roof|slates": "Slate, moss, and three holes that show the rafters. It has kept "
                       "most of the rain out for a hundred years and is asking for a week "
                       "off.",
        "cottage|home": "The miller's house: white plaster in a timber frame, red tiles, a "
                        "green door, ivy helping itself to one corner. No smoke. No light.",
        "sign": "ALDER MILL, in letters somebody painted carefully, once.",
        "window": "Dark. Yours is the only face in it.",
        "trees|wood": "Alders, mostly, and oaks behind. The mill doesn't so much stand "
                      "among them as hide.",
        "race|water": "A wooden trough on posts comes round the end of the mill to the "
                      "top of the wheel. The path to the right follows it back.",
        "path|ground|grass": "A dirt path: to the mill door, to the house door, and off to "
                             "the right along the mill race.",
        "ivy": "Ivy. Nobody has told it the house is empty; it would not care.",
        "sky|sun|chimney|smoke": "The sun is down in the trees: an hour of light, perhaps. "
                                 "The chimney of the miller's house is cold.",
        "hatch": "A loading door upstairs, and a beam with a hook to hoist sacks. Nothing "
                 "on the hook.",
        "pit": "The stone pit under the wheel, where the water leaves again.",
    })
    r += said_if([["look", "door"], ["look", "lock"]], """    if (mill_open) {
""" + pr("The mill door stands unlocked. The house door was never locked at all.",
         "      ") + """    }
    else {
""" + pr("The mill door has a padlock, newer than anything else here. The house door, "
         "the green one, has only a latch.", "      ") + "    }\n")
    # "house" is a group-0 word (words.base), so LOOK HOUSE is a bare LOOK:
    # at the green door it describes the house
    r += reply([["look"]],
               "The miller's house: whitewash, a red roof, a green door on the latch. "
               "Somebody shut the windows properly before leaving.",
               pre=f"tx < {hd2 + 10} && ty < 140 && ")
    # at the green door, "open door" means the house
    r += said_if([["open", "door"], ["enter"], ["open"]], f"""    if (wheel_turns) {{
      new.room(43);
    }}
    else {{
""" + pr("The miller's house. The door isn't even locked. But there is an hour of light "
         "left, and the mill is what you came for: first the wheel.", "      ")
                 + "    }\n", pre=f"tx < {hd2 + 10} && ty < 140 && ")
    r += said_if([["unlock", "door"], ["unlock", "mill"], ["use", "key"], ["use", "key", "door"],
                  ["open", "door"], ["open", "mill"], ["unlock", "door", "key"],
                  ["open", "door", "key"], ["put", "key", "door"], ["put", "key", "lock"],
                  ["unlock", "lock"], ["open", "lock"], ["use", "key", "lock"],
                  ["unlock"], ["use", "key", "mill"], ["enter", "mill"], ["go", "mill"]],
                 f"""    if (mill_open) {{
""" + pr("It is open. Walk in.", "      ") + f"""    }}
    else {{
      if (tx < {md1 - 26} || tx > {md2 + 14} || ty > 142) {{
""" + pr("From here? Walk up to the mill door first.", "        ") + """      }
      else {
        if (!has(27)) {
""" + pr("You pat your pockets for Doctor Vale's key. It was there this morning.",
         "          ") + """        }
        else {
          set(mill_open);
          sound(5, sound_done);
""" + pr("Doctor Vale's key, the padlock, half a turn. The door swings in on a smell of "
         "dust, old flour and cold stone. Murphy is through it before it stops moving.",
         "          ") + "          " + P("unlock", 2) + """
        }
      }
    }
""")
    r += reply([["knock"], ["knock", "door"], ["knock", "cottage"], ["talk", "door"]],
               "You knock, because it is somebody's door. Nobody. You knew that, but you "
               "are glad you asked.")
    r += reply([["climb", "helm"], ["climb", "roof"], ["climb", "mill"], ["fix", "roof"]],
               "Not today, not alone, and not in this light. The roof has waited years. It "
               "can wait for more hands.")
    r += said_if([["follow", "murphy"], ["talk", "murphy", "search"], ["murphy", "search"]],
                 pr("Murphy doesn't need to search. He has been here before: you would bet "
                    "your last cracker on it, if you had one.", "    "))
    hint = ([("!mill_open", "The mill door is padlocked, and Doctor Vale gave me a key for "
                            "exactly that. Walk up to it and UNLOCK THE DOOR."),
             ("!cog_fitted", "The trouble will be inside the mill: the drive. And I am "
                             "carrying a wooden part somebody made for it."),
             ("!wheel_turns", "The drive is mended. Now the water: the path to the right "
                              "follows the race back to its sluice."),
             ("!murphy_fed", "The wheel turns. Now the miller's house, the green door: a "
                             "roof, a stove, supper.")],
            "Nothing more to do out here tonight.")
    doc_ = ("Logic 40: Alder Mill among the trees. Pic 240 (the card DAY 7) first, then pic "
            "40; o1 the wheel (view 150), o2/o3 its water once it turns. Murphy runs ahead "
            "to the mill door (cut 1-5). unlock door +2 -> 41; the house -> 43 once the "
            "wheel turns; right -> 42.")
    return room(CH, 40, doc_, "#define wheel o1\n#define race o2\n#define pitw o3\n", init,
                cycle, r, hint=hint)


# ------------------------------------------------------------------ 41
def logic41():
    init = enter(41, (152, 153), (5, 50)) + obj("pwheel", 152, 0, *PWS, cel=0, pri=9) \
        + obj("cogo", 153, 0, *MS["cog"], cel=0, pri=10) \
        + obj("lant", 153, 1, *MS["lantern"], cel=0, pri=10) \
        + obj("brake", 153, 2, *MS["brake"], cel=0, pri=8) \
        + obj("mall", 153, 3, *MS["mallet"], pri=8, draw=False) \
        + obj("pot", 153, 4, *MS["grease"], pri=8, draw=False) + """  if (cog_out) {
    set.cel(cogo, 1);
  }
  if (cog_fitted) {
    set.cel(cogo, 2);
  }
  if (brake_off) {
    set.cel(brake, 1);
  }
  if (!has("mallet")) {
    draw(mall);
    stop.cycling(mall);
  }
  if (!has("pot of grease") && !sluice_free) {
    draw(pot);
    stop.cycling(pot);
  }
  if (wheel_turns) {
    erase(cogo);
    set.loop(pwheel, 1);
    anim_speed = 2;
    cycle.time(pwheel, anim_speed);
    start.cycling(pwheel);
    cycle.time(lant, anim_speed);
    start.cycling(lant);
  }
""" + ego_in({}, (76, 156)) + """  if (!inside_seen) {
    set(inside_seen);
""" + pr("Inside the mill. One big room of stone and timber, and in it the works: a "
         "wooden gear wheel as tall as you on the water wheel's axle, a cage gear on an "
         "upright shaft, the stones somewhere overhead. All of it still.", "    ") \
        + pr("Somebody has nailed a page of notes to the post. Murphy sneezes at the flour "
             "dust, twice.", "    ") + """  }
  if (wheel_turns) {
""" + pr("The mill is alive. The pit wheel goes round, the cage gear spins, the whole "
         "building hums through the soles of your shoes.", "    ") + "  }\n"

    cycle = """if (cut_step == 0 && ty > 162) {
  new.room(40);
}
""" + seq([
        do("""  set.cel(cogo, 1);
  sound(5, sound_done);""", wait=4),
        do(pr("Two knocks with the mallet from behind and the stub jumps out of its "
              "mortise: a wooden cog, split down the grain. The gap is clean. A new one "
              "would go straight in.", "  ")),
    ], 10) + seq([
        do("""  set.cel(cogo, 2);
  sound(5, sound_done);""", wait=4),
        do(pr("The cog from the allotments. You offer it to the gap and it fits like a "
              "word in a crossword: somebody cut it for exactly this wheel. Three blows "
              "of the mallet and it is home.", "  ")
           + pr("You run your thumb round the rim. Twenty-four teeth. All present.", "  ")),
    ], 20) + seq([
        do("""  set.cel(brake, 1);
  sound(5, sound_done);""", wait=4),
        do(pr("You slip the rope and the lever swings up. Somewhere in the works a "
              "wooden shoe lets go of something with a sigh. The brake is off.", "  ")),
    ], 30)

    r = reply([["look"], ["look", "mill"], ["look", "room"]],
              "The working floor of Alder Mill. On the right the pit wheel on its axle and "
              "the cage gear it drives; a brake lever on the wall; the stones' casing and "
              "the meal chute above the bin. A post with the miller's notes, a shelf, a "
              "mallet on its nail, sacks. The door is behind you.")
    r += said_if([["read", "paper"], ["look", "paper"], ["get", "paper"], ["read", "post"],
                  ["look", "post"], ["read", "message"]],
                 pr("The miller's hand, in pencil. 'Pit wheel threw a cog in the spring. The "
                    "new one is cut. I buried it with the oats at the allotment, so it "
                    "wouldn't walk. Knock the stub out, drive the new one in. Mallet is on "
                    "its nail.'", "    ")
                 + pr("'Brake OFF before water. Grease the sluice screw or you will never "
                      "shift it. Clear the race. And let the water in GENTLY, or she will "
                      "shake her teeth out again.' Under it, a small drawing of a cog, and: "
                      "'Back soon.'", "    ") + """    if (!notes_read) {
      set(notes_read);
      """ + P("notes", 2) + """
    }
""")
    r += said_if([["look", "gear"], ["look", "helm"], ["look", "cog"], ["look", "axle"],
                  ["look", "cage", "cog"], ["look", "cage"]], """    if (wheel_turns) {
""" + pr("Wood on wood, turning. The new cog comes round with the others; you can't tell "
         "which it is any more. That seems right.", "      ") + """    }
    else {
      if (cog_fitted) {
""" + pr("The pit wheel has all its teeth again. One of them is pale new wood.",
         "        ") + """      }
      else {
        if (cog_out) {
""" + pr("The pit wheel: wooden cogs set into its rim like teeth. Where the broken one "
         "was there is now a clean square hole.", "          ") + """        }
        else {
""" + pr("The pit wheel: wooden cogs set into its rim like teeth, and one of them, low on "
         "the left, is a splintered stub. One tooth short, and nothing in this building "
         "can turn.", "          ") + "        }\n      }\n    }\n")
    r += said_if([["get", "mallet"], ["get", "hammer"]], """    if (has("mallet")) {
""" + pr("You have it.", "      ") + """    }
    else {
      erase(mall);
      get("mallet");
""" + pr("You lift the mallet off its nail. It is heavier than it looks and exactly as "
         "heavy as it should be.", "      ") + "    }\n")
    r += said_if([["get", "grease"], ["get", "pot"], ["get", "pot", "grease"]],
                 """    if (has("pot of grease")) {
""" + pr("You have it. Your pocket will never forgive you.", "      ") + """    }
    else {
      if (sluice_free) {
""" + pr("It is on the sluice screw now, all of it.", "        ") + """      }
      else {
        erase(pot);
        get("pot of grease");
""" + pr("A tin pot of tallow off the shelf, yellow and stiff. You take it.",
         "        ") + "      }\n    }\n")
    r += said_if([["remove", "cog"], ["pull", "cog"], ["get", "cog"], ["push", "cog"],
                  ["knock", "cog"], ["push", "cog", "mallet"], ["use", "mallet"],
                  ["use", "mallet", "cog"], ["knock", "cog", "mallet"],
                  ["remove", "cog", "mallet"], ["use", "hammer", "cog"], ["use", "hammer"],
                  ["push", "cog", "hammer"], ["use", "mallet", "gear"]],
                 """    if (cog_out) {
""" + pr("The stub is out. The gap is waiting.", "      ") + """    }
    else {
      if (tx < 70) {
""" + pr("The broken cog is over on the right, in the rim of the big gear wheel.",
         "        ") + """      }
      else {
        if (!has("mallet")) {
""" + pr("The stub is wedged in its mortise as if it grew there. Fingers get you a "
         "splinter. It wants knocking out, with something made for knocking.",
         "          ") + """        }
        else {
          set(cog_out);
          """ + P("cog out", 3) + """
          cut_step = 10;
          wait_timer = 2;
        }
      }
    }
""")
    r += said_if([["fit", "cog"], ["put", "cog"], ["put", "cog", "gear"], ["put", "cog", "helm"],
                  ["use", "cog"], ["use", "cog", "gear"], ["fix", "gear"], ["fix", "helm"],
                  ["fix", "mill"], ["fix", "cog"], ["fit", "cog", "gear"], ["fit", "cog", "helm"],
                  ["put", "cog", "pit"], ["use", "cog", "helm"], ["fix"],
                  ["fix", "gear", "cog"], ["push", "cog", "gear"], ["fit", "rol"]],
                 """    if (cog_fitted) {
""" + pr("It is in, and it is staying in.", "      ") + """    }
    else {
      if (!has(34)) {
""" + pr("With what? You had a wooden cog from the allotments. You look in the backpack "
         "again.", "        ") + """      }
      else {
        if (tx < 70) {
""" + pr("The gear wheel with the missing tooth is over on the right.", "          ") + """        }
        else {
          if (!cog_out) {
""" + pr("The broken stub is still sitting in the hole. Nothing goes in until that comes "
         "out.", "            ") + """          }
          else {
            if (!has("mallet")) {
""" + pr("It goes in a finger's width by hand and no further. It wants driving home.",
         "              ") + """            }
            else {
              set(cog_fitted);
              drop(34);
              """ + P("cog in", 5) + """
              cut_step = 20;
              wait_timer = 2;
            }
          }
        }
      }
    }
""")
    r += said_if([["unlock", "brake"], ["pull", "brake"], ["pull", "pry"], ["unlock", "pry"],
                  ["push", "pry"], ["push", "brake"], ["use", "brake"], ["use", "pry"],
                  ["remove", "rope"], ["pull", "rope"], ["turn", "brake"], ["lift", "pry"],
                  ["raise", "pry"], ["open", "brake"], ["remove", "brake"], ["get", "rope"],
                  ["lift", "brake"], ["raise", "brake"], ["unlock", "rope"]],
                 """    if (brake_off) {
""" + pr("The brake is off. Leave it off: the notes were firm about that.", "      ") + """    }
    else {
      set(brake_off);
      """ + P("brake", 2) + """
      cut_step = 30;
      wait_timer = 2;
    }
""")
    r += said_if([["look", "brake"], ["look", "pry"], ["look", "rope"]], """    if (brake_off) {
""" + pr("The brake lever, up, its rope hanging loose.", "      ") + """    }
    else {
""" + pr("A long lever with a red handle, held down by a loop of rope: the brake. While "
         "that is on, the wheel is held whatever the water says.", "      ") + "    }\n")
    r += said_if([["touch", "gear"], ["touch", "helm"], ["touch", "cog"], ["grease", "gear"],
                  ["stop", "gear"], ["stop", "helm"]], """    if (wheel_turns) {
""" + pr("While it turns? You count your fingers, arrive at the usual number, and keep "
         "it that way.", "      ") + """    }
    else {
""" + pr("Dry old wood, worn smooth where tooth meets stave. It has ground a lot of "
         "bread.", "      ") + "    }\n")
    r += looks({
        "stones": "Up above, in their round wooden casing: two millstones, one on the "
                  "other. The upright shaft turns the top one, when anything turns.",
        "basket|chute": "The meal bin, under the chute. A dusting of old flour in the "
                        "bottom, and mouse prints in the dust.",
        "sack|flour": "Sacks. FLOUR, says the stencil. Mice, say the corners.",
        "table|grease|pot": "A shelf, with a pot of tallow on it, or the ring where it "
                            "stood.",
        "mallet|hammer": "A wooden mallet, on its nail or in your hand.",
        "window": "A small window, the evening going red and green in it.",
        "lamp|lantern": "A lantern on a hook. No oil. Day seven: you no longer even reach for "
                "the switch.",
        "floor|wall": "Stone walls a yard thick, a board floor worn into paths: door to "
                      "bin, bin to stones, stones to door.",
        "door": "The door back out to the yard, behind you.",
    })
    r += reply([["use", "grease"], ["grease", "cog"], ["grease", "axle"], ["put", "grease"],
                ["grease", "sluice"], ["grease", "crank"]],
               "The notes say what wants grease: the sluice screw, out at the race. "
               "Wooden teeth run dry.")
    r += reply([["talk", "murphy"], ["talk", "murphy", "rol"]],
               "Murphy sneezes: flour. He has nothing to add.", pre="murphy_with && ")
    r += reply([["climb"], ["climb", "ladder"], ["go", "stones"], ["climb", "stones"]],
               "The stair to the stone floor is a job for daylight. The trouble is down "
               "here anyway.")
    hint = ([("!notes_read", "Somebody left notes nailed to the post. READ THE NOTES "
                             "before touching anything with teeth."),
             ("!has(\"mallet\") && !cog_fitted", "The notes say the mallet is on its nail. "
                                               "GET THE MALLET."),
             ("!cog_out", "Stand by the big gear wheel and KNOCK OUT THE BROKEN COG with "
                          "the mallet."),
             ("!cog_fitted", "The hole is clean. FIT THE COG: the wooden one from the "
                             "allotments."),
             ("!brake_off", "Brake OFF before water, the notes say. RELEASE THE BRAKE: the "
                            "lever with the red handle."),
             ("!has(\"pot of grease\") && !sluice_free", "The sluice screw will want "
                                                       "grease. There is a pot on the "
                                                       "shelf: GET THE GREASE."),
             ("!wheel_turns", "Everything in here is ready. The rest is outside: the path "
                              "to the right of the mill, the race and its sluice.")],
            "The mill runs. The miller's house is next: the green door.")
    doc_ = ("Logic 41: inside the mill (pic 41). o1 the pit wheel (view 152), o2 the cog's "
            "seat, o3 the lantern gear, o4 the brake, o5 mallet, o6 grease (view 153). read "
            "notes +2, remove cog (mallet) +3, fit cog +5, release brake +2. Bottom -> 40.")
    return room(CH, 41, doc_, "#define pwheel o1\n#define cogo o2\n#define lant o3\n"
                              "#define brake o4\n#define mall o5\n#define pot o6\n",
                init, cycle, r, hint=hint)


# ------------------------------------------------------------------ 42
def logic42():
    gx, gy = WS["gate"]
    dx, dy = ch6.DAM_X, ch6.DAM_TOP
    l1, l2 = ch6.LADDER42
    init = enter(42, (150, 151, 156), (5, 50, 51)) + wheel_obj(W42) \
        + obj("race", 151, 1, *WS["race"], pri=5, cycle=True, speed=2, draw=False) \
        + obj("fall", 151, 2, *WS["fall"], pri=12, cycle=True, speed=2, draw=False) \
        + obj("pitw", 151, 4, *WS["pit"], pri=11, cycle=True, speed=3, draw=False) \
        + obj("gate", 151, 5, gx, gy, pri=5) \
        + obj("crank", 151, 6, *WS["crank"], cel=0, pri=6) \
        + obj("deb", 151, 7, *WS["debris"], pri=6, draw=False) + f"""  if (!race_clear) {{
    draw(deb);
    stop.cycling(deb);
  }}
  if (wheel_turns) {{
    reposition.to(gate, {gx}, {gy - 5});
    draw(race);
    draw(fall);
    draw(pitw);
  }}
""" + ego_in({}, (6, 138)) + """  if (race_seen == 0) {
    race_seen = 1;
""" + pr("Round the end of the mill. Here is the wheel itself, on its own wall, over a "
         "dry stone pit; the race, a wooden trough on a trestle; and at the far end a "
         "dam, a sluice gate, and a ladder up to it. Below you the river goes by, fast.",
         "    ") + "  }\n"

    up = f"""  set(follow_off);
  program.control();
  stop.motion(ego);
  stop.motion(murphy);
  stop.cycling(murphy);
  set.priority(ego, 14);
  reposition.to(ego, {dx}, {dy});
  set.loop(ego, 0);"""
    down = f"""  release.priority(ego);
  reposition.to(ego, {l1 - 4}, 132);
  set.loop(ego, 2);
  player.control();
  reset(follow_off);
  set(murphy_done);"""
    cycle = f"""if (cut_step == 0 && tx < 2) {{
  new.room(40);
}}
if (cut_step == 0 && tx > 144) {{
  temp = 142;
  reposition.to.v(ego, temp, ty);
  ego_dir = stopped;
}}
if (cut_step == 0 && ty > {ch6.RIVER42}) {{
  if (tour_on || !ch6_river_warned) {{
{pushback(ch6.RIVER42 - 5, "    ")}    if (!ch6_river_warned) {{
      set(ch6_river_warned);
""" + pr("The bank crumbles under your shoe and a piece of it drops into the river and "
         "is gone downstream before you have finished stepping back. Not that way.",
         "      ") + f"""    }}
  }}
  else {{
    erase(ego);
    stop.motion(murphy);
{die("ch6_death_river", "    ")}  }}
}}
""" + seq([
        do(up, wait=8),
        do("  erase(deb);\n  sound(5, sound_done);", wait=5),
        do(pr("Up the ladder. Half a tree has washed down and jammed in the mouth of the "
              "race: branches, leaves, a bird's nest that nobody is using. You haul it "
              "out armful by armful and throw it down the bank.", "  ")
           + pr("The trough is clear from the gate to the wheel.", "  ") + down),
    ], 10) + seq([
        do(up, wait=8),
        do("  set.cel(crank, 1);", wait=4),
        do("  set.cel(crank, 0);", wait=4),
        do(pr("Up the ladder with the pot. You work tallow into the screw of the sluice "
              "with two fingers, all of it, and lean on the crank. It gives a quarter "
              "turn, complaining. It will move now.", "  ") + down),
    ], 20) + seq([
        # the brake is still on: the wheel takes the weight and holds
        do(up, wait=8),
        do(f"""  set.cel(crank, 1);
  reposition.to(gate, {gx}, {gy - 3});
  draw(race);
  draw(fall);
  sound(51, sound_done);""", wait=30),
        do("  sound(50, sound_done);\n  set.cel(wheel, 1);", wait=6),
        do("  set.cel(wheel, 0);", wait=14),
        do(f"""  erase(race);
  erase(fall);
  set.cel(crank, 0);
  reposition.to(gate, {gx}, {gy});""", wait=4),
        do(pr("Water comes down the race and over the wheel. The wheel groans, takes the "
              "weight, shifts a hand's width, and stops dead. Something inside the mill "
              "is holding it. You wind the gate shut again before anything breaks.",
              "  ") + down),
    ], 30) + seq([
        # the heart of the game
        do(up, wait=10),
        do(pat("You put both hands on the crank. A hand's width, the notes said. Gently.")
           .split("\n"), wait=3),
        do("  set.cel(crank, 1);\n  sound(5, sound_done);", wait=5),
        do(f"  set.cel(crank, 0);\n  reposition.to(gate, {gx}, {gy - 2});", wait=5),
        do(f"""  set.cel(crank, 1);
  reposition.to(gate, {gx}, {gy - 4});
  set.loop(race, 0);
  set.cel(race, 0);
  draw(race);
  anim_speed = 4;
  cycle.time(race, anim_speed);
  reset(anim_done);
  end.of.loop(race, anim_done);
  sound(51, sound_done);"""),
        (do(f"""  set.cel(crank, 0);
  reposition.to(gate, {gx}, {gy - 5});
  set.loop(race, 1);
  anim_speed = 2;
  cycle.time(race, anim_speed);
  start.cycling(race);
  draw(fall);""", wait=22), "isset(anim_done)"),
        do("  sound(50, sound_done);\n  set.cel(wheel, 1);", wait=5),
        do("  set.cel(wheel, 0);", wait=16),
        do(pat("Water in the buckets. The wooden wheel creaks.").split("\n"), wait=4),
        do("  sound(50, sound_done);\n  set.cel(wheel, 1);", wait=14),
        do("  set.cel(wheel, 2);", wait=12),
        do("  set.cel(wheel, 3);\n  set.loop(pitw, 3);\n  set.cel(pitw, 0);\n  draw(pitw);\n"
           "  stop.cycling(pitw);", wait=10),
        do("  set.cel(wheel, 4);", wait=9),
        do("  set.cel(wheel, 5);\n  set.cel(pitw, 1);", wait=8),
        do("  set.cel(wheel, 0);", wait=7),
        do("  set.cel(wheel, 1);\n  sound(50, sound_done);", wait=6),
        do("  set.cel(wheel, 2);", wait=6),
        do("  set.cel(wheel, 3);\n  set.loop(pitw, 4);\n  anim_speed = 3;\n"
           "  cycle.time(pitw, anim_speed);\n  start.cycling(pitw);", wait=5),
        do("  set.cel(wheel, 4);", wait=5),
        do("  set.cel(wheel, 5);", wait=4),
        do("  anim_speed = 4;\n  cycle.time(wheel, anim_speed);\n  start.cycling(wheel);",
           wait=30),
        do(pat("Slowly, it begins to turn.").split("\n")
           + ["  anim_speed = 3;", "  cycle.time(wheel, anim_speed);",
              "  sound(51, sound_done);"], wait=26),
        do(["  if (murphy_with) {", "    load.view(156);", "    set.view(murphy, 156);",
            "    set.loop(murphy, 3);", "    fix.loop(murphy);", "    anim_speed = 3;",
            "    cycle.time(murphy, anim_speed);", "    start.cycling(murphy);", "  }"],
           wait=24),
        do(pat("All week you have watched things stop. Lights, taps, engines, phones, a "
               "city. This evening, with a wooden tooth and a pot of grease, you made one "
               "thing go.").split("\n")
           + ["  set(wheel_turns);", "  " + P("wheel", 8)], wait=20),
        do(pat("Murphy barks at the wheel until he is sure it has understood.").split("\n")
           + ["  if (murphy_with) {", "    release.loop(murphy);", "    set.view(murphy, 74);",
              "    anim_speed = 1;", "    cycle.time(murphy, anim_speed);", "  }"]
           + down.split("\n")),
    ], 50)

    near = f"tx > {l1 - 26} && ty < 146"
    far = pr("Up there, at the top of the ladder. Walk over to its foot first.", "      ")
    r = said_if([["look"], ["look", "mill"]], """    if (wheel_turns) {
""" + pr("Water down the race, over the wheel, out through the pit to the river. The "
         "wheel turns as if it had only stopped to think.", "      ") + """    }
    else {
""" + pr("The mill's end wall and the big wheel, standing over a dry pit. A wooden race "
         "on a trestle runs from the wheel back to a dam; on the dam, the sluice gate "
         "and its crank; a ladder goes up. The river runs along the bottom of the bank.",
         "      ") + "    }\n")
    r += said_if([["look", "helm"], ["look", "water", "helm"]], """    if (wheel_turns) {
""" + pr("Sixteen buckets, filling at the top, emptying at the bottom, over and over. "
         "You could watch it all night. Murphy already is.", "      ") + """    }
    else {
""" + pr("The water wheel: oak, iron bands, sixteen buckets round the rim, every one of "
         "them empty. It hangs over its pit like a clock that has stopped.",
         "      ") + "    }\n")
    r += said_if([["look", "race"], ["look", "branches"], ["look", "leaves"]],
                 """    if (race_clear) {
""" + pr("The race: a trough of boards from the gate to the top of the wheel. Clear, "
         "end to end.", "      ") + """    }
    else {
""" + pr("The race: a trough of boards from the gate to the top of the wheel. Its mouth "
         "is jammed solid with branches and leaves. The first water down it would carry "
         "all that straight into the buckets.", "      ") + "    }\n")
    r += said_if([["look", "sluice"], ["look", "gate"], ["look", "crank"], ["look", "dam"]],
                 """    if (wheel_turns) {
""" + pr("The gate is up a hand's width and the pond is pouring quietly through it.",
         "      ") + """    }
    else {
      if (sluice_free) {
""" + pr("The sluice gate between its two posts, the screw shining with tallow. The "
         "crank will turn now.", "        ") + """      }
      else {
""" + pr("A stone-faced dam holds the mill pond. In it, between two posts, a wooden "
         "gate on a screw with a crank. Screw and crank are one colour: rust.",
         "        ") + "      }\n    }\n")
    r += looks({
        "water|pond": "The mill pond, behind the dam: dark, full, patient. All that "
                      "weight has been waiting for somebody to ask.",
        "river|bank": "The river, brown and quick after rain. The bank above it is "
                      "undercut. Keep your feet on the path.",
        "ladder": "A ladder up the face of the dam, to the sluice and the mouth of the "
                  "race.",
        "pit": "The stone pit under the wheel, and the tail race that takes the water "
               "back to the river.",
        "wall|window": "The mill's end wall, stone to the eaves. The wheel's axle goes "
                       "in through it to the works inside.",
        "trees|ivy": "Alders along the pond. The mill is named for them.",
        "reeds": "Reeds, at the river's edge. They have the sense to lean back from it.",
        "path|ground|grass": "A path along the foot of the wall to the ladder.",
    })
    r += said_if([["clear", "race"], ["clear", "branches"], ["get", "branches"],
                  ["remove", "branches"], ["pull", "branches"], ["clean", "race"],
                  ["clear"], ["remove", "leaves"], ["get", "leaves"], ["clear", "leaves"],
                  ["get", "pole"], ["remove", "pole"], ["clear", "sluice"],
                  ["throw", "branches"], ["push", "branches"]],
                 f"""    if (race_clear) {{
""" + pr("The race is clear already.", "      ") + f"""    }}
    else {{
      if ({near}) {{
        set(race_clear);
        """ + P("race", 3) + """
        cut_step = 10;
        wait_timer = 2;
      }
      else {
""" + far + "      }\n    }\n")
    r += said_if([["grease", "sluice"], ["grease", "crank"], ["grease", "gate"],
                  ["use", "grease"], ["use", "grease", "sluice"], ["use", "grease", "crank"],
                  ["put", "grease", "sluice"], ["put", "grease", "crank"],
                  ["use", "grease", "gate"], ["put", "grease", "gate"], ["grease"],
                  ["use", "pot"], ["put", "grease"], ["use", "pot", "crank"],
                  ["use", "pot", "sluice"]],
                 f"""    if (sluice_free) {{
""" + pr("It has had the whole pot. It is as greased as a sluice gets.", "      ") + f"""    }}
    else {{
      if (!has("pot of grease")) {{
""" + pr("With what? The screw wants grease, a lot of it. Mills keep such things; look "
         "inside.", "        ") + f"""      }}
      else {{
        if ({near}) {{
          set(sluice_free);
          drop("pot of grease");
          """ + P("grease", 2) + """
          cut_step = 20;
          wait_timer = 2;
        }
        else {
""" + far.replace("      ", "          ", 1) + "        }\n      }\n    }\n")
    r += said_if([["open", "sluice"], ["open", "gate"], ["turn", "crank"], ["use", "crank"],
                  ["raise", "gate"], ["lift", "gate"], ["raise", "sluice"], ["lift", "sluice"],
                  ["open", "dam"], ["start", "helm"], ["start", "mill"], ["turn", "helm"],
                  ["pull", "crank"], ["push", "crank"], ["open", "water"], ["turn", "sluice"],
                  ["open"], ["use", "sluice"], ["start", "water"], ["pull", "gate"],
                  ["turn", "gate"], ["open", "race"], ["fill", "race"]],
                 f"""    if (wheel_turns) {{
""" + pr("It is open exactly as far as it should be. Leave well alone.", "      ") + f"""    }}
    else {{
      if (!({near})) {{
""" + far.replace("      ", "        ", 1) + """      }
      else {
        if (!race_clear) {
""" + pr("Not with that nest of branches in the mouth of the race. The first water "
         "would carry the lot straight into the wheel. Clear it first.",
         "          ") + """        }
        else {
          if (!sluice_free) {
""" + pr("You climb up and throw your weight on the crank. Nothing. You hang from it. "
         "Nothing. Years of rust have made the screw and the gate one piece. It wants "
         "grease, and plenty.", "            ") + """          }
          else {
            if (!cog_fitted) {
""" + pr("Hand on the crank, you stop. Inside, the drive is still a tooth short: water "
         "now would only break more teeth. Mend the gear first.", "              ") + """            }
            else {
              if (!brake_off) {
                brake_tried = 1;
                cut_step = 30;
                wait_timer = 2;
              }
              else {
                cut_step = 50;
                wait_timer = 2;
              }
            }
          }
        }
      }
    }
""")
    r += reply([["close", "sluice"], ["close", "gate"], ["stop", "helm"], ["stop", "water"]],
               "Shut it again? You have spent a week learning what stopped looks like.")
    r += said_if([["climb", "ladder"], ["climb"], ["climb", "dam"], ["go", "ladder"]],
                 pr("You climb up and look. The pond, the gate, the screw, the mouth of the "
                    "race. Whatever you mean to do up here, say what.", "    "))
    r += reply([["drink", "water"], ["drink", "river"], ["drink"], ["fill", "bottle"],
                ["get", "water"]],
               "River water? You have read an ambulance log this week. The last clean "
               "water is in your bottle, and it has plans.")
    r += reply([["swim"], ["swim", "river"], ["cross", "river"], ["jump", "river"],
                ["enter", "river"], ["go", "river"]],
               "In that? It would carry you back to the city for nothing. Stay on the "
               "path.")
    r += reply([["climb", "helm"], ["turn", "helm", "mitchell"], ["push", "helm"],
                ["pull", "helm"]],
               "You set your shoulder to a spoke. The wheel weighs what a small car "
               "weighs and has the same opinion of being pushed. Water turns it, or "
               "nothing does.")
    r += reply([["talk", "murphy"], ["talk", "murphy", "rol"]],
               "Murphy looks at you, then at the wheel. He's waiting for the good part.",
               pre="murphy_with && ")
    hint = ([("!cog_fitted", "No use letting water in while the gear inside is a tooth "
                             "short. Into the mill first; the notes on the post."),
             ("!race_clear", "The mouth of the race is choked with branches. Walk to the "
                             "foot of the ladder and CLEAR THE RACE."),
             ("!sluice_free && !has(\"pot of grease\")", "The sluice screw is rusted "
                                                       "solid. There was a pot of grease "
                                                       "on the shelf in the mill."),
             ("!sluice_free", "GREASE THE SLUICE, from the foot of the ladder."),
             ("!brake_off", "Brake OFF before water, the notes said. The lever is inside "
                            "the mill."),
             ("!wheel_turns", "Everything is ready. Stand at the foot of the ladder and "
                              "OPEN THE SLUICE. Gently.")],
            "It turns. Back to the yard: the miller's house, the green door.")
    doc_ = ("Logic 42: the wheel, the race, the sluice (pic 42). o1 the wheel (view 150), "
            "o2 race, o3 fall, o4 pit water, o5 gate, o6 crank, o7 branches (view 151). "
            "clear race +3 (cut 10), grease sluice +2 (cut 20), open sluice: with the brake "
            "on the wheel holds (cut 30); else the wheel turns +8 (cut 50). The river: a "
            "warning, then ch6_death_river. Left -> 40.")
    return room(CH, 42, doc_, "#define wheel o1\n#define race o2\n#define fall o3\n"
                              "#define pitw o4\n#define gate o5\n#define crank o6\n"
                              "#define deb o7\n", init, cycle, r, hint=hint)


# ------------------------------------------------------------------ 43
def logic43():
    kx, ky = KS["basket"]
    c1, c2 = ch6.CUPB43
    init = enter(43, (154, 155), (5,)) \
        + obj("cup", 154, 0, *KS["cup"], cel=0, pri=8, draw=False) \
        + obj("blank", 154, 1, *KS["blanket"], pri=9, draw=False) \
        + obj("bask", 154, 2, kx, ky, cel=0) \
        + obj("fire", 154, 3, *KS["fire"], pri=9, cycle=True, speed=2, draw=False) \
        + obj("steam", 154, 4, *KS["steam"], pri=9, cycle=True, speed=3, draw=False) \
        + obj("photo", 154, 6, *KS["photo"], pri=11, draw=False) \
        + obj("inset", 155, 0, 48, 96, pri=15, draw=False) + """  if (ch6_cup_open) {
    if (has("dog bowl")) {
      set.cel(cup, 1);
    }
    draw(cup);
    stop.cycling(cup);
    if (!photo_seen) {
      draw(photo);
      stop.cycling(photo);
    }
  }
  if (ch6_bed_made) {
    set.cel(bask, 1);
  }
  else {
    draw(blank);
    stop.cycling(blank);
  }
  if (stove_lit) {
    draw(fire);
  }
  if (oats_cooked) {
    draw(steam);
  }
""" + ego_in({}, (76, 158)) + """  if (house_seen == 0) {
    house_seen = 1;
""" + pr("The miller's kitchen. Somebody left it tidy: a cold stove with wood stacked "
         "beside it, a cupboard, a chest, a basket, a table with a lamp, four chairs "
         "pushed in. A sheet of paper lies on the table under the lamp.", "    ") \
        + pr("Murphy goes round the room once, quickly, the way you check a house you "
             "used to live in.", "    ") + "  }\n"

    cycle = """if (cut_step == 0 && ty > 164) {
  new.room(40);
}
""" + seq([
        do("  draw(cup);\n  stop.cycling(cup);\n  sound(5, sound_done);", wait=5),
        do("  draw(photo);\n  stop.cycling(photo);", wait=5),
        do(pr("Plates, a jar, and on the bottom shelf an old enamel dog bowl. As the door "
              "swings, something that was tucked behind it slides out and flutters to the "
              "floor: a photograph.", "  ")),
    ], 10) + seq([
        do("  erase(photo);\n  draw(inset);\n  stop.cycling(inset);", wait=6),
        do(pr("A photograph, soft at the corners. The water wheel, in sunshine. Doctor "
              "Vale, some years younger.", "  ")),
        do(pr("Beside her stands Eli. Your neighbour from 3B, in a blue cardigan, holding "
              "a puppy up to the camera: black and tan, all ears and feet.", "  ")),
        do(pr("Murphy.", "  ")),
        do(pr("You look at the dog. He looks at the basket by the stove, and then at you.",
              "  ") + pr('"So that\'s how you knew the way."', "  ")),
        do("""  erase(inset);
  if (!photo_seen) {
    set(photo_seen);
    get("photo");
    """ + P("photo", 5) + """
  }""", wait=2),
        do(pr("He was here as a puppy. All those miles, he was not following you. He was "
              "coming back.", "  ")),
    ], 20) + seq([
        do("  draw(fire);\n  sound(4, sound_done);", wait=8),
        do(pr("Kindling from the stack, a match, a held breath. The stove catches, ticks, "
              "and begins to give the room back its corners. Fire: the one utility that "
              "still takes new customers.", "  ")),
    ], 40) + seq([
        do("  draw(steam);", wait=8),
        do(pr("The last of the clean water, the oats from the tin, the pot. You stir "
              "with a wooden spoon that has done this before. It thickens. It smells "
              "like a morning from a long time ago.", "  ")),
    ], 50) + seq([
        do("  erase(blank);\n  set.cel(bask, 1);", wait=6),
        do(pr("The blanket from the chest, folded twice into the old basket by the "
              "stove. Murphy watches every fold. It isn't the first time that basket has "
              "been his: he steps in, turns round three times, and steps out again to "
              "see about supper.", "  ")),
    ], 60)

    near_cup = f"tx > {c1 - 34}"
    r = reply([["look"], ["look", "kitchen"], ["look", "room"], ["look", "cottage"]],
              "A kitchen for one miller: white walls, dark beams, a window with checked "
              "curtains. An iron stove on the left, firewood beside it and a basket; a "
              "shelf, a chest and a tall cupboard on the right; in the middle the table, "
              "the lamp, four chairs. The door is behind you.")
    r += said_if([["open", "cabinet"], ["look", "cabinet"], ["search", "cabinet"],
                  ["open", "cabinet", "door"]],
                 f"""    if (ch6_cup_open) {{
      if (has("dog bowl")) {{
""" + pr("Plates, a jar, a shelf where a bowl stood.", "        ") + f"""      }}
      else {{
""" + pr("Plates, a jar, and an enamel dog bowl on the bottom shelf.", "        ") + f"""      }}
    }}
    else {{
      if ({near_cup}) {{
        set(ch6_cup_open);
        cut_step = 10;
        wait_timer = 2;
      }}
      else {{
""" + pr("A tall cupboard against the right-hand wall, doors shut. Go and open it.",
         "        ") + "      }\n    }\n")
    r += said_if([["get", "bowl"], ["get", "dog", "bowl"], ["look", "bowl"]],
                 f"""    if (has("dog bowl")) {{
      inv_item = 38;
      call(89);
    }}
    else {{
      if (!ch6_cup_open) {{
""" + pr("You see no bowl. Kitchens keep such things in cupboards.", "        ") + f"""      }}
      else {{
        if ({near_cup}) {{
          set.cel(cup, 1);
          get("dog bowl");
          """ + P("bowl", 2) + """
""" + pr("An enamel dog bowl, white, blue rim, chipped. Somebody kept it on the bottom "
         "shelf, where a dog could see it. You take it out. Murphy's tail starts before "
         "the bowl is clear of the cupboard.", "          ") + """        }
        else {
""" + pr("It is in the cupboard, over on the right.", "          ") + "        }\n      }\n    }\n")
    r += said_if([["get", "poster"], ["look", "poster"], ["read", "poster"]],
                 """    if (!ch6_cup_open) {
""" + pr("You see no photograph here.", "      ") + """    }
    else {
      cut_step = 20;
      wait_timer = 2;
    }
""")
    r += said_if([["get", "matches"], ["look", "matches"]], """    if (has("matches")) {
""" + pr("A box of kitchen matches. Eleven left. You counted.", "      ") + """    }
    else {
      get("matches");
""" + pr("On the shelf, between the jars: a box of matches, dry. You take it. Seven days "
         "ago you would have looked for the switch.", "      ") + "    }\n")
    r += said_if([["lamp", "stove"], ["lamp", "fire"], ["start", "fire"], ["start", "stove"],
                  ["use", "matches"], ["use", "matches", "stove"], ["lamp", "firewood"],
                  ["put", "firewood", "stove"], ["lamp", "stove", "matches"],
                  ["make", "fire"], ["use", "stove"], ["use", "matches", "firewood"],
                  ["lamp", "fire", "matches"], ["open", "stove"], ["use", "firewood"],
                  ["get", "firewood"], ["put", "firewood"]],
                 """    if (stove_lit) {
""" + pr("It is burning well. It needs nothing from you but admiration.", "      ") + """    }
    else {
      if (!has("matches")) {
""" + pr("There is wood, there is kindling, there is a stove. There is no fire in your "
         "pockets. Kitchens keep matches somewhere dry: a shelf, usually.",
         "        ") + """      }
      else {
        set(stove_lit);
        """ + P("stove", 2) + """
        cut_step = 40;
        wait_timer = 2;
      }
    }
""")
    r += said_if([["cook", "oats"], ["cook"], ["make", "oats"], ["put", "oats", "pot"],
                  ["put", "oats"], ["use", "oats"], ["cook", "oats", "water"],
                  ["put", "water", "pot"], ["use", "pot"], ["put", "oats", "stove"],
                  ["make", "kibble"], ["cook", "kibble"], ["use", "oats", "pot"],
                  ["put", "oats", "water", "pot"], ["fill", "pot"], ["cook", "water"],
                  ["use", "water", "oats"], ["put", "water"]],
                 """    if (oats_cooked) {
""" + pr("It is done, and keeping warm.", "      ") + """    }
    else {
      if (!stove_lit) {
""" + pr("Oats, water, a pot: everything but heat. The stove is stone cold.",
         "        ") + """      }
      else {
        set(oats_cooked);
        drop(33);
        """ + P("oats", 3) + """
        cut_step = 50;
        wait_timer = 2;
      }
    }
""")
    r += said_if([["make", "bed"], ["put", "blanket", "basket"], ["put", "blanket"],
                  ["get", "blanket"], ["get", "basket"], ["use", "blanket"],
                  ["use", "basket"], ["make", "bed", "murphy"], ["use", "blanket", "basket"],
                  ["make", "basket"], ["give", "blanket", "murphy"], ["open", "chest"],
                  ["give", "basket", "murphy"], ["put", "blanket", "murphy"]],
                 """    if (ch6_bed_made) {
""" + pr("Murphy's bed is made. It is the best bed in the house, and he knows whose it "
         "is.", "      ") + """    }
    else {
      set(ch6_bed_made);
      """ + P("bed", 3) + """
      cut_step = 60;
      wait_timer = 2;
    }
""")
    r += said_if([["read", "message"], ["look", "message"], ["read", "paper"],
                  ["look", "paper"], ["get", "message"], ["get", "paper"], ["read", "letter"],
                  ["look", "letter"]],
                 pr("A sheet from a prescription pad, held down by the lamp. Doctor Vale's "
                    "handwriting, the same as on the label of the key: \"Can you mill for "
                    "the families downriver?\"", "    ")
                 + pr("That is all. No please, no signature. She was sure enough of the "
                      "answer to save the ink.", "    ") + "    set(message_read);\n")
    r += said_if([["kibble", "murphy"], ["give", "kibble", "murphy"], ["put", "kibble", "bowl"],
                  ["fill", "bowl"], ["give", "dog", "kibble", "murphy"], ["kibble"],
                  ["put", "kibble"], ["use", "kibble"], ["give", "kibble"],
                  ["use", "bowl"], ["put", "bowl"], ["give", "bowl", "murphy"],
                  ["put", "dog", "kibble", "bowl"], ["eat"], ["eat", "oats"],
                  ["eat", "kibble"], ["give", "oats", "murphy"], ["sit"], ["sit", "chair"],
                  ["sit", "table"], ["put", "bowl", "floor"], ["eat", "bread"]],
                 """    if (!has("dog bowl")) {
""" + pr("Supper. For Murphy first: but out of what? He has eaten off pavements all "
         "week. Tonight he gets a bowl, if this kitchen has one.", "      ") + """    }
    else {
      if (!photo_seen) {
""" + pr("In a moment. The photograph that fell out of the cupboard is still lying on "
         "the floor.", "        ") + """      }
      else {
        if (!oats_cooked) {
""" + pr("Murphy first, fair enough. But get your own supper on the fire as well, or "
         "you will be eyeing his.", "          ") + """        }
        else {
          if (!ch6_bed_made) {
""" + pr("Nearly. He has slept on concrete and under a boat. Make him a proper bed "
         "before you both sit down: there is a basket by the stove.",
         "            ") + """          }
          else {
            set(murphy_fed);
            new.room(44);
          }
        }
      }
    }
""")
    r += looks({
        "stove|fire|pot": "A black iron stove with a pot on top and a pipe up through "
                          "the ceiling.",
        "firewood|wood": "Split logs and kindling, stacked by somebody who liked it "
                         "square.",
        "basket|bed": "A wicker dog basket by the stove, the rim chewed in one place. By "
                      "small teeth, a long time ago.",
        "blanket|chest": "A blanket chest under the shelf; a blue wool blanket, or the "
                         "place where it lay.",
        "chair|chairs": "Four chairs round the table. Nobody has sat on them for a "
                        "while. They have the look of furniture that is waiting.",
        "lamp": "An oil lamp on the table, a little oil left in it.",
        "window|curtains": "Checked curtains, and the evening going down behind the "
                           "alders. From outside comes a sound you made: the wheel.",
        "jar": "Two jars on the shelf, and a box of matches between them, or the gap "
               "where it was.",
        "shelf|table": "The table: four chairs, the lamp, and a sheet of paper under it. "
                       "The shelf over the chest: two jars and a box of matches.",
        "rug|door": "A rag rug, and the door back to the yard.",
        "floor|wall": "Stone flags, white plaster, beams you will learn to duck.",
    })
    r += reply([["talk", "murphy"], ["talk", "murphy", "rol"]],
               "Murphy looks from you to the pot and back. He has made his point.",
               pre="murphy_with && ")
    hint = ([("!ch6_cup_open", "A dog needs a bowl and a kitchen has a cupboard. Walk over "
                           "and OPEN THE CUPBOARD."),
             ("!photo_seen", "Something fell out of the cupboard. LOOK AT THE PHOTO."),
             ("!has(\"dog bowl\")", "The bowl is still in the cupboard. GET THE BOWL."),
             ("!stove_lit && !has(\"matches\")", "A stove, wood, no fire. GET THE MATCHES "
                                               "from the shelf."),
             ("!stove_lit", "LIGHT THE STOVE."),
             ("!oats_cooked", "The oats from the allotment, the last clean water, a pot "
                              "on a hot stove: COOK THE OATS."),
             ("!ch6_bed_made", "Murphy needs somewhere to sleep. The basket by the stove, "
                           "the blanket on the chest: MAKE A BED."),
             ("!message_read", "There is a sheet of paper on the table. READ THE "
                               "MESSAGE. Then FEED MURPHY.")],
            "Everything is ready. FEED MURPHY, and sit down.")
    doc_ = ("Logic 43: the miller's kitchen (pic 43; view 154). open cupboard (cut 10: the "
            "photograph falls), get bowl +2, look photo +5 (cut 20, the close-up view 155), "
            "get matches, light stove +2 (cut 40), cook oats +3 (cut 50), make bed +3 (cut "
            "60), read message, feed murphy -> 44. Bottom -> 40.")
    return room(CH, 43, doc_, "#define cup o1\n#define blank o2\n#define bask o3\n"
                              "#define fire o4\n#define steam o5\n#define photo o7\n"
                              "#define inset o8\n", init, cycle, r, hint=hint,
                solids=[(None, kx, 20, ky)])


# ------------------------------------------------------------ 44 and 45
def evening_objs():
    """The kitchen by lamplight as films 44 and 45 stage it."""
    sx, sy = ch6.SEAT44
    return (obj("mitch", 157, 0, sx, sy, cel=0, pri=13)
            + obj("bask", 154, 2, *KS["basket"], cel=1)
            + obj("fire", 154, 3, *KS["fire"], pri=9, cycle=True, speed=2)
            + obj("steam", 154, 4, *KS["steam"], pri=9, cycle=True, speed=3)
            + obj("flame", 154, 7, *KS["flame"], pri=14, cycle=True, speed=3)
            + obj("bowl", 154, 5, *ch6.BOWL44, cel=1, pri=14))


EVENING_DEFS = ("#define mitch o1\n#define bask o2\n#define fire o3\n#define steam o4\n"
                "#define flame o5\n#define bowl o6\n#define mur o7\n#define kib o8\n"
                "#define inset o9\n")


def logic44():
    mx, my = ch6.MURPHY44
    sx, sy = ch6.SEAT44
    seat = ch6_figs.view_seated()[0][0]
    shoe_x = sx + seat.w - 5
    init = film_in(44, (154, 155, 156, 157, 74), (5,)) + evening_objs() \
        + obj("mur", 156, 1, mx, my, pri=14, cycle=True, speed=4) \
        + obj("kib", 154, 8, shoe_x + 1, sy - 1, pri=15, draw=False) \
        + obj("inset", 155, 1, 48, 92, pri=15, draw=False)
    lst = [
        sub("", "Evening. Oats for one, kibble for the other. The stove ticks. Outside, "
                "the wheel goes round."),
        sub("", "It isn't much. It is the best meal you have had since the lights went "
                "out."),
        do([CLEAR_SUB, "  set.cel(mitch, 1);"], wait=14),
        do(["  set.cel(mitch, 0);"], wait=10),
        do(["  set.view(mur, 74);", "  set.loop(mur, 0);", "  anim_speed = 2;",
            "  cycle.time(mur, anim_speed);", "  set.priority(mur, 14);"]
           + move("mur", shoe_x + 4, sy + 6, 1).split("\n")
           + sub("", "Murphy takes a mouthful. Then he stops, picks out one piece, and "
                     "carries it across the floor.")),
        (do(["  set.view(mur, 156);", "  set.loop(mur, 0);", "  set.cel(mur, 0);",
             "  stop.cycling(mur);", "  draw(kib);", "  stop.cycling(kib);"], wait=10),
         "isset(move_done)"),
        do(["  draw(inset);", "  stop.cycling(inset);"]
           + sub("", "He lays it on your shoe. One piece. Carefully. And sits down to see "
                     "what you will do.")),
        do([CLEAR_SUB], wait=22),
        sub("", "You find that you are smiling. You had wondered whether that still "
                "worked."),
        do(["  erase(inset);", "  anim_speed = 6;", "  cycle.time(mur, anim_speed);",
            "  start.cycling(mur);"]
           + sub("", "For the first time in seven days, you both feel safe.")),
        sub("", "On the table lies Doctor Vale's message. 'Can you mill for the families "
                "downriver?'"),
        sub("", "You look at the chairs round the table. Four. Three of them empty."),
        sub("", "You could do more here than keep one man and one dog alive."),
        do([CLEAR_SUB], wait=6),
    ]
    return film(CH, 44, "Logic 44: film, the kitchen by lamplight (pic 44). Mitchell on the "
                        "table's chair (view 157), Murphy at his bowl (view 156), one piece "
                        "of kibble on the shoe (view 154 loop 8; the close-up view 155 loop "
                        "1). Safe. The message, the empty chairs -> 45.",
                EVENING_DEFS, init, lst, nxt=45)


def logic45():
    sx, sy = ch6.SEAT44
    seat = ch6_figs.view_seated()[0][0]
    shoe_x = sx + seat.w - 5
    init = closeup_in(44, (154, 156, 157)) + evening_objs() \
        + obj("mur", 156, 0, shoe_x + 4, sy + 6, pri=14, cycle=True, speed=6) + """  cut_step = 1;
  wait_timer = 8;
"""
    cycle = """if (cut_step == 1 && wait_timer == 0) {
""" + pr("Tomorrow there is a mill to run. The question is who for. Two answers keep "
         "you awake, and you can't find anything wrong with either.") \
        + pr("TRADE: keep the mill going and grind for anybody who brings grain, in "
             "return for their help. Or SHARE: open this kitchen, with Doctor Vale and "
             "Ana if they will come, and lay the table for whoever needs it.") + """  cut_step = 0;
  accept.input();     // the prompt comes back under the picture
}
if (cut_step == 5 && wait_timer == 0) {
  if (ending_b) {
    new.room(47);
  }
  else {
    new.room(46);
  }
}
"""
    choose_a = """    if (!chosen) {
      set(chosen);
      """ + P("choice", 3) + """
    }
    reset(ending_b);
""" + pr("The mill, then. Keep it turning, grind what people bring, and ask for hands "
         "in return: for the roof, for the garden, for everything you don't know yet. "
         "You fold Doctor Vale's message into your pocket. Yes.", "    ") + """    clear.lines(22, 24, 0);
    cut_step = 5;
    wait_timer = 3;
"""
    choose_b = """    if (!chosen) {
      set(chosen);
      """ + P("choice", 3) + """
    }
    set(ending_b);
""" + pr("The table, then. Four chairs is a start. You will send word up the hill to "
         "Doctor Vale and down the river to Ana: a kitchen, at the mill, for anybody. "
         "You fold the message into your pocket. Yes.", "    ") + """    clear.lines(22, 24, 0);
    cut_step = 5;
    wait_timer = 3;
"""
    r = said_if([["trade"], ["trade", "rol"], ["keep", "mill"], ["keep", "rol"], ["grind"],
                 ["grind", "rol"], ["home"], ["use", "mill"], ["fix", "roof"],
                 ["get", "mill"], ["mill"], ["plant", "seeds"], ["plant"], ["anyword", "trade"],
                 ["talk", "families"], ["talk", "families", "rol"], ["keep"]], choose_a)
    r += said_if([["share"], ["share", "rol"], ["kitchen"], ["open", "kitchen"],
                  ["make", "kitchen"], ["talk", "vale"], ["talk", "vale", "rol"],
                  ["talk", "ana"], ["talk", "ana", "rol"], ["talk", "doctor"],
                  ["cook", "rol"], ["cook"], ["use", "table"], ["anyword", "share"],
                  ["give", "kibble", "rol"], ["share", "table"], ["start", "kitchen"],
                  ["talk", "doctor", "rol"]], choose_b)
    r += reply([["look"], ["look", "kitchen"], ["look", "room"]],
               "The kitchen by lamplight. The stove, the dog, the table, the message. "
               "Four chairs. TRADE or SHARE: the mill can do either. Only you can't do "
               "nothing.")
    r += reply([["help", "families"]],
               "You will. Both answers do that; the question is how: TRADE, or SHARE.")
    r += reply([["look", "stove"], ["look", "fire"]],
               "The stove ticks as it cools. Somebody will have to split more wood: "
               "somebody, or a few somebodies.")
    r += reply([["look", "window"]],
               "Black glass and a few stars. Under them the wheel goes round.")
    r += reply([["look", "chair"], ["look", "chairs"], ["look", "table"], ["sit"]],
               "Four chairs, three empty. You count them twice. Chairs want people the "
               "way a wheel wants water.")
    r += reply([["read", "message"], ["look", "message"], ["look", "paper"], ["read", "paper"],
                ["read", "letter"]],
               "\"Can you mill for the families downriver?\" Yes. That was never the "
               "question. The question is how: TRADE, or SHARE.")
    r += reply([["look", "murphy"], ["talk", "murphy"], ["pet", "murphy"]],
               "Murphy has finished both suppers' worth of thinking and is asleep with "
               "one eye. Whatever you decide, he is in favour.")
    r += reply([["look", "shoe"], ["get", "kibble"], ["eat", "kibble"], ["look", "kibble"]],
               "One piece of kibble, on your shoe. You leave it exactly where it is. "
               "Some things are not for eating.")
    r += reply([["wait"], ["sleep"], ["no"], ["yes"], ["leave"], ["go"]],
               "Not yet. Decide first, then sleep: TRADE, or SHARE. Neither is wrong.")
    hint = ([], "Both answers are right; pick the one you would want to live in. TRADE: "
                "the mill grinds for whoever brings grain and gets help in return. "
                "SHARE: a common kitchen here with Doctor Vale and Ana. Type TRADE or "
                "SHARE.")
    r += said_if(HINT_FORMS, pr(hint[1], "    "))
    return closeup(CH, 45, "Logic 45: the choice, typed, at the table (pic 44). TRADE (keep "
                           "the mill: ending A, room 46) or SHARE (the common kitchen: "
                           "ending B, room 47): +3 either way.",
                   EVENING_DEFS, init, cycle, r)


# ------------------------------------------------------------------ 46
def mill_film_objs():
    return (obj("wheel", 150, 0, *W40, cel=0, cycle=True, speed=3, draw=False)
            + obj("race", 151, 8, *WS["race40"], pri=10, cycle=True, speed=2, draw=False)
            + obj("pitw", 151, 9, *WS["pit40"], pri=11, cycle=True, speed=3, draw=False))


MILL_DRAW = ["  draw(wheel);", "  draw(race);", "  draw(pitw);"]


def card_then(pic, extra):
    """Film step: the card goes, the picture comes, the objects are drawn."""
    return do([CLEAR_SUB] + repic(pic).rstrip("\n").split("\n") + extra, wait=10)


def logic46():
    rx, ry = ch6.ROOFER46
    lx, ly = ch6.LADMAN46
    md1, _ = ch6.MILL_DOOR
    init = film_in(246, (150, 151, 161, 162, 164, 1, 74, 156), (54, 5), wait=45) \
        + mill_film_objs() \
        + obj("roofer", 164, 0, rx, ry, pri=14, cycle=True, speed=5, draw=False) \
        + obj("ladman", 164, 1, lx, ly, pri=14, cycle=True, speed=7, draw=False) \
        + obj("farmer", 161, 1, 0, 150, cycle=True, speed=3, draw=False) \
        + obj("mitch", 1, 2, md1 + 16, 134, cel=0, draw=False) \
        + obj("mur", 74, 0, md1 + 30, 136, cel=0, draw=False) \
        + obj("woman", 162, 0, 150, 156, cycle=True, speed=3, draw=False)
    lst = [
        card_then(46, MILL_DRAW + ["  draw(roofer);", "  draw(ladman);", "  draw(mitch);",
                                   "  stop.cycling(mitch);", "  draw(mur);",
                                   "  stop.cycling(mur);", "  sound(54, sound_done);"]),
        sub("", "You keep the mill. The news goes down the river faster than the water "
                "does."),
        do(["  draw(farmer);"] + move("farmer", 44, 150, 1).split("\n")
           + ["  sound(54, sound_done);"]
           + sub("", "They come with grain. They stay to help: slates, a ladder, two men "
                     "who know roofs.")),
        (do(["  stop.cycling(farmer);", "  set.loop(farmer, 0);", "  draw(woman);"]
            + move("woman", 112, 152, 1, "move2_done").split("\n")
            + ["  sound(54, sound_done);"]
            + sub("", "Farmers bring wheat and oats. Others bring tools, clean water, "
                      "seed.")), "isset(move_done)"),
        (do(["  stop.cycling(woman);"]
            + sub("", "You grind. They mend. Nobody writes any of it down, and "
                      "everybody remembers.")), "isset(move2_done)"),
        do([CLEAR_SUB, "  erase(roofer);", "  erase(ladman);", "  erase(farmer);",
            "  erase(woman);"] + repic(146).rstrip("\n").split("\n")
           + ["  reposition.to(mitch, 64, 150);", "  load.view(156);", "  set.view(mur, 156);",
              "  set.loop(mur, 0);", "  set.cel(mur, 0);", "  reposition.to(mur, 82, 152);"],
           wait=12),
        sub("", "You dig a garden behind the house and sow the seeds from the "
                "allotments. Two for every one you took."),
        sub("", "Some of them even come up. You learn what a week of rain is for."),
        sub("", "Alder Mill becomes a small place where things change hands: flour, "
                "eggs, nails, news. A place called home."),
        do([CLEAR_SUB], wait=8),
    ]
    return film(CH, 46, "Logic 46: film, ending A 'A Place Called Home'. Pic 246 the card, "
                        "pic 46 the roof mended together (view 164 the men on the roof, "
                        "161 the farmer, 162 the woman), pic 146 the garden -> 48.",
                "#define wheel o1\n#define race o2\n#define pitw o3\n#define roofer o4\n"
                "#define ladman o5\n#define farmer o6\n#define mitch o7\n#define mur o8\n"
                "#define woman o9\n", init, lst, nxt=48)


# ------------------------------------------------------------------ 47
def logic47():
    vx, vy = ch6.VALE47
    ax, ay = ch6.ANA47
    (c1x, c1y), (c2x, c2y) = ch6.CANDLES147
    init = film_in(247, (154, 159, 160, 1, 74), (5,), wait=45) \
        + obj("mitch", 1, 2, 72, 152, cel=0, draw=False) \
        + obj("mur", 74, 0, 90, 154, cel=0, draw=False) \
        + obj("vale", 159, 2, 40, 167, cycle=True, speed=3, draw=False) \
        + obj("ana", 160, 2, 104, 167, cycle=True, speed=3, draw=False) \
        + obj("cand1", 154, 9, c1x, c1y - 1, pri=15, cycle=True, speed=3, draw=False) \
        + obj("cand2", 154, 9, c2x, c2y - 1, pri=15, cycle=True, speed=4, draw=False)
    lst = [
        card_then(47, ["  draw(mitch);", "  stop.cycling(mitch);", "  draw(mur);",
                       "  stop.cycling(mur);"]),
        sub("", "You send word up the hill and down the river: a kitchen, at Alder Mill. "
                "For anybody."),
        do(["  draw(vale);"] + move("vale", vx, vy, 1).split("\n")
           + sub("", "Doctor Vale is the first up the path, with a sack of grain on her "
                     "shoulder.")),
        (do(["  set.loop(vale, 0);", "  anim_speed = 6;", "  cycle.time(vale, anim_speed);"]
            + sub("VALE", "First sack of the year. All it costs you is supper.")), "isset(move_done)"),
        do(["  stop.cycling(vale);", "  set.cel(vale, 0);", "  draw(ana);"]
           + move("ana", ax, ay, 1).split("\n")
           + sub("", "And behind her, from the river road, somebody you last saw at a "
                     "water tanker in the north harbour.")),
        (do(["  set.loop(ana, 0);", "  anim_speed = 6;", "  cycle.time(ana, anim_speed);"]
            + sub("ANA", "Twelve bowls. Don't ask. We are going to need more bowls.")),
         "isset(move_done)"),
        do(["  stop.cycling(ana);", "  set.cel(ana, 0);"]
           + sub("", "People bring what they have: food, water, a vet's hands, a nurse's. Everybody gives what they can.")),
        do([CLEAR_SUB, "  erase(mitch);", "  erase(vale);", "  erase(ana);"]
           + repic(147).rstrip("\n").split("\n")
           + ["  draw(cand1);", "  draw(cand2);", "  reposition.to(mur, 4, 166);",
              "  set.priority(mur, 15);", "  anim_speed = 2;", "  cycle.time(mur, anim_speed);"]
           + move("mur", 140, 166, 1).split("\n"), wait=12),
        sub("", "By winter there are twenty chairs round the table. Some of them are "
                "boxes. Nobody minds."),
        sub("", "Murphy knows every one of them by now. He knows best the ones who drop "
                "things."),
        (sub("", "A seat at the table. It turns out that was the thing in short supply."),
         "isset(move_done)"),
        do([CLEAR_SUB, "  stop.cycling(mur);"], wait=8),
    ]
    return film(CH, 47, "Logic 47: film, ending B 'A Seat at the Table'. Pic 247 the card, "
                        "pic 47 the kitchen by day: Doctor Vale (view 159) brings the first "
                        "sack, Ana (view 160) twelve bowls; pic 147 by winter, twenty "
                        "chairs, Murphy goes along them -> 48.",
                "#define mitch o1\n#define mur o2\n#define vale o3\n#define ana o4\n"
                "#define cand1 o5\n#define cand2 o6\n", init, lst, nxt=48)


# ------------------------------------------------------------------ 48
def logic48():
    mx, my = ch6.MITCH48
    ux, uy = ch6.MURPH48
    md1, _ = ch6.MILL_DOOR
    smx, smy = ch6.SMOKE40
    ox, oy = ch6.OVEN48
    init = film_in(248, (150, 151, 156, 158, 159, 160, 163, 165, 74), (52, 5), wait=50) \
        + mill_film_objs() \
        + obj("mitch", 158, 2, mx, my, cel=0, draw=False) \
        + obj("mur", 156, 0, ux, uy, cel=0, draw=False) \
        + obj("smoke", 163, 0, smx - 4, smy, pri=14, cycle=True, speed=4, draw=False) \
        + obj("smoke2", 163, 0, ox - 2, oy, pri=14, cycle=True, speed=5, draw=False) \
        + obj("hoe", 165, 0, 18, 160, pri=15, cycle=True, speed=7, draw=False) \
        + obj("dig", 165, 1, 126, 162, pri=15, cycle=True, speed=9, draw=False) \
        + obj("vale", 159, 0, 34, 132, cel=0, draw=False) \
        + obj("ana", 160, 0, 112, 134, cel=0, draw=False)
    lst = [
        card_then(48, MILL_DRAW + ["  draw(mitch);", "  stop.cycling(mitch);", "  draw(mur);",
                                   "  stop.cycling(mur);", "  draw(smoke);", "  draw(smoke2);",
                                   "  draw(hoe);", "  draw(dig);", "  draw(vale);",
                                   "  stop.cycling(vale);", "  draw(ana);",
                                   "  stop.cycling(ana);"]),
        sub("", "Three months have gone by. The power never came back."),
        sub("", "The big cities are mostly silent. A great many people are gone. Everywhere, small groups start again."),
        sub("", "At Alder Mill the wheel turns. Smoke from the chimney, bread baking, people on the land. Laughter."),
        sub("", "You stand in front of the mill. A beard, a coat gone at the elbows, hands that have learned to work."),
        sub("", "You think of a morning when your biggest problem was a half-fried egg."),
        do([CLEAR_SUB, "  sound(52, sound_done);"], wait=14),
        do(["  set.loop(mur, 3);", "  anim_speed = 3;", "  cycle.time(mur, anim_speed);",
            "  start.cycling(mur);"] + sub("", "Two short notes. Murphy is on his feet.")),
        sub("MITCHELL", "Come on, Murph. We've got work to do."),
        do([CLEAR_SUB, "  release.loop(mur);", "  set.view(mur, 74);", "  set.loop(mur, 3);",
            "  fix.loop(mur);", "  anim_speed = 1;", "  cycle.time(mur, anim_speed);",
            "  set.loop(mitch, 3);", "  anim_speed = 1;", "  cycle.time(mitch, anim_speed);"]
           + move("mitch", md1 + 1, 124, 1).split("\n")
           + move("mur", md1 + 14, 126, 1, "move2_done").split("\n")),
        (do(["  erase(mitch);", "  erase(mur);", "  sound(5, sound_done);"], wait=16),
         "isset(move_done) && isset(move2_done)"),
        do(["  erase(vale);", "  erase(ana);", "  erase(hoe);", "  erase(dig);"]
           + repic(148).rstrip("\n").split("\n"), wait=26),
        do(["  erase(smoke);", "  erase(smoke2);"], wait=8),
    ]
    return film(CH, 48, "Logic 48: film, the epilogue DAY 90. Pic 248 the card, pic 48 the "
                        "mill at work: the wheel, smoke (view 163), people on the land "
                        "(165), Doctor Vale and Ana, Mitchell with three months of beard "
                        "(view 158), Murphy (156). Two short notes (sound 52); they walk "
                        "to the mill; pic 148 the same going dark -> 49.",
                "#define wheel o1\n#define race o2\n#define pitw o3\n#define mitch o4\n"
                "#define mur o5\n#define smoke o6\n#define smoke2 o7\n#define hoe o8\n"
                "#define dig o9\n#define vale o10\n#define ana o11\n", init, lst, nxt=49)


# ------------------------------------------------------------------ 49
def logic49():
    wx, wy = ch6.wheel_spot(ch6.WHEEL49)
    init = film_in(49, (150,), (53,), wait=20) \
        + obj("wheel", 150, 0, wx, wy, cel=0, pri=14, cycle=True, speed=5)
    lst = [
        do(["  sound(53, sound_done);"], wait=60),
        do(["  set.text.attribute(15, 0);",
            '  display(22, 7, "You scored %v3 of %v7 points.");',
            "  set.text.attribute(14, 0);",
            '  display(23, 5, "Thank you for playing BLACKOUT.");',
            "  set.text.attribute(7, 0);",
            '  display(24, 1, "Esc: the menu (restore, restart, quit)");',
            "  set.text.attribute(15, 0);"]),
    ]
    return film(CH, 49, "Logic 49: the end card (pic 49): 'The grid never came back. The "
                        "mill did. BLACKOUT', the wheel (view 150) turning in the dark, the "
                        "end tune (sound 53), the score. The game stays here (no "
                        "new.room): restore, restart or quit from the menu.",
                "#define wheel o1\n", init, lst, nxt=None)


def logics():
    return {40: logic40(), 41: logic41(), 42: logic42(), 43: logic43(), 44: logic44(),
            45: logic45(), 46: logic46(), 47: logic47(), 48: logic48(), 49: logic49()}
