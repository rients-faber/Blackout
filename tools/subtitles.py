import textwrap
COL = {"RADIO": 12, "STANLEY": 10, "PLUM": 13, "BINNY": 11, "COURIER": 14, "PIDGE": 14, "GRANNY": 2, "KRILL": 3, "GLOAT": 5, "MANGO": 6, "BANYA": 7}

def sub(name, text):
    out = ["  clear.lines(22, 24, 0);"]
    if name:
        rows = textwrap.wrap(text, 29)
        out += [f"  set.text.attribute({COL[name]}, 0);",
                f'  display(22, 1, "{name}");',
                "  set.text.attribute(15, 0);"]
        col = 10
    else:
        rows = textwrap.wrap(text, 38)
        col = 1
    assert len(rows) <= 3, text
    for i, r in enumerate(rows):
        out.append(f'  display({22 + i}, {col}, "{r}");')
    out.append(f"  wait_timer = {25 + len(text) * 2 // 3};")
    return out

def step(n, body, cond=""):
    c = f"cut_step == {n} && wait_timer == 0" + (f" && {cond}" if cond else "")
    return [f"if ({c}) {{"] + body + [f"  cut_step = {n + 1};", "}"]

HEAD = """if (wait_timer > 0) {
  wait_timer--;
}
if (!new_room && have.key()) {   // not the key that ended the last room
  wait_timer = 0;
}
"""

def steps(lst, start=0):
    out = []
    for i, it in enumerate(lst):
        body, cond = (it + ("",))[:2] if isinstance(it, tuple) else (it, "")
        out += step(start + i, body, cond)
    return out
