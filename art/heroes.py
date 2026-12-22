"""PLACEHOLDER heroes (the old games' figures) until Mitchell and Murphy are
drawn: views 0, 1, 2 Mitchell, 73/74 Murphy. The real module replaces this."""
from agi import *          # noqa: F401,F403


def mitchell_loops(view=1):
    import stanley
    return stanley.ego_loops("pajamas" if view == 0 else "uniform")


def murphy_walk():
    import droid
    return droid.view74()


def murphy_poses():
    import droid
    return droid.view73()


def build(out_dir, preview_dir=None):
    for n in (0, 1, 2):
        open(f"{out_dir}/view/{n}.agiview", "wb").write(build_view(mitchell_loops(n)))
    open(f"{out_dir}/view/73.agiview", "wb").write(build_view(murphy_poses()))
    open(f"{out_dir}/view/74.agiview", "wb").write(build_view(murphy_walk()))
