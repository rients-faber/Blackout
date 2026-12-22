"""Blackout, chapter 0: the prologue and day 1 (rooms 1-6), 30 points.

1 the opening film and the title (the author's own film, 22-12-2026): the
  Earth far off with its lights (pic 1), closer (101), North America (104),
  the city (201), the street (2), the window of 3A (102), the kitchen at
  06:12 (103: Mitchell, coffee, toast, an egg). The power dies: every
  picture's dark version is a cel of view 10, put on with add.to.pic. Back
  out through the same pictures, dark; on the Earth the lights go out
  region by region. Then BLACKOUT: eight lamps (view 12, o1-o8) that falter
  before they hold. A key during the film jumps to the title; a key at the
  title -> 2.
2 the card DAY 1 - IT'LL BE BACK SOON (pic 202) -> 3.
3 apartment 3A, kitchen and living room (pic 3; 203 towards evening).
4 bedroom and bathroom (pic 4 / 204): the bottom edge -> 3.
5 the street from the window, a close-up (pic 205 morning, 5 afternoon,
  105 evening). BACK -> 3.
6 film: the night (pic 6), Eli next door, first light (106) -> 7.

The day moves by what you do: day_time 0 morning (check something
electric +1, get the phone +1 and try it; then WAIT twice), 1 afternoon
(the worry: backpack +2, get dressed +2, the radio's broadcast +5, which
brings on) 2 evening (the fire from the window +2; the front door or the
bed, with everything packed: +4 -> 6). Any time: window +2, bottle +1,
fill it +2 (tap; in the evening the kettle), crackers +1, flashlight +1,
first aid kit +1, radio +1, mouse batteries +2, into the radio +2.
Nothing can be missed: the night only starts with everything done, so
everybody leaves with 30.
Objects: 3: o1 fridge, o2 cupboard, o3 drawer, o4 water, o5 phone, o6
bottle. 4: o1 closet, o2 cabinet, o3 radio. 5: o1 fire, o2 smoke, o3
lights. 6: o1 glow.
"""
import os
import random
import sys

TOOLS = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [TOOLS, os.path.join(TOOLS, "..", "art")] + [
    os.path.join(TOOLS, "..", "art", d) for d in ("deel1", "deel2", "deel3")]
from genlib import *        # noqa: E402,F401,F403
import genlib               # noqa: E402

CH = 0
P = lambda key, n: pts(CH, key, n)      # noqa: E731
genlib.COL["ELI"] = 14

DEFINES = """
#define power_checked       f113  // tried something electric: nothing
#define phone_tried         f114
#define window_seen         f115
#define saw_fire            f116  // the evening from the window
#define bottle_full         f117
#define heard_news          f118  // the emergency broadcast
#define batt_in             f119  // the mouse's batteries are in the radio
#define day1_seen           f120  // room 3's first text
#define yoghurt_eaten       f121
#define bed_seen            f122  // room 4's first text
#define worried             f123  // the afternoon has begun
#define music_heard         f124
#define takeaway_sniffed    f125
#define day_time            v120  // 0 morning, 1 afternoon, 2 evening
#define wait_n              v121
#define ov_t                v122  // cycles an opened door stays open
#define ov_n                v123  // which one (room 3: 1 fridge 2 cupboard 3 drawer 4 water)
#define zone_in             v124  // ego stands in the front door's zone (told once)
"""

WORDS = {
    0: "first front while face print",
    103: "step",
    660: "backpack pack rucksack knapsack",
    661: "crackers cracker",
    662: "flashlight torch",
    663: "phone cellphone smartphone mobile telephone sister mom mum",
    664: "kit aid firstaid bandages bandage medicine",
    665: "batteries battery",
    666: "mouse",
    667: "stove cooker hob hotplate",
    668: "pan skillet",
    669: "toaster toast bread",
    670: "tap faucet",
    671: "kettle",
    672: "drawer drawers",
    673: "keyboard",
    674: "pajamas pyjamas pajama slippers",
    675: "jeans sneakers",
    676: "toilet",
    677: "mirror",
    678: "yoghurt yogurt",
    679: "takeaway leftovers takeout noodles",
    680: "beer beers",
    681: "pizza",
    682: "sock socks laundry",
    684: "books paperbacks games",
    685: "blinds",
    686: "towel",
    687: "basin washbasin",
    688: "back return away",
    689: "news broadcast",
    690: "bathroom",
    691: "neighbor neighbour eli neighbors neighbours",
    692: "cactus",
    693: "sill windowsill",
    694: "try flip test",
    695: "network bars reception service",
    696: "siren sirens",
    697: "lemon mustard lettuce",
    698: "tune",
    699: "power electricity",
    34: "strip pendant",
    185: "block",
    20: "see",
    21: "collect fetch",
    159: "hear",
    1022: "lie rest nap",
    308: "undress dressed",
    683: "trophy controller",
    270: "cook fry",
    18: "time",
    287: "blanket pillow sheets",
    22: "flush",
    253: "awning grocer bookshop",
    302: "glow",
    571: "lean",
}

ITEMS = [
    (1, "backpack", "backpack",
     "Your old backpack, last used for a festival you'd rather not discuss. Everything "
     "you carry goes in it."),
    (2, "water bottle", "bottle",
     "A plastic sports bottle from a gym you went to twice. It holds what you put in it."),
    (3, "crackers", "crackers",
     "A sleeve of crackers. Best before: a date that used to matter."),
    (4, "flashlight", "flashlight",
     "A yellow flashlight from the kitchen drawer. It works. Something does."),
    (5, "phone", "phone",
     "Your phone. A very expensive clock now, and it won't be that for long."),
    (6, "first aid kit", "kit",
     "A red first aid kit: bandages, tape, disinfectant, small scissors. Never opened. "
     "You were planning to keep it that way."),
    (7, "radio", "radio",
     "An old portable radio with a pull-out aerial. Two AA batteries. It was your "
     "father's; it outlived three phones."),
    (8, "mouse batteries", "batteries",
     "Two AA batteries out of your wireless mouse. The mouse has retired."),
]

DEATHS = []

STOPS = [
    (2, ""),
    (3, "set(pajamas_on);\nday_time = 0;"),
    (4, 'set(day1_seen);\nset(power_checked);\nget("phone");\nset(phone_tried);\n'
        'day_time = 1;\nset(worried);\nset(window_seen);\nget("water bottle");\n'
        'set(bottle_full);\nget("crackers");\nget("flashlight");\n'
        'get("mouse batteries");\nscore = 11;'),
    (5, 'set(bed_seen);\nget("backpack");\nget("first aid kit");\nget("radio");\n'
        'drop("mouse batteries");\nset(batt_in);\nset(heard_news);\nday_time = 2;\n'
        'reset(pajamas_on);\nscore = 24;'),
    (6, "set(saw_fire);\nscore = 30;"),
]

DONE = "score = 30;"

# things that still answer after day 1, wherever Mitchell is
GLOBAL = (
    reply([["use", "phone"], ["talk", "phone"], ["look", "network"], ["switch", "phone"]],
          "No service. The phone shows the time and a photo of a pizza you once liked.",
          pre='has("phone") && room_no > 6 && ')
    + reply([["use", "radio"], ["listen", "radio"], ["switch", "radio"], ["tune", "radio"],
             ["listen"]],
            "Static from one end of the dial to the other.",
            pre='has("radio") && room_no > 6 && ')
    + reply([["use", "flashlight"], ["switch", "flashlight"]],
            "You click the flashlight on and off. Still works. You save it for the dark.",
            pre='has("flashlight") && ')
    + reply([["eat", "crackers"], ["eat"]],
            "One cracker. You make it last, which is new.",
            pre='has("crackers") && ')
    + reply([["drink", "water"], ["drink"], ["drink", "bottle"], ["use", "bottle"]],
            "One mouthful. You screw the cap back on like a man closing a safe.",
            pre='has("water bottle") && bottle_full && room_no > 6 && ')
    + reply([["look", "backpack"], ["open", "backpack"], ["search", "backpack"]],
            "Everything you own that matters, apparently. It isn't heavy.",
            pre='has("backpack") && ')
)

FAR = "You're not close enough."


def star(forms):
    """'fill bottle*' -> the form, and the form with anything after it."""
    out = []
    for f in forms:
        if f.endswith("*"):
            w = f[:-1].split()
            out += [w, w + ["rol"]]
        else:
            out.append(f.split())
    return out


def act(forms, near, body, far=FAR, pre=""):
    """A said() that needs Mitchell near something."""
    if near:
        body = (f"    if ({near}) {{\n" + body + "    }\n    else {\n"
                + pr(far, "      ") + "    }\n")
    return said_if(star(forms), body, pre)


def award(flag, key, n, text, ind="      ", extra=""):
    return (f"{ind}if (!{flag}) {{\n{ind}  set({flag});\n{ind}  {P(key, n)}\n{extra}"
            f"{ind}}}\n" + (pr(text, ind) if text else ""))


def take(item, key, n, text, ind="      ", extra=""):
    """Get an inventory item once, with its points."""
    return (f'{ind}if (has("{item}")) {{\n' + pr("You have it already.", ind + "  ")
            + f'{ind}}}\n{ind}else {{\n{ind}  get("{item}");\n{ind}  {P(key, n)}\n{extra}'
            + pr(text, ind + "  ") + f"{ind}}}\n")


class Later:
    """Prints that must come a cycle or two after the objects changed."""

    def __init__(self, start=10):
        self.n = start
        self.code = ""

    def add(self, body):
        n = self.n
        self.n += 1
        self.code += (f"if (cut_step == {n} && wait_timer == 0) {{\n  cut_step = 0;\n"
                      + body + "}\n")
        return f"cut_step = {n};\n      wait_timer = 2;\n"


# ============================================================ 1: the film
def addpic(loop, cel, ind="  "):
    import ch0
    at = ch0.DIFF_AT[(loop, cel)]
    if at is None:
        return ""
    return f"{ind}add.to.pic(10, {loop}, {cel}, {at[0]}, {at[1]}, 15, 4);\n"


def pic_dark(pic, cels, ind="  "):
    """Draw a picture and put dark cels over it before it is shown."""
    import ch0
    s = f"{ind}temp = {pic};\n{ind}load.pic(temp);\n{ind}draw.pic(temp);\n{ind}discard.pic(temp);\n"
    for c in cels:
        s += addpic(ch0.DIFF[pic], c, ind)
    return s + f"{ind}show.pic();\n"


def logic1():
    import ch0
    import ch0_city as C
    D = ch0.DIFF
    # ---- the film's steps
    sat = obj("o1", 11, ch0.F_SAT, ch0.SAT[0], ch0.SAT[1], pri=15, cycle=True, speed=6) \
        + "  anim_speed = 3;\n  step.time(o1, anim_speed);\n" \
        + move("o1", ch0.SAT[2], ch0.SAT[3], 1)
    city_objs = ""
    lanes = []
    for k, (y0, down) in enumerate(((46, True), (90, True), (150, False), (100, False))):
        w = C.av_w
        if down:
            xa, xb = round(C.av_x(y0) - w(y0) * 0.5) - 1, round(C.av_x(166) - w(166) * 0.5) - 1
            city_objs += obj(f"o{k + 1}", 11, ch0.F_HEAD, xa, y0, pri=15, ind="  ") \
                + move(f"o{k + 1}", xb, 166, 1, flag=f"f{70 + k}")
            lanes.append((k + 1, round(C.av_x(40) - 1), 40, xb, 166, f"f{70 + k}"))
        else:
            xa, xb = round(C.av_x(y0) + w(y0) * 0.5) - 1, round(C.av_x(40))
            city_objs += obj(f"o{k + 1}", 11, ch0.F_TAIL, xa, y0, pri=15, ind="  ") \
                + move(f"o{k + 1}", xb, 40, 1, flag=f"f{70 + k}")
            lanes.append((k + 1, round(C.av_x(166) + w(166) * 0.5) - 1, 166, xb, 40,
                          f"f{70 + k}"))
    beacons = obj("o5", 11, ch0.F_BEACON, *ch0.BEACON1, pri=15, cycle=True, speed=7) \
        + obj("o6", 11, ch0.F_BEACON, *ch0.BEACON2, pri=15, cycle=True, speed=9)
    street_objs = obj("o1", 11, ch0.F_CAR, 117, ch0.STREET_CAR_Y, pri=15) \
        + "  anim_speed = 1;\n  step.time(o1, anim_speed);\n" \
        + move("o1", 0, ch0.STREET_CAR_Y, 2) \
        + obj("o2", 11, ch0.F_TRAFFIC, *ch0.TRAFFIC_AT, cel=0, pri=15)
    kx, ky = ch0.KITCHEN_EGO
    kitchen = f"""  load.view(0);
  set.view(ego, 0);
  set.loop(ego, 0);
  fix.loop(ego);
  set.cel(ego, 0);
  ignore.blocks(ego);
  set.priority(ego, 15);
  position(ego, {kx}, {ky});
  draw(ego);
  stop.cycling(ego);
""" + obj("o1", 11, ch0.F_STEAM, *ch0.STEAM_AT, pri=15, cycle=True, speed=3) \
        + obj("o2", 11, ch0.F_TOAST, *ch0.TOAST_AT, pri=15, cycle=True, speed=5) \
        + obj("o3", 11, ch0.F_EGG, *ch0.EGG_AT, pri=15, cycle=True, speed=3) \
        + obj("o4", 11, ch0.F_DRIP, *ch0.DRIP_AT, pri=15, cycle=True, speed=2)
    ERASE4 = "  erase(o1);\n  erase(o2);\n  erase(o3);\n  erase(o4);\n"
    lst = [
        do(sat, wait=18),
        sub("", "Night. From up here the lights draw the continents: millions of them."),
        do(CLEAR_SUB, wait=3),
        do("  erase(o1);\n" + repic(101), wait=38),
        do(repic(104), wait=38),
        do(repic(201) + city_objs + beacons + "  v79 = 1;\n", wait=22),
        sub("", "A big city. Somewhere down there, somebody is already late for work."),
        do(CLEAR_SUB, wait=3),
        do("  v79 = 0;\n" + ERASE4 + "  erase(o5);\n  erase(o6);\n" + repic(2) + street_objs,
           wait=16),
        sub("", "An apartment building. Third floor."),
        do(CLEAR_SUB + "\n  set.cel(o2, 1);", wait=8),
        do("  erase(o1);\n  erase(o2);\n" + repic(102)
           + obj("o1", 11, ch0.F_WSTEAM, *ch0.WSTEAM_AT, pri=15, cycle=True, speed=4),
           wait=14),
        sub("", "Apartment 3A."),
        do(CLEAR_SUB, wait=3),
        do("  erase(o1);\n" + repic(103) + kitchen, wait=16),
        sub("", "06:12. Coffee, toast, an egg. Mitchell is 35, and this is going to be an "
                "ordinary day."),
        do(CLEAR_SUB, wait=14),
        # ---- everything dies at once
        do("  sound(23, sound_done);\n" + ERASE4 + addpic(D[103], 0), wait=22),
        do("  set.loop(ego, 2);", wait=9),
        do("  set.loop(ego, 1);", wait=7),
        do("  set.loop(ego, 0);", wait=7),
        do("  set.loop(ego, 2);", wait=5),
        sub("MITCHELL", "Oh, come on."),
        do(CLEAR_SUB, wait=3),
        # ---- and back out, dark
        do("  erase(ego);\n" + pic_dark(102, [0]), wait=30),
        do(pic_dark(2, [0]) + obj("o1", 11, ch0.F_CAR, 117, ch0.STREET_CAR_Y, pri=15)
           + "  anim_speed = 1;\n  step.time(o1, anim_speed);\n"
           + move("o1", 0, ch0.STREET_CAR_Y, 2), wait=10),
        sub("", "The building. The street."),
        do(CLEAR_SUB, wait=3),
        do("  erase(o1);\n" + pic_dark(201, [0]) + city_objs + "  v79 = 1;\n", wait=10),
        sub("", "The neighbourhood. The whole city."),
        do(CLEAR_SUB, wait=3),
        do("  v79 = 0;\n" + ERASE4 + pic_dark(104, [0]), wait=12),
    ]
    for r in range(1, 6):
        if ch0.DIFF_AT[(D[104], r)]:
            lst.append(do(addpic(D[104], r), wait=7))
    lst.append(do(pic_dark(101, range(0, 6)), wait=10))
    lst.append(sub("", "And then everything else."))
    for r in range(6, 13):
        if ch0.DIFF_AT[(D[101], r)]:
            lst.append(do(addpic(D[101], r), wait=7))
    lst.append(do(CLEAR_SUB, wait=3))
    lst.append(do(pic_dark(1, range(0, 13)), wait=12))
    for r in range(13, ch0.NREG):
        if ch0.DIFF_AT[(D[1], r)]:
            lst.append(do(addpic(D[1], r), wait=12))
    lst.append(do("  stop.sound();", wait=22))
    TITLE = len(lst)
    # ---- the title: eight lamps
    letters = ""
    for i, (x, y) in enumerate(ch0.LETTER_AT):
        letters += obj(f"o{i + 1}", 12, i, x, y, cel=0, pri=15, draw=False)
    title_in = ("  unanimate.all();\n  stop.sound();\n  clear.lines(22, 24, 0);\n"
                + pic_dark(1, range(ch0.NREG)) + letters + "  v70 = 0;\n")
    rnd = random.Random(1989)
    order = [2, 6, 0, 4, 7, 1, 5, 3]
    pats = [[(0, 1), (2, 0), (3, 2), (5, 0), (6, 1), (9, 2)],
            [(0, 2), (1, 0), (4, 1), (5, 2), (6, 0), (8, 2)],
            [(0, 1), (1, 2), (2, 1), (4, 0), (7, 2), (8, 1), (10, 2)]]
    ev = {}
    t = 6
    for n in order:
        for dt, cel in rnd.choice(pats):
            ev.setdefault(t + dt, []).append((n, cel))
        t += rnd.choice((7, 9, 11))
    t += 6
    for dt, cel in ((0, 0), (2, 2), (3, 0), (7, 1), (8, 2)):      # the O has second thoughts
        ev.setdefault(t + dt, []).append((5, cel))
    END = t + 16
    title = f"if (cut_step == {TITLE + 1}) {{\n  v70++;\n"
    for tt in sorted(ev):
        title += f"  if (v70 == {tt}) {{\n"
        for n, cel in ev[tt]:
            title += f"    draw(o{n + 1});\n    stop.cycling(o{n + 1});\n    set.cel(o{n + 1}, {cel});\n"
            if cel == 2:
                title += "    sound(22, sound_done);\n"
        title += "  }\n"
    all_on = "".join(f"    draw(o{i + 1});\n    stop.cycling(o{i + 1});\n    set.cel(o{i + 1}, 2);\n" for i in range(8))
    title += f"""  if (v70 == {END}) {{
{all_on}    set.text.attribute(7, 0);
    display(22, 6, "Starring Mitchell and Murphy");
    display(23, 12, "A game by Rients");
    set.text.attribute(8, 0);
    display(24, 14, "Press a key");
    set.text.attribute(15, 0);
    cut_step = {TITLE + 2};
  }}
}}
"""
    # the cars on the avenue go round and round while v79 is 1
    after = "if (v79 == 1) {\n"
    for o, xa, ya, xb, yb, flag in lanes:
        after += f"""  if (isset({flag})) {{
    reset({flag});
    erase(o{o});
    position(o{o}, {xa}, {ya});
    draw(o{o});
    move.obj(o{o}, {xb}, {yb}, 1, {flag});
  }}
"""
    after += "}\n" + title
    s = head(CH, "Logic 1: the opening film and the title. Pics 1, 101, 104 (the Earth), "
                 "201, 2, 102, 103; view 10 holds their dark versions (add.to.pic), view "
                 "11 the moving bits, view 12 the title's lamps (o1-o8). cut_step "
                 f"{TITLE} starts the title (a key jumps there), {TITLE + 2} = it stands "
                 "(a key -> 2).")
    s += "\nif (new_room) {\n" + picture(1) + loads((10, 11, 12), (22, 23)) + """  status.line.off();
  prevent.input();
  program.control();
  set(murphy_hidden);
  clear.lines(22, 24, 0);
  show.pic();
  cut_step = 0;
  wait_timer = 12;
  v79 = 0;
  v70 = 0;
}

if (wait_timer > 0) {
  wait_timer--;
}
if (!new_room && have.key()) {
"""
    s += f"""  if (cut_step > {TITLE + 1}) {{
    clear.lines(22, 24, 0);
    stop.sound();
    new.room(2);
  }}
  if (cut_step == {TITLE + 1}) {{
    v70 = {END - 1};
  }}
  if (cut_step < {TITLE}) {{
    v79 = 0;
    cut_step = {TITLE};
    wait_timer = 0;
  }}
}}
"""
    s += steps(lst)
    s += f"if (cut_step == {TITLE} && wait_timer == 0) {{\n" + title_in \
        + f"  cut_step = {TITLE + 1};\n}}\n"
    return s + after + "\nreturn();\n"


def logic2():
    lst = [
        do(CLEAR_SUB, wait=38),
        do("  set(pajamas_on);\n  day_time = 0;", wait=2),
    ]
    return film(CH, 2, "Logic 2: the card DAY 1 - IT'LL BE BACK SOON (pic 202) -> 3.",
                "", film_in(202), lst, nxt=3)


# ============================================================ shared by 3 and 4
def eve_cel(name, base, ind="  "):
    """Set an object's cel: base by day, base + n towards evening (n = half the loop)."""
    return f"{ind}temp = {base[0]};\n{ind}if (day_time == 2) {{\n{ind}  temp += {base[1]};\n" \
           f"{ind}}}\n{ind}set.cel.v({name}, temp);\n"


def common(room):
    """Replies that work in both rooms of the apartment: the phone, the
    radio, waiting, eating, the things in the backpack."""
    evening = repic(203 if room == 3 else 204, "        ")
    if room == 3:
        evening += ("        if (!has(\"phone\")) {\n          set.cel(ph, 1);\n        }\n"
                    "        if (!has(\"water bottle\")) {\n          set.cel(bo, 1);\n        }\n")
    else:
        evening += "        if (!has(\"radio\")) {\n          set.cel(rad, 1);\n        }\n"
    r = ""
    # ---- the phone
    r += said_if(star(["use phone*", "talk", "talk cop", "talk farmer", "look network", "switch phone",
                       "look phone", "talk phone", "try phone", "read phone", "look bars",
                       "use network"]),
                 """    set(phone_tried);
    if (day_time == 0) {
""" + pr("Two bars. You call the power company: a recorded voice thanks you for your "
         "patience, which is news to you. You call your sister: it rings, and rings.",
         "      ") + """    }
    if (day_time == 1) {
""" + pr("NETWORK BUSY. You try six times. Everybody in the city is calling everybody "
         "else in the city, and nobody is getting through.", "      ") + """    }
    if (day_time == 2) {
""" + pr("No service. Not one bar. The phone has become a clock with a photo on it.",
         "      ") + "    }\n", pre='has("phone") && ')
    r += reply(star(["use phone*", "talk", "talk phone", "talk cop", "try phone"]),
               "Your phone is on the kitchen counter, by the sink.",
               pre='!has("phone") && ')
    # ---- batteries into the radio
    r += said_if(star(["put batteries*", "use batteries*", "put mouse radio", "fix radio",
                       "open radio", "use mouse radio"]),
                 '    drop("mouse batteries");\n    set(batt_in);\n    ' + P("batt_in", 2) + "\n"
                 + pr("You thumb the mouse's two batteries into the radio and snap the lid "
                      "shut. A small red light comes on. It is the best thing you've seen "
                      "all day."),
                 pre='has("radio") && has("mouse batteries") && ')
    r += reply(star(["put batteries*", "use batteries*"]),
               "Into what? The batteries would fit that old radio on the bedroom shelf.",
               pre='has("mouse batteries") && ')
    r += reply(star(["put batteries*", "use batteries*", "put mouse radio", "fix radio",
                     "open radio"]),
               "The batteries are in. The red light says so.", pre="batt_in && ")
    r += reply(star(["put batteries*", "use batteries*", "fix radio", "open radio"]),
               "You haven't got any batteries. The radio takes two AAs, and your wireless "
               "mouse has two.", pre='!batt_in && !has("mouse batteries") && ')
    r += reply(star(["use radio*", "listen radio", "switch radio", "tune radio", "try radio",
                     "play radio", "listen news", "hear radio", "hear news"]),
               "You haven't got a radio on you. Your dad's old one is on the shelf over "
               "your bed.", pre='!has("radio") && ')
    # ---- the radio
    radio = """    if (!batt_in) {
""" + pr("You turn the knob. Nothing. The battery lid at the back is open and the space "
         "behind it is empty: two AAs' worth of nothing.", "      ") + """    }
    else {
      if (day_time == 0) {
        set(music_heard);
""" + pr("Static, more static, and one station playing soft rock as if nothing has "
         "happened. So nothing has happened. Probably.", "        ") + """      }
      else {
        if (!heard_news) {
          set(heard_news);
          """ + P("news", 5) + """
          sound(24, sound_done);
""" + pr("Three tones. Then a tired voice, reading slowly: \"...this is not a local "
         "failure. The grid is down across the whole continent. Several other countries "
         "report the same...\"", "          ") \
        + pr("\"...the cause is not known. We do not know when power will return. Stay "
             "indoors. Save your water...\" The voice starts again from the top. Then "
             "only static.", "          ") + """          stop.sound();
          day_time = 2;
""" + evening.replace("        ", "          ") \
        + pr("You sit with the radio in your lap. When you look up, the light is going. "
             "It gets dark in here fast, without lamps.", "          ") + """        }
        else {
""" + pr("Static. Once, very faint, the same voice reading the same words.",
         "          ") + "        }\n      }\n    }\n"
    r += said_if(star(["use radio", "listen radio", "switch radio", "tune radio", "listen",
                       "try radio", "play radio", "listen news", "hear radio",
                       "hear news", "use radio rol"]),
                 radio, pre='has("radio") && ')
    # ---- waiting
    r += said_if(star(["wait", "wait rol", "sit", "sit couch", "sit chair", "use couch",
                       "play game", "use computer", "play computer", "play",
                       "read books", "sit rol"]),
                 """    if (day_time == 0) {
      if (!power_checked) {
        set(power_checked);
        """ + P("power", 1) + """
""" + pr("You sit down at the PC to wait it out with a game. The power button does "
         "nothing, three times. Right. No power. It'll be back soon.", "        ") + """      }
      else {
        if (!phone_tried) {
""" + pr("Before you settle in for a long wait: somebody must know what's going on. "
         "Your PHONE is on the kitchen counter.", "          ") + """        }
        else {
          wait_n++;
          if (wait_n == 1) {
""" + pr("You sit on the couch and wait. An hour goes by. Then the morning does. "
         "Nothing hums. Nothing blinks.", "            ") + """          }
          else {
            day_time = 1;
            set(worried);
""" + pr("A morning becomes an afternoon. Outside: horns, a lot of horns. The "
         "fridge is quietly warming up. So are you.", "            ") \
    + pr("This is taking too long. Maybe you should get a few things together. Just "
         "in case.", "            ") + """          }
        }
      }
    }
    else {
      if (day_time == 1) {
""" + pr("You wait. The afternoon gets older. Waiting has stopped working: better "
         "find out what is going on, and pack a few things.", "        ") + """      }
      else {
""" + pr("It's nearly dark, and darker in here than outside. Waiting isn't a plan "
         "any more.", "        ") + "      }\n    }\n")
    # ---- small things he carries
    r += said_if(star(["eat crackers", "eat"]),
                 pr("You eat two crackers, standing up. Dinner."),
                 pre='has("crackers") && ')
    r += said_if(star(["drink water", "drink", "drink bottle", "use bottle"]),
                 pr("One mouthful. Better keep the rest."),
                 pre='has("water bottle") && bottle_full && ')
    r += reply(star(["use mouse", "look batteries"]),
               "Two AA batteries. The same size the old radio takes, if memory serves.",
               pre='has("mouse batteries") && ')
    r += reply(star(["look time", "look hours"]), "", pre="0 == 1 && ") if False else ""
    r += reply(star(["look pajamas", "look jeans", "look clothes"]),
               "Purple T-shirt, checked pajama pants, yellow slippers. The uniform of a "
               "man with no plans.", pre="pajamas_on && ")
    r += reply(star(["remove pajamas", "remove clothes", "undress", "remove jeans"]),
               "The neighbours across the street have had a hard enough day.")
    r += reply(star(["shout", "shout rol", "talk neighbor", "knock wall", "look neighbor"]),
               "Eli lives next door in 3B, with a small terrier called Murphy. You nod on "
               "the gallery. You've never had to ask each other for anything.")
    r += reply(star(["look power", "fix power", "use power", "fix fuse", "look fuse",
                     "use fuse", "fix light", "fix breaker", "look breaker"]),
               "The fuse box is in the hall and every switch in it is where it should "
               "be. Whatever this is, it isn't your fuses.")
    return r


HINT3 = [
    ("!power_checked", "First things first: is it just the bulb? TRY the LIGHT switch, "
                       "or the coffee machine."),
    ('!has("phone")', "Somebody must know what's going on. My PHONE is on the kitchen "
                      "counter."),
    ("!phone_tried", "I could USE the PHONE. Call somebody."),
    ("day_time == 0", "It'll be back soon. All I have to do is WAIT."),
    ('!has("backpack")', "This is taking too long. My old BACKPACK is in the closet in "
                         "the bedroom. Just in case."),
    ("pajamas_on", "I can't face whatever this is in pajamas. The CLOSET in the bedroom: "
                   "GET DRESSED."),
    ('!has("water bottle")', "Water. There's an empty BOTTLE on my desk."),
    ("!bottle_full && day_time < 2", "The tap is running thinner. FILL the BOTTLE while "
                                     "it still runs."),
    ("!bottle_full", "The tap is dry. But the KETTLE on the stove is still half full: "
                     "FILL the BOTTLE from it."),
    ('!has("crackers")', "Food. There are CRACKERS in the cupboard over the counter."),
    ('!has("flashlight")', "It will be dark tonight, really dark. The FLASHLIGHT is in "
                           "the kitchen DRAWER."),
    ('!has("first aid kit")', "There's a FIRST AID KIT in the bathroom cabinet. You "
                              "never know."),
    ('!has("radio")', "Somebody must be broadcasting. Dad's old RADIO is on the shelf "
                      "over my bed."),
    ('!batt_in && !has("mouse batteries")',
     "The radio needs two AA batteries. My wireless MOUSE has two."),
    ("!batt_in", "PUT the BATTERIES in the RADIO."),
    ("!heard_news", "Now TURN ON the RADIO."),
    ("!saw_fire", "Sirens. Shouting. I should LOOK out of the WINDOW."),
]
HINT3_LAST = ("Everything is packed. I could try the front DOOR... or just go to BED and "
              "hope.")

READY = ('has("backpack") && has("water bottle") && bottle_full && has("crackers") && '
         'has("flashlight") && has("phone") && has("first aid kit") && has("radio") && '
         'heard_news && saw_fire && !pajamas_on')


def night(ind="    "):
    """The front door or the bed, in the evening: the night begins when
    everything is done; else Mitchell says what is missing."""
    missing = [
        ("pajamas_on", "Not in pajamas. If you have to run, you want shoes. The closet "
                       "is in the bedroom."),
        ('!has("backpack")', "If you had to leave in a hurry you'd want a bag. Your old "
                             "backpack is in the bedroom closet."),
        ('!has("water bottle")', "Water first. There's an empty bottle on your desk."),
        ("!bottle_full", "Your bottle is empty. The tap is dry, but the kettle on the "
                         "stove isn't."),
        ('!has("crackers")', "You have no food on you at all. There are crackers in the "
                             "kitchen cupboard."),
        ('!has("flashlight")', "It is getting too dark to do anything without the "
                               "flashlight from the kitchen drawer."),
        ('!has("phone")', "Your phone is still on the counter. Dead weight, maybe. You "
                          "want it anyway."),
        ('!has("first aid kit")', "The first aid kit in the bathroom cabinet. Tonight "
                                  "of all nights."),
        ("!saw_fire", "Sirens outside, and shouting. Before anything else you want to "
                      "LOOK out of the WINDOW."),
    ]
    return cascade(missing, "", ind).replace(pr("", ind + "  " * len(missing)),
                                              f"{ind}{'  ' * len(missing)}{P('night', 4)}\n"
                                              f"{ind}{'  ' * len(missing)}new.room(6);\n")


def logic3():
    import ch0
    L = Later()
    A = ch0.T3_AT
    d = "#define fr o1\n#define cb o2\n#define dr o3\n#define wat o4\n#define ph o5\n#define bo o6\n"
    init = """  temp = 3;
  if (day_time == 2) {
    temp = 203;
  }
  load.pic(temp);
  draw.pic(temp);
  discard.pic(temp);
""" + loads((13,), (5, 24)) \
        + obj("fr", 13, ch0.T3_FRIDGE, *A[ch0.T3_FRIDGE], pri=8, draw=False) \
        + obj("cb", 13, ch0.T3_CUPB, *A[ch0.T3_CUPB], pri=8, draw=False) \
        + obj("dr", 13, ch0.T3_DRAWER, *A[ch0.T3_DRAWER], pri=8, draw=False) \
        + obj("wat", 13, ch0.T3_WATER, *A[ch0.T3_WATER], pri=8, draw=False) \
        + obj("ph", 13, ch0.T3_PHONE, *A[ch0.T3_PHONE], pri=8, draw=False) \
        + obj("bo", 13, ch0.T3_BOTTLE, *A[ch0.T3_BOTTLE], pri=8, draw=False) + """  if (!has("phone")) {
    draw(ph);
""" + eve_cel("ph", (0, 1), "    ") + """  }
  if (!has("water bottle")) {
    draw(bo);
""" + eve_cel("bo", (0, 1), "    ") + "  }\n  ov_t = 0;\n  ov_n = 0;\n  zone_in = 0;\n" \
        + ego_in({4: ch0.FROM4, 5: ch0.FROM5, 2: ch0.START3}, ch0.START3) + """  if (!day1_seen) {
    set(day1_seen);
""" + pr("The light over the counter is dead. So is the coffee machine. The fridge has "
         "stopped humming. You stand in your kitchen with a half-fried egg, annoyed.",
         "    ") + pr("A power cut. It'll be back soon. It always is.", "    ") + "  }\n"

    CLOSE = ("      if (ov_n == 1) {\n        erase(fr);\n      }\n"
             "      if (ov_n == 2) {\n        erase(cb);\n      }\n"
             "      if (ov_n == 3) {\n        erase(dr);\n      }\n"
             "      if (ov_n == 4) {\n        erase(wat);\n      }\n")

    def open_(name, n, cel_code, later, t=40):
        return (CLOSE + f"      draw({name});\n" + cel_code
                + f"      ov_n = {n};\n      ov_t = {t};\n      " + later)

    # the left wall's door (bedroom) and the right wall's (the front door)
    cyc = f"""if (ty > {ch0.BED_DOOR[0] - 3} && ty < {ch0.BED_DOOR[1] + 2} && cut_step == 0) {{
  temp = ty;
  temp -= {ch0.FL};
  temp /= 2;
  temp2 = 18;
  temp2 -= temp;
  if (tx < temp2) {{
    new.room(4);
  }}
}}
temp = 0;
if (ty > {ch0.FRONT_DOOR[0] - 4} && ty < {ch0.FRONT_DOOR[1] + 2}) {{
  temp = ty;
  temp -= {ch0.FL};
  temp /= 2;
  temp += 126;
  if (tx > temp) {{
    temp = 1;
  }}
  else {{
    temp = 0;
  }}
}}
if (temp == 1 && zone_in == 0 && cut_step == 0) {{
  zone_in = 1;
  ego_dir = stopped;
  if (day_time < 2) {{
""" + pr("Your front door, the chain on. Beyond it: a gallery, a dead lift, a dark "
         "stairwell. In here: a couch. You stay in. It'll be back soon.", "    ") + """  }
  else {
""" + night("    ") + """  }
}
if (temp == 0) {
  zone_in = 0;
}
if (ov_t > 0) {
  ov_t--;
  if (ov_t == 0) {
""" + CLOSE.replace("      ", "    ") + """    ov_n = 0;
  }
}
"""
    r = ""
    # ---------------- looking round
    r += said_if([["look"], ["look", "room"], ["look", "kitchen"], ["look", "building"]],
                 """    if (day_time == 2) {
""" + pr("Apartment 3A, going dark. The kitchen on the left, the couch and your desk on "
         "the right; the bedroom through the door on the left, the front door on the "
         "right. Nothing in it glows.", "      ") + """    }
    else {
""" + pr("Apartment 3A: yours, and it shows. Kitchen on the left (fridge, sink, toaster, "
         "coffee machine, stove), a window over the sink. On the right the couch under "
         "the big window, and your desk.", "      ")
                 + pr("The bedroom is through the door on the left. The front door, chain "
                      "on, is on the right.", "      ") + "    }\n")
    power_try = lambda text: (  # noqa: E731
        "    if (!power_checked) {\n      set(power_checked);\n      " + P("power", 1) + "\n"
        + pr(text + " It'll be back soon.", "      ") + "    }\n    else {\n"
        + pr(text, "      ") + "    }\n")
    r += said_if(star(["use light", "switch light", "try light", "push light", "use switch",
                       "push switch", "try switch", "look switch", "flip switch",
                       "flip light", "switch", "look light", "try light switch",
                       "use light switch", "flip light switch", "switch light switch",
                       "push light switch", "look light switch"]),
                 power_try("You flip the switch by the wall clock. Up, down, up. The "
                           "strip over the counter stays dead, and so does the lamp in "
                           "the living room."))
    r += said_if(star(["use coffee*", "make coffee", "use machine", "switch machine",
                       "switch coffee*", "try coffee*", "look coffee*", "look machine",
                       "get coffee", "drink coffee", "try machine"]),
                 power_try("The coffee machine got as far as one splash before it died. "
                           "You press its button anyway. You drink the splash. It is "
                           "lukewarm and it is all there is."))
    r += said_if(star(["use toaster", "look toaster", "push toaster", "get toaster",
                       "try toaster", "eat toaster", "switch toaster"]),
                 power_try("The toaster is dead, with the bread stuck halfway down: warm "
                           "on one side, bread on the other. You pry at it and get a "
                           "burnt fingertip and no breakfast."))
    r += said_if(star(["use stove", "look stove", "switch stove", "try stove", "look pan",
                       "look egg", "eat egg", "get egg", "get pan", "use pan", "cook egg",
                       "look hood", "look fire", "try egg", "switch egg"]),
                 power_try("An electric stove, going cold. The egg in the pan is white "
                           "round the edge and see-through in the middle: half fried, "
                           "and it will stay half fried. You are not that hungry."))
    r += said_if(star(["use computer", "look computer", "switch computer", "look screen",
                       "look keyboard", "use keyboard", "look desk", "try computer",
                       "search desk"]),
                 power_try("Your desk: the game PC, dark; a monitor showing you your own "
                           "face; keyboard, a wireless mouse, an empty water bottle. You "
                           "were on the last level, too."))
    r += reply(star(["look clock", "look time", "read clock"]),
               ["The wall clock runs on a battery and doesn't know anything is wrong. "
                "The clock on the stove is blank."])
    # ---------------- the fridge
    fr_text = L.add("""  if (day_time == 0) {
""" + pr("No light, no hum. Still cold in there, for now: a yoghurt, one beer, mustard, "
         "half a lemon, last night's takeaway in its box, and something that was "
         "lettuce.", "    ") + """  }
  if (day_time == 1) {
""" + pr("The fridge isn't a fridge any more, it's a cupboard. Everything in it is "
         "the temperature of the room: one beer, mustard, the takeaway.", "    ") + """  }
  if (day_time == 2) {
""" + pr("Warm, and it smells of last night's takeaway turning the corner. You shut "
         "it quickly, out of respect.", "    ") + "  }\n")
    r += act(["open fridge", "look fridge", "use fridge", "search fridge", "try fridge",
              "look food", "get food"], "tx < 40 && ty < 132",
             "      if (!power_checked) {\n        set(power_checked);\n        "
             + P("power", 1) + "\n      }\n"
             + open_("fr", 1, "      temp = 0;\n      if (yoghurt_eaten) {\n        temp = 1;\n"
                              "      }\n      if (day_time == 2) {\n        temp += 2;\n      }\n"
                              "      set.cel.v(fr, temp);\n", fr_text),
             far="The fridge is in the kitchen, far left.")
    r += said_if(star(["eat yoghurt", "get yoghurt"]),
                 """    if (yoghurt_eaten) {
""" + pr("You ate it. It was the high point of the day.", "      ") + """    }
    else {
      if (day_time == 2) {
""" + pr("You sniff the yoghurt. The yoghurt sniffs back. No.", "        ") + """      }
      else {
        set(yoghurt_eaten);
""" + pr("You eat the yoghurt standing at the open fridge, the way nature intended. "
         "Still cool. Breakfast, sorted.", "        ") + "      }\n    }\n")
    r += said_if(star(["eat takeaway", "get takeaway", "look takeaway", "smell takeaway",
                       "eat food", "eat pizza", "eat lemon"]),
                 """    if (day_time < 2) {
""" + pr("Cold noodles from last night. You're saving those for when the microwave "
         "works again. So: soon.", "      ") + """    }
    else {
""" + pr("You open the box and take one sniff. A whole day warm. Even you have "
         "standards, and you've just found out where they are.", "      ") + "    }\n")
    r += reply(star(["drink beer", "get beer", "look beer"]),
               "One beer left. You look at it for a while. You have a feeling you'll want "
               "a clear head, and that is not a feeling you get often.")
    # ---------------- sink, tap, water
    wat_text = L.add("""  if (day_time == 0) {
""" + pr("Water, cold and plenty of it. At least the plumbing doesn't need a plug.",
         "    ") + """  }
  if (day_time == 1) {
""" + pr("The tap coughs, then runs: a thinner stream than this morning. Water needs "
         "pumps, you suppose. Pumps need power.", "    ") + """  }
  if (day_time == 2) {
""" + pr("The tap gasps, gives up three drops and is done. That's the water, then.",
         "    ") + "  }\n")
    fill_text = L.add("""  if (day_time == 0) {
""" + pr("You fill the bottle to the top. No idea why. It feels like something a "
         "grown-up would do.", "    ") + """  }
  else {
""" + pr("The tap coughs and runs thin. You hold the bottle under it until it is full, "
         "and then you stand there a moment longer than you need to.", "    ") + "  }\n")
    WATER = ("      temp = %d;\n      set.loop.v(wat, temp);\n      anim_speed = 2;\n"
             "      cycle.time(wat, anim_speed);\n      start.cycling(wat);\n")
    kettle = ("      set(bottle_full);\n      " + P("fill", 2) + "\n"
              + pr("The kettle is still half full from yesterday's tea. You pour every "
                   "drop of it into the bottle. Tea-flavoured water, faintly. You "
                   "aren't proud."))
    r += said_if(star(["fill bottle*", "put water*", "use bottle tap", "use bottle sink",
                       "use bottle kettle", "use kettle*", "empty kettle*", "get water*",
                       "fill water bottle*",
                       "put kettle*", "fill"]),
                 """    if (!has("water bottle")) {
""" + pr("Fill what? There's an empty bottle on your desk.", "      ") + """    }
    else {
      if (bottle_full) {
""" + pr("The bottle is full. You check the cap. Twice.", "        ") + """      }
      else {
        if (tx < 92 && ty < 134) {
          if (day_time == 2) {
""" + kettle.replace("      ", "            ") + """          }
          else {
            if (tx < 70) {
              set(bottle_full);
              """ + P("fill", 2) + """
""" + open_("wat", 4, WATER % (ch0.T3_WATER if True else 0), fill_text, 25).replace(
                     "      ", "              ").replace(
                     f"temp = {ch0.T3_WATER};",
                     f"temp = {ch0.T3_WATER};\n              if (day_time == 1) {{\n"
                     f"                temp = {ch0.T3_DRIP};\n              }}") + """            }
            else {
""" + pr("The kettle? The tap still runs. Use the sink.", "              ") + """            }
          }
        }
        else {
""" + pr("The sink is in the kitchen, under the window.", "          ") + """        }
      }
    }
""")
    r += act(["use tap", "switch tap", "open tap", "try tap", "look tap", "use sink",
              "look sink", "look water", "drink water", "drink", "wash", "wash dishes",
              "wash rol", "try water", "drink tap"], "tx < 70 && ty < 134",
             "      if (day_time == 2) {\n" + pr("The tap gasps, gives up three drops and "
                                                 "is done. That's the water, then.",
                                                 "        ")
             + "      }\n      else {\n"
             + open_("wat", 4, WATER % ch0.T3_WATER, wat_text, 25).replace(
                 "      ", "        ").replace(
                 f"temp = {ch0.T3_WATER};",
                 f"temp = {ch0.T3_WATER};\n        if (day_time == 1) {{\n"
                 f"          temp = {ch0.T3_DRIP};\n        }}") + "      }\n",
             far="The sink is in the kitchen, under the window.")
    r += reply(star(["look kettle", "get kettle"]),
               "A kettle on the stove's cold plate, half full of yesterday's water.")
    r += reply(star(["look dishes", "look mug", "get mug", "get dishes"]),
               "A mug and yesterday's plate, waiting for a dishwasher that isn't coming.")
    # ---------------- the phone, the cupboard, the drawer
    r += act(["get phone", "look counter", "search counter"], "tx < 78 && ty < 134",
             take("phone", "phone", 1,
                  "You unplug your phone from its dead charger. Sixty-one per cent, as "
                  "the phone itself would put it. Two bars.".replace(" per cent", " percent"),
                  extra="        erase(ph);\n"),
             far="Your phone is on the kitchen counter, by the sink.")
    cb_text = L.add('  if (has("crackers")) {\n'
                    + pr("Two mugs, a jar of instant coffee you can't make, one can of "
                         "something without a label. That's the larder.", "    ")
                    + "  }\n  else {\n"
                    + pr("Two mugs, a jar of instant coffee, a can without a label, and a "
                         "sleeve of CRACKERS. You'd call it a larder if you were being "
                         "kind.", "    ") + "  }\n")
    r += act(["open cupboard", "look cupboard", "search cupboard", "use cupboard",
              "open cupboard rol"], "tx < 80 && ty < 134",
             open_("cb", 2, "      temp = 0;\n      if (has(\"crackers\")) {\n        temp = 1;\n"
                            "      }\n      if (day_time == 2) {\n        temp += 2;\n      }\n"
                            "      set.cel.v(cb, temp);\n", cb_text),
             far="The cupboards are over the kitchen counter.")
    cr_text = L.add(pr("You take the sleeve of crackers out of the wall cupboard. Lunch, "
                       "dinner and, the way things are going, breakfast.", "  "))
    r += act(["get crackers", "get food", "get can"], "tx < 80 && ty < 134",
             '      if (has("crackers")) {\n' + pr("You have the crackers. The can without "
                                                    "a label stays: you're not that "
                                                    "desperate yet.", "        ")
             + '      }\n      else {\n        get("crackers");\n        ' + P("crackers", 1) + "\n"
             + open_("cb", 2, "      temp = 1;\n      if (day_time == 2) {\n        temp += 2;\n"
                              "      }\n      set.cel.v(cb, temp);\n", cr_text).replace(
                 "      ", "        ") + "      }\n",
             far="The crackers are in the cupboard over the kitchen counter.")
    dr_text = L.add('  if (has("flashlight")) {\n'
                    + pr("Takeaway menus, rubber bands, a corkscrew, eleven keys to "
                         "nothing.", "    ") + "  }\n  else {\n"
                    + pr("The drawer every kitchen has: takeaway menus, rubber bands, a "
                         "corkscrew, eleven keys to nothing, and a yellow FLASHLIGHT.",
                         "    ") + "  }\n")
    r += act(["open drawer", "look drawer", "search drawer", "use drawer",
              "search kitchen", "search counter"], "tx < 80 && ty < 134",
             open_("dr", 3, "      temp = 0;\n      if (has(\"flashlight\")) {\n        temp = 1;\n"
                            "      }\n      if (day_time == 2) {\n        temp += 2;\n      }\n"
                            "      set.cel.v(dr, temp);\n", dr_text),
             far="The drawers are under the kitchen counter.")
    fl_text = L.add(pr("You dig the yellow flashlight out of the kitchen drawer and click "
                       "it. A weak, honest beam. It works!", "  "))
    r += act(["get flashlight"], "tx < 80 && ty < 134",
             '      if (has("flashlight")) {\n' + pr("You have it already.", "        ")
             + '      }\n      else {\n        get("flashlight");\n        '
             + P("flashlight", 1) + "\n"
             + open_("dr", 3, "      temp = 1;\n      if (day_time == 2) {\n        temp += 2;\n"
                              "      }\n      set.cel.v(dr, temp);\n", fl_text).replace(
                 "      ", "        ") + "      }\n",
             far="There's a flashlight somewhere in the kitchen drawers.")
    # ---------------- the desk: bottle and mouse
    r += act(["get bottle"], "tx > 96 && ty < 134",
             take("water bottle", "bottle", 1,
                  "An empty sports bottle from your desk. Empty is a start.",
                  extra="        erase(bo);\n"),
             far="The bottle is on your desk, on the right.")
    r += reply(star(["look bottle"]), "An empty sports bottle on the desk, next to the "
               "keyboard.", pre='!has("water bottle") && ')
    r += act(["get batteries*", "open mouse", "get mouse", "use mouse", "search mouse",
              "empty mouse", "remove batteries*", "look mouse"], "tx > 96 && ty < 134",
             """      if (batt_in) {
""" + pr("The mouse is empty. It gave everything it had.", "        ") + """      }
      else {
""" + take("mouse batteries", "batteries", 2,
           "You turn the wireless mouse over and thumb out its two AA batteries. A "
           "mouse you can't use, on a computer you can't use. No loss.", "        ")
             + "      }\n", far="Your mouse is on the desk, on the right.")
    r += reply(star(["look chair", "sit chair"]), "A gaming chair with red stripes. It "
               "has seen things. Mostly you, losing.")
    # ---------------- the windows
    r += said_if(star(["look window", "look street", "open window", "use window",
                       "look building", "look sky", "look cars", "look traffic",
                       "look fire", "look smoke", "look siren", "listen", "look city",
                       "look people", "go window"]),
                 "    new.room(5);\n")
    # ---------------- the doors
    r += said_if(star(["open door", "use door", "leave", "go", "go door", "unlock door",
                       "remove chain", "open chain", "use chain", "leave apartment",
                       "go hall", "enter hall", "exit", "leave room", "go gallery"]),
                 """    if (day_time < 2) {
""" + pr("Out there: a dead lift and a dark stairwell. In here: a couch, and your "
         "things. The chain stays on. It'll be back soon.", "      ") + """    }
    else {
""" + night("      ") + "    }\n")
    r += said_if(star(["sleep", "sleep rol", "go bed", "use bed"]),
                 """    if (day_time < 2) {
""" + pr("You're wide awake. The bed is in the other room anyway.", "      ") + """    }
    else {
""" + night("      ") + "    }\n")
    r += reply(star(["look door", "look chain", "look hall"]),
               "Your front door, on the right: a lock, a spyhole, the chain on. The "
               "bedroom is through the open door on the left.")
    r += reply(star(["go bedroom", "enter bedroom", "go bathroom", "enter bathroom"]),
               "Through the open door in the left wall. Walk there.")
    r += reply(star(["get backpack", "wear backpack", "look backpack", "look closet",
                     "open closet"]),
               "Your backpack is in the closet, in the bedroom: through the door on the left.",
               pre='!has("backpack") && ')
    r += reply(star(["wear clothes", "get clothes", "wear", "get dressed", "dress", "change",
                     "wear jeans", "get jeans", "put clothes*", "put jeans", "change clothes"]),
               "Your clothes are in the closet, in the bedroom: through the door on the left.",
               pre="pajamas_on && ")
    r += reply(star(["get radio", "look radio", "get kit", "look kit", "open cabinet bathroom"]),
               "Not in here. Try the bedroom and the bathroom, through the door on the left.",
               pre='!has("radio") && !has("first aid kit") && ')
    r += reply(star(["close fridge", "close cupboard", "close drawer", "close door",
                     "close tap", "switch tap", "close"]),
               "It's shut. You're a tidy man when it costs nothing.")
    r += common(3)
    r += looks({
        "living room|tv": "The living room end: the couch, the window, your desk, and a "
                          "coffee table that has given up.",
        "yoghurt|mustard|lemon|lettuce": "Things that live in your fridge. Open it if you "
                                         "want to meet them.",
        "couch": "A red couch that fits you exactly, by now. A cushion, and the game "
                 "controller where you dropped it last night.",
        "cushion|controller": "A game controller. Its little light is off, like "
                              "everything else's.",
        "table|bottle|bottles|mail|dishes": "The coffee table: two empty bottles, a bowl, "
                                            "a pile of mail you were going to open.",
        "pizza|floor|rug|sock|can": "A pizza box, a sock, a can. The floor plan of a man "
                                    "who lives alone.",
        "poster|shelf|books": "A rocket leaving a ringed planet, and a shelf of games "
                              "under it. In the games, the end of the world has a "
                              "soundtrack.",
        "wall|ceiling": "A smoke detector, a lamp that doesn't. Teal walls: they came "
                        "with the place.",
        "counter": "The counter: the sink, the toaster with the bread stuck in it, the "
                   "coffee machine. Drawers and doors underneath.",
        "plant": "You don't have a plant. You have a cactus on the window sill. It is "
                 "doing fine.",
        "cactus|sill": "A cactus. It needs nothing from anybody. You're starting to see "
                       "the point of it.",
    })
    return room(CH, 3, "Logic 3: apartment 3A, kitchen and living room (pic 3; 203 "
                       "towards evening). The left wall's door -> 4, the window -> 5; "
                       "the front door or SLEEP in the evening with everything packed "
                       "-> 6. Things that open (o1-o4) close again after ov_t cycles.",
                d, init, cyc + L.code, r, follow=False,
                hint=(HINT3, HINT3_LAST))


def logic4():
    import ch0
    L = Later()
    A = ch0.T4_AT
    d = "#define clo o1\n#define cab o2\n#define rad o3\n"
    init = """  temp = 4;
  if (day_time == 2) {
    temp = 204;
  }
  load.pic(temp);
  draw.pic(temp);
  discard.pic(temp);
""" + loads((14,), (5, 24)) \
        + obj("clo", 14, ch0.T4_CLOSET, *A[ch0.T4_CLOSET], pri=8, draw=False) \
        + obj("cab", 14, ch0.T4_CABINET, *A[ch0.T4_CABINET], pri=8, draw=False) \
        + obj("rad", 14, ch0.T4_RADIO, *A[ch0.T4_RADIO], pri=8, draw=False) + """  if (!has("radio")) {
    draw(rad);
""" + eve_cel("rad", (0, 1), "    ") + "  }\n  ov_t = 0;\n  ov_n = 0;\n" \
        + ego_in({}, ch0.START4) + """  if (!bed_seen) {
    set(bed_seen);
""" + pr("Your bedroom, and the bathroom past the end of the wall. The bed is as you "
         "left it, which is to say: left.", "    ") + "  }\n"
    CLOSE = ("      if (ov_n == 1) {\n        erase(clo);\n      }\n"
             "      if (ov_n == 2) {\n        erase(cab);\n      }\n")
    CLO_CEL = ("      temp = 0;\n      if (has(\"backpack\")) {\n        temp = 1;\n      }\n"
               "      if (!pajamas_on) {\n        temp += 2;\n      }\n"
               "      if (day_time == 2) {\n        temp += 4;\n      }\n"
               "      set.cel.v(clo, temp);\n")
    CAB_CEL = ("      temp = 0;\n      if (has(\"first aid kit\")) {\n        temp = 1;\n      }\n"
               "      if (day_time == 2) {\n        temp += 2;\n      }\n"
               "      set.cel.v(cab, temp);\n")

    def open_(name, n, cel_code, later, t=45):
        return (CLOSE + f"      draw({name});\n" + cel_code
                + f"      ov_n = {n};\n      ov_t = {t};\n      " + later)
    cyc = """if (ty > 162 && cut_step == 0) {
  new.room(3);
}
if (ov_t > 0) {
  ov_t--;
  if (ov_t == 0) {
""" + CLOSE.replace("      ", "    ") + "    ov_n = 0;\n  }\n}\n"
    NC = "tx > 40 && tx < 92 && ty < 134"
    r = ""
    r += reply([["look"], ["look", "room"], ["look", "kitchen"]],
               "The bedroom: your bed, a shelf over it, the closet. Past the end of the "
               "wall, the bathroom: basin, mirror cabinet, toilet. The living room is "
               "back the way you came, at the bottom.")
    clo_text = L.add('  if (has("backpack")) {\n'
                     + pr("Shirts on hangers, jeans, a shoe box of cables that fit "
                          "nothing you still own.", "    ") + "  }\n  else {\n"
                     + pr("Shirts on hangers, jeans, a shoe box of cables, and at the "
                          "bottom your old BACKPACK, green, flat, patient.", "    ")
                     + "  }\n")
    r += act(["open closet", "look closet", "search closet", "use closet", "look clothes",
              "look backpack", "look jeans"], NC,
             open_("clo", 1, CLO_CEL, clo_text), far="The closet is against the back wall.")
    pk_text = L.add(pr("You pull the old backpack out from under the shirts and shake "
                       "the dust off. Just a few things. Just in case.", "  "))
    r += act(["get backpack", "use backpack", "wear backpack", "search backpack"], NC,
             """      if (has("backpack")) {
""" + pr("It's on your back.", "        ") + """      }
      else {
        if (day_time == 0) {
""" + pr("A backpack? For a power cut? You're not going anywhere. It'll be back soon.",
         "          ") + """        }
        else {
          get("backpack");
          """ + P("backpack", 2) + """
""" + open_("clo", 1, CLO_CEL, pk_text).replace("      ", "          ") + """        }
      }
""", far="Your backpack is in the closet, against the back wall.")
    dr_text = L.add(pr("Jeans, the grey-green jacket, sneakers. You look like a man who "
                       "has somewhere to be. You don't, yet. But you have the shoes for "
                       "it.", "  "))
    r += act(["wear clothes", "get clothes", "wear", "wear rol", "get dressed", "dress",
              "change", "change clothes", "use clothes", "wear jeans", "get jeans",
              "wear jacket", "get jacket", "remove pajamas", "change rol",
              "get shirt", "wear shirt", "put clothes", "put jeans", "put jacket",
              "put shirt", "put clothes rol", "put sneakers"], NC,
             """      if (!pajamas_on) {
""" + pr("You are dressed. It's the most organised you've been in months.", "        ") + """      }
      else {
        if (day_time == 0) {
""" + pr("You're at home in pajamas during a power cut. This is exactly what pajamas "
         "are FOR.", "          ") + """        }
        else {
          reset(pajamas_on);
          """ + P("dressed", 2) + """
          ego_view_no = 1;
          load.view.v(ego_view_no);
          set.view.v(ego, ego_view_no);
""" + open_("clo", 1, CLO_CEL, dr_text).replace("      ", "          ") + """        }
      }
""", far="Your clothes are in the closet, against the back wall.")
    cab_text = L.add('  if (has("first aid kit")) {\n'
                     + pr("Aftershave, painkillers, a toothbrush for guests you never "
                          "have.", "    ") + "  }\n  else {\n"
                     + pr("Behind the mirror: aftershave, painkillers, and a red FIRST "
                          "AID KIT, still in its plastic.", "    ") + "  }\n")
    NB = "tx > 92 && tx < 128 && ty < 136"
    r += act(["open cabinet", "look cabinet", "search cabinet", "use cabinet",
              "open mirror", "look mirror", "search bathroom", "use mirror"], NB,
             open_("cab", 2, CAB_CEL, cab_text),
             far="The mirror cabinet is over the basin, in the bathroom.")
    kit_text = L.add(pr("You take the first aid kit out of the bathroom cabinet. Never "
                        "opened. You'd like to keep it that way.", "  "))
    r += act(["get kit", "get aid kit", "get bandages", "get aid"], NB,
             '      if (has("first aid kit")) {\n' + pr("You have it already.", "        ")
             + '      }\n      else {\n        get("first aid kit");\n        '
             + P("kit", 1) + "\n"
             + open_("cab", 2, "      temp = 1;\n      if (day_time == 2) {\n        temp += 2;\n"
                               "      }\n      set.cel.v(cab, temp);\n", kit_text).replace(
                 "      ", "        ") + "      }\n",
             far="The first aid kit is in the mirror cabinet, in the bathroom.")
    r += act(["get radio", "look radio", "look shelf", "search shelf"], "tx < 62 && ty < 136",
             take("radio", "radio", 1,
                  "Dad's old portable radio, off the shelf. It takes two AA batteries. "
                  "It hasn't got any.", extra="        erase(rad);\n"),
             far="The radio is on the shelf over the bed.", pre='!has("radio") && ')
    r += said_if(star(["sleep", "sleep rol", "go bed", "use bed", "enter bed", "sit bed",
                       "sleep bed"]),
                 """    if (day_time < 2) {
""" + pr("You lie down for a minute. The ceiling has nothing new to say. You get up "
         "again: you can't sleep through this, you've tried.", "      ") + """    }
    else {
""" + night("      ") + "    }\n")
    r += said_if(star(["open door", "use door", "leave", "go", "go door", "exit",
                       "leave room", "go kitchen", "enter kitchen", "back", "go back"]),
                 "    new.room(3);\n")
    r += act(["use toilet", "sit toilet", "flush toilet", "look toilet"], "tx > 100",
             """      if (day_time == 2) {
""" + pr("It flushes once more, with a sigh, and doesn't refill. You stand and listen "
         "to it not refilling.", "        ") + """      }
      else {
""" + pr("It flushes. For now. You catch yourself being grateful to a toilet.",
         "        ") + "      }\n", far="The toilet is in the bathroom, on the right.")
    r += act(["use basin", "look basin", "use tap", "switch tap", "open tap", "wash",
              "wash rol", "drink", "drink water", "look tap", "use sink", "look sink",
              "fill bottle*"], NB,
             """      if (day_time == 2) {
""" + pr("The bathroom tap doesn't even gasp. Dry.", "        ") + """      }
      else {
""" + pr("A trickle. You wash your face in it. For filling a bottle the kitchen tap is "
         "better.", "        ") + "      }\n",
             far="The basin is in the bathroom, on the right.")
    r += reply(star(["get radio*"]), "You have it already.", pre='has("radio") && ')
    r += reply(star(["get flashlight", "get crackers", "get bottle", "get phone",
                     "get water*"]),
               "Not in here. Look in the other room: the kitchen and your desk.")
    r += reply(star(["make bed", "fix bed"]),
               "Now? You've managed without for months.")
    r += reply(star(["open bathroom cabinet", "look bathroom cabinet",
                     "open kit cabinet", "look kit cabinet"]),
               "The mirror cabinet over the basin. Walk into the bathroom and OPEN the "
               "CABINET.", pre='!has("first aid kit") && ')
    r += reply(star(["flush"]), "Not while you're standing over here.", pre="tx < 101 && ")
    r += reply(star(["flush"]), "Once is all you get. Save it.", pre="tx > 100 && ")
    r += reply(star(["leave bedroom", "leave bathroom", "go living room"]),
               "The way out is at the bottom: walk down.")
    r += reply(star(["look window", "open window", "open blinds", "look blinds",
                     "use blinds"]),
               "You part the blinds with two fingers. An air shaft, and somebody else's "
               "blinds. The street is on the other side: the living room window.")
    r += common(4)
    r += looks({
        "bed|blanket|pillow": "Your bed: unmade since some time in the spring.",
        "poster": "The same rocket as in the living room. They were two for one.",
        "trophy|books": "Paperbacks with spaceships on them, and a bowling trophy: third "
                        "place, team event, four teams.",
        "sock|floor|clothes|shirt": "Yesterday's clothes, where yesterday left them.",
        "towel": "A towel. Red, or it was.",
        "rug": "The bath mat. Blue. Dry, for once.",
        "wall|ceiling|light": "The lamp is as dead as the one next door.",
        "bathroom": "Basin, mirror cabinet, toilet, a towel. Small, tiled, yours.",
    })
    hint = [(c, t) for c, t in HINT3]
    return room(CH, 4, "Logic 4: the bedroom and the bathroom (pic 4; 204 towards "
                       "evening). The closet (o1: backpack, clothes), the mirror cabinet "
                       "(o2: first aid kit), the radio on the shelf (o3). Bottom edge -> "
                       "3; SLEEP in the evening with everything packed -> 6.",
                d, init, cyc + L.code, r, follow=False, hint=(hint, HINT3_LAST))


def logic5():
    import ch0
    A = ch0.T5_AT
    init = """  temp = 205;
  if (day_time == 1) {
    temp = 5;
  }
  if (day_time == 2) {
    temp = 105;
  }
  load.pic(temp);
  draw.pic(temp);
  discard.pic(temp);
""" + loads((15,), (21,)) + """  status.line.on();
  accept.input();
  program.control();
  set(murphy_hidden);
  clear.lines(22, 24, 0);
  if (day_time == 2) {
""" + obj("o1", 15, ch0.T5_FIRE, *A[ch0.T5_FIRE], pri=15, cycle=True, speed=2, ind="    ") \
        + obj("o2", 15, ch0.T5_SMOKE, *A[ch0.T5_SMOKE], pri=15, cycle=True, speed=4, ind="    ") \
        + obj("o3", 15, ch0.T5_BLUE, *A[ch0.T5_BLUE], pri=15, cycle=True, speed=3, ind="    ") \
        + """    sound(21, sound_done);
  }
  show.pic();
  cut_step = 1;
  wait_timer = 3;
"""
    cyc = """if (cut_step == 1 && wait_timer == 0) {
  cut_step = 0;
  if (!window_seen) {
    set(window_seen);
    """ + P("window", 2) + """
  }
  if (day_time == 0) {
""" + pr("Three floors down the traffic lights are dead, all of them. Cars creep "
         "across the crossing one at a time, very politely. It'll sort itself out.",
         "    ") + """  }
  if (day_time == 1) {
""" + pr("Gridlock, as far as you can see. People have got out of their cars and stand "
         "about holding phones up at the sky. Nobody is in charge. Somebody leans on a "
         "horn, as if that's been the problem.", "    ") + """  }
  if (day_time == 2) {
    if (!saw_fire) {
      set(saw_fire);
      """ + P("fire", 2) + """
    }
""" + pr("The cars are still there. The people aren't. Sirens, without a break; "
         "shouting, somewhere; far off, bangs that you decide are fireworks.", "    ") \
        + pr("A block away the sky is orange: the old print shop is burning, and nobody "
             "is coming to put it out. (BACK steps away from the window.)", "    ") + """  }
}
"""
    r = ""
    r += said_if(star(["back", "go back", "leave", "exit", "close window", "go",
                       "leave window", "go kitchen", "look room", "sit", "back rol",
                       "go room", "close"]),
                 "    stop.sound();\n    new.room(3);\n")
    r += said_if([["look"], ["look", "window"], ["look", "street"]],
                 """    if (day_time == 0) {
""" + pr("Your street, three floors down: the diner, the bookshop, the grocer. The "
         "traffic lights are dark and the cars take turns. BACK steps away from the "
         "window.", "      ") + """    }
    if (day_time == 1) {
""" + pr("Your street, full of standing cars and people who don't know what to do "
         "with their hands. Every shop is dark. BACK steps away from the window.",
         "      ") + """    }
    if (day_time == 2) {
""" + pr("Abandoned cars, doors open. The bookshop's window is gone. Smoke, and an "
         "orange sky behind the grocer's roof. BACK steps away from the window.",
         "      ") + "    }\n")
    r += said_if(star(["look cars", "look traffic", "look van", "look highway"]),
                 """    if (day_time == 0) {
""" + pr("Slow, careful, everybody waving everybody else through. It won't last.",
         "      ") + """    }
    if (day_time == 1) {
""" + pr("Bumper to bumper, engines off. A delivery van is parked across both lanes, "
         "and its driver is gone.", "      ") + """    }
    if (day_time == 2) {
""" + pr("Left where they stopped, some with the doors open. A fortune in cars, and "
         "not one of them going anywhere.", "      ") + "    }\n")
    r += said_if(star(["look people", "look man", "look crowd", "talk people", "shout",
                       "shout rol", "talk rol", "hello"]),
                 """    if (day_time == 2) {
""" + pr("One figure, running, keeping close to the wall. You don't call out. You "
         "notice that you don't.", "      ") + """    }
    else {
""" + pr("A man in a suit, a woman with a toddler, a cyclist. Everybody is looking at "
         "a phone or at the sky. Neither is answering.", "      ") + "    }\n")
    r += reply(star(["look light", "look lights", "look traffic light", "look sign"]),
               "The traffic lights at the crossing: three dark circles. You'd never "
               "noticed how much they did.")
    r += said_if(star(["look fire", "look smoke", "look glow", "look sky", "look siren",
                       "listen", "look cloud"]),
                 """    if (day_time == 2) {
""" + pr("The old print shop, a block over: you can't see the building, only what it "
         "has become, climbing into the sky. No hoses. No blue lights that stop.",
         "      ") + """    }
    else {
""" + pr("A clear sky, and quiet in a way it shouldn't be: no planes. You hadn't "
         "noticed there were always planes.", "      ") + "    }\n")
    r += said_if(star(["look shop", "look books", "look building", "look awning"]),
                 """    if (day_time == 2) {
""" + pr("The diner and the grocer are shuttered and black. Somebody has put the "
         "bookshop's window in. For books. You almost admire it.", "      ") + """    }
    else {
""" + pr("A diner, a bookshop, a grocer's: no lights in any of them. The grocer has "
         "put a hand-written sign in his door: CASH ONLY.", "      ") + "    }\n")
    r += reply(star(["look cactus", "look plant", "look sill", "get cactus",
                     "talk cactus"]),
               "The cactus on the sill. It was a gift. It has never needed anything from "
               "you, which is why it's alive.")
    r += reply(star(["open window", "jump", "jump rol", "go street", "climb rol"]),
               "Three floors. You like your ankles. The window stays shut.")
    r += reply(star(["look cart", "look door"]),
               "Things dropped and left. People were in a hurry to be somewhere else.")
    r += reply(star(["wait", "wait rol"]),
               "You watch a while. Nothing down there gets any better. BACK steps away.")
    r += hints([("day_time == 2", "I've seen enough. BACK away from the window.")],
               "Nothing I can do from up here. BACK away from the window.")
    return closeup(CH, 5, "Logic 5: the street from the window, a close-up (pic 205 in "
                          "the morning, 5 in the afternoon, 105 in the evening with o1 "
                          "the fire, o2 smoke, o3 flashing lights). First look +2; the "
                          "evening's +2 (saw_fire). BACK -> 3.",
                   "", init, cyc, r)


def logic6():
    import ch0
    ex, ey = ch0.NIGHT_EGO
    init = film_in(6, (1, 13), (20, 21)) + f"""  load.view(1);
  set.view(ego, 1);
  set.loop(ego, 0);
  fix.loop(ego);
  set.cel(ego, 0);
  ignore.blocks(ego);
  position(ego, {ex}, {ey});
  draw(ego);
  stop.cycling(ego);
""" + obj("o1", 13, ch0.T3_GLOW, *ch0.GLOW6, pri=4, cycle=True, speed=3)
    bang = do("  sound(20, sound_done);\n  shake.screen(1);")
    lst = [
        sub("", "Night. No street lamps, no windows. The only light in the city is the "
                "kind that burns."),
        do("  sound(21, sound_done);", wait=4),
        sub("", "Sirens, without a break. Shouting. Far off, bangs."),
        sub("", "Then, through the wall: apartment 3B."),
        do("  stop.sound();\n  set.loop(ego, 2);", wait=6),
        sub("ELI", "No! Help! Somebody, HELP!"),
        do(CLEAR_SUB, wait=4),
        bang + ["  wait_timer = 9;"],
        bang + ["  wait_timer = 26;"],
        sub("", "Two bangs. Then nothing."),
        do(CLEAR_SUB, wait=28),
        sub("MITCHELL", "...Eli?"),
        do(CLEAR_SUB + "\n  set.loop(ego, 0);", wait=14),
        sub("", "Your hand goes to the chain. It comes away again."),
        sub("", "You sit down with your back against the door, and you stay there."),
        do(CLEAR_SUB, wait=4),
        do("  erase(o1);\n" + repic(106), wait=14),
        sub("", "First light. Half a bottle of water. A sleeve of crackers."),
        do("  set.loop(ego, 2);", wait=6),
        sub("MITCHELL", "I have to go out."),
        do(CLEAR_SUB, wait=4),
    ]
    return film(CH, 6, "Logic 6: the night of day 1 (pic 6: the apartment dark, a fire's "
                       "glow in the window, o1; Mitchell at his front door). Eli calls "
                       "for help next door; two shots; silence. First light (pic 106) "
                       "-> 7.",
                "", init, lst, nxt=7)


def logics():
    import ch0
    ch0.spots()
    return {1: logic1(), 2: logic2(), 3: logic3(), 4: logic4(), 5: logic5(), 6: logic6()}
