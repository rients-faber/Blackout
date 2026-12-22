"""Blackout, chapter 2: DAY 3, "No Way Out" (rooms 14-21, 45 points).

14 the north harbour (pic 14; first the title card, pic 114): Ana (o1),
   the volunteer at the tanker's tap (o2), smoke (o3). Left: the city (no
   way back), right edge -> 15.
15 the quay: the dead pump station, the fouled river, a bench. Left edge
   -> 14, right edge -> 16.
16 the great bridge at dusk: the barricade (drum fires o1/o2), the family
   (o3), a shot (o4). Bottom edge -> 15, the gap in the right rail -> 17.
17 under the bridge: the gate (o1), the strap (o2), the cable duct.
   Left (the stairs) -> 16, right edge -> 18 once the gate is open.
18 the boathouse: canvas o1, tar o2, boat hook o3, oars o4, toolbox o5,
   the hull's hole o6. Left edge -> 17; LOOK BOAT -> 19; LAUNCH -> 20.
19 the hull in close-up (pic 19 / 119 / 219). LEAVE -> 18.
20 the crossing (typed, no walking): the boat o1, the wreck o2, fires
   o3-o5. -> 21.
21 film: the night under the upturned boat. -> 22 (chapter 3).

The chain (45 points):
  14: talk to ana                                             +2
      give batteries to ana                                   +5
      fill bottle (at the tanker, once Ana has spoken for you) +3
  15: give water to murphy                                    +3
      (he trots off to the river steps) whistle               +5  whistle_known
  16: give chocolate to family (after the scene at the cars)  +4
  17: send murphy through the duct                            +3
      whistle (he pulls the strap: the latch lifts)           +5
  18: get canvas +1, open toolbox / get hammer +1, get tar +1,
      get hook, get oars (with the hook) +2
  19: patch hole (canvas + hammer) +3, tar patch +3
  18: launch boat                                             +1
  20: row; push the wreck off with the hook (or row hard)     +3
      bail; row -> 21
Deaths: death_river (15: drink from the river twice), death_bridge (16:
walk up to the barricade twice), death_drowned (20: the wreck hits you
after its warning; or STAND UP twice). None while tour_on.
"""
import os
import sys

TOOLS = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [TOOLS, os.path.join(TOOLS, "..", "art")]
from genlib import *        # noqa: E402,F401,F403
import genlib               # noqa: E402

CH = 2
P = lambda key, n: pts(CH, key, n)      # noqa: E731

genlib.COL["ANA"] = 11

DEFINES = """
#define card_done           f150  // the DAY 3 card has been shown
#define ana_met             f151
#define ana_helped          f152  // she has the batteries: the tanker is open to you
#define ch2_bottle_full         f153
#define river_warned        f154
#define murphy_drank        f155
#define bridge_seen         f156  // the family at the cars, the shot
#define bridge_warned       f157
#define choc_given          f158
#define murphy_through      f159  // he is beyond the gate
#define gate_open           f160
#define box_open            f161
#define hull_patched        f162
#define hull_tarred         f163
#define stand_warned        f164
#define wreck_passed        f165
#define boat_bailed         f166
#define murphy_sniff        f167  // 15: he has trotted off to the river steps
#define gate_told           f168
#define sniff_told          f169
#define seen14              v140  // first looks (0/1)
#define seen15              v141
#define seen16              v142
#define seen17              v143
#define seen18              v144
#define seen19              v145
#define row_stage           v146  // the crossing: 0 .. 5
#define wreck_t             v147
#define ana_n               v148  // what Ana says next
#define fam_n               v149
"""

WORDS = {
    0: "hard north upstream",
    43: "concrete asphalt",
    44: "tray abutment",
    326: "boathouse",
    477: "container containers",
    551: "quay",
    569: "chocks",
    339: "wreckage cruiser hulk",
    204: "taste",
    352: "grating",
    1012: "point",
    740: "ana nurse woman",
    741: "batteries battery",
    742: "tanker truck lorry",
    743: "river harbour basin sheen",
    744: "chocolate candy",
    745: "volunteer luis vest",
    746: "queue line",
    747: "tent canopy aid",
    748: "fountain",
    749: "barrel drum barrels drums",
    750: "gunmen gunman soldiers robbers rifles rifle barricade toll roofs",
    751: "mother father parents girl daughter sweater",
    752: "latch lock padlock hinge",
    753: "canvas sailcloth cloth",
    754: "tar pitch tin varnish",
    755: "tacks nails nail tack",
    756: "oars oar",
    757: "toolbox",
    758: "seal smear caulk waterproof spread apply daub",
    759: "row paddle",
    760: "bail scoop",
    761: "teach train",
    762: "share",
    763: "cranes crane",
    764: "warehouse",
    765: "tap valve",
    766: "railing rail rails",
    767: "bollard bollards",
    768: "rafters beams beam girders",
    769: "ferry pontoon",
    770: "workbench",
    771: "vice",
    772: "fend dodge",
    773: "mesh razor",
    774: "suitcase shoe",
    775: "skyline buildings",
    776: "kneel crouch",
    777: "back away",
    778: "bow stern thwart side",
    779: "shot",
}

ITEMS = [
    (16, "canvas", "canvas|sail",
     "A piece of old sailcloth, stiff with salt. Big enough to cover a hole the size of "
     "a dinner plate."),
    (17, "hammer", "hammer|tacks",
     "A claw hammer and a tobacco tin of tacks. The tin says the tobacco was mild."),
    (18, "tin of tar", "tar",
     "Half a tin of roofing tar, still soft under its skin. It smells like a road in "
     "August."),
    (19, "boat hook", "hook",
     "A boat hook: eight feet of ash pole with a brass hook on the end. For reaching "
     "things, and for keeping things at a distance."),
    (20, "oars", "oars",
     "A pair of oars. One blade is red. The other used to be."),
]

DEATHS = [
    (20, "death_river",
     "You drink. It tastes of pennies and worse. By midnight you know exactly what the "
     "sewage pumps were for. Murphy stays with you to the end, which is not long."),
    (21, "death_bridge",
     "You walk up to the cars with your hands open. They wanted the bag. Then they "
     "wanted you to stop arguing about the bag. One shot; nobody on the bridge turns "
     "round."),
    (22, "death_drowned",
     "The river is colder than anything has a right to be, and it is going somewhere "
     "in a hurry. You were never much of a swimmer. Murphy is. He looks for you a long "
     "time."),
]

STOPS = [
    (14, ""),
    (15, 'set(card_done);\nset(ana_met);\nset(ana_helped);\ndrop("spare batteries");\n'
         'set(ch2_bottle_full);\nscore = 75;'),
    (16, 'set(murphy_drank);\nset(whistle_known);\nscore = 83;'),
    (17, 'set(bridge_seen);\nset(choc_given);\ndrop("chocolate");\nscore = 87;'),
    (18, 'set(murphy_through);\nset(gate_open);\nscore = 95;'),
    (19, 'get("canvas");\nget("hammer");\nget("tin of tar");\nget("boat hook");\n'
         'get("oars");\nset(box_open);\nscore = 100;'),
    (20, 'set(hull_patched);\nset(hull_tarred);\ndrop("canvas");\ndrop("hammer");\n'
         'drop("tin of tar");\nscore = 107;'),
    (21, 'set(wreck_passed);\nset(boat_bailed);\nscore = 110;'),
]

DONE = ('drop("oars");\ndrop("boat hook");\ndrop("canned food");\ndrop("sealed water");\n'
        'drop("chocolate");\ndrop("spare batteries");\nscore = 110;')

# ---------------------------------------------------------------------------
# TEST SCAFFOLD: in a working copy where chapters 0 and 1 are still
# placeholders, their items don't exist and nothing gives the state this
# chapter starts in. Lend the placeholders the contract's items and end
# state, so this chapter builds and its tour starts right. With the real
# chapters (ITEMS not empty) this does nothing.
# ---------------------------------------------------------------------------
import gen_ch0      # noqa: E402
import gen_ch1      # noqa: E402
if not gen_ch0.ITEMS and not gen_ch1.ITEMS:
    gen_ch0.ITEMS = [(n, name, name.split()[-1], "(chapter 0's item.)") for n, name in (
        (1, "backpack"), (2, "water bottle"), (3, "crackers"), (4, "flashlight"),
        (5, "phone"), (6, "first aid kit"), (7, "radio"))]
    gen_ch1.ITEMS = [(n, name, name.split()[-1], "(chapter 1's item.)") for n, name in (
        (10, "canned food"), (11, "dog food"), (12, "chocolate"), (13, "spare batteries"),
        (14, "sealed water"))]
    gen_ch1.DONE = "".join(f'get("{n}");\n' for n in (
        "backpack", "water bottle", "crackers", "flashlight", "phone", "first aid kit",
        "radio", "canned food", "dog food", "chocolate", "spare batteries",
        "sealed water")) + "set(murphy_with);\nreset(pajamas_on);\nscore = 65;"
    _stubs = gen_ch1.logics

    def _logics():
        """Room 13's placeholder hands over chapter 1's end state, so that
        chapter 2 can be played from the start without the tour."""
        out = _stubs()
        out[13] = out[13].replace("  new.room(14);", "".join(
            "  " + l + "\n" for l in gen_ch1.DONE.split("\n")) + "  new.room(14);")
        return out
    gen_ch1.logics = _logics
    gen_ch0.WORDS = {660: "phone", 661: "crackers", 662: "flashlight torch"}
    gen_ch1.WORDS = {700: "can cans beans", 701: "kit", 702: "backpack pack bag"}

HINT = [
    ("!ana_met", "That nurse with the radio looks like the one person here who knows "
                 "what's going on. Talk to her."),
    ("!ana_helped", "Ana's radio is dying, and there are spare batteries in the pack. "
                    "Give them to her."),
    ("!ch2_bottle_full", "Ana spoke for you at the tanker. Fill the bottle there before "
                     "anybody changes their mind."),
    ("!murphy_drank", "Murphy hasn't had a drink all day. Somewhere quieter than this, "
                      "along the quay: give him water."),
    ("!whistle_known", "Murphy doesn't answer to his name, not from you. Something "
                       "simpler, then. You can whistle. Sort of."),
    ("!bridge_seen", "The big bridge north of the harbour is the way out of the city. "
                     "Go and look at it."),
    ("!gate_open && !murphy_through",
     "Not over the bridge. Under it, then: the service stairs by the right rail. A "
     "gate, and a duct beside it that only a small dog would fit."),
    ("!gate_open", "Murphy is on the right side of that gate, next to the strap on the "
                   "latch. He knows one signal. Whistle."),
    ('!hull_patched && !has("canvas")',
     "The rowing boat in the boathouse has a hole in her. Something to cover it: that "
     "old sail on its peg."),
    ('!hull_patched && !has("hammer")',
     "Canvas won't hold itself on. The toolbox on the workbench."),
    ("!hull_patched", "Canvas, hammer, tacks. Look at the boat and patch that hole."),
    ('!hull_tarred && !has("tin of tar")',
     "A canvas patch will leak like a tea bag. Something to seal it: the shelf over "
     "the workbench."),
    ("!hull_tarred", "Tar the patch. Look at the boat again."),
    ('!has("oars") && !has("boat hook")',
     "No oars, no crossing. They lie on the beams under the roof, out of reach. That "
     "boat hook by the wall is long, though."),
    ('!has("oars")', "Fish the oars off the beams with the boat hook."),
]
HINT_LAST = "She'll float, or she won't. Launch the boat."


def blk(code, ind="    "):
    return "".join(ind + l + "\n" for l in code.strip("\n").split("\n"))


def near(cond, far, body, ind="    "):
    """body when Mitchell stands where cond says, else the 'walk over' text."""
    return (f"{ind}if ({cond}) {{\n" + body + f"{ind}}}\n{ind}else {{\n"
            + pr(far, ind + "  ") + f"{ind}}}\n")


def alts(forms, word, others):
    """The forms, and each form that holds word again with every other word."""
    out = list(forms)
    for f in forms:
        if word in f:
            out += [[o if w == word else w for w in f] for o in others]
    return out


def once(var, text, ind="  "):
    """The room's first look."""
    msgs = [text] if isinstance(text, str) else text
    return (f"{ind}if ({var} == 0) {{\n{ind}  {var} = 1;\n" + prs(msgs, ind + "  ")
            + f"{ind}}}\n")


def common():
    """Replies that work in every walking room of the chapter."""
    r = said_if([["drink"], ["drink", "water"], ["drink", "bottle"], ["drink", "water", "bottle"]],
                """    if (ch2_bottle_full) {
""" + pr("One mouthful, and the cap back on. A full bottle has to get two of you a long "
         "way.", "      ") + """    }
    else {
""" + pr("Two warm mouthfuls left in the bottle. You take one of them and feel no "
         "better about the other.", "      ") + "    }\n")
    r += reply([["eat", "chocolate"], ["eat", "candy"]],
               "Not yet. Chocolate is for when things are really bad, and you have a "
               "feeling today isn't finished.", pre='has("chocolate") && ')
    r += reply([["eat", "can"], ["eat", "food"], ["open", "can"], ["eat"]],
               "Save it. Tonight you'll want it more than you do now.")
    r += reply([["use", "phone"], ["call", "phone"], ["look", "phone"]],
               "No bars, no network, eleven percent of battery and a photo of a pizza "
               "as wallpaper. You put it away.".replace("percent", "per cent"))
    r += reply([["use", "radio"], ["listen", "radio"], ["listen"]],
               "The same emergency loop as yesterday, fainter: stay indoors, conserve "
               "water, await instructions. Nobody says whose.")
    r += reply([["feed", "murphy"], ["give", "food", "murphy"]],
               "Murphy had his breakfast out of the bag this morning. He would like "
               "you to know that was a long time ago. Tonight, buddy.")
    return r


WATER_FORMS = [["give", "water", "murphy"], ["give", "murphy", "water"], ["share", "water"],
               ["share", "water", "murphy"], ["give", "water"], ["put", "water", "hand"],
               ["give", "bottle", "murphy"], ["give", "drink", "murphy"],
               ["give", "murphy", "drink"], ["water", "murphy"], ["share", "bottle"],
               ["give", "murphy", "bottle"], ["share", "water", "rol"], ["feed", "murphy", "water"],
               ["use", "bottle", "murphy"], ["use", "water", "murphy"]]


# --------------------------------------------------- 14: the north harbour
def logic14():
    import ch2
    ax, ay = ch2.ANA
    vx, vy = ch2.VOL
    sx, sy = ch2.SMOKE14
    fl = ch2.FL14
    tapx = ch2.TAP[0]
    card = picture(114) + """  status.line.off();
  prevent.input();
  program.control();
  set(murphy_hidden);
  clear.lines(22, 24, 0);
  show.pic();
  cut_step = 90;
  wait_timer = 60;
"""
    normal = enter(14, (40, 41), (4, 5, 6)) \
        + obj("ana", 40, 1, ax, ay, cycle=True, speed=9) \
        + obj("vol", 41, 0, vx, vy, cel=0) \
        + """  if (ana_helped) {
    set.loop(ana, 0);
    set.cel(ana, 0);
    stop.cycling(ana);
  }
""" + ego_in({15: (140, 140)}, (10, 140)) \
        + once("seen14", ["The north harbour. Volunteers are handing out drinking water "
                          "from a tanker truck, and half the city has come for it: a "
                          "queue behind crowd barriers, cans, buckets, short tempers.",
                          "Under a canopy by the warehouse a nurse is talking into a "
                          "small radio. Nobody in uniform anywhere. Murphy keeps close "
                          "to your ankle."])
    init = "  if (!card_done) {\n" + card + "  }\n  else {\n" + normal + "  }\n"

    cycle = f"""if (cut_step == 90) {{
  if (!new_room && have.key()) {{
    wait_timer = 0;
  }}
  if (wait_timer == 0) {{
    set(card_done);
    new.room(14);
  }}
}}
if (ego_edge_code == right_edge && cut_step == 0) {{
  new.room(15);
}}
if (ego_edge_code == left_edge && cut_step == 0) {{
  tx = 4;
  reposition.to.v(ego, tx, ty);
  ego_dir = stopped;
""" + pr("Back into the city? You've seen the city. It's out of everything, and "
         "tomorrow it'll be out of that as well.", "  ") + """}
if (cut_step == 5 && wait_timer == 0) {
""" + pr("The man in the yellow vest holds up a hand before you're within reach of "
         "the tap. \"Back of the line, pal. It starts at the warehouse and it's "
         "four hours long.\"", "  ") + """  set.cel(vol, 0);
  start.motion(ego);
  cut_step = 0;
}
if (cut_step == 10 && wait_timer == 0) {
""" + pr("You dig the spare batteries out of the pack. Ana looks at them the way "
         "people used to look at a winning ticket. She has the back off the radio "
         "before you've let go.", "  ") \
        + pr("The radio spits, clears, and a tired voice starts reading out which "
             "clinics still have power. Ana writes them on her arm.", "  ") \
        + pr("ANA: \"Luis! This one's with me. Fill his bottle.\" The man at the "
             "tanker looks you over, and nods.", "  ") + """  set.cel(ana, 0);
  stop.cycling(ana);
  start.motion(ego);
  cut_step = 0;
}
if (cut_step == 20 && wait_timer == 0) {
""" + pr("Luis opens the valve a quarter turn. Water: clear, cold, ordinary, "
         "miraculous. He fills your bottle to the neck and shuts the valve like a "
         "safe.", "  ") \
        + pr("LUIS: \"Make it last.\" Murphy licks the drips off the concrete.", "  ") + """  set.cel(vol, 0);
  start.motion(ego);
  cut_step = 0;
}
"""
    near_ana = f"tx > {ax - 30} && tx < {ax + 34} && ty < {ay + 26}"
    far_ana = "Ana stands by the canopy at the warehouse. Walk over to her."
    near_tap = f"tx > {tapx - 44} && ty < {fl + 26}"
    far_tap = "The tanker is parked at the back, on the right. Walk over to its tap."

    r = reply([["look"], ["look", "harbour"], ["look", "pier"]],
              "North Pier 9: a brick warehouse with an aid post under a canopy, a "
              "queue behind barriers, a water tanker with a man in a yellow vest at "
              "its tap. Dead cranes and a moored freighter across the basin. The quay "
              "runs on to the right, towards the river.")
    r += said_if([["talk", "ana"], ["talk", "ana", "rol"], ["hello", "ana"], ["talk"], ["talk", "woman"]],
                 near(near_ana, far_ana, """      if (!ana_met) {
        set(ana_met);
        """ + P("ana", 2) + """
""" + pr("NURSE: \"If you're hurt, sit down over there. If you're thirsty, the line "
         "starts at the warehouse. If you're a doctor, I'll kiss you.\" You are "
         "none of these, and say so.", "        ")
                      + pr("Her name is Ana. She has been here since yesterday morning, "
                           "trying to raise the medical posts on that little radio. \"The "
                           "hospitals are on the last of their fuel. Everybody who's on a "
                           "machine...\" She doesn't finish.", "        ")
                      + pr("The radio fades to a hiss in her hand. She shakes it. \"And "
                           "this is dying too. Batteries. That's what the end of the "
                           "world comes down to: double-A batteries.\"", "        ") + """      }
      else {
        if (!ana_helped) {
""" + pr("ANA: \"Batteries. If you see any, I'll trade you my car for them. It "
         "doesn't go either.\"", "          ") + """        }
        else {
          ana_n++;
          if (ana_n == 4) {
            ana_n = 1;
          }
          if (ana_n == 1) {
""" + pr("ANA: \"Don't drink from the river, whatever you do. The sewage pumps "
         "stopped with everything else, and all of it goes straight in now.\"",
         "            ") + """          }
          if (ana_n == 2) {
""" + pr("ANA: \"If you've got anywhere to go that isn't here, go. The big bridge "
         "north of the quay is the only way out on foot. People come back from it "
         "without their bags, though.\"", "            ") + """          }
          if (ana_n == 3) {
""" + pr("ANA: \"Me? I'm staying. Somebody has to write the names down.\" She looks "
         "at Murphy. \"Look after him. Or the other way round.\"", "            ") + """          }
        }
      }
"""))
    r += said_if([["give", "batteries"], ["give", "batteries", "ana"], ["give", "ana", "batteries"],
                  ["put", "batteries", "radio"], ["use", "batteries"], ["use", "batteries", "radio"],
                  ["show", "batteries"], ["show", "batteries", "ana"], ["fix", "radio"],
                  ["give", "batteries", "rol"], ["use", "batteries", "ana"],
                  ["swap", "batteries"], ["swap", "batteries", "rol"], ["give", "batteries", "woman"]],
                 near(near_ana, far_ana, """      if (ana_helped) {
""" + pr("She has them, and the radio is talking. Best thing those batteries ever "
         "did.", "        ") + """      }
      else {
        set(ana_met);
        set(ana_helped);
        drop("spare batteries");
        """ + P("batteries", 5) + """
        stop.motion(ego);
        set.loop(ana, 0);
        set.cel(ana, 1);
        stop.cycling(ana);
        sound(4, sound_done);
        wait_timer = 8;
        cut_step = 10;
      }
"""))
    r += reply([["give", "radio"], ["give", "radio", "ana"], ["show", "radio"]],
               "She has a radio. What it lacks is power.")
    r += reply([["give", "kit"], ["give", "kit", "ana"]],
               "ANA: \"Keep it. Where you're going there won't be a me.\"")
    r += reply([["give", "anyword", "ana"], ["give", "ana", "anyword"]],
               "Ana shakes her head. \"Keep it. You'll need it more.\"")
    r += said_if([["look", "ana"], ["look", "radio"], ["look", "badge"], ["look", "woman"]],
                 """    if (ana_helped) {
""" + pr("Ana: teal scrubs, a grey cardigan, hair in a bun that gave up yesterday. "
         "The radio is alive again, and she is writing names on her arm.", "      ") + """    }
    else {
""" + pr("A nurse: teal scrubs, a grey cardigan, a hospital badge, hair in a bun "
         "that gave up yesterday. She holds a small radio to her ear and gets "
         "mostly hiss.", "      ") + "    }\n")
    r += reply([["kiss", "ana"], ["hug", "ana"]],
               "You're not a doctor. She was clear about the terms.")
    fill = """      if (ch2_bottle_full) {
""" + pr("Your bottle is full. Luis has four hundred other people to disappoint.",
         "        ") + """      }
      else {
        if (!ana_helped) {
          stop.motion(ego);
          set.cel(vol, 1);
          wait_timer = 3;
          cut_step = 5;
        }
        else {
          set(ch2_bottle_full);
          """ + P("fill", 3) + """
          stop.motion(ego);
          sound(4, sound_done);
          wait_timer = 6;
          cut_step = 20;
        }
      }
"""
    r += said_if([["fill", "bottle"], ["get", "water"], ["fill", "bottle", "tap"], ["use", "tap"],
                  ["fill", "bottle", "tanker"], ["open", "tap"], ["turn", "tap"], ["fill"],
                  ["fill", "bottle", "water"], ["use", "bottle", "tap"], ["put", "bottle", "tap"],
                  ["use", "tanker"], ["get", "water", "tanker"], ["use", "bottle", "tanker"],
                  ["give", "bottle", "volunteer"], ["give", "bottle"], ["use", "bottle"],
                  ["talk", "volunteer", "water"], ["get", "water", "tap"], ["fill", "water"]],
                 near(near_tap, far_tap, fill))
    r += said_if([["talk", "volunteer"], ["talk", "volunteer", "rol"], ["talk", "man"]],
                 near(near_tap, far_tap, """      if (ana_helped) {
        if (ch2_bottle_full) {
""" + pr("LUIS: \"Four tankers yesterday. One today. Tomorrow I'm bringing a "
         "book.\"", "          ") + """        }
        else {
""" + pr("LUIS: \"You're Ana's? Come on, then. Hold your bottle out.\" (FILL "
         "BOTTLE.)", "          ") + """        }
      }
      else {
        stop.motion(ego);
        set.cel(vol, 1);
        wait_timer = 3;
        cut_step = 5;
      }
"""))
    r += reply([["look", "volunteer"], ["look", "man"], ["look", "cap"]],
               "A big man in a yellow vest and a red cap, one hand on the valve. He "
               "has said \"back of the line\" so often today it has worn smooth.")
    r += reply([["wait"], ["wait", "queue"], ["enter", "queue"], ["stand", "queue"],
                ["go", "queue"], ["use", "queue"]],
               "You join the line. In twenty minutes it moves by one jerrycan. At "
               "this rate you'll be drinking on Thursday. You step out again.")
    r += reply([["look", "queue"], ["look", "people"], ["look", "crowd"], ["talk", "people"],
                ["talk", "crowd"], ["talk", "queue"], ["look", "barrier"]],
               "Hundreds of people with cans, buckets and soda bottles, four hours "
               "from the tap. Two men are arguing about a place in the line; a woman "
               "is telling them both where to put it. Nobody is in charge.")
    r += reply([["look", "child"], ["look", "girl"]],
               "A little girl in the queue, holding her father's hand, holding a "
               "bucket bigger than her head.")
    r += reply([["look", "tanker"], ["look", "tap"], ["look", "fill"], ["look", "valve"]],
               "A water tanker, DRINKING WATER on its side in letters a foot high. "
               "One of the last ones, people say. The tap at the back drips into a "
               "puddle that nobody has given up on yet.")
    r += reply([["drink", "puddle"], ["get", "puddle"], ["fill", "bottle", "puddle"]],
               "Murphy has already tried it and looks sorry. No.")
    r += looks({
        "puddle": "A puddle under the tap, with a film of diesel on it.",
        "tent|post|table|canopy|carton": "The aid post: a canopy against the warehouse wall, a "
                           "table, a carton of dressings, three bottles of water "
                           "for people who faint. Ana's whole hospital.",
        "warehouse|wall": "A brick warehouse, NORTH PIER 9. Somebody has put a "
                          "brick through one window, for old times' sake.",
        "sign": "NORTH PIER 9. And on the tanker: DRINKING WATER.",
        "window": "Dark, like every window in the city. One is broken.",
        "cranes|crane": "Dock cranes, stopped mid-reach two days ago. They look like "
                  "they're waiting for someone to say go.",
        "freighter|ship|container": "A rusty freighter at the far quay, containers still on "
                          "deck. Nobody aboard. Nobody unloading.",
        "river|water|basin": "The harbour basin. Flat, grey-green, and not for drinking.",
        "smoke|sky|city": "Smoke over the city in three places. Nobody is coming "
                          "to put them out.",
        "bollard": "Yellow bollards along the edge of the quay.",
        "floor|dock": "Concrete, with dock markings worn down to a rumour.",
        "can|bucket": "Everything that holds water has come out today.",
    })
    doc_ = ("Logic 14: the north harbour (pic 14), and before it, once, the DAY 3 card "
            "(pic 114, cut 90, then new.room(14) again). o1 Ana (view 40: loop 1 the "
            "radio at her ear, loop 0 once she has batteries), o2 the volunteer (view "
            "41 loop 0, cel 1 arm up), o3 smoke. talk ana +2, give batteries +5 (cut "
            "10), fill bottle +3 (cut 20; before Ana's word: cut 5). Right edge -> 15.")
    return room(CH, 14, doc_, "#define ana o1\n#define vol o2\n#define smoke o3\n", init,
                cycle, r + common(), hint=(HINT, HINT_LAST),
                solids=[(None, ax, 13, ay), (None, vx, 11, vy)])


# ------------------------------------------------------------ 15: the quay
def logic15():
    import ch2
    fl = ch2.FL15
    bx, by, bw = ch2.BENCH
    sx, sy = ch2.SNIFF
    init = enter(15, (72, 73), (30,)) + ego_in({16: (140, 144)}, (8, 140)) \
        + once("seen15", ["The quay along the river. It's quieter here, and you soon "
                          "smell why: PUMP STATION 4 stands silent, and the river "
                          "along this bank has gone brown.",
                          "A bench, a dry drinking fountain, steps down to the water. "
                          "Far to the right the great bridge crosses to the other "
                          "side: the country, green and a long way off."]) + """  if (murphy_sniff) {
    reset(murphy_sniff);
  }
"""
    cycle = f"""if (ego_edge_code == left_edge && cut_step == 0) {{
  if (murphy_sniff) {{
    tx = 4;
    reposition.to.v(ego, tx, ty);
    ego_dir = stopped;
""" + pr("Not without Murphy. He's over by the river steps, and he isn't listening.",
         "    ") + f"""  }}
  else {{
    new.room(14);
  }}
}}
if (ego_edge_code == right_edge && cut_step == 0) {{
  if (murphy_sniff) {{
    tx = 140;
    reposition.to.v(ego, tx, ty);
    ego_dir = stopped;
""" + pr("Not without Murphy. He's over by the river steps, and he isn't listening.",
         "    ") + f"""  }}
  else {{
    new.room(16);
  }}
}}
// the water: Mitchell goes down on one knee, Murphy drinks from his hand
if (cut_step == 1 && wait_timer == 0) {{
""" + pr("You go down on one knee and pour water into your cupped hand. Murphy "
         "drinks it, and the next handful, and the one after, and licks your wrist "
         "for the drops.", "  ") \
        + pr("Somewhere around the third handful he stops being somebody else's dog.",
             "  ") + f"""  set.view.v(ego, ego_view_no);
  set(murphy_drank);
  set(murphy_sniff);
  set(follow_off);
  ignore.blocks(murphy);
  reset(move2_done);
  start.cycling(murphy);
  move.obj(murphy, {sx}, {sy}, 2, move2_done);
  cut_step = 2;
}}
if (cut_step == 2 && isset(move2_done)) {{
  set.view(murphy, 73);
  set.loop(murphy, 2);
  anim_speed = 4;
  cycle.time(murphy, anim_speed);
  start.cycling(murphy);
""" + pr("Then, refreshed, he trots off along the railing with his nose down, "
         "straight to the steps that go down to the river. He puts a paw on the top "
         "one.", "  ") + """  start.motion(ego);
  idle_t = 0;
  cut_step = 0;
}
if (murphy_sniff && cut_step == 0) {
  idle_t++;
  if (idle_t > 200 && !sniff_told) {
    set(sniff_told);
""" + pr("Murphy looks down the steps at the brown water, and back at you, as if "
         "asking for a second opinion. You need a way to tell him NO from across a "
         "quay.", "    ") + f"""  }}
}}
// the whistle: he comes back
if (cut_step == 5 && wait_timer == 0) {{
  reset(move2_done);
  set.view(murphy, 74);
  anim_speed = 1;
  cycle.time(murphy, anim_speed);
  start.cycling(murphy);
  get.posn(ego, tx, ty);
  v70 = tx;
  v70 += 14;
  if (tx > 120) {{
    v70 = tx;
    v70 -= 16;
  }}
  move.obj.v(murphy, v70, ty, 2, move2_done);
  cut_step = 6;
}}
if (cut_step == 6 && isset(move2_done)) {{
  stop.cycling(murphy);
""" + pr("Two short notes: the only two you can whistle. Murphy's head comes up. He "
         "looks at the river, then at you, and he comes, all four feet off the "
         "ground at once.", "  ") \
        + pr("You try it again an hour later, to be sure, and he comes again. It's a "
             "signal. He is starting to trust you. You hope he knows something you "
             "don't.", "  ") + """  reset(murphy_sniff);
  set(whistle_known);
  """ + P("whistle", 5) + """
  observe.blocks(murphy);
""" + FOLLOW_ON + """  start.motion(ego);
  cut_step = 0;
}
"""
    give = """    if (murphy_drank) {
""" + pr("He's had his fill. He burps, which in a dog that size is mostly a "
         "surprise to the dog.", "      ") + """    }
    else {
      if (!ch2_bottle_full) {
""" + pr("Two warm mouthfuls in the bottle. Murphy looks at it, and at you. He "
         "needs more than that, and so do you. They're handing out water at the "
         "harbour.", "        ") + """      }
      else {
        """ + P("water", 3) + """
        stop.motion(ego);
        set.view(ego, 72);
        set.loop(ego, 0);
        set.cel(ego, 0);
        wait_timer = 14;
        cut_step = 1;
      }
    }
"""
    r = reply([["look"], ["look", "pier"]],
              "The river quay: the pump station on the left, a railing with steps down "
              "to the water, a bench, a drinking fountain, mooring bollards. The "
              "river is brown along this bank. The harbour is to the left; to the "
              "right, the quay leads on to the great bridge.")
    r += said_if(WATER_FORMS, give)
    r += said_if([["whistle"], ["whistle", "rol"]],
                 """    if (murphy_sniff) {
      stop.motion(ego);
      sound(30, sound_done);
      wait_timer = 10;
      cut_step = 5;
    }
    else {
      if (whistle_known) {
        sound(30, sound_done);
""" + pr("Two short notes. Murphy is at your heel before the second one has "
         "finished. He looks pleased with both of you.", "        ") + """      }
      else {
""" + pr("You whistle something tuneless. Murphy looks politely away.",
         "        ") + """      }
    }
""")
    r += reply([["call", "murphy"], ["talk", "murphy"], ["talk", "murphy", "rol"],
                ["murphy", "come"], ["come"], ["call"], ["murphy"], ["murphy", "stay"],
                ["get", "murphy"], ["pull", "murphy"]],
               "\"Murphy! MURPHY!\" Not an ear. It was Eli's voice that went with that "
               "name. From you it's just a noise. You'd need a noise of your own.",
               pre="murphy_sniff && ")
    r += reply([["teach", "murphy"], ["teach", "murphy", "rol"], ["teach", "whistle"]],
               "Teach him what, and how? You can't even teach yourself to cook. You "
               "can whistle, though. Two notes of it.")
    drink = """    if (tour_on || !river_warned) {
      set(river_warned);
""" + pr("You get as far as the top step. The smell comes up to meet you. The "
         "sewage pumps have stopped: everything four hundred thousand toilets ever "
         "held is in that water. Don't. Really don't.", "      ") + """    }
    else {
""" + die("death_river", "      ") + "    }\n"
    r += said_if([["drink", "river"], ["drink", "water", "river"], ["drink", "river", "water"],
                  ["taste", "river"]], drink)
    r += reply([["fill", "bottle", "river"], ["get", "water", "river"], ["fill", "bottle"],
                ["get", "water"], ["fill"], ["use", "bottle", "river"],
                ["put", "bottle", "river"], ["fill", "bottle", "water"]],
               "Put that in your bottle and you'd never trust the bottle again. No. Not "
               "from this river.")
    r += reply([["go", "down", "steps"], ["climb", "down", "steps"], ["climb", "down"],
                ["go", "down"], ["go", "steps"], ["climb", "steps"], ["use", "steps"], ["climb"],
                ["swim"], ["swim", "river"], ["enter", "river"], ["jump", "river"],
                ["wash"], ["wash", "rol"]],
               "Down there is the river. You'd come out of it dirtier than you went "
               "in, and possibly sicker than you've ever been. No.")
    r += reply([["look", "river"], ["look", "water"], ["smell", "river"], ["smell"],
                ["smell", "water"], ["look", "sheen"]],
               "The river is wide here, and along this bank it has turned brown, with "
               "a sheen on it and a smell like a blocked drain the size of a city. "
               "The sewage pumps have stopped. Further out it still looks like water.")
    r += reply([["look", "fish"], ["get", "fish"]],
               "Dead fish, white side up, turning slowly in the brown. Murphy is very "
               "interested. You are not, and you outvote him.")
    r += reply([["look", "pump"], ["look", "station"], ["look", "pump", "station"],
                ["listen", "pump"], ["listen", "station"]],
               "PUMP STATION 4. Two days ago it hummed day and night and nobody ever "
               "heard it. Now it's silent, and the whole quay can smell what it was "
               "for.")
    r += reply([["open", "door"], ["knock", "door"], ["enter", "station"], ["unlock", "door"],
                ["look", "door"], ["enter", "door"], ["open", "station"], ["fix", "pump"],
                ["look", "plate"], ["look", "lock"],
                ["use", "pump"]],
               "A steel door with a DANGER plate and a lock the size of your fist. "
               "Behind it: pumps that need three thousand volts and a staff of six. "
               "You have a flashlight.")
    r += said_if([["sit"], ["sit", "bench"], ["use", "bench"], ["wait"]],
                 pr("You sit on the bench. For one minute the day is about a bench. "
                    "Murphy sits on your foot."))
    r += reply([["look", "bench"]], "A park bench facing the river, from when that was "
                                    "a view.")
    r += reply([["use", "fountain"], ["drink", "fountain"], ["push", "fountain"],
                ["fill", "bottle", "fountain"], ["look", "fountain"], ["open", "fountain"]],
               "A public drinking fountain. You press the button. It gives one dry "
               "cough of air, like a smoker being polite.")
    r += looks({
        "bridge|tower|cable": "The great bridge, far to the right: two towers and a mile of "
                  "cable, crossing to the country. From here it looks like the way "
                  "out.",
        "steps": "Stone steps down through a gap in the railing to the water. "
                 "The bottom ones are brown.",
        "railing|rails": "An iron railing along the edge, with a gap for the steps.",
        "bollard": "Iron mooring bollards. Nothing is moored.",
        "sign": "PUMP STATION 4. On the door: a yellow DANGER plate.",
        "sun|sky": "A low sun behind the haze. Smoke over the city, one more plume "
                   "than this morning.",
        "smoke|city": "Smoke over the city, one more plume than this morning.",
        "bank|shore|town|country|silo|trees|field": "The far bank: fields, a few trees, a silo. It looks "
                           "like a country where the taps work. They don't, of "
                           "course.",
        "pipe": "A fat green pipe from the pump station down into the quay. "
                "Nothing is going through it.",
        "floor": "Concrete slabs.",
    })
    doc_ = ("Logic 15: the quay (pic 15). give water to murphy +3 (needs "
            "ch2_bottle_full; cut 1: ego is view 47 for a moment; cut 2: Murphy trots to "
            "the river steps, murphy_sniff: the exits are shut). whistle +5 (cut 5/6: "
            "he comes, whistle_known). drink from the river: a warning, then "
            "death_river. Left edge -> 14, right edge -> 16.")
    return room(CH, 15, doc_, "", init, cycle, r + common(), hint=(HINT, HINT_LAST))


# ---------------------------------------------------------- 16: the bridge
def logic16():
    import ch2
    fl = ch2.FL16
    f1x, f1y = ch2.FAMILY_FROM
    f2x, f2y = ch2.FAMILY_AT
    g1, g2 = ch2.STAIRS16
    b1x, b1y = ch2.BARREL1
    b2x, b2y = ch2.BARREL2
    hx, hy = ch2.FLASH16
    init = enter(16, (41, 42), (31,)) \
        + obj("fire1", 41, 2, b1x, b1y - 8, pri=4, cycle=True, speed=3) \
        + obj("fire2", 41, 2, b2x, b2y - 8, pri=4, cycle=True, speed=4) \
        + obj("fam", 42, 0, f1x, f1y, pri=None, draw=False) \
        + obj("flash", 41, 4, hx, hy, pri=4, draw=False) + f"""  if (bridge_seen) {{
    set.loop(fam, 1);
    set.cel(fam, 0);
    if (choc_given) {{
      set.cel(fam, 1);
    }}
    position(fam, {f2x}, {f2y});
    draw(fam);
    stop.cycling(fam);
  }}
""" + ego_in({17: (126, g1 + 8)}, (76, 160)) + """  if (!bridge_seen) {
    stop.motion(ego);
    program.control();
    wait_timer = 12;
    cut_step = 1;
  }
"""
    cycle = f"""if (ego_edge_code == bottom_edge && cut_step == 0) {{
  new.room(15);
}}
if (tx > 136 && ty > {g1 - 2} && cut_step == 0) {{
  new.room(17);
}}
// the scene at the cars, the first time
if (cut_step == 1 && wait_timer == 0) {{
""" + pr("The great bridge, at dusk. Two cars nose to nose across the roadway, oil "
         "drums burning, men with rifles standing on the roofs. An armed group has "
         "taken the only way out of the city, and turned it into a toll.", "  ") \
        + pr("A family is at the cars now: father, mother, a girl of about six. The "
             "father opens their bag. A rifle points at the bag, and then at the "
             "road back.", "  ") + f"""  draw(fam);
  set.loop(fam, 0);
  anim_speed = 3;
  cycle.time(fam, anim_speed);
  step.time(fam, anim_speed);
  start.cycling(fam);
  reset(move_done);
  move.obj(fam, {f2x}, {f2y}, 1, move_done);
  cut_step = 2;
}}
if (cut_step == 2 && isset(move_done)) {{
  set.loop(fam, 1);
  set.cel(fam, 0);
  stop.cycling(fam);
  draw(flash);
  sound(31, sound_done);
  wait_timer = 4;
  cut_step = 3;
}}
if (cut_step == 3 && wait_timer == 0) {{
  erase(flash);
  wait_timer = 12;
  cut_step = 4;
}}
if (cut_step == 4 && wait_timer == 0) {{
""" + pr("They come back down the road without the bag. It was the last of their "
         "food.", "  ") \
        + pr("Somewhere on the bridge, a shot. Nobody on this side screams. Murphy "
             "presses himself against your leg and stays there.", "  ") + f"""  set(bridge_seen);
  player.control();
  start.motion(ego);
  cut_step = 0;
}}
// too close to the barricade
if (ty < {fl} && cut_step == 0) {{
  if (tour_on || !bridge_warned) {{
    ty = {fl + 8};
    reposition.to.v(ego, tx, ty);
    ego_dir = stopped;
    if (!bridge_warned) {{
      set(bridge_warned);
""" + pr("A man on a car roof swings his rifle round until you're looking into it, "
         "and shakes his head. One at a time. Hands open. Bag first. You have a bag; "
         "everything you own is in it. You back off.", "      ") + """    }
  }
  else {
""" + die("death_bridge", "    ") + """  }
}
"""
    near_fam = f"tx < {f2x + 60} && ty > {f2y - 30}"
    far_fam = "The family stands by the left rail, down the road. Walk over to them."
    r = reply([["look"], ["look", "bridge"], ["look", "road"]],
              "The approach to the great bridge. Ahead, the barricade: two cars, two "
              "burning drums, armed men. On the left the family that was turned "
              "back. On the right an abandoned car, and behind it a gap in the rail "
              "where service stairs go down, with a NO ENTRY sign. The quay is back "
              "the way you came.")
    r += said_if([["give", "chocolate"], ["give", "chocolate", "family"],
                  ["give", "chocolate", "child"], ["give", "chocolate", "mother"], ["give", "chocolate", "woman"],
                  ["give", "family", "chocolate"], ["give", "child", "chocolate"],
                  ["share", "chocolate"], ["show", "chocolate"], ["give", "chocolate", "rol"],
                  ["share", "chocolate", "rol"], ["feed", "child"], ["feed", "family"]],
                 near(near_fam, far_fam, """      if (choc_given) {
""" + pr("You gave it already. The girl is making it last. She's better at that "
         "than you ever were.", "        ") + """      }
      else {
        set(choc_given);
        drop("chocolate");
        """ + P("chocolate", 4) + """
        set.cel(fam, 1);
        wait_timer = 3;
        cut_step = 20;
      }
"""), pre='has("chocolate") && ')
    cycle += """if (cut_step == 20 && wait_timer == 0) {
""" + pr("You hold out the bar of chocolate. The girl looks at her mother first. "
         "Then she takes it in both hands, as if it could still be taken away.",
         "  ") \
        + pr("The father nods to you, once. Nobody says anything. It doesn't fix "
             "anything, either.", "  ") + """  cut_step = 0;
}
"""
    r += reply([["give", "chocolate"], ["give", "chocolate", "rol"], ["give", "candy", "rol"]],
               "The chocolate is gone. It went to the right place.")
    r += said_if([["give", "can"], ["give", "can", "rol"], ["give", "food"],
                  ["give", "food", "rol"], ["give", "water"], ["give", "water", "rol"],
                  ["give", "bottle", "rol"], ["give", "anyword", "family"]],
                 near(near_fam, far_fam, """      if (choc_given) {
""" + pr("The father shakes his head. \"You've done enough. You'll need that "
         "yourself.\"", "        ") + """      }
      else {
""" + pr("The father shakes his head. \"You'll need that yourself. Everybody "
         "will.\" The girl is looking at the chocolate sticking out of your pack, "
         "and then, quickly, at her shoes.", "        ") + """      }
"""))
    r += said_if([["talk", "family"], ["talk", "mother"], ["talk", "man"], ["talk", "child"],
                  ["talk", "family", "rol"], ["talk", "mother", "rol"], ["talk"], ["talk", "woman"]],
                 near(near_fam, far_fam, """      fam_n++;
      if (fam_n == 3) {
        fam_n = 1;
      }
      if (fam_n == 1) {
""" + pr("FATHER: \"They take the food. All of it. Then maybe you can cross, if "
         "they feel like it. They didn't feel like it.\" His daughter says nothing "
         "at all.", "        ") + """      }
      if (fam_n == 2) {
""" + pr("MOTHER: \"My brother did maintenance on this bridge. There's a walkway "
         "underneath, he said, along to the old ferry. But it's gated. It was "
         "always locked.\"", "        ") + """      }
"""))
    r += said_if([["look", "family"], ["look", "mother"], ["look", "child"], ["look", "man"], ["look", "woman"]],
                 """    if (choc_given) {
""" + pr("They stand by the rail, deciding where to go that isn't here. The girl "
         "holds the chocolate in both hands and takes very small bites.",
         "      ") + """    }
    else {
""" + pr("A father, a mother, a girl of about six in a yellow sweater. They stand "
         "by the rail without their bag, not looking at the bridge.", "      ") + "    }\n")
    r += reply([["talk", "gunmen"], ["talk", "gunmen", "rol"], ["give", "anyword", "gunmen"],
                ["pay"], ["pay", "rol"], ["bridge", "bridge"], ["go", "bridge"],
                ["bridge"], ["enter", "bridge"], ["bridge", "river"]],
               "Everything you own, down to Murphy's bandana, and then maybe a walk "
               "across, if they feel like it. And you heard the shot. Not this way.")
    r += reply([["look", "gunmen"], ["look", "car"], ["look", "gun"], ["look", "men"]],
               "Six or seven men, rifles, a heap of other people's bags between the "
               "cars. No uniforms, no speeches. They just got here first. And down "
               "here on the right, an abandoned blue car with its doors open.")
    r += reply([["hit", "gunmen"], ["kill", "gunmen"], ["shoot", "gunmen"], ["hit", "rol"]],
               "With what? A flashlight and a small dog? Murphy would, to be fair. "
               "That's why you're the one who decides.")
    r += reply([["look", "barrel"], ["look", "fire"]],
               "Oil drums with fires in them, for light and for show.")
    r += reply([["search", "car"], ["open", "car"], ["enter", "car"], ["use", "car"]],
               "The blue car has been gone through by experts: glove box open, "
               "trunk open, even the floor mats are gone. The key is in it. It "
               "doesn't start. Nothing starts.")
    r += reply([["look", "sign"], ["read", "sign"], ["look", "steps"], ["look", "gap"]],
               "NO ENTRY: SERVICE STAIRS. They go down through a gap in the right "
               "rail, under the bridge. Murphy has his nose pointed at them.")
    r += reply([["go", "down", "steps"], ["climb", "down", "steps"], ["climb", "down"],
                ["go", "down"], ["go", "steps"], ["climb", "steps"], ["use", "steps"],
                ["follow", "murphy"]],
               "The service stairs are at the gap in the right-hand rail, behind the "
               "blue car. Just walk down them.")
    r += looks({
        "suitcase": "A suitcase and one white shoe in the road. People left in a "
                    "hurry, and then came back slower.",
        "river|water": "The river, wide and dark under the bridge, red where it "
                       "catches the sky.",
        "sky|sun|smoke": "The sun is down behind the far bank. Behind you the "
                         "smoke over the city has gone black against the red.",
        "railing|rails": "Steel guard rails on both sides of the road. On the right, a "
                   "gap.",
        "cable|tower": "Two towers and their cables, black against the sky. It was "
                       "built to carry forty thousand cars a day. Tonight it "
                       "carries seven men.",
        "bank|shore|town": "The far bank is a black line under the last of the "
                           "light. So close.",
        "floor|road|line": "Asphalt, with a yellow line up the middle that leads straight "
                 "to the rifles.",
    })
    doc_ = ("Logic 16: the bridge at dusk (pic 16). o1/o2 the drum fires, o3 the "
            "family (view 42), o4 a muzzle flash. First time: cut 1-4 (the family is "
            "robbed and walks down, a shot; bridge_seen). ty above the line: a "
            "warning, then death_bridge. give chocolate to family +4 (cut 20). Bottom "
            "edge -> 15; the gap in the right rail -> 17.")
    return room(CH, 16, doc_, "#define fire1 o1\n#define fire2 o2\n#define fam o3\n"
                              "#define flash o4\n", init, cycle, r + common(),
                hint=(HINT, HINT_LAST),
                solids=[("bridge_seen", f2x, 33, f2y)])


# -------------------------------------------------- 17: under the bridge
def logic17():
    import ch2
    fl = ch2.FL17
    gx, gy = ch2.GATE
    lx, ly = ch2.GAP_L
    rx, ry = ch2.GAP_R
    sx, sy = ch2.STRAP
    px, py = ch2.PULL_TO
    stop_x = gx - 16
    init = enter(17, (44, 73), (5, 30)) \
        + obj("gate", 44, 0, gx, gy, cel=0, pri=13) \
        + obj("strap", 44, 1, sx, sy, cel=0, pri=12) + """  if (gate_open) {
    set.cel(gate, 1);
    set.priority(gate, 5);
    erase(strap);
  }
  v70 = 0;
""" + ego_in({18: (138, 136)}, (22, 134)) \
        + once("seen17", ["The service stairs come down under the bridge, onto a "
                          "concrete walkway along the river. It's nearly dark here; "
                          "the last red light comes in from the far end, where a "
                          "boathouse roof shows against the sky.",
                          "Halfway, a steel mesh gate shuts the walkway off, floor "
                          "to girders. Beside it a cable duct runs through the "
                          "wall, its grating hanging loose. Murphy is already "
                          "sniffing at it."])
    cycle = f"""if (new_room && murphy_through && !gate_open) {{
  set(follow_off);
  reposition.to(murphy, {rx + 6}, {ry + 4});
  stop.cycling(murphy);
}}
if (tx < 4 && cut_step == 0) {{
  if (murphy_through && !gate_open) {{
    tx = 8;
    reposition.to.v(ego, tx, ty);
    ego_dir = stopped;
""" + pr("And leave Murphy on the wrong side of that gate? No.", "    ") + f"""  }}
  else {{
    new.room(16);
  }}
}}
if (ego_edge_code == right_edge && cut_step == 0) {{
  new.room(18);
}}
if (!gate_open && tx > {stop_x} && cut_step == 0) {{
  tx = {stop_x};
  reposition.to.v(ego, tx, ty);
  ego_dir = stopped;
  if (!gate_told) {{
    set(gate_told);
""" + pr("The gate is shut. Steel mesh, too fine for fingers; the latch sits in a "
         "box on the far side, with a strap hanging from it for people coming the "
         "other way.", "    ") + f"""  }}
}}
// Murphy goes through the duct
if (cut_step == 1 && isset(move2_done)) {{
  erase(murphy);
  sound(5, sound_done);
  wait_timer = 16;
  cut_step = 2;
}}
if (cut_step == 2 && wait_timer == 0) {{
  position(murphy, {rx + 2}, {ry});
  set.loop(murphy, 1);
  draw(murphy);
  stop.cycling(murphy);
  wait_timer = 3;
  cut_step = 3;
}}
if (cut_step == 3 && wait_timer == 0) {{
""" + pr("Murphy noses the grating aside and is gone. A scrabble of claws in the "
         "dark, a sneeze, and then a small pleased face on the far side of the "
         "gate.", "  ") \
        + pr("He is in. You are out. He wags at you through the mesh, waiting for "
             "the rest of the plan.", "  ") + f"""  set(murphy_through);
  """ + P("through", 3) + f"""
  start.motion(ego);
  cut_step = 0;
}}
// the whistle: Murphy takes the strap and pulls
if (cut_step == 10 && wait_timer == 0) {{
  reset(move2_done);
  start.cycling(murphy);
  set.loop(murphy, 1);
  move.obj(murphy, {sx + 2}, {ry}, 1, move2_done);
  cut_step = 11;
}}
if (cut_step == 11 && isset(move2_done)) {{
  set.cel(strap, 1);
  set.view(murphy, 73);
  set.loop(murphy, 4);
  fix.loop(murphy);
  anim_speed = 3;
  cycle.time(murphy, anim_speed);
  step.time(murphy, anim_speed);
  start.cycling(murphy);
  reset(move2_done);
  move.obj(murphy, {px}, {py}, 1, move2_done);
  cut_step = 12;
}}
if (cut_step == 12 && isset(move2_done)) {{
  stop.cycling(murphy);
  erase(strap);
  set.cel(gate, 1);
  set.priority(gate, 5);
  sound(5, sound_done);
  wait_timer = 4;
  cut_step = 13;
}}
if (cut_step == 13 && wait_timer == 0) {{
""" + pr("Two short notes. Murphy starts for you, finds a gate in the way, and "
         "takes it out on the nearest thing: the strap. He gets it in his teeth and "
         "pulls, backwards, the way he pulls a leash.", "  ") \
        + pr("The latch lifts. The gate swings in. Murphy lets go and sits down, "
             "looking like a dog who meant to do that.", "  ") \
        + pr("\"Good boy.\" It's the first time you've said it. He seems to have "
             "been waiting.", "  ") + """  set(gate_open);
  """ + P("gate", 5) + """
  set.view(murphy, 74);
  release.loop(murphy);
  anim_speed = 1;
  cycle.time(murphy, anim_speed);
  step.time(murphy, anim_speed);
""" + FOLLOW_ON + """  start.motion(ego);
  cut_step = 0;
}
"""
    send = """    if (gate_open) {
""" + pr("The gate is open. Murphy has retired from ducts.", "      ") + """    }
    else {
      if (murphy_through) {
""" + pr("He's through already, and wondering what's keeping you.", "        ") + f"""      }}
      else {{
        stop.motion(ego);
        set(follow_off);
        ignore.blocks(murphy);
        reset(move2_done);
        start.cycling(murphy);
        move.obj(murphy, {lx + 2}, {ly}, 1, move2_done);
        cut_step = 1;
      }}
    }}
"""
    r = reply([["look"], ["look", "bridge"]],
              "Under the bridge: a concrete walkway along the river, the girders "
              "black overhead. A mesh gate with razor wire on top shuts it off. A "
              "cable duct runs through the wall beside the gate. The stairs back up "
              "are on the left; beyond the gate, a boathouse.")
    r += said_if(alts([["send", "murphy"], ["send", "murphy", "rol"], ["murphy", "go"],
                  ["murphy", "go", "gap"], ["murphy", "crawl"], ["murphy", "crawl", "gap"],
                  ["murphy", "gap"], ["talk", "murphy", "go"], ["talk", "murphy", "go", "gap"],
                  ["talk", "murphy", "crawl"], ["talk", "murphy", "crawl", "gap"],
                  ["use", "murphy", "gap"], ["put", "murphy", "gap"], ["murphy", "enter"],
                  ["murphy", "enter", "gap"], ["talk", "murphy", "enter", "gap"],
                  ["talk", "murphy", "gap"], ["murphy", "search"], ["use", "murphy"],
                  ["talk", "murphy", "search"], ["follow", "murphy"], ["show", "murphy", "gap"],
                  ["show", "gap", "murphy"], ["murphy", "search", "gap"],
                  ["talk", "murphy", "enter"], ["murphy", "go", "gate"],
                  ["talk", "murphy", "search", "gap"], ["send", "murphy", "gap"],
                  ["talk", "murphy", "open", "gate"], ["murphy", "open", "gate"],
                  ["point", "gap"]], "gap", ["duct", "hole"]) + alts(
                  [["tell", "murphy", "go"], ["tell", "murphy", "go", "gap"],
                   ["tell", "murphy", "crawl", "gap"], ["tell", "murphy", "enter", "gap"],
                   ["tell", "murphy", "gap"]], "gap", ["duct", "hole"]), send)
    r += said_if([["whistle"], ["whistle", "rol"], ["call", "murphy"], ["murphy", "come"],
                  ["tell", "murphy", "come"]],
                 """    if (murphy_through && !gate_open) {
      if (whistle_known) {
        stop.motion(ego);
        sound(30, sound_done);
        wait_timer = 10;
        cut_step = 10;
      }
      else {
""" + pr("You call, you whistle something. Murphy wags at you through the mesh, "
         "glad you're enjoying yourself. He has no idea what you want. You never "
         "taught him a signal.", "        ") + """      }
    }
    else {
      if (whistle_known) {
        sound(30, sound_done);
""" + pr("Two short notes, very loud under all this steel. Murphy looks up at you: "
         "ready when you are.", "        ") + """      }
      else {
""" + pr("You whistle something tuneless. It echoes off the girders and comes back "
         "worse.", "        ") + """      }
    }
""")
    r += reply([["murphy", "pull", "strap"], ["talk", "murphy", "pull", "strap"],
                ["murphy", "pull"], ["talk", "murphy", "pull"], ["murphy", "get", "strap"],
                ["talk", "murphy", "strap"], ["murphy", "strap"], ["murphy", "open"],
                ["talk", "murphy", "get", "strap"], ["talk", "murphy", "open"],
                ["talk", "murphy", "rol"], ["talk", "murphy"], ["tell", "murphy"],
                ["tell", "murphy", "rol"], ["tell", "murphy", "pull", "strap"]],
               "Murphy tilts his head at every word. He doesn't know \"strap\", or "
               "\"pull\", or \"latch\". He knows one thing you've taught him.",
               pre="murphy_through && !gate_open && ")
    r += said_if([["open", "gate"], ["push", "gate"], ["pull", "gate"], ["unlock", "gate"],
                  ["open", "latch"], ["use", "latch"], ["pull", "strap"], ["get", "strap"],
                  ["lift", "latch"], ["look", "gate"], ["look", "latch"], ["look", "strap"],
                  ["use", "strap"], ["kick", "gate"], ["hit", "gate"], ["use", "gate"],
                  ["push", "latch"], ["look", "mesh"], ["pull", "latch"], ["look", "hinge"], ["look", "lock"]],
                 """    if (gate_open) {
""" + pr("The gate stands open against the wall. The strap did it. And a "
         "terrier.", "      ") + """    }
    else {
""" + pr("A steel mesh gate, floor to girders. No handle on this side: the latch "
         "is in a box on the far side, and the mesh is too fine to get a finger "
         "through. A red strap hangs from the latch, for pulling it up. From over "
         "there.", "      ") + "    }\n")
    r += reply([["climb", "down"], ["go", "down"], ["climb", "down", "steps"],
                ["go", "down", "steps"]],
               "You're as far down as the stairs go. The river is the next step, and "
               "you're not taking it.")
    r += reply([["climb", "gate"], ["climb"], ["climb", "mesh"], ["jump", "gate"],
                ["look", "wire"], ["climb", "wire"]],
               "Razor wire along the top, right up against the girders. Somebody "
               "really didn't want the public on this walkway.")
    r += reply(alts([["crawl"], ["crawl", "gap"], ["enter", "gap"], ["go", "gap"],
                     ["use", "gap"]], "gap", ["duct", "hole"]),
               "You get one arm and half a shoulder into the duct. That's all of "
               "you that goes. This is a problem about the size of a small dog.")
    r += reply(alts([["look", "gap"], ["search", "gap"], ["open", "gap"], ["pull", "gap"]],
                    "gap", ["duct", "hole"]),
               "A cable duct through the wall, round the end of the fence: its "
               "grating hangs by one screw. It's about as wide as a shoebox, and it "
               "comes out beyond the gate. Murphy keeps sniffing at it.")
    r += reply([["swim"], ["swim", "river"], ["jump", "river"], ["jump"], ["enter", "river"]],
               "The current under the bridge would have you in the next county by "
               "morning, face down. No.")
    r += looks({
        "river|water": "The river slides past below the walkway, black, with red "
                       "in it from the sky.",
        "rafters|bridge|rivets": "The underside of the bridge: girders, rivets, forty "
                          "thousand cars a day of nothing going over.",
        "wall|tray|abutment": "The abutment: poured concrete, water stains, a dead cable tray.",
        "sign": "STAFF ONLY, on the wall. And on the gate: NO.",
        "steps": "The service stairs back up to the road.",
        "boat|shore|sky|boathouse|roof": "Beyond the gate the walkway runs on to a boathouse on "
                          "the bank. Its roof shows black against the sky.",
        "cable|wire": "Dead cables in a tray along the wall.",
        "floor|walkway": "A concrete walkway, a yard above the river.",
    })
    doc_ = ("Logic 17: under the bridge (pic 17). o1 the gate (view 44 loop 0: shut / "
            "open), o2 the strap (loop 1: slack / pulled). send murphy through the "
            "duct +3 (cut 1-3; he waits beyond the gate, follow_off). whistle (needs "
            "whistle_known) +5: cut 10-13, he pulls the strap, the gate opens. tx < 4 "
            "-> 16, right edge -> 18.")
    return room(CH, 17, doc_, "#define gate o1\n#define strap o2\n", init, cycle,
                r + common(), hint=(HINT, HINT_LAST))


# ------------------------------------------------------ 18: the boathouse
def logic18():
    import ch2
    fl = ch2.FL18
    cx, cy = ch2.CANVAS
    tx_, ty_ = ch2.TAR
    hx, hy = ch2.HOOK
    ox, oy = ch2.OARS
    bx_, by_ = ch2.TOOLBOX
    boat_x, boat_y = ch2.BOAT
    hux, huy = ch2.HULL
    w = ch2.BOAT_W
    init = enter(18, (45,), (5, 33)) \
        + obj("canvas", 45, 0, cx, cy, pri=6, draw=False) \
        + obj("tar", 45, 1, tx_, ty_, pri=6, draw=False) \
        + obj("hook", 45, 2, hx, hy, pri=6, draw=False) \
        + obj("oars", 45, 3, ox, oy, pri=6, draw=False) \
        + obj("box", 45, 4, bx_, by_, cel=0, pri=6) \
        + obj("hull", 45, 5, hux, huy, cel=0, pri=14) + """  if (box_open) {
    set.cel(box, 1);
  }
  if (hull_patched) {
    set.cel(hull, 1);
  }
  if (hull_tarred) {
    set.cel(hull, 2);
  }
  if (!has("canvas") && !hull_patched) {
    draw(canvas);
  }
  if (!has("tin of tar") && !hull_tarred) {
    draw(tar);
  }
  if (!has("boat hook")) {
    draw(hook);
  }
  if (!has("oars")) {
    draw(oars);
  }
""" + ego_in({19: (boat_x + 26, boat_y + 12), 17: (6, 138)}, (6, 138)) \
        + once("seen18", ["The old boathouse of the river ferry. Nobody here. Through "
                          "the big doorway you can see the ferry itself, laid up at "
                          "its pontoon and chained.",
                          "But on a cradle in the middle of the floor sits a wooden "
                          "rowing boat: TUESDAY. She has a hole in her side you "
                          "could put your head through. Murphy sniffs her all the "
                          "way round and sits down by the bow."])
    cycle = """if (ego_edge_code == left_edge && cut_step == 0) {
  new.room(17);
}
if (cut_step == 1 && wait_timer == 0) {
""" + pr("You knock the chocks out and put your shoulder to the stern. TUESDAY "
         "thinks about it, and then slides down the greased rails into the dock "
         "with a splash that sounds like applause.", "  ") \
        + pr("Murphy jumps into the bow before you've got a leg over the side. You "
             "fit the oars. The patch holds. More or less.", "  ") + """  new.room(20);
}
"""
    near_bench = "tx < 70 && ty < 136"
    far_bench = "The workbench stands against the back wall, on the left. Walk over to it."
    near_boat = f"tx > {boat_x - 26} && tx < {boat_x + w + 10}"
    far_boat = "The rowing boat sits on her cradle in the middle of the floor. Walk over to her."
    r = reply([["look"], ["look", "boathouse"]],
              "The ferry's boathouse: a workbench under a shelf of tins, a toolbox, "
              "coils of rope, a life ring. Under the roof, tie beams. In the middle "
              "the rowing boat TUESDAY on her cradle, on rails that slope into the "
              "wet dock on the right. The walkway back is on the left.")
    r += said_if([["get", "canvas"], ["get", "sail"], ["pull", "sail"], ["pull", "canvas"],
                  ["get", "canvas", "rol"]],
                 """    if (has("canvas")) {
""" + pr("You have the canvas.", "      ") + """    }
    else {
      if (hull_patched) {
""" + pr("It's on the boat, where it belongs.", "        ") + """      }
      else {
        if (tx < 44) {
          erase(canvas);
          get("canvas");
          """ + P("canvas", 1) + """
""" + pr("You unhook the old sail and tear a square out of it, about the size of a "
         "pillowcase. It tears the way old canvas does: not at all, and then all "
         "at once.", "          ") + """        }
        else {
""" + pr("The old sail hangs on a peg at the far left. Walk over to it.",
         "          ") + """        }
      }
    }
""")
    r += reply([["look", "canvas"], ["look", "sail"]],
               "A torn old sail on a peg, stiff with salt. Sound enough in the "
               "middle.", pre='!has("canvas") && !hull_patched && ')
    r += said_if([["open", "toolbox"], ["search", "toolbox"], ["look", "toolbox"],
                  ["get", "hammer"], ["get", "tacks"], ["get", "toolbox"], ["use", "toolbox"],
                  ["get", "hammer", "rol"], ["get", "tool"], ["get", "tools"]],
                 near(near_bench, far_bench, """      if (has("hammer")) {
""" + pr("You have the hammer and the tacks. The rest is a spanner for a size of "
         "nut nobody makes any more.", "        ") + """      }
      else {
        if (hull_patched) {
""" + pr("The toolbox has given all it had.", "          ") + """        }
        else {
          set(box_open);
          set.cel(box, 1);
          get("hammer");
          """ + P("hammer", 1) + """
""" + pr("You open the toolbox. A claw hammer, a tobacco tin full of tacks, and a "
         "spanner for a size of nut nobody makes any more. You take the first "
         "two.", "          ") + """        }
      }
"""))
    r += said_if([["get", "tar"], ["get", "pot"], ["get", "tar", "rol"], ["get", "paint"],
                  ["search", "shelf"], ["look", "shelf"], ["look", "tar"], ["look", "pot"],
                  ["look", "paint"], ["open", "tar"]],
                 near(near_bench, far_bench, """      if (has("tin of tar")) {
""" + pr("You have the tar. The other tins are paint, dried to a puck.",
         "        ") + """      }
      else {
        if (hull_tarred) {
""" + pr("Old paint tins, dried to a puck, every one.", "          ") + """        }
        else {
          erase(tar);
          get("tin of tar");
          """ + P("tar", 1) + """
""" + pr("Paint, paint, varnish: all dried to a puck. But the black tin at the end "
         "is roofing tar, half full and still soft under its skin. You take it.",
         "          ") + """        }
      }
"""))
    r += said_if([["get", "pole"], ["get", "pole", "rol"]], """    erase(oars);
    get("oars");
    """ + P("oars", 2) + """
    sound(5, sound_done);
""" + pr("You reach up with the boat hook and fish the oars off the beams, one "
         "after the other. The first comes down into your hand. The second comes "
         "down on your shoulder.", "    "), pre='has("boat hook") && !has("oars") && ')
    r += said_if([["get", "hook"], ["get", "boat", "hook"], ["get", "pole"], ["look", "hook"],
                  ["get", "hook", "rol"], ["look", "pole"]],
                 """    if (has("boat hook")) {
""" + pr("You're holding it. Eight feet of it.", "      ") + """    }
    else {
""" + near(f"tx > {hx - 30} && tx < {hx + 30} && ty < 140",
           "The boat hook leans against the back wall, right of the workbench. Walk "
           "over to it.", """        erase(hook);
        get("boat hook");
""" + pr("A boat hook: eight feet of ash pole with a brass hook on the end. You "
         "take it, and nearly put it through the life ring turning round.",
         "        "), "      ") + "    }\n")
    r += said_if([["get", "oars"], ["get", "oars", "hook"], ["use", "hook", "oars"],
                  ["use", "hook"], ["get", "oars", "rol"], ["pull", "oars"], ["push", "oars"],
                  ["hook", "oars"], ["use", "hook", "rafters"], ["hit", "oars"],
                  ["get", "oars", "boat", "hook"], ["use", "boat", "hook"],
                  ["use", "boat", "hook", "oars"]],
                 """    if (has("oars")) {
""" + pr("You have both oars. Two is the usual number.", "      ") + """    }
    else {
      if (has("boat hook")) {
        erase(oars);
        get("oars");
        """ + P("oars", 2) + """
        sound(5, sound_done);
""" + pr("You reach up with the boat hook and fish the oars off the beams, one "
         "after the other. The first comes down into your hand. The second comes "
         "down on your shoulder.", "        ") + """      }
      else {
""" + pr("The oars lie across the tie beams, two feet above your best jump. You do "
         "the jump anyway, for the record. Something long would reach them.",
         "        ") + """      }
    }
""")
    r += reply([["look", "oars"], ["look", "rafters"], ["climb", "rafters"], ["climb"],
                ["jump"]],
               "A pair of oars lies across the tie beams under the roof, where "
               "somebody tall put them for the winter. Well out of your reach.",
               pre='!has("oars") && ')
    r += said_if([["look", "boat"], ["look", "hole"], ["fix", "boat"], ["fix", "hole"],
                  ["search", "boat"], ["patch", "boat"], ["patch", "hole"], ["look", "hull"],
                  ["fix", "hull"], ["patch"], ["fix"], ["use", "canvas"], ["use", "hammer"],
                  ["use", "tar"], ["put", "canvas", "rol"], ["put", "tar", "rol"],
                  ["nail", "canvas"], ["nail", "canvas", "rol"], ["seal", "rol"], ["seal"],
                  ["use", "canvas", "rol"], ["use", "tar", "rol"], ["use", "hammer", "rol"],
                  ["cover", "hole"], ["cover", "hole", "rol"], ["look", "patch"]],
                 near(near_boat, far_boat, "      new.room(19);\n"))
    launch = """      if (!hull_patched) {
""" + pr("With that hole in her? She'd float for about as long as you can hold your "
         "breath. Mend her first.", "        ") + """      }
      else {
        if (!hull_tarred) {
""" + pr("A canvas patch, nailed on dry? She'd leak like a tea bag. It wants "
         "sealing first.", "          ") + """        }
        else {
          if (!has("oars")) {
""" + pr("She's sound enough. And you'd row her with what, your hands? The oars "
         "first.", "            ") + """          }
          else {
            """ + P("launch", 1) + """
            stop.motion(ego);
            sound(33, sound_done);
            wait_timer = 6;
            cut_step = 1;
          }
        }
      }
"""
    r += said_if([["launch", "boat"], ["launch"], ["push", "boat"], ["pull", "boat"],
                  ["use", "boat"], ["enter", "boat"], ["put", "boat", "water"],
                  ["put", "boat", "river"], ["go", "boat"], ["sit", "boat"], ["row"],
                  ["row", "boat"], ["bridge", "river"], ["get", "boat"], ["lower", "boat"],
                  ["put", "oars", "boat"], ["use", "oars"], ["leave"], ["bridge"],
                  ["launch", "boat", "rol"], ["push", "boat", "rol"]],
                 near(near_boat, far_boat, launch))
    r += reply([["look", "ferry"], ["use", "ferry"], ["enter", "ferry"], ["get", "ferry"],
                ["look", "chain"]],
               "The river ferry, laid up at its pontoon with a chain through the "
               "rail. Forty tons of steel and a diesel that needs a battery to "
               "start. It's going nowhere.")
    r += reply([["look", "notice"], ["read", "notice"], ["look", "sign"], ["read", "sign"]],
               "NO FERRY. SERVICE SUSPENDED UNTIL FURTHER NOTICE. Somebody has "
               "added in pencil: \"further than you think.\"")
    r += reply([["get", "ring"], ["use", "ring"], ["wear", "ring"]],
               "One of you can swim, and he's wearing a bandana. Still, a life ring "
               "the size of a truck tyre isn't going in a backpack.")
    r += reply([["get", "rope"], ["use", "rope"]],
               "The rope is tarred hard into its coil. It would take a knife and a "
               "week.")
    r += reply([["swim"], ["swim", "rol"], ["enter", "water"], ["jump", "water"],
                ["drink", "water"], ["drink", "river"]],
               "The wet dock is black and cold, and it's the same river as at the "
               "quay. You stay out of it and it stays out of you.")
    r += looks({
        "workbench|shelf|vice|bench": "A workbench with a vice, a toolbox on it, and a "
                                "shelf of tins above.",
        "ring": "A life ring, white and red, FERRY stencilled on it.",
        "rope|peg": "A coil of tarred rope on a peg.",
        "rafters": "Tie beams under the roof.",
        "door|river|water|sky|window|dock": "The big doors stand open on the river at dusk: "
                                "the ferry at its pontoon, the far bank a black "
                                "line, the last red going out of the sky.",
        "cradle|plank|rail|rails|ramp|slip|bow": "The boat sits on a cradle on two greased rails "
                                  "that slope into the wet dock. Knock out the "
                                  "chocks and she'd go.",
        "bank|shore": "The far bank. A few hundred yards of river. It looks "
                      "further in the dark.",
        "wall|floor|boards": "Boards, weathered grey. The floor has a century of tar and "
                      "varnish in it.",
    })
    doc_ = ("Logic 18: the boathouse (pic 18). o1 canvas, o2 tar, o3 boat hook, o4 "
            "oars, o5 the toolbox (shut/open), o6 the hull's hole (hole / patch / "
            "tarred). get canvas +1, open toolbox +1 (hammer), get tar +1, get hook, "
            "get oars with the hook +2; look/fix boat -> 19; launch boat (patched, "
            "tarred, oars) +1 -> 20. Left edge -> 17.")
    return room(CH, 18, doc_, "#define canvas o1\n#define tar o2\n#define hook o3\n"
                              "#define oars o4\n#define box o5\n#define hull o6\n",
                init, cycle, r + common(), hint=(HINT, HINT_LAST))


# ------------------------------------------------- 19: the hull, close up
def logic19():
    init = """  temp = 19;
  if (hull_patched) {
    temp = 119;
  }
  if (hull_tarred) {
    temp = 219;
  }
  load.pic(temp);
  draw.pic(temp);
  discard.pic(temp);
  load.sound(32);
  load.sound(5);
  status.line.on();
  accept.input();
  program.control();
  set(murphy_hidden);
  clear.lines(22, 24, 0);
  show.pic();
  cut_step = 0;
  wait_timer = 0;
""" + once("seen19", "TUESDAY's side, close up. Clinker planks, copper rivets, and "
                     "two planks stove in near the bow: a hole the size of a "
                     "dinner plate. The wood around it is sound. (LEAVE takes you "
                     "back.)")
    cycle = """if (cut_step == 1 && wait_timer == 0) {
""" + repic(119) + """  wait_timer = 3;
  cut_step = 2;
}
if (cut_step == 2 && wait_timer == 0) {
""" + pr("You stretch the canvas over the hole and tack it down all the way round: "
         "forty tacks, of which thirty-one go in straight. Your thumb takes the "
         "other nine.", "  ") \
        + pr("It's on. It's a boat with a bandage. It would keep out a breeze.",
             "  ") + """  cut_step = 0;
}
if (cut_step == 5 && wait_timer == 0) {
""" + repic(219) + """  wait_timer = 3;
  cut_step = 6;
}
if (cut_step == 6 && wait_timer == 0) {
""" + pr("You work the tar into the canvas with a stick and then, the stick being "
         "slow, with your hand. It goes on the patch, the planks, your jacket and "
         "your left ear.", "  ") \
        + pr("It's black, it's ugly, and water will have to think twice. You've "
             "mended a boat. Nobody is more surprised than you.", "  ") + """  cut_step = 0;
}
"""
    patch = """    if (hull_patched) {
""" + pr("The canvas is on, tacked all the way round.", "      ") + """    }
    else {
      if (!has("canvas")) {
""" + pr("With what? You'd need something to cover the hole: a board, a sheet of "
         "something. Look around the boathouse.", "        ") + """      }
      else {
        if (!has("hammer")) {
""" + pr("You hold the canvas over the hole. It stays there exactly as long as "
         "you hold it. It wants nailing down.", "          ") + """        }
        else {
          set(hull_patched);
          drop("canvas");
          drop("hammer");
          """ + P("patch", 3) + """
          sound(32, sound_done);
          wait_timer = 14;
          cut_step = 1;
        }
      }
    }
"""
    r = said_if([["look"], ["look", "boat"], ["look", "hole"], ["look", "hull"],
                 ["look", "patch"], ["look", "canvas"], ["look", "plank"],
                 ["look", "rivets"], ["look", "wood"], ["look", "splinters"], ["look", "bow"]],
                """    if (hull_tarred) {
""" + pr("A square of canvas, tacked down and black with tar, where the hole was. "
         "It isn't pretty. It doesn't have to be pretty.", "      ") + """    }
    else {
      if (hull_patched) {
""" + pr("A square of canvas tacked over the hole. Tight as a drum, and about as "
         "waterproof as a shirt. It wants sealing with something.", "        ") + """      }
      else {
""" + pr("Two planks stove in: a hole the size of a dinner plate, with splinters "
         "round it. The wood around is sound enough to take a nail.",
         "        ") + """      }
    }
""")
    r += said_if([["patch", "hole"], ["patch", "boat"], ["patch"], ["fix", "hole"],
                  ["fix", "boat"], ["fix"], ["put", "canvas", "hole"], ["put", "canvas"],
                  ["use", "canvas"], ["use", "canvas", "hole"], ["nail", "canvas"],
                  ["nail", "canvas", "hole"], ["use", "hammer"], ["cover", "hole"],
                  ["cover", "hole", "canvas"], ["nail", "canvas", "boat"],
                  ["put", "canvas", "boat"], ["use", "hammer", "canvas"],
                  ["use", "canvas", "boat"], ["hit", "tacks"], ["use", "tacks"],
                  ["hammer", "canvas"], ["hammer", "canvas", "rol"], ["nail"],
                  ["patch", "hole", "rol"], ["fix", "hole", "rol"], ["fix", "hull"],
                  ["patch", "hull"], ["use", "hammer", "rol"], ["nail", "rol"]], patch)
    r += said_if([["use", "tar"], ["seal", "patch"], ["seal", "canvas"], ["seal"],
                  ["put", "tar"], ["put", "tar", "patch"], ["put", "tar", "canvas"],
                  ["seal", "hole"], ["seal", "boat"], ["tar", "patch"], ["tar", "canvas"],
                  ["tar"], ["tar", "boat"], ["use", "tar", "patch"], ["use", "tar", "canvas"],
                  ["paint", "patch"], ["paint", "canvas"], ["paint"], ["tar", "hole"],
                  ["seal", "patch", "tar"], ["seal", "canvas", "tar"], ["put", "tar", "hole"],
                  ["use", "tar", "hole"], ["use", "tar", "boat"], ["put", "tar", "boat"],
                  ["seal", "rol"], ["paint", "rol"], ["tar", "rol"], ["cover", "patch", "tar"],
                  ["cover", "canvas", "tar"], ["open", "tar"], ["cover", "patch"]],
                 """    if (hull_tarred) {
""" + pr("It has had all the tar there was.", "      ") + """    }
    else {
      if (!hull_patched) {
""" + pr("Tar over a hole is just a black hole. Something has to cover it first.",
         "        ") + """      }
      else {
        if (!has("tin of tar")) {
""" + pr("The patch wants sealing, and you've nothing to seal it with. Something "
         "sticky and waterproof. Look around the boathouse.", "          ") + """        }
        else {
          set(hull_tarred);
          drop("tin of tar");
          """ + P("seal", 3) + """
          wait_timer = 6;
          cut_step = 5;
        }
      }
    }
""")
    r += said_if([["leave"], ["back"], ["go"], ["go", "back"], ["stand"], ["leave", "rol"],
                  ["look", "ferry"], ["go", "rol"], ["exit"], ["launch"], ["launch", "boat"],
                  ["push", "boat"]],
                 "    new.room(18);\n")
    r += reply([["look", "cradle"], ["look", "floor"]],
               "The cradle she sits on, and the boathouse floor.")
    r += reply([["touch", "hole"], ["search", "hole"], ["put", "hand", "hole"]],
               "You put your hand through the hole and wave at yourself. It's a "
               "hole, all right.", pre="!hull_patched && ")
    doc_ = ("Logic 19: the boat's hull in close-up (pic 19, 119 patched, 219 "
            "tarred). patch hole (canvas + hammer) +3 (cut 1/2), tar patch +3 (cut "
            "5/6). LEAVE -> 18.")
    return closeup(CH, 19, doc_, "", init, cycle, r, hint=None) \
        .replace("return();\n", "") + hint_tail()


def hint_tail():
    """Close-ups: the same HINT cascade as the walking rooms."""
    return ("if (input_recieved && !input_parsed && unknown_word_no == 0 && cut_step == 0) {\n"
            + hints(HINT, HINT_LAST) + "}\nreturn();\n")


# ------------------------------------------------------ 20: the crossing
def logic20():
    import ch2
    y = ch2.ROW_Y
    x0, x1, x2 = ch2.ROW_FROM, ch2.ROW_MID, ch2.ROW_TO
    wx, wy = ch2.WRECK_FROM
    init = closeup_in(20, (41, 46), (5, 33)) \
        + obj("boat", 46, 2, x0, y, pri=14) \
        + obj("wreck", 46, 1, wx, wy, pri=13, draw=False)
    for i, (fx, fy) in enumerate(ch2.FIRES):
        init += obj(f"fire{i + 1}", 41, 3, fx, fy, pri=4, cycle=True, speed=3 + i)
    init += """  row_stage = 0;
  wreck_t = 0;
  reset(boat_bailed);
  reset(wreck_passed);
""" + pr("The river takes TUESDAY the moment she's clear of the dock. It's night "
         "now. Murphy stands in the bow like a figurehead with opinions.", "  ") \
        + pr("Behind you the city is dark from end to end, except where it burns. "
             "The far bank is somewhere ahead, in the black. (ROW.)", "  ") \
        + "  accept.input();           // closeup_in clears the prompt line: draw it again\n"
    cycle = f"""// stage 1: out to the middle
if (row_stage == 1 && isset(move_done)) {{
  set.loop(boat, 2);
  stop.cycling(boat);
  draw(wreck);
  anim_speed = 6;
  cycle.time(wreck, anim_speed);
  start.cycling(wreck);
  anim_speed = 4;
  step.time(wreck, anim_speed);
  reset(move2_done);
  move.obj(wreck, {x1 + 52}, {wy}, 1, move2_done);
  row_stage = 2;
  wreck_t = 0;
""" + pr("Midstream, Murphy barks: once, at the water upstream. Something big and "
         "dark is coming down on the current, low in the water. A cabin cruiser, "
         "half sunk, nobody at the wheel.", "  ") \
        + pr("It's coming straight for you, and it isn't going to steer.", "  ") + f"""}}
if (row_stage == 2) {{
  wreck_t++;
  if (wreck_t == 80) {{
""" + pr("The wreck is close enough to read its name, if it still had one. Do "
         "something, Mitchell. Push it off, or pull out of its way!", "    ") + f"""  }}
  if (isset(move2_done)) {{
    if (tour_on) {{
      row_stage = 3;
      set(wreck_passed);
      wait_timer = 2;
    }}
    else {{
      sound(10, sound_done);
""" + die("death_drowned", "      ") + f"""    }}
  }}
}}
// stage 3: the wreck slides by
if (row_stage == 3 && wait_timer == 0) {{
  reset(move2_done);
  anim_speed = 1;
  step.time(wreck, anim_speed);
  move.obj(wreck, 0, {wy + 6}, 2, move2_done);
  row_stage = 4;
  wait_timer = 40;
}}
if (row_stage == 4 && wait_timer == 0) {{
  erase(wreck);
  row_stage = 5;
""" + pr("It's gone, downstream, into the dark. Your heart is still going like a "
         "washing machine. And your feet are wet.", "  ") \
        + pr("The patch is weeping. There's an inch of river in the boat, and Murphy "
             "has climbed onto the thwart to keep his paws out of it.", "  ") + f"""}}
// stage 6: the last pull to the bank
if (row_stage == 6 && isset(move_done)) {{
  set.loop(boat, 2);
  stop.cycling(boat);
  row_stage = 7;
  wait_timer = 4;
}}
if (row_stage == 7 && wait_timer == 0) {{
""" + pr("The bow grates on gravel. Murphy is over the side and up the bank before "
         "you've shipped the oars. You follow, on legs that have forgotten how.",
         "  ") + """  clear.lines(22, 24, 0);
  new.room(21);
}
"""
    passed = """      set(wreck_passed);
      """ + P("wreck", 3) + """
      row_stage = 3;
      wait_timer = 3;
"""
    r = said_if([["use", "hook"], ["push", "wreck"], ["push", "wreck", "hook"],
                 ["use", "hook", "wreck"], ["fend"], ["fend", "wreck"], ["push"],
                 ["fend", "wreck", "hook"], ["push", "boat"], ["hit", "wreck"],
                 ["use", "boat", "hook"], ["push", "wreck", "boat", "hook"], ["get", "hook"],
                 ["use", "boat", "hook", "wreck"], ["stop", "wreck"], ["push", "rol"],
                 ["hit", "wreck", "rol"], ["fend", "rol"]],
                """    if (row_stage == 2) {
""" + pr("You ship the oars, grab the boat hook and plant it on the wreck's bow as "
         "it looms over you. And push. TUESDAY slides sideways; the dead boat "
         "grinds past an arm's length off, taller than you'd like.", "      ")
                + passed + """    }
    else {
""" + pr("Nothing to push off. Yet.", "      ") + "    }\n")
    r += said_if([["row", "fast"], ["row", "back"], ["steer"], ["steer", "rol"], ["turn"],
                  ["turn", "rol"], ["dodge"], ["dodge", "rol"], ["row", "fast", "rol"],
                  ["row", "back", "rol"], ["pull"], ["pull", "oars"], ["fast"], ["back"],
                  ["go", "back"], ["row", "city"]],
                 """    if (row_stage == 2) {
""" + pr("You dig both oars in and pull till your shoulders crack. TUESDAY "
         "lurches out from under the wreck's bow; it slides past your stern close "
         "enough to touch. Nobody touches it.", "      ") + passed + """    }
    else {
""" + pr("There's nothing to get out of the way of. Just row.", "      ") + "    }\n")
    r += said_if([["row"], ["row", "boat"], ["use", "oars"], ["go"], ["bridge"],
                  ["bridge", "river"], ["row", "rol"], ["go", "rol"], ["row", "bank"],
                  ["pull", "oars"]],
                 f"""    if (row_stage == 0) {{
      set.loop(boat, 0);
      anim_speed = 3;
      cycle.time(boat, anim_speed);
      start.cycling(boat);
      anim_speed = 2;
      step.time(boat, anim_speed);
      reset(move_done);
      move.obj(boat, {x1}, {y}, 1, move_done);
      row_stage = 1;
""" + pr("You row. It turns out you row the way you do most things: badly, and "
         "then a bit better. The dock slides away behind Murphy's ears.",
         "      ") + f"""    }}
    else {{
      if (row_stage == 2) {{
""" + pr("You pull straight on. So does the wreck. That is not going to end "
         "well: push it off, or pull hard out of its way!", "        ") + f"""      }}
      if (row_stage == 5) {{
        if (!boat_bailed) {{
""" + pr("With this much river inside her TUESDAY rows like a bathtub. Bail "
         "first.", "          ") + f"""        }}
        else {{
          set.loop(boat, 0);
          anim_speed = 3;
          cycle.time(boat, anim_speed);
          start.cycling(boat);
          reset(move_done);
          move.obj(boat, {x2}, {y}, 1, move_done);
          row_stage = 6;
        }}
      }}
    }}
""")
    r += said_if([["bail"], ["bail", "rol"], ["empty", "boat"], ["get", "water"],
                  ["use", "bottle"], ["use", "hands"], ["use", "shoe"], ["empty", "water"],
                  ["fix", "patch"], ["fix", "boat"], ["fix"], ["empty"]],
                 """    if (row_stage == 5) {
      if (boat_bailed) {
""" + pr("She's as dry as she's going to get. Row.", "        ") + """      }
      else {
        set(boat_bailed);
        sound(33, sound_done);
""" + pr("You bail with your cupped hands and then, more sensibly, with your shoe. "
         "Murphy supervises. The inch becomes half an inch, and holds there. Good "
         "enough. Row.", "        ") + """      }
    }
    else {
""" + pr("She's dry. For now.", "      ") + "    }\n")
    r += said_if([["stand"], ["stand", "rol"], ["jump"], ["jump", "rol"], ["swim"],
                  ["swim", "rol"], ["leave"], ["leave", "boat"], ["dance"], ["enter", "water"],
                  ["enter", "river"]],
                 """    if (tour_on || !stand_warned) {
      set(stand_warned);
""" + pr("You half rise. TUESDAY tips; the river looks in over the side; Murphy "
         "gives you a look you'll remember. You sit down again, very carefully. "
         "Don't do that again.", "      ") + """    }
    else {
      sound(33, sound_done);
""" + die("death_drowned", "      ") + "    }\n")
    r += said_if([["whistle"], ["whistle", "rol"], ["call", "murphy"]],
                 "    sound(30, sound_done);\n"
                 + pr("Two short notes. Murphy looks round from the bow, sees "
                      "you're still there, and goes back to steering."))
    r += reply([["look"], ["look", "city"], ["look", "fire"], ["look", "skyline"],
                ["look", "smoke"], ["look", "back"]],
               "The city, from the water, at night. No lit window in all of it. "
               "Three, four buildings burning, and nobody putting them out. You "
               "wonder if you'll ever go back. You wonder what there'd be to go "
               "back to.")
    r += reply([["look", "wreck"]],
               "A cabin cruiser, down by the stern, dark. Somebody's pride and joy, "
               "a week ago.")
    r += reply([["look", "boat"], ["look", "patch"], ["look", "water"], ["look", "river"],
                ["look", "oars"], ["look", "hole"]],
               "TUESDAY: a hull, a patch, two oars and a river trying to get in. "
               "The water is black and cold and in a hurry.")
    r += reply([["look", "bridge"]],
               "The great bridge, upstream. Two fires on it, small as cigarette "
               "ends. They're still taking tolls.")
    r += reply([["look", "bank"], ["look", "shore"]],
               "Ahead: black on black. You'll know the far bank when you hit it.")
    r += reply([["drink"], ["drink", "rol"]],
               "Not this water. Not ever this water.")
    r += said_if(HINT_FORMS, """    if (row_stage == 0) {
""" + pr("Sitting here won't get you across. Row.", "      ") + """    }
    if (row_stage == 1) {
""" + pr("Keep rowing. And keep an eye on Murphy: he sees more than you do.",
         "      ") + """    }
    if (row_stage == 2) {
""" + pr("That wreck is going to hit you! The boat hook: push it off. Or pull hard "
         "out of its way.", "      ") + """    }
    if (row_stage > 2 && row_stage < 5) {
""" + pr("Breathe.", "      ") + """    }
    if (row_stage == 5) {
      if (boat_bailed) {
""" + pr("Row for the far bank.", "        ") + """      }
      else {
""" + pr("There's water in the boat. Bail it out before you row on.",
         "        ") + """      }
    }
""")
    doc_ = ("Logic 20: the crossing (pic 20), typed. o1 the boat (view 46: loop 0 "
            "rowing, 2 still), o2 the wreck, o3-o5 fires. row_stage: 0 at the dock, 1 "
            "rowing out, 2 the wreck bears down (wreck_t; it arrives = "
            "death_drowned), 3/4 it passes (+3: hook or row hard), 5 water in the "
            "boat (bail), 6/7 the far bank -> 21. stand up: a warning, then "
            "death_drowned.")
    d = "#define boat o1\n#define wreck o2\n#define fire1 o3\n#define fire2 o4\n#define fire3 o5\n"
    return closeup(CH, 20, doc_, d, init, cycle, r)


# -------------------------------------------------------- 21: the night
def logic21():
    init = film_in(21, (), ()) + """  drop("canned food");
  drop("sealed water");
  drop("chocolate");
  drop("spare batteries");
  drop("oars");
  drop("boat hook");
  drop("canvas");
  drop("hammer");
  drop("tin of tar");
"""
    lst = [
        sub("", "The far bank. You drag TUESDAY up the mud and turn her over on two "
                "stones. It's a roof."),
        sub("", "Supper is a can of beans, cold, and the sealed bottle of water. "
                "Murphy gets the bigger half of both."),
        sub("MITCHELL", "Two days ago my biggest problem was a half-fried egg."),
        sub("", "Across the river the city burns in four places. No sirens. You "
                "can hear the fires from here."),
        sub("", "Murphy turns round twice and lies down against your ribs."),
        sub("MITCHELL", "Okay. You take the first watch."),
        sub("", "He is asleep before you are."),
        do("  clear.lines(22, 24, 0);", wait=14),
    ]
    return film(CH, 21, "Logic 21: film, the night on the far bank under the upturned "
                        "boat (pic 21). The can, the sealed water (and whatever of the "
                        "boathouse is left) are dropped. -> 22.",
                "", init, lst, nxt=22)


def logics():
    return {14: logic14(), 15: logic15(), 16: logic16(), 17: logic17(), 18: logic18(),
            19: logic19(), 20: logic20(), 21: logic21()}
