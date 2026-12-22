"""Blackout, chapter 4: Day 5, "A Little Kindness" (rooms 28-33, 35 points).

28 the practice on the hill at sunrise (the day's title card first, pic
   128). KNOCK: Doctor Vale opens. The door -> 29.
29 the treatment room: Vale behind the table. Bottom -> 28, the YARD door
   -> 30, the PRIVATE door -> 32 (the kitchen; only once the work is done).
30 the yard: the rain barrel, the hand pump, the bucket on the fence
   post. The back door -> 29, the right edge -> 31.
31 the kennels and the goat pen. Left edge -> 30.
32 the kitchen in the evening. Bottom -> 29; with the key: the night -> 33.
33 film: the morning after (pic 28), then the valley (pic 33) -> 34.

The chain (35 points):
  28: knock                                                    +2
  29: put murphy on table (the sling comes off: murphy_carried
      off, ego view 1)                                         +3
      hold murphy / talk to him (the thorn comes out:
      murphy_hurt off)                                         +5
      give kit to vale (half the first aid kit; he keeps it)   +4
      make bed / put jacket on floor (Murphy sleeps on it for
      the rest of the chapter)                                 +2
  30: get bucket (the fence post)                              +1
      fill bucket from barrel, pour water in pump (priming)    +3
      put bucket under spout, pump                             +3
  31: water dogs                                               +2
      (30: pump another bucket) water goats                    +2
      feed goats (the hay)                                     +2
      calm the grey dog: sit / talk / wait, twice; the second
      time only works once the dogs have water                 +3
  32: talk vale (bread, dog food), talk vale (Alder Mill; the
      key on the table), get key                               +3
      talk vale / sleep / leave -> 33.
Death: death_barrel (30: drinking the rain barrel's water; a warning
first; never on the tour).
Objects: 28: o1 the open door, o2 Vale. 29: o1 Vale, o2 Murphy on the
table, o3 Murphy asleep on the jacket. 30: o1 the pump handle, o2 the
water, o3 the bucket. 31: o1 the grey dog, o2/o3 the goats, o4/o5 water
in the troughs. 32: o1 Vale, o2 the candle flame, o3 the bread, o4 the
key. 33: o1 the door, o2 Vale, o3 Mitchell, o4 Murphy.
"""
import os
import sys

TOOLS = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [TOOLS, os.path.join(TOOLS, "..", "art")]
from genlib import *        # noqa: E402,F401,F403
import genlib               # noqa: E402

CH = 4
P = lambda key, n: pts(CH, key, n)      # noqa: E731

genlib.COL["VALE"] = 11

DEFINES = """
#define day5_seen           f185  // the title card and the first look
#define vale_met            f186  // she has opened the door
#define on_table            f187  // Murphy lies on the examination table
#define paw_done            f188  // the thorn is out
#define kit_given           f189  // half the first aid kit: the paw is dressed
#define bed_made            f190  // Murphy sleeps on Mitchell's jacket
#define bucket_got          f191
#define pump_primed         f192
#define pumped_once         f193  // the first full bucket
#define dogs_watered        f194
#define goats_watered       f195
#define goats_fed           f196
#define shy_calm            f197  // the grey dog trusts him
#define bread_got           f198
#define mill_told           f199  // Vale has told about Alder Mill: the key lies on the table
#define bucket_w            v160  // 0 empty, 1 barrel water, 2 clean water
#define bucket_at           v161  // 1: it stands under the spout
#define barrel_warn         v162
#define seen29              v163
#define seen30              v164
#define seen31              v165
#define seen32              v166
#define shy_n               v167  // how long he has sat with the grey dog
#define chores_told         v168  // 1: Vale has called him in (all the work done)
#define pump_tried          v169
"""

WORDS = {
    0: "first rain softly gently slowly quietly him them here there again more private grey gray question",
    74: "lay",
    266: "jars",
    327: "pail",
    1022: "rest nap",
    820: "vale doctor vet woman lady doc",
    821: "thorn splinter",
    822: "paw foot leg",
    823: "kit bandage bandages dressing dressings gauze aid",
    824: "calm soothe comfort reassure hush",
    825: "prime priming",
    826: "barrel butt rainwater",
    827: "trough troughs tub",
    828: "goat goats nanny",
    829: "hay bale bales",
    830: "kennel kennels",
    831: "dogs animals patients",
    832: "bread loaf",
    833: "kneel crouch squat",
    834: "handle",
    835: "spout",
    836: "brother",
    837: "alder",
    838: "stove",
    839: "candle",
    840: "kettle",
    841: "rabbit rabbits hutch hutches",
    842: "cat",
    843: "pitchfork fork",
    844: "bicycle bike",
    845: "yard garden",
    846: "barn stable shed",
    847: "practice clinic surgery",
    848: "shy frightened scared stray shepherd",
    849: "line laundry clothesline",
    850: "hill valley hills view",
    851: "river",
    852: "whisper",
    853: "bo pip",
    854: "basin",
    855: "bell doorbell",
    856: "pen",
    857: "roof chimney",
    858: "slab",
    859: "pipe downpipe gutter",
}

ITEMS = [
    (27, "mill key", "key|mill",
     "A heavy iron key, worn smooth, on a loop of baling twine. Stamped into the bow: "
     "A. M. Alder Mill."),
    (28, "bread", "bread",
     "A loaf of Doctor Vale's bread in a clean cloth. Still a little warm. It smells "
     "like a world with ovens in it."),
    (29, "bucket", "bucket",
     "A galvanised bucket, dented, with a wire handle. It has carried more water than "
     "you ever have."),
]

DEATHS = [
    (40, "death_barrel",
     "You drink. By evening your stomach has left the union; by morning the fever has "
     "the rest of you. The world ended, and what got you was a rain barrel."),
]

STOPS = [
    (28, ""),
    (29, "set(day5_seen);\nset(vale_met);\nscore = 142;"),
    (30, "set(on_table);\nset(paw_done);\nset(kit_given);\nset(bed_made);\n"
         "reset(murphy_carried);\nreset(murphy_hurt);\nseen29 = 1;\nscore = 156;"),
    (31, 'set(bucket_got);\nget("bucket");\nset(pump_primed);\nset(pumped_once);\n'
         "bucket_w = 2;\nbucket_at = 0;\nseen30 = 1;\nscore = 163;"),
    (32, 'set(dogs_watered);\nset(goats_watered);\nset(goats_fed);\nset(shy_calm);\n'
         'drop("bucket");\nbucket_w = 0;\nchores_told = 1;\nseen31 = 1;\nscore = 172;'),
    (33, 'set(bread_got);\nget("bread");\nset(mill_told);\nget("mill key");\nseen32 = 1;\n'
         "score = 175;"),
]

DONE = "score = 175;"

GLOBAL = reply([["eat", "bread"], ["get", "bread", "eat"]],
               "Not yet. Bread like that is for when you've earned it or when you're "
               "desperate, and you are somewhere in between.",
               pre='has("bread") && ')


def blk(code, ind="    "):
    return "".join(ind + l + "\n" for l in code.strip("\n").split("\n"))


def near(cond, far, body, ind="    "):
    """body when Mitchell stands where cond says, else the 'walk over' text."""
    return (f"{ind}if ({cond}) {{\n" + body + f"{ind}}}\n{ind}else {{\n"
            + pr(far, ind + "  ") + f"{ind}}}\n")


def once(var, texts, ind="  "):
    """The room's first look."""
    return (f"{ind}if ({var} == 0) {{\n{ind}  {var} = 1;\n" + prs(texts, ind + "  ")
            + f"{ind}}}\n")


def back(axis, value, text, ind="  "):
    """Put Mitchell back a step and say why."""
    return (f"{ind}{axis} = {value};\n{ind}reposition.to.v(ego, tx, ty);\n"
            f"{ind}ego_dir = stopped;\n" + pr(text, ind))


HINT = [
    ("!vale_met", "A vet is a doctor, near enough, and Murphy isn't fussy. Knock on the door."),
    ("!on_table", "Doctor Vale is waiting in the treatment room. Murphy goes on her table."),
    ("!paw_done", "She has nothing to put him under. Hold Murphy, and talk to him."),
    ("!kit_given", "She is out of dressings. There's a first aid kit in my backpack: give "
                   "it to her."),
    ("!bed_made", "He needs sleep, and not on a steel table. My jacket would make a bed."),
    ("!bucket_got", "One good turn. The yard is through the YARD door; the bucket hangs on "
                    "the fence post."),
    ("!pump_primed && bucket_w == 0",
     "A dry pump has to be primed. Fill the bucket from the rain barrel first."),
    ("!pump_primed", "Pour the barrel water into the pump. In at the top, to get water "
                     "out at the bottom."),
    ("!dogs_watered && bucket_w != 2",
     "Put the bucket under the spout and pump."),
    ("!dogs_watered", "A full bucket. The kennels are in the barn, right of the yard: "
                      "water the dogs."),
    ("!goats_watered && bucket_w != 2",
     "The goats still need water. Back to the pump: bucket under the spout, and pump."),
    ("!goats_watered", "Water the goats: their trough hangs on the rail of the pen."),
    ("!goats_fed", "The goats want hay. The bales are in the corner of the barn."),
    ("!shy_calm", "The grey dog in the last kennel. No reaching in. Sit down near him, "
                  "talk, wait. And again."),
    ("!bread_got", "Vale called from the house. The kitchen is behind the PRIVATE door of "
                   "the treatment room. Talk to her."),
    ("!mill_told", "Talk to Vale again. She was going to say something."),
    ('!has("mill key")', "The key to Alder Mill is on the kitchen table. Take it."),
]
HINT_LAST = "A key, a loaf and a place to go. Sleep first: talk to Vale, in the kitchen."


def kits(forms):
    """"first aid kit" reaches the parser as "kit kit" (first is skipped)."""
    out = list(forms)
    for f in forms:
        if "kit" in f:
            i = f.index("kit")
            out.append(f[:i + 1] + ["kit"] + f[i + 1:])
    return out


def common():
    """Replies for every playable room of the practice."""
    r = reply([["whistle"], ["whistle", "rol"], ["talk", "murphy"], ["wake", "murphy"],
               ["get", "murphy"], ["carry", "murphy"]],
              "Murphy is asleep on your jacket in the treatment room. Let him.",
              pre="bed_made && ")
    r += reply([["look", "murphy"]],
               "He's asleep on your jacket, in the treatment room. First time in five days "
               "that neither of you is looking over a shoulder.", pre="bed_made && ")
    r += reply([["look", "bucket"], ["look", "water"]],
               "The bucket holds a few inches of green rain water from the barrel. Nothing "
               "should drink that.", pre='has("bucket") && bucket_w == 1 && ')
    r += reply([["look", "bucket"], ["look", "water"]],
               "The bucket is full of clean pump water, and heavier than it has any right "
               "to be.", pre='has("bucket") && bucket_w == 2 && ')
    r += reply(kits([["look", "kit"], ["open", "kit"]]),
               "Your first aid kit: gauze, tape, disinfectant, plasters with cartoon "
               "animals on them. It came with the apartment.", pre="!kit_given && ")
    r += reply(kits([["look", "kit"], ["open", "kit"]]),
               "Half a first aid kit. The other half is on Murphy's paw.",
               pre="kit_given && ")
    return r


# ------------------------------------------------- 28: the practice, sunrise
def logic28():
    import ch4
    d1, d2 = ch4.DOOR28
    dx, dy = ch4.DOOR_OBJ
    vx, vy = ch4.VALE28
    fl = ch4.FL28
    s1, s2 = ch4.SIGN28
    init = """  if (day5_seen) {
    temp = 28;
  }
  else {
    temp = 128;
  }
  load.pic(temp);
  draw.pic(temp);
  discard.pic(temp);
""" + loads((110, 111), (41,)) \
        + obj("door", 111, 0, dx, dy, pri=5, draw=False) \
        + obj("vale", 110, 0, vx, vy, pri=6, draw=False) \
        + ego_in({29: (d1 + 1, fl + 5)}, (62, 158)) + """  if (!day5_seen) {
    erase(ego);
    prevent.input();
    program.control();
    status.line.off();
    cut_step = 50;
    wait_timer = 50;
  }
  v70 = 0;
"""
    cycle = """if (cut_step == 50 && !new_room && have.key()) {
  wait_timer = 0;
}
if (cut_step == 50 && wait_timer == 0) {
""" + repic(28) + """  draw(ego);
  accept.input();
  player.control();
  status.line.on();
  set(day5_seen);
  wait_timer = 4;
  cut_step = 51;
}
if (cut_step == 51 && wait_timer == 0) {
  cut_step = 0;
""" + prs(["Sunrise. The rails ran out an hour ago; the chalk arrows went on, up a hill, "
           "and end here: a white house with a red roof and a sign by the path.",
           "Murphy hasn't moved in the sling for a long time. You've been talking to him "
           "anyway."], "  ") + f"""}}
if (cut_step == 0 && ego_edge_code == bottom_edge) {{
""" + back("ty", 160, "That's the way you came: a night of railway line. Murphy can't, and "
                      "you'd rather not.") + f"""}}
if (cut_step == 0 && ego_edge_code == left_edge) {{
""" + back("tx", 6, "Round the back, probably. But front doors are for strangers, and "
                    "you are one.") + f"""}}
if (cut_step == 0 && ego_edge_code == right_edge) {{
""" + back("tx", 140, "The hill drops away to a wide valley. Later. Murphy first.") + f"""}}
if (cut_step == 0 && ty < {fl + 2} && tx > {d1 - 9} && tx < {d2 - 2}) {{
  if (vale_met) {{
    new.room(29);
  }}
  else {{
""" + back("ty", fl + 5, "The door is shut. No bell works anywhere any more. Knocking still "
                         "does.", "    ") + """  }
}
if (cut_step == 1 && wait_timer == 0) {
  draw(door);
  draw(vale);
  stop.cycling(vale);
  wait_timer = 4;
  cut_step = 2;
}
if (cut_step == 2 && wait_timer == 0) {
  set(vale_met);
  """ + P("knock", 2) + """
""" + prs(["The door opens a hand's width. A grey-haired woman in a white coat looks at "
           "you, at the backpack, at the sling. \"I've nothing left worth stealing,\" she "
           "says. Then: \"Oh. Who's this?\"",
           "\"Murphy. It's his paw. He can't walk.\" The door opens all the way. \"Doctor "
           "Vale. Don't stand there. Bring him in.\""], "  ") + """  cut_step = 0;
}
"""
    r = said_if([["look"], ["look", "practice"], ["look", "hill"]],
                pr("A white clapboard house on top of the hill, in the first light: a "
                   "bench, a bicycle against the wall, a card in the window of the front "
                   "door. A sign stands by the path. Behind the fence the hill drops away "
                   "into a valley."))
    r += said_if([["look", "sign"], ["read", "sign"]],
                 prs(["HILLTOP VETERINARY PRACTICE. You read it twice. Medical help, the "
                      "chalk said. It didn't say for whom.",
                      "\"Well,\" you tell the sling, \"at least one of us has health "
                      "insurance.\""]))
    r += reply([["read", "card"], ["read", "note"], ["read", "door"]],
               "The card in the door, in careful capitals: KNOCK LOUD. NO POWER, NO "
               "BELL. ANIMALS FIRST.")
    r += reply([["hold", "murphy"], ["hold"], ["hold", "body"], ["calm", "murphy"],
                ["calm", "body"], ["pet", "body"], ["talk", "body"]],
               "He's in the sling, hot and light against your chest. \"Nearly there,\" "
               "you tell him. Knock.")
    r += said_if([["knock"], ["knock", "door"], ["use", "door"], ["knock", "rol"],
                  ["use", "bell"], ["push", "bell"], ["talk", "vale"], ["hello"],
                  ["talk"]],
                 near(f"tx > {d1 - 24} && tx < {d2 + 12} && ty < {fl + 16}",
                      "From here? Walk up to the front door first.",
                      """      if (vale_met) {
""" + pr("\"In,\" says Doctor Vale. \"Before he gets any heavier.\"", "        ") + """      }
      else {
        sound(41, sound_done);
        wait_timer = 14;
        cut_step = 1;
      }
"""))
    r += said_if([["open", "door"], ["enter"], ["enter", "door"], ["enter", "practice"],
                  ["go", "door"], ["pull", "door"], ["push", "door"]],
                 """    if (vale_met) {
""" + pr("It's open. Walk in.", "      ") + """    }
    else {
""" + pr("Locked. Somebody moves inside. Knocking would be more polite than "
         "rattling.", "      ") + "    }\n")
    r += looks({
        "door": "A brown front door with a small window. Behind the glass a card, in "
                "careful capitals: KNOCK LOUD. NO POWER, NO BELL. ANIMALS FIRST.",
        "card|note|window": "The windows are dark, like every window now. The card in the "
                            "door says: KNOCK LOUD. NO POWER, NO BELL. ANIMALS FIRST.",
        "bench": "A bench under the window, worn pale where people have waited with cat "
                 "baskets on their knees.",
        "bicycle": "An old red bicycle with a basket. The tyres are pumped hard. Somebody "
                   "here still makes house calls.",
        "roof": "A red roof and a brick chimney. A thin thread of smoke. Somebody is "
                "home, and has a fire.",
        "sun|sky": "The sun is coming up over the far side of the valley, the same as on "
                   "any other morning. It hasn't heard.",
        "fence|valley|river": "Beyond the white fence the hill falls away into a valley: "
                              "fields, woods, a line of mist where a river must be. No "
                              "smoke. No sirens.",
        "path|floor|grass": "A dirt path from the gate to the front door. Your footprints "
                            "are the only fresh ones.",
        "tree": "A big tree behind the house, already more yellow than green.",
        "flowers|pot|plant": "Two flower pots by the door, watered. In a week like this, "
                             "somebody watered the flowers.",
        "vale": "Grey hair in a bun, a white coat over a green sweater, boots. She looks "
                "as tired as you feel, and far more useful.",
    })
    hint = (HINT[:1], "Doctor Vale said to bring him in. Through the front door.")
    return room(CH, 28, "Logic 28: the practice on the hill at sunrise. First the day's "
                        "title card (pic 128), then pic 28. o1 the open door, o2 Vale "
                        "in the doorway (after KNOCK). The door -> 29.",
                "#define door o1\n#define vale o2\n", init, cycle, common() + r, hint=hint)


# ------------------------------------------------- 29: the treatment room
def logic29():
    import ch4
    y1, y2 = ch4.YARD_DOOR
    k1, k2 = ch4.KIT_DOOR
    t1, t2 = ch4.TABLE
    vx, vy = ch4.VALE29
    mx, my = ch4.MURPHY_T
    bx, by = ch4.BED
    fl = ch4.FL29
    at_table = f"tx > {t1 - 26} && tx < {t2 + 16}"
    init = enter(29, (110, 111, 73)) + "  set(murphy_hidden);\n" \
        + obj("vale", 110, 0, vx, vy, pri=11, draw=False) \
        + obj("mt", 73, 3, mx, my, pri=13, draw=False) \
        + obj("bed", 111, 2, bx, by, draw=False) + """  if (chores_told == 0) {
    draw(vale);
    stop.cycling(vale);
  }
  if (on_table && !bed_made) {
    draw(mt);
    stop.cycling(mt);
  }
  if (bed_made) {
    draw(bed);
    anim_speed = 12;
    cycle.time(bed, anim_speed);
  }
  if (on_table && !kit_given) {
    set.loop(vale, 1);
    set.cel(vale, 0);
  }
""" + ego_in({28: (72, 160), 30: (y1 + 1, fl + 5), 32: (k1 - 2, fl + 5)}, (72, 160)) \
        + """  if (seen29 == 0) {
    seen29 = 1;
""" + prs(["A treatment room: a steel table, a glass cabinet with almost nothing in it, "
           "a window full of morning. It smells of disinfectant and wet dog. Doctor Vale "
           "is already behind the table.",
           "\"Up here with him,\" she says."], "    ") + """  }
  else {
    if (prev_room_no == 28 && !on_table) {
""" + pr("\"On the table with him,\" says Doctor Vale.", "      ") + """    }
  }
"""
    cycle = f"""if (cut_step == 0 && ego_edge_code == bottom_edge) {{
  if (bed_made) {{
    new.room(28);
  }}
  else {{
""" + back("ty", 160, "Not now. Murphy first.", "    ") + f"""  }}
}}
if (cut_step == 0 && ty < {fl + 4} && tx < {y2 - 3}) {{
  if (bed_made) {{
    new.room(30);
  }}
  else {{
""" + back("ty", fl + 5, "The yard can wait. Murphy can't.", "    ") + f"""  }}
}}
if (cut_step == 0 && ty < {fl + 4} && tx > {k1 - 7} && tx < {k2 - 3}) {{
  if (chores_told != 0) {{
    new.room(32);
  }}
  else {{
""" + back("ty", fl + 5, "PRIVATE. Her own rooms. Nobody asked you in, and five days "
                         "haven't changed that yet.", "    ") + """  }
}
if (cut_step == 10 && wait_timer == 0) {
""" + prs(["You lift Murphy out of the sling and lay him on the steel. He is lighter than "
           "he was on Monday. So are you.",
           "Vale's fingers go straight to the left front paw. \"There you are. Deep, and "
           "dirty. I've no sedative left, so you are the sedative. Hold him. Talk to "
           "him - he knows your voice.\""], "  ") + """  cut_step = 0;
}
if (cut_step == 20 && wait_timer == 0) {
  stop.cycling(vale);
  set.loop(vale, 0);
  set.cel(vale, 0);
  wait_timer = 3;
  cut_step = 21;
}
if (cut_step == 21 && wait_timer == 0) {
  set(paw_done);
  reset(murphy_hurt);
  """ + P("thorn", 5) + """
""" + prs(["You hold Murphy against your chest and tell him about the worst day you ever "
           "had at work: a printer, a presentation, a fire drill. He listens with his "
           "whole body. Vale works.",
           "\"Got it.\" She holds the tweezers up to the window: a thorn as long as a "
           "match. \"Blackthorn. He walked on that. For you, I should think.\"",
           "\"Now it wants cleaning and a proper dressing, and I used my last on a "
           "farmer's hand on Tuesday.\" She looks at your backpack. She doesn't ask."],
          "  ") + """  cut_step = 0;
}
if (cut_step == 30 && wait_timer == 0) {
""" + prs(["You fold your jacket in the corner, out of the draught, and carry him over. "
           "Murphy turns round once, on principle, and is asleep before he is all the "
           "way down.",
           "Vale watches him breathe. \"I've eleven animals out the back, one pair of "
           "hands and no running water. There's a pump in the yard. If you're staying "
           "until he wakes...\" You are, apparently."], "  ") + """  cut_step = 0;
}
"""
    r = said_if([["look"], ["look", "practice"]],
                """    if (bed_made) {
""" + pr("The treatment room: the steel table, the cabinet, the window. Murphy sleeps on "
         "your jacket in the corner. A door marked YARD on the left, one marked PRIVATE "
         "on the right; the way out is behind you.", "      ") + """    }
    else {
""" + pr("A treatment room: a steel examination table, an instrument trolley, a glass "
         "cabinet, a poster of a dog, a clock, a counter with a basin and an oil lamp. "
         "Doors marked YARD and PRIVATE.", "      ") + "    }\n")
    # Murphy on the table
    r += said_if([["put", "murphy", "table"], ["put", "murphy"], ["use", "table"],
                  ["give", "murphy", "vale"], ["give", "murphy"], ["show", "murphy"],
                  ["show", "murphy", "vale"], ["show", "paw"], ["show", "paw", "vale"],
                  ["get", "murphy"], ["carry", "murphy", "table"], ["put", "murphy", "rol"],
                  ["put", "body", "table"], ["put", "body"], ["put", "body", "rol"]],
                 near(at_table, "Walk over to the table first.", """      set(on_table);
      reset(murphy_carried);
      ego_view_no = 1;
      set.view.v(ego, ego_view_no);
      draw(mt);
      stop.cycling(mt);
      set.loop(vale, 1);
      set.cel(vale, 0);
      """ + P("table", 3) + """
      wait_timer = 4;
      cut_step = 10;
"""), pre="!on_table && ")
    r += reply([["put", "murphy", "table"], ["put", "murphy"], ["use", "table"]],
               "He's on it already.", pre="on_table && !bed_made && ")
    # holding him: the thorn
    r += said_if([["hold", "murphy"], ["hold"], ["calm", "murphy"], ["calm"],
                  ["talk", "murphy"], ["talk", "murphy", "rol"], ["pet", "murphy"],
                  ["hold", "paw"], ["hold", "murphy", "rol"], ["hug", "murphy"],
                  ["hold", "body"], ["talk", "body"], ["calm", "body"], ["pet", "body"],
                  ["hold", "body", "rol"],
                  ["talk"], ["whisper"], ["whisper", "murphy"], ["get", "thorn"],
                  ["pull", "thorn"], ["look", "paw"], ["look", "thorn"]],
                 near(at_table, "Not from over here. Go and stand by the table.",
                      """      anim_speed = 5;
      cycle.time(vale, anim_speed);
      start.cycling(vale);
      wait_timer = 30;
      cut_step = 20;
"""), pre="on_table && !paw_done && ")
    r += reply([["hold", "murphy"], ["hold"], ["calm", "murphy"], ["calm"]],
               "He's still in the sling, against your chest. The table first.",
               pre="!on_table && ")
    r += reply([["get", "thorn"], ["look", "thorn"], ["look", "paw"]],
               "The thorn is in a steel dish on the trolley. It looks much too small to "
               "have ruined two days.", pre="paw_done && ")
    # the first aid kit
    kit_forms = [["give", "kit"], ["give", "kit", "vale"], ["use", "kit"], ["open", "kit"],
                 ["give", "vale", "kit"], ["use", "kit", "murphy"], ["use", "kit", "paw"],
                 ["put", "kit", "paw"], ["put", "kit", "table"], ["kit", "paw"],
                 ["kit", "murphy"], ["show", "kit"], ["show", "kit", "vale"],
                 ["give", "kit", "rol"], ["put", "kit", "murphy"], ["get", "kit"]]
    kit_forms = kits(kit_forms)
    r += said_if(kit_forms, """    set(kit_given);
    """ + P("kit", 4) + """
    stop.cycling(vale);
    set.loop(vale, 0);
    set.cel(vale, 0);
""" + prs(["You open the first aid kit on the table. Vale takes one roll of gauze, the "
           "disinfectant and the tape, and pushes the rest back at you. \"Half. You'll "
           "need the other half. People always do.\"",
           "She cleans the wound and wraps the paw in white. Murphy inspects the "
           "bandage, sneezes on it, and lets his head sink onto the steel.",
           "\"Sleep is what he needs now. Not on my table, though - and I've no "
           "blankets left that haven't been bled on.\""]),
                 pre="paw_done && !kit_given && ")
    r += reply(kit_forms, "\"Keep it shut for now,\" says Vale. \"One thing at a time. "
                          "First we find out what's in that paw.\"",
               pre="!paw_done && ")
    r += reply(kit_forms, "She has what she needs, and you have the other half.",
               pre="kit_given && ")
    # the jacket
    bed_forms = [["make", "bed"], ["make", "bed", "rol"], ["put", "coat"],
                 ["put", "coat", "floor"], ["fold", "coat"], ["use", "coat"],
                 ["give", "coat"], ["give", "coat", "murphy"], ["put", "murphy", "coat"],
                 ["put", "murphy", "floor"], ["put", "murphy", "bed"], ["carry", "murphy"],
                 ["get", "coat"], ["remove", "coat"], ["put", "coat", "murphy"],
                 ["put", "murphy", "coat", "rol"], ["get", "murphy"], ["make", "bed", "coat"],
                 ["use", "coat", "murphy"], ["use", "coat", "bed"], ["put", "coat", "rol"]]
    r += said_if(bed_forms, """    set(bed_made);
    """ + P("bed", 2) + """
    erase(mt);
    draw(bed);
    anim_speed = 12;
    cycle.time(bed, anim_speed);
    wait_timer = 4;
    cut_step = 30;
""", pre="kit_given && !bed_made && ")
    r += reply(bed_forms, "Not yet. He isn't done on the table.",
               pre="on_table && !kit_given && ")
    r += reply(bed_forms, "He has your jacket already. You weren't getting it back anyway.",
               pre="bed_made && ")
    # Murphy, in his three states
    r += reply([["look", "murphy"]],
               "Murphy lies on the steel table, very small, eyes on you. He doesn't know "
               "what happens here. He has decided it's all right if you stay.",
               pre="on_table && !bed_made && ")
    r += reply([["look", "murphy"], ["look", "bed"], ["look", "coat"]],
               "Murphy, asleep on your jacket, the bandaged paw stuck out in front. His "
               "feet twitch. He is chasing something, and winning.", pre="bed_made && ")
    r += reply([["pet", "murphy"], ["wake", "murphy"], ["whistle"], ["get", "murphy"],
                ["talk", "murphy"], ["get", "coat"], ["carry", "murphy"]],
               "One ear turns towards you. The rest of him stays asleep. Let him be.",
               pre="bed_made && ")
    # Vale
    r += said_if([["talk", "vale"], ["talk", "vale", "rol"], ["talk"], ["thank", "vale"],
                  ["thank"], ["hello"], ["look", "vale"]],
                 near("chores_told == 0", "She isn't here. She called you from the "
                      "kitchen: the PRIVATE door.",
                      cascade([
                          ("!on_table", "\"On the table with him,\" says Vale, drying her "
                                        "hands. \"I don't bite. He might.\""),
                          ("!paw_done", "\"Hold him, and talk to him. About anything. "
                                        "It's the voice.\""),
                          ("!kit_given", "\"I'm out of dressings,\" says Vale. \"Out of "
                                         "most things. If there's anything clean in that "
                                         "backpack, now is the moment.\""),
                          ("!bed_made", "\"He can't sleep on my table. Find him "
                                        "something soft. That jacket would do.\""),
                          ("!pump_primed", "\"The bucket hangs on the fence post. And the "
                                           "pump wants priming before it gives you a "
                                           "drop: water in at the top first. The rain "
                                           "barrel will do for that - for that only.\""),
                          ("!dogs_watered", "\"Dogs first. They've been dry since last "
                                            "night. The barn is across the yard.\""),
                      ], "\"Goats: water and hay. And mind the grey one in the last "
                         "kennel. Somebody tied him to my gate on the second day and "
                         "drove off. He isn't bad. He's waiting for the next blow.\"",
                              ind="      "), ind="    "))
    r += looks({
        "table": "A steel examination table on a column. Cold, clean, and scratched by a "
                 "great many nervous claws.",
        "trolley": "An instrument trolley: tweezers, a kidney dish, one brown bottle with "
                   "a finger of liquid left in it.",
        "cabinet|bottle": "The medicine cabinet. Two weeks ago it must have been full. "
                          "Three bottles and one box are left, spaced out to look like "
                          "more.",
        "poster": "A poster of a dog with its parts named in small print. Murphy has all "
                  "of them. One is currently out of order.",
        "window|valley": "Morning over the valley. From up here the world looks as if "
                         "nothing has happened to it.",
        "clock": "The clock on the wall says twelve minutes past six. They all do. That "
                 "was when the mains stopped, and mains clocks with it.",
        "counter|sink|basin": "A counter with a basin. The tap is dry; the water in the "
                              "basin has been boiled, and carried here from somewhere.",
        "lamp": "An oil lamp on the counter and a dead strip light on the ceiling. One of "
                "them still has a future.",
        "chair": "A red stool, for owners who need to sit down when they hear the bill.",
        "door": "Three ways out: YARD on the left, PRIVATE on the right, and the front "
                "door behind you.",
        "yard|yard door": "A green door with a window. Grass and sky behind the glass.",
        "kitchen": "The door says PRIVATE.",
        "floor|wall": "Grey linoleum, scrubbed. Somebody here still mops. With what "
                      "water, you can't imagine.",
    })
    r += reply([["get", "bottle"], ["open", "cabinet"], ["get", "tool"], ["get", "lamp"]],
               "Hers. And she has little enough left.")
    hint = (HINT, HINT_LAST)
    return room(CH, 29, "Logic 29: the treatment room. o1 Vale behind the table (until "
                        "she calls from the kitchen), o2 Murphy on the table, o3 Murphy "
                        "asleep on the jacket. Bottom -> 28, YARD door -> 30, PRIVATE "
                        "door -> 32.",
                "#define vale o1\n#define mt o2\n#define bed o3\n", init, cycle,
                r + common(),
                solids=[("bed_made", bx, 23, by), ("chores_told == 0", vx, 11, vy)],
                hint=hint)


# ------------------------------------------------------------ 30: the yard
def logic30():
    import ch4
    d1, d2 = ch4.DOOR30
    b1, b2 = ch4.BARREL
    u1, u2 = ch4.PUMP
    hx, hy = ch4.HANDLE
    sx, sy = ch4.STREAM
    px, py = ch4.SPOUT_BUCKET
    mx, my = ch4.PUMPER
    ox, oy = ch4.POST_BUCKET
    fl = ch4.FL30
    at_pump = f"tx > {u1 - 40} && tx < {u2 + 24} && ty < 168"
    at_barrel = f"tx > {b1 - 20} && tx < {b2 + 6} && ty < 168"
    at_post = f"tx > {ox - 28} && ty < 168"
    init = enter(30, (111, 72), (40,)) + "  set(murphy_hidden);\n" \
        + obj("handle", 111, 4, hx, hy, cel=0, pri=11) \
        + obj("stream", 111, 5, sx, sy, pri=11, draw=False) \
        + obj("bucket", 111, 3, ox, oy, cel=2, pri=11, draw=False) + f"""  if (!bucket_got) {{
    draw(bucket);
    stop.cycling(bucket);
  }}
  if (bucket_at == 1) {{
    set.cel(bucket, 0);
    if (bucket_w == 2) {{
      set.cel(bucket, 1);
    }}
    position(bucket, {px}, {py});
    draw(bucket);
    stop.cycling(bucket);
  }}
  v70 = 0;
""" + ego_in({29: (d1 + 1, fl + 6), 31: (136, 146)}, (d1 + 1, fl + 6)) \
        + once("seen30", ["The yard behind the house: grass, a rain barrel under the "
                          "downpipe, a red hand pump on a stone slab, a line of bandages "
                          "drying. A bucket hangs upside down on a fence post. A path "
                          "leads right, to a barn."])
    pump_anim = f"""if (cut_step == 9 && wait_timer == 0) {{
  program.control();
  stop.motion(ego);
  set.view(ego, 72);
  set.loop(ego, 5);
  fix.loop(ego);
  set.cel(ego, 0);
  tx = {mx};
  ty = {my};
  reposition.to.v(ego, tx, ty);
  wait_timer = 3;
  cut_step = 10;
}}
"""
    for i in range(8):
        k = i % 4
        pump_anim += f"if (cut_step == {10 + i} && wait_timer == 0) {{\n"
        pump_anim += f"  set.cel(ego, {k});\n  set.cel(handle, {(0, 1, 2, 1)[k]});\n"
        if i in (1, 5):
            pump_anim += "  sound(40, sound_done);\n"
        if i == 5:
            pump_anim += """  if (v70 > 1) {
    draw(stream);
    anim_speed = 2;
    cycle.time(stream, anim_speed);
  }
"""
        if i == 6:
            pump_anim += "  if (v70 == 3) {\n    set.cel(bucket, 1);\n  }\n"
        if i == 7:
            pump_anim += """  if (v70 > 1) {
    erase(stream);
  }
"""
        pump_anim += f"  wait_timer = 3;\n  cut_step = {11 + i};\n}}\n"
    pump_anim += """if (cut_step == 18 && wait_timer == 0) {
  set.cel(handle, 0);
  release.loop(ego);
  set.view.v(ego, ego_view_no);
  set.loop(ego, 0);
  player.control();
  start.motion(ego);
  ego_dir = stopped;
"""
    prime = """      bucket_w = 0;
      set(pump_primed);
      """ + P("prime", 3) + """
""" + pr("You pour the green water into the top of the pump, slowly. It gurgles away "
         "inside. Somewhere down in the iron, old leather swells and remembers what it "
         "was for.", "      ")
    cycle = f"""if (cut_step == 0 && ego_edge_code == right_edge) {{
  new.room(31);
}}
if (cut_step == 0 && ty < {fl + 2} && tx > {d1 - 12} && tx < {d2 - 2}) {{
  new.room(29);
}}
if (cut_step == 0 && ego_edge_code == bottom_edge) {{
""" + back("ty", 160, "Down there the hill gets steep and the brambles get serious. One "
                      "thorn is enough for today.") + f"""}}
if (cut_step == 0 && ego_edge_code == left_edge) {{
""" + back("tx", 6, "Round the house and you're back at the front door. There's work "
                    "here.") + f"""}}
""" + pump_anim + f"""  if (v70 == 1) {{
    if (pump_tried == 0) {{
      pump_tried = 1;
""" + prs(["You work the handle. It swings like a broken arm: no weight on it at all. A "
           "dry wheeze, a smell of rust, no water.",
           "Dry leather doesn't suck. You saw this in a film once: a pump like this has "
           "to be primed. Water in at the top first, to get water out."], "      ") + """    }
    else {
""" + pr("Wheeze. Nothing. It wants priming: water in at the top first.", "      ") + """    }
  }
  if (v70 == 2) {
""" + pr("Cold, clear water gushes out of the spout, over the slab and into your shoes. "
         "A bucket under it would have been an idea.", "    ") + """  }
  if (v70 == 3) {
    bucket_w = 2;
    if (!pumped_once) {
      set(pumped_once);
      """ + P("pump", 3) + """
""" + pr("Six strokes of nothing. Then the handle goes heavy, the pump coughs, and "
         "water comes: cold, clear, smelling of stone. The bucket fills. Your shoulders "
         "file a complaint.", "      ") + """    }
    else {
""" + pr("The handle goes heavy at once. The bucket fills to the brim.", "      ") + """    }
  }
  v70 = 0;
  cut_step = 0;
}
"""
    r = said_if([["look"], ["look", "yard"]],
                pr("The yard behind the practice. A rain barrel stands under the downpipe "
                   "by the back door; a red hand pump on a slab in the middle; a washing "
                   "line; a kitchen garden along the fence. The path to the right goes to "
                   "the barn."))
    # the bucket
    r += said_if([["get", "bucket"], ["get", "bucket", "rol"], ["lift", "bucket"]],
                 """    if (!bucket_got) {
""" + near(at_post, "The bucket hangs on the fence post, on the right. Walk over to it.",
           """        erase(bucket);
        get("bucket");
        set(bucket_got);
        bucket_w = 0;
        bucket_at = 0;
        """ + P("bucket", 1) + """
""" + pr("You lift the bucket off the fence post. Galvanised, dented, one spider. The "
         "spider leaves under protest.", "        "), "      ") + """    }
    else {
      if (bucket_at == 1) {
""" + near(at_pump, "It stands under the spout. Walk over to the pump.",
           """          erase(bucket);
          bucket_at = 0;
          if (bucket_w == 2) {
""" + pr("You pick up the full bucket. Water is heavy. Nobody ever tells you that; you "
         "turn a tap and it just arrives.", "            ") + """          }
          else {
""" + pr("You pick the empty bucket up again.", "            ") + """          }
""", "        ") + """      }
      else {
""" + pr("You're holding it.", "        ") + """      }
    }
""")
    # the barrel
    r += said_if([["fill", "bucket", "barrel"], ["fill", "bucket", "water", "barrel"],
                  ["get", "water", "barrel"], ["put", "bucket", "barrel"],
                  ["use", "bucket", "barrel"], ["get", "water", "barrel", "bucket"],
                  ["use", "barrel"], ["fill", "bucket", "rainwater"], ["get", "rainwater"],
                  ["get", "water", "bucket", "barrel"], ["empty", "barrel"]],
                 """    v71 = 1;
""")
    r += said_if([["fill", "bucket"], ["get", "water"], ["fill", "bucket", "water"],
                  ["get", "water", "bucket"]],
                 f"""    v71 = 2;
    if ({at_barrel}) {{
      v71 = 1;
    }}
    if (pump_primed) {{
      v71 = 2;
    }}
    if (!bucket_got) {{
      v71 = 0;
""" + pr("In what? Your hands leak. A bucket hangs on the fence post over there.",
         "      ") + "    }\n")
    r += """  if (v71 == 1) {
    v71 = 0;
""" + near(at_barrel, "The rain barrel stands by the back door, under the downpipe. Walk "
                      "over to it.",
           cascade([
               ("!bucket_got", "You cup your hands. Most of it runs out between your "
                               "fingers. The bucket on the fence post was made for this."),
               ("bucket_at == 1", "The bucket is standing under the spout of the pump."),
               ("bucket_w == 2", "The bucket is full of clean water. Don't spoil it."),
               ("bucket_w == 1", "There's barrel water in the bucket already."),
               ("pump_primed", "The pump is working. Nobody needs the green stuff any "
                               "more."),
           ], "@", ind="      "), "    ").replace(
        pr("@", "                "),
        """                bucket_w = 1;
""" + pr("You dip the bucket in the barrel: a few inches of rain water, green, and busy "
         "with small life. Not for drinking. For priming, perhaps.", "                ")) \
        + "  }\n"
    # the pump
    pump_forms = [["pump"], ["use", "pump"], ["pump", "water"], ["use", "handle"],
                  ["pull", "handle"], ["push", "handle"], ["pump", "handle"],
                  ["pump", "rol"], ["turn", "handle"], ["get", "water", "pump"],
                  ["fill", "bucket", "pump"], ["pull", "pump"], ["push", "pump"],
                  ["lift", "handle"], ["use", "pump", "rol"], ["start", "pump"]]
    r += said_if(pump_forms, """    v71 = 2;
""")
    r += """  if (v71 == 2) {
    v71 = 0;
""" + near(at_pump, "The pump stands in the middle of the yard. Walk over to it.",
           """      v70 = 1;
      if (pump_primed) {
        v70 = 2;
        if (bucket_at == 1) {
          v70 = 3;
        }
      }
      if (v70 == 3 && bucket_w == 2) {
        v70 = 0;
""" + pr("The bucket is full. Any more and you're watering the slab.", "        ") + """      }
      if (v70 == 2 && has("bucket")) {
        v70 = 0;
""" + pr("The bucket is in your hand. It would do more good under the spout.",
         "        ") + """      }
      if (v70 != 0) {
        wait_timer = 1;
        cut_step = 9;
      }
""", "    ") + "  }\n"
    # priming
    r += reply([["water", "goat"], ["water", "dogs"], ["give", "water", "goat"],
                ["give", "water", "dogs"], ["give", "goat", "water"],
                ["give", "dogs", "water"], ["feed", "goat"], ["give", "hay", "goat"]],
               "The animals are in the barn: follow the path to the right.")
    r += reply([["put", "bottle", "pump"], ["use", "bottle", "pump"], ["prime", "pump", "bottle"],
                ["put", "water", "bottle", "pump"], ["empty", "bottle", "pump"],
                ["use", "bottle"]],
               "Your bottle holds one mouthful, and it's the last clean one you own. The "
               "rain barrel is full of the other kind.", pre="!pump_primed && ")
    prime_forms = [["prime", "pump"], ["prime"], ["put", "water", "pump"], ["fill", "pump"],
                   ["use", "water", "pump"], ["put", "water"], ["empty", "bucket", "pump"],
                   ["empty", "bucket"], ["put", "bucket", "pump"], ["use", "bucket", "pump"],
                   ["put", "water", "pump", "rol"], ["prime", "pump", "rol"],
                   ["put", "rainwater", "pump"], ["fill", "pump", "rol"],
                   ["put", "water", "handle"], ["use", "bucket"], ["put", "barrel", "pump"],
                   ["put", "barrel", "water", "pump"], ["put", "water", "barrel", "pump"]]
    place_forms = [["put", "bucket", "spout"], ["put", "bucket"], ["put", "bucket", "slab"],
                   ["put", "bucket", "floor"], ["drop", "bucket"], ["put", "bucket", "rol"],
                   ["use", "bucket", "spout"], ["put", "bucket", "water"]]
    r += said_if(prime_forms, """    v71 = 3;
    if (pump_primed && bucket_w != 1) {
      v71 = 4;
    }
""", pre='has("bucket") && ')
    r += said_if(place_forms, """    v71 = 4;
    if (bucket_w == 1) {
      v71 = 3;
    }
""", pre='has("bucket") && ')
    r += reply(prime_forms[:6] + [["prime", "pump", "rol"]],
               "With what? Your hands leak. A pump has to be primed with water, and water "
               "has to be carried in something.", pre="!bucket_got && ")
    r += reply(place_forms + prime_forms[6:],
               "The bucket is standing under the spout.", pre="bucket_at == 1 && ")
    r += reply(place_forms, "You have no bucket. One hangs on the fence post.",
               pre="!bucket_got && ")
    r += """  if (v71 == 3) {
    v71 = 0;
""" + near(at_pump, "The pump stands in the middle of the yard. Walk over to it.",
           """      if (pump_primed) {
""" + pr("It's primed. Tip barrel water in now and you'll only poison the well.",
         "        ") + """      }
      else {
        if (bucket_w == 0) {
""" + pr("The bucket is empty. The pump wants water before it gives water, which seems "
         "unfair. There is the rain barrel, though.", "          ") + """        }
        else {
""" + blk(prime, "    ") + """        }
      }
""", "    ") + """  }
  if (v71 == 4) {
    v71 = 0;
""" + near(at_pump, "The pump stands in the middle of the yard. Walk over to it.",
           f"""      if (bucket_w == 2) {{
""" + pr("It's full. It belongs in the barn now, not under the spout.", "        ") + f"""      }}
      else {{
        bucket_at = 1;
        set.cel(bucket, 0);
        position(bucket, {px}, {py});
        draw(bucket);
        stop.cycling(bucket);
""" + pr("You set the bucket on the slab, under the spout.", "        ") + """      }
""", "    ") + "  }\n"
    # drinking
    r += said_if([["drink", "barrel"], ["drink", "water", "barrel"], ["drink", "rainwater"],
                  ["drink", "bucket"], ["drink", "water", "bucket"]],
                 """    v71 = 5;
    if (bucket_w == 2) {
      v71 = 6;
    }
""")
    r += said_if([["drink"], ["drink", "water"], ["drink", "pump"], ["drink", "water", "pump"],
                  ["drink", "spout"], ["drink", "rol"]],
                 f"""    v71 = 7;
    if (pump_primed) {{
      v71 = 6;
    }}
    if (!pump_primed && {at_barrel}) {{
      v71 = 5;
    }}
    if (bucket_w == 1) {{
      v71 = 5;
    }}
""")
    r += """  if (v71 == 5) {
    v71 = 0;
    if (tour_on || barrel_warn == 0) {
      barrel_warn = 1;
""" + pr("You look at the green water. Something in it looks back. You remember the "
         "ambulance log: a whole street, and it started with one glass. Don't.",
         "      ") + """    }
    else {
""" + die("death_barrel", "      ") + """    }
  }
  if (v71 == 6) {
    v71 = 0;
""" + pr("You drink pump water out of your hands until your teeth hurt. It is the best "
         "thing you have tasted in five days.", "    ") + """  }
  if (v71 == 7) {
    v71 = 0;
""" + pr("There's nothing here to drink. The pump is dry and the barrel is green.",
         "    ") + "  }\n"
    r += said_if([["fill", "bottle"], ["fill", "bottle", "rol"], ["put", "water", "bottle"],
                  ["fill", "water", "bottle"]],
                 """    if (pump_primed) {
""" + pr("You hold your water bottle under the spout and work the handle with the other "
         "hand. Full, cold, free. Five days ago that was called a kitchen.", "      ") + """    }
    else {
""" + pr("Not from that barrel. And the pump gives nothing yet.", "      ") + "    }\n")
    r += said_if([["wash"], ["wash", "hand"], ["wash", "rol"]],
                 """    if (pump_primed) {
""" + pr("You wash your hands and face at the pump. Under five days of city there turns "
         "out to be a person.", "      ") + """    }
    else {
""" + pr("In what?", "      ") + "    }\n")
    r += said_if([["look", "pump"], ["look", "handle"], ["look", "spout"], ["look", "slab"]],
                 """    if (pump_primed) {
""" + pr("The old red hand pump. The spout drips; the slab under it is dark and wet. It "
         "works. You made a machine work.", "      ") + """    }
    else {
""" + pr("A hand pump of red cast iron on a stone slab, older than anybody you know. "
         "The slab is bone dry and the handle hangs loose. Vale said it needs priming.",
         "      ") + "    }\n")
    r += said_if([["look", "barrel"], ["look", "rainwater"], ["look", "pipe"],
                  ["look", "water"], ["look", "downpipe"]],
                 pr("A wooden rain barrel under the downpipe, a third full. The water is "
                    "green and has tenants. Good enough for a garden. Not for anything "
                    "with a stomach."))
    r += said_if([["look", "bucket"], ["look", "post"]],
                 """    if (!bucket_got) {
""" + pr("A galvanised bucket, hung upside down on a fence post to keep the rain out.",
         "      ") + """    }
    else {
      if (bucket_at == 1) {
""" + pr("The bucket stands on the slab under the spout.", "        ") + """      }
      else {
        if (bucket_w == 2) {
""" + pr("The bucket is full of clean pump water, and heavier than it has any right "
         "to be.", "          ") + """        }
        else {
          if (bucket_w == 1) {
""" + pr("The bucket holds a few inches of green rain water from the barrel.",
         "            ") + """          }
          else {
""" + pr("An empty bucket, in your hand. It is waiting for you to have an idea.",
         "            ") + """          }
        }
      }
    }
""")
    r += looks({
        "fence|grass|valley|hill": "A rail fence, and beyond it a meadow, a stubble "
                                   "field, the first yellow trees. No engine anywhere. "
                                   "You can hear a crow from a mile off.",
        "yard|plant": "A kitchen garden against the fence: leeks, kale, the last beans. "
                      "Somebody planted it when it was a hobby. It has been promoted.",
        "line|laundry": "A washing line of bandages, boiled and pegged out to dry. She washes "
                "them and uses them again.",
        "barn": "The corner of a wooden barn, at the end of the path. Something in it "
                "bleats.",
        "door|practice": "The back door of the practice, green, with a window.",
        "tree": "Trees along the far field, turning. Autumn is coming, power or no power.",
        "sky|sun|cloud": "A wide sky with slow clouds. No vapour trails. You hadn't "
                         "noticed until now how many there used to be.",
        "path": "A trodden path from the back door to the barn.",
        "window": "A small dark window. The washroom, at a guess.",
    })
    hint = (HINT, HINT_LAST)
    return room(CH, 30, "Logic 30: the yard. o1 the pump handle, o2 the water from the "
                        "spout, o3 the bucket (on the fence post, or under the spout). "
                        "v70 = what a stroke of the pump gives (1 nothing, 2 water on "
                        "the slab, 3 a full bucket), v71 = the command understood. The "
                        "back door -> 29, right edge -> 31.",
                "#define handle o1\n#define stream o2\n#define bucket o3\n", init, cycle,
                "  v71 = 0;\n" + r + common(), hint=hint)


# ----------------------------------------------- 31: kennels and goat pen
def logic31():
    import ch4
    sx, sy = ch4.SHY
    ax, ay = ch4.GOAT_A
    gx, gy = ch4.GOAT_B
    wx, wy = ch4.TROUGH_W
    hx, hy = ch4.GTROUGH_W
    k3 = ch4.KENNELS[2]
    px = ch4.PEN_X
    at_dogs = "tx < 92 && ty < 146"
    at_shy = f"tx > {k3[0] - 30} && tx < {k3[1] + 8} && ty < 146"
    at_pen = f"tx > {px - 26}"
    init = enter(31, (111, 112)) + "  set(murphy_hidden);\n" \
        + obj("shy", 112, 2, sx, sy, pri=8, cycle=True, speed=7) \
        + obj("goata", 112, 0, ax, ay, cycle=True, speed=6) \
        + obj("goatb", 112, 1, gx, gy, cycle=True, speed=9) \
        + obj("water", 111, 6, wx, wy, pri=11, draw=False) \
        + obj("gwater", 111, 10, hx, hy, pri=13, draw=False) + """  if (shy_calm) {
    set.loop(shy, 3);
  }
  if (dogs_watered) {
    draw(water);
    stop.cycling(water);
  }
  if (goats_watered) {
    draw(gwater);
    stop.cycling(gwater);
  }
  v70 = 0;
""" + ego_in({30: (6, 142)}, (6, 142)) \
        + once("seen31", ["The barn. Three kennels along the back wall with hutches on "
                          "top; a pen with two goats on the right; hay bales in the "
                          "corner. Everything alive in here turns to look at you. "
                          "Everything except the grey dog in the last kennel."])
    cycle = """if (cut_step == 0 && ego_edge_code == left_edge) {
  new.room(30);
}
if (cut_step == 5 && wait_timer == 0) {
  cut_step = 0;
""" + prs(["You stay where you are. After a long while a grey nose comes through the "
           "bars and reads your whole week in three sniffs.",
           "Then he drinks from the trough, with his eyes on you all the time. He "
           "doesn't wag. He sits up, though. It's a start."], "  ") + """}
"""
    after = """if (cut_step == 0 && chores_told == 0 && dogs_watered && goats_watered &&
    goats_fed && shy_calm) {
  chores_told = 1;
  if (has("bucket")) {
    drop("bucket");
  }
""" + prs(["You hang the bucket on a nail by the barn door and look round. Everybody has "
           "water. Everybody has food. Nobody is afraid. When did you last get three "
           "things right in one day?",
           "From the house, Vale's voice: \"That'll do! Wash your hands and come in. "
           "Kitchen - the PRIVATE door!\""], "  ") + "}\n"
    r = said_if([["look"], ["look", "barn"]],
                pr("A wooden barn. Three kennels: BO, PIP, and one with a question mark "
                   "on its card. Hutches on top with rabbits and a cat. A long trough "
                   "for the dogs. On the right a pen with two goats, a trough on its "
                   "rail, hay bales in the corner. The door to the yard is on the left."))
    # watering
    r += said_if([["give", "water", "dogs"], ["water", "dogs"], ["fill", "trough", "dogs"],
                  ["give", "dogs", "water"], ["use", "bucket", "dogs"],
                  ["give", "water", "murphy"], ["water", "murphy"], ["give", "water", "kennel"],
                  ["give", "bucket", "dogs"], ["give", "water", "bo"], ["give", "water", "shy"],
                  ["give", "dogs", "drink"], ["give", "murphy", "water"]],
                 "    v71 = 1;\n")
    r += said_if([["give", "water", "goat"], ["water", "goat"], ["fill", "trough", "goat"],
                  ["give", "goat", "water"], ["use", "bucket", "goat"],
                  ["give", "bucket", "goat"], ["put", "water", "pen"],
                  ["give", "goat", "drink"], ["put", "water", "trough", "goat"]],
                 "    v71 = 2;\n")
    r += said_if([["fill", "trough"], ["put", "water", "trough"], ["put", "water"],
                  ["use", "bucket", "trough"], ["empty", "bucket", "trough"],
                  ["empty", "bucket"], ["use", "bucket"], ["put", "bucket", "trough"],
                  ["give", "water"], ["fill", "trough", "rol"], ["put", "water", "rol"],
                  ["use", "water"], ["water", "dogs", "rol"], ["put", "bucket"],
                  ["water", "rol"], ["use", "water", "trough"]],
                 """    v71 = 1;
    if (tx > 84) {
      v71 = 2;
    }
""")
    nowater = [
        ("!bucket_got", "With what? There's a bucket on the fence post in the yard, and a "
                        "pump to fill it at."),
        ("bucket_w == 0", "The bucket is empty. The pump is in the yard."),
        ("bucket_w == 1", "Barrel water? You wouldn't drink it. Neither should they."),
    ]
    r += """  if (v71 == 1) {
    v71 = 0;
""" + near(at_dogs, "The dogs' trough runs along the front of the kennels. Walk over.",
           cascade([("dogs_watered", "The trough is full. Bo is still drinking, as if "
                                     "somebody might take it away again.")] + nowater,
                   "@", ind="      "), "    ").replace(
        pr("@", "              "),
        """              bucket_w = 0;
              set(dogs_watered);
              draw(water);
              stop.cycling(water);
              """ + P("dogs", 2) + """
""" + prs(["You tip the bucket into the trough. Bo and Pip drink shoulder to shoulder, "
           "the way you would if somebody turned the taps back on.",
           "The grey dog in the third kennel doesn't come forward. He watches the "
           "water. Then he watches you."], "              ")) + """  }
  if (v71 == 2) {
    v71 = 0;
""" + near(at_pen, "The goats' trough hangs on the rail of the pen, on the right. Walk "
                   "over.",
           cascade([("goats_watered", "Their trough is full. The brown goat is washing "
                                      "her beard in it.")] + nowater,
                   "@", ind="      "), "    ").replace(
        pr("@", "              "),
        """              bucket_w = 0;
              set(goats_watered);
              draw(gwater);
              stop.cycling(gwater);
              """ + P("goats", 2) + """
""" + pr("You pour the water into the trough on the rail. The white goat drinks. The "
         "brown one waits her turn by eating your sleeve.", "              ")) + "  }\n"
    # hay
    r += said_if([["feed", "goat"], ["give", "hay", "goat"], ["give", "hay"], ["get", "hay"],
                  ["put", "hay", "pen"], ["use", "hay"], ["give", "goat", "hay"],
                  ["give", "feed", "goat"], ["put", "hay"], ["put", "hay", "rol"],
                  ["give", "straw", "goat"], ["get", "straw"], ["use", "pitchfork"],
                  ["get", "pitchfork"], ["feed", "goat", "rol"], ["give", "hay", "rol"],
                  ["feed", "dogs", "hay"], ["get", "hay", "rol"]],
                 near(at_pen, "The hay and the goats are on the right side of the barn. "
                              "Walk over.",
                      """      if (goats_fed) {
""" + pr("They have hay. They would like your shoelaces as well, but they have hay.",
         "        ") + """      }
      else {
        set(goats_fed);
        """ + P("hay", 2) + """
""" + pr("You pull an armful of hay off the top bale - it prickles everywhere at once - "
         "and drop it over the rail. Both goats stop looking at you as if you were the "
         "hay.", "        ") + "      }\n"))
    # the grey dog
    r += reply([["open", "kennel"], ["open", "cage"], ["pet", "murphy"], ["pet", "shy"],
                ["get", "murphy"], ["get", "shy"], ["open", "door"], ["touch", "murphy"],
                ["open", "kennel", "rol"], ["enter", "kennel"]],
               "You reach for the latch of the third kennel. The grey dog flattens "
               "himself against the back wall and shows you every tooth he owns. You "
               "take your hand back while it is still yours. Not like that.",
               pre="!shy_calm && ")
    r += said_if([["sit"], ["kneel"], ["wait"], ["talk", "murphy"], ["talk", "shy"],
                  ["calm", "murphy"], ["calm", "shy"], ["calm"], ["whisper"],
                  ["whisper", "murphy"], ["sit", "rol"], ["kneel", "rol"],
                  ["talk", "murphy", "rol"], ["talk", "shy", "rol"], ["give", "feed"],
                  ["give", "feed", "murphy"], ["give", "feed", "shy"], ["feed", "murphy"],
                  ["feed", "shy"], ["give", "murphy", "feed", "murphy"], ["whistle"],
                  ["give", "murphy", "feed"], ["give", "murphy", "feed", "shy"],
                  ["give", "murphy", "murphy", "feed"], ["give", "murphy", "feed", "rol"],
                  ["wait", "rol"], ["calm", "rol"], ["talk"], ["use", "feed"],
                  ["give", "hand"], ["show", "hand"]],
                 near(at_shy, "From across the barn? Go nearer to the last kennel. Not "
                              "too near.",
                      """      if (shy_n == 0) {
        shy_n = 1;
""" + pr("You sit down on the concrete a little way off, not looking at him, and roll "
         "a few pieces of Murphy's dog food towards the bars. Then you tell the wall "
         "about your week. The growling stops somewhere around day three.",
         "        ") + """      }
      else {
        if (!dogs_watered) {
""" + pr("He has stopped growling. He keeps looking past you, at the dry trough. Trust "
         "might come easier after a drink.", "          ") + """        }
        else {
          set(shy_calm);
          """ + P("shy", 3) + """
          set.loop(shy, 3);
          wait_timer = 5;
          cut_step = 5;
        }
      }
"""), pre="!shy_calm && ")
    r += reply([["pet", "murphy"], ["pet", "shy"], ["talk", "murphy"], ["talk", "shy"],
                ["calm", "murphy"], ["sit"], ["kneel"], ["wait"], ["calm"]],
               "You put two fingers through the bars. The grey dog lets you scratch one "
               "ear. Just the one. Somebody used to do that for him.", pre="shy_calm && ")
    r += reply([["open", "kennel"], ["open", "cage"], ["get", "murphy"], ["get", "shy"],
                ["get", "dogs"]],
               "He stays here. Vale will know what to do with a dog that has decided to "
               "try again.", pre="shy_calm && ")
    r += said_if([["look", "shy"], ["look", "murphy"], ["look", "name"], ["look", "card"],
                  ["look", "mark"]],
                 """    if (shy_calm) {
""" + pr("The grey dog sits at the front of his kennel and watches the door you came in "
         "by. The card still says '?'. He'll need a name. That's Vale's department.",
         "      ") + """    }
    else {
""" + pr("A big grey dog, pressed into the back corner of the last kennel, all eyes. "
         "The card on the door says only: ?", "      ") + "    }\n")
    r += reply([["feed", "dogs"], ["give", "feed", "dogs"], ["feed", "bo"], ["feed", "rol"]],
               "Their bowls were filled this morning. It's water they have been missing.")
    r += reply([["pet", "dogs"], ["pet", "bo"], ["talk", "dogs"], ["talk", "bo"]],
               "Bo leans on the bars to be scratched. Pip spins twice and falls over. "
               "Neither has heard about the end of the world.")
    r += reply([["pet", "goat"], ["talk", "goat"], ["get", "goat"]],
               "The white goat allows it. The brown goat eats a button off your cuff and "
               "looks you in the eye while she does it.")
    r += reply([["pet", "rabbit"], ["pet", "cat"], ["get", "rabbit"], ["get", "cat"],
                ["talk", "cat"], ["open", "rabbit"]],
               "The rabbits go on chewing. The cat gives you the look cats gave people "
               "before the blackout as well.")
    r += looks({
        "kennel|cage|dogs|bo": "Three kennels with barred doors. BO, a brown mutt with "
                               "one ear up. PIP, small, white and mostly tail. And the "
                               "third, with a question mark.",
        "rabbit|cat": "Hutches on top of the kennels: rabbits in two of them and a grey "
                      "cat in the middle one, who clearly considers the arrangement an "
                      "insult.",
        "goat|pen": "Two goats behind a rail, one white with a brown patch, one brown. "
                    "They have the look of old ladies who have seen your sort before.",
        "trough": "The dogs' trough runs along the kennels; the goats' hangs on the rail "
                  "of their pen. Both are filled by hand. By whose hand is today's "
                  "question.",
        "hay|straw": "Hay bales, stacked in the corner. The whole barn smells of summer, "
                     "kept for later.",
        "lantern|lamp": "A storm lantern on the beam. Oil, not mains. This barn was "
                        "ready for the blackout a hundred years early.",
        "pitchfork|tool": "A pitchfork against the wall. You have only ever seen one in "
                          "cartoons, in the hands of a mob.",
        "window": "A small window over the pen. The goats have chewed the sill.",
        "door|yard": "The barn door stands open on the yard. Daylight comes in as far as "
                     "the kennels.",
        "floor|wall": "Plank walls and a swept concrete floor.",
    })
    hint = (HINT, HINT_LAST)
    return room(CH, 31, "Logic 31: the kennels and the goat pen. o1 the grey dog (view "
                        "112 loop 2 cowering, 3 sitting up), o2/o3 the goats, o4/o5 "
                        "water in the troughs. v71 = which trough a command means. "
                        "Left edge -> 30.",
                "#define shy o1\n#define goata o2\n#define goatb o3\n#define water o4\n"
                "#define gwater o5\n", init, cycle, "  v71 = 0;\n" + r + common(),
                after=after, hint=hint)


# -------------------------------------------------------- 32: the kitchen
def logic32():
    import ch4
    vx, vy = ch4.VALE32
    cx, cy = ch4.CANDLE
    bx, by = ch4.BREAD
    k1, k2 = ch4.KTABLE
    at_table = f"tx > {k1 - 16} && tx < {k2 + 10}"
    init = enter(32, (110, 111)) + "  set(murphy_hidden);\n" \
        + obj("vale", 110, 0, vx, vy) \
        + obj("flame", 111, 7, cx, cy, pri=12, cycle=True, speed=3) \
        + obj("bread", 111, 8, bx, by, pri=12, draw=False) \
        + obj("key", 111, 9, k1 + 22, by - 1, pri=12, draw=False) + """  if (!bread_got) {
    draw(bread);
    stop.cycling(bread);
  }
  if (mill_told && !has("mill key")) {
    draw(key);
    stop.cycling(key);
  }
""" + ego_in({29: (112, 158)}, (112, 158)) \
        + once("seen32", ["Evening in the kitchen. A wood stove ticks, a candle burns on "
                          "the table, and there is a smell you had filed under Things "
                          "That Used To Exist: fresh bread.",
                          "\"Sit,\" says Vale. \"A wood stove doesn't care about power "
                          "cuts. Neither does my mother's recipe.\""])
    night = pr("\"You sleep here, by the stove. He'll be on four legs by morning - "
               "terriers are mostly spite. Take the road down to the river and follow "
               "the alders.\"", "    ") + "    new.room(33);\n"
    cycle = """if (cut_step == 0 && ego_edge_code == bottom_edge) {
  if (mill_told && !has("mill key")) {
""" + back("ty", 160, "\"You're forgetting something,\" says Vale, and nods at the key on "
                      "the table.", "    ") + """  }
  else {
    if (has("mill key")) {
      new.room(33);
    }
    else {
      new.room(29);
    }
  }
}
if (cut_step == 5 && wait_timer == 0) {
  cut_step = 0;
""" + prs(["\"Where are you two going?\" You open your mouth and find no answer in it. "
           "Away. Away was the whole plan.",
           "\"Down the valley there's an old water mill. Alder Mill. It's my brother's. "
           "He went to the city on the second day, to help, and the mill has stood "
           "still ever since.\"",
           "\"It doesn't need a grid. It needs water, and somebody stubborn. Get it "
           "turning and every farm in this valley can grind its grain again.\" She lays "
           "a heavy iron key on the table. \"He would want it used.\""], "  ") + """}
"""
    r = said_if([["look"], ["look", "kitchen"]],
                pr("A wood-panelled kitchen by candle light: a black stove with a kettle, "
                   "a table and a chair, shelves with a few jars and tins, a dead fridge "
                   "with a note on it, a window full of dusk. Vale stands by the stove."))
    r += said_if([["talk", "vale"], ["talk", "vale", "rol"], ["talk"], ["thank", "vale"],
                  ["thank"], ["talk", "mill"], ["talk", "vale", "mill"], ["hello"],
                  ["talk", "vale", "brother"], ["talk", "brother"], ["talk", "rol"]],
                 """    if (!bread_got) {
      set(bread_got);
      get("bread");
      erase(bread);
""" + prs(["\"For the water and the hay. And for sitting with the grey one - I watched "
           "from the window.\" Vale wraps the loaf in a cloth and fills your bag of dog "
           "food to the top from a sack.",
           "You say it's too much. She says she's a doctor and you'll take what is "
           "prescribed."], "      ") + """    }
    else {
      if (!mill_told) {
        set(mill_told);
        draw(key);
        stop.cycling(key);
        wait_timer = 3;
        cut_step = 5;
      }
      else {
        if (has("mill key")) {
""" + blk(night, "      ") + """        }
        else {
""" + pr("\"Take it,\" says Vale. \"A key in a drawer never ground a sack of "
         "flour.\"", "          ") + """        }
      }
    }
""")
    r += said_if([["get", "key"], ["get", "key", "rol"], ["get", "mill", "key"]],
                 """    if (has("mill key")) {
""" + pr("It's in your pocket. You keep checking.", "      ") + """    }
    else {
      if (!mill_told) {
""" + pr("What key?", "        ") + """      }
      else {
""" + near(at_table, "The key lies on the table. Walk over to it.", """          erase(key);
          get("mill key");
          """ + P("key", 3) + """
""" + prs(["You pick up the key. Iron, heavy, worn smooth by a hundred years of the "
           "same pocket.",
           "For five days you have been going away from things. This is the first "
           "thing you could go TO."], "          "), "        ") + """      }
    }
""")
    r += said_if([["get", "bread"], ["eat", "bread"], ["get", "bread", "rol"]],
                 pr("It isn't yours. Yet, perhaps. Manners survived the blackout, just "
                    "about."), pre="!bread_got && ")
    r += said_if([["sleep"], ["sleep", "rol"], ["go", "bed"]],
                 blk(night, ""), pre='has("mill key") && ')
    r += reply([["read", "note"], ["read", "fridge"]],
               "A note under a magnet: USE THE CELLAR. IT IS COLDER THAN YOU ARE.")
    r += reply([["sit"], ["sit", "rol"], ["use", "chair"]],
               "You sit. The chair is the first thing in five days that expects nothing "
               "of you. Vale puts a bowl of soup in front of you without asking.")
    r += reply([["eat"], ["eat", "rol"], ["drink"], ["drink", "rol"]],
               "Soup, from a pot on the stove. Leek, potato, and something generous. You "
               "had forgotten that food could be hot.")
    r += looks({
        "vale": "Without the white coat's authority she is a tired woman in a green "
                "sweater who has not sat down today either.",
        "stove|fire|kettle": "A black iron stove with a kettle on top and a fire behind "
                             "the grate. The warmest thing you have stood next to since "
                             "Monday.",
        "candle|lamp": "One candle in a saucer. It lights the table and not much else. "
                       "It is enough.",
        "table|plate|glass|jar": "A scrubbed table with a candle on it; shelves above with a "
                             "few jars and tins, turned label-out, the way you'd count "
                             "them.",
        "bread": "A round loaf with a split crust. You'd forgotten bread came from "
                 "people.",
        "key": "A heavy iron key on a loop of twine.",
        "window|sky": "Dusk over the valley, and the first star. No lights down there. "
                      "Not one.",
        "fridge|note": "The fridge is a cupboard now. A note under a magnet: USE THE "
                       "CELLAR. IT IS COLDER THAN YOU ARE.",
        "sink|bucket": "A sink with a bucket standing in it, doing the tap's job.",
        "chair": "A wooden chair. Just the one at the table. She has been eating alone.",
        "floor|wall": "Wood panelling gone dark with a hundred years of stove.",
        "door": "The way back to the treatment room is behind you.",
        "brother|mill|alder": "Her brother's mill, down the valley. She says his name "
                              "the way people do when they haven't heard from somebody.",
    })
    hint = (HINT, HINT_LAST)
    return room(CH, 32, "Logic 32: the kitchen in the evening (only once the work is "
                        "done). o1 Vale, o2 the candle flame, o3 the bread, o4 the mill "
                        "key. Bottom -> 29, or -> 33 once he has the key.",
                "#define vale o1\n#define flame o2\n#define bread o3\n#define key o4\n",
                init, cycle, r + common(), solids=[(None, vx, 11, vy)], hint=hint)


# ------------------------------------------------ 33: film, the morning after
def logic33():
    import ch4
    dx, dy = ch4.DOOR_OBJ
    vx, vy = ch4.VALE28
    ox, oy = ch4.OUT28
    road = ch4.ROAD33
    init = film_in(28, (1, 74, 110, 111)) \
        + obj("door", 111, 0, dx, dy, pri=5) \
        + obj("vale", 110, 0, vx, vy, pri=6) \
        + obj("mitch", 1, 2, ox + 6, oy + 14, cel=0) \
        + obj("murph", 74, 2, ox + 1, oy - 2, cel=0, draw=False)
    walk_off = do(f"""  erase(door);
  erase(vale);
  erase(mitch);
  erase(murph);
""" + picture(33) + f"""  show.pic();
  set.loop(mitch, 3);
  set.loop(murph, 3);
  position(mitch, {road[0][0]}, {road[0][1]});
  position(murph, {road[0][0] + 16}, {road[0][1]});
  draw(mitch);
  draw(murph);
""" + move("mitch", road[2][0], road[2][1], 1, "move_done")
                  + move("murph", road[2][0] + 14, road[2][1] + 2, 1, "move2_done"), wait=6)
    lst = [
        sub("", "Morning. Mitchell slept eight hours on a kitchen floor and would not "
                "have swapped it for a hotel."),
        do(f"""  draw(murph);
  set.loop(murph, 2);
""" + move("murph", ox + 26, oy + 24, 1, "move2_done"), wait=4),
        sub("", "Murphy comes out of the door on four legs. He tries all of them, twice."),
        (do(f"""  set.loop(murph, 1);
""" + move("murph", ox - 22, oy + 30, 2, "move2_done")), "isset(move2_done)"),
        (do(f"""  set.loop(murph, 0);
""" + move("murph", ox + 20, oy + 16, 2, "move2_done") + """  set.loop(vale, 2);
  anim_speed = 4;
  cycle.time(vale, anim_speed);
  start.cycling(vale);
"""), "isset(move2_done)"),
        sub("VALE", "Keep that bandage dry. Two days."),
        (do("  stop.cycling(murph);\n  set.loop(murph, 2);\n  stop.cycling(vale);\n"
            "  set.loop(vale, 0);\n  set.cel(vale, 0);\n"), "isset(move2_done)"),
        sub("MITCHELL", "I'll tell him. He never listens."),
        sub("VALE", "The road down to the river. Where the alders start, that's the mill."),
        sub("MITCHELL", "I've never fixed anything that didn't have a reset button."),
        sub("VALE", "Then it's time you did."),
        do("  clear.lines(22, 24, 0);\n  set.loop(vale, 2);\n  start.cycling(vale);\n", wait=14),
        walk_off,
        sub("", "For the first time since the lights went out, Mitchell is not walking "
                "away from something."),
        (sub("", "He is walking to it."), "isset(move_done)"),
        do("  stop.cycling(mitch);\n  stop.cycling(murph);\n", wait=10),
    ]
    return film(CH, 33, "Logic 33: the film of the next morning. Pic 28: Vale in the "
                        "doorway, Mitchell on the path, Murphy comes out on four legs; "
                        "pic 33: the two of them walk down the road into the valley. "
                        "-> 34.",
                "#define door o1\n#define vale o2\n#define mitch o3\n#define murph o4\n",
                init, lst, nxt=34)


def logics():
    return {28: logic28(), 29: logic29(), 30: logic30(), 31: logic31(), 32: logic32(),
            33: logic33()}
