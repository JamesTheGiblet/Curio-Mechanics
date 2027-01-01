"""Bring the website up to date with the robots folder. Run:  python tools/update.py

1. Converts any robot picture or animation that is newer than the site's copy.
2. Rebuilds index.html.
3. Lists robots that aren't on the site yet.

It only reads the robots folder. The pull-apart scenes, cut-outs and running robots are rendered
from the Blender files separately, so it only warns when those models have changed.
To redo a robot's pictures anyway, name it:  python tools/update.py kip
"""
import os
import re
import sys
from concurrent.futures import ProcessPoolExecutor

from PIL import Image, ImageSequence

HERE = os.path.dirname(os.path.abspath(__file__))
SITE = os.path.dirname(HERE)
SOURCE = os.path.join(os.path.dirname(SITE), "Cybot Robot")
ROBOTS = os.path.join(SOURCE, "robots")
OUT = os.path.join(SITE, "assets")
W, H = 1200, 1050            # bench pictures are 8:7
LEFT = (0, 0, 540, 480)      # the left-hand scene of a split animation

# name on the site: (folder, hero picture, animation, keep every nth frame, crop box)
PICTURES = {
    "scuttle": ("scuttle", "scuttle_hero.png", "scuttle_walk.gif", 1, None),
    "rollo": ("rollo", "rollo_hero.png", "rollo_roll.gif", 1, None),
    "wriggle": ("wriggle", "wriggle_hero.png", "wriggle_fly.gif", 1, None),
    "tumble": ("tumble", "tumble_hero.png", "tumble_fly.gif", 1, None),
    "tiltwhirl": ("tiltwhirl", "tiltwhirl_hero.png", "tiltwhirl_moves.gif", 1, None),
    "bloom": ("arachnobloom", "bloom_hero.png", "bloom_moves.gif", 1, None),
    "hurdle": ("hurdle", "hurdle_hero.png", "hurdle_change.gif", 1, None),
    "sproing": ("sproing", "sproing_hero.png", "sproing_hop.gif", 1, None),
    "scritch": ("scritch", "scritch_hero.png", "scritch_unfolds.gif", 1, None),
    "kip": ("kip", "kip_hero.png", "kip_swing.gif", 2, None),
    "sherpa": ("sherpa", "sherpa_hero.png", "sherpa_run.gif", 2, None),
    "tinker": ("tinker", "tinker_hero.png", "tinker_run.gif", 2, None),
    "loopy": ("loopy", "loopy_hero.png", "loopy_run.gif", 1, None),
    "morph": ("morph/robot", "morph_hero.png", "morph_run.gif", 1, None),
    "sway": ("sway", "sway_hero.png", "sway_run.gif", 2, (0, 0, 450, 400)),
    "shifty": ("shifty", "shifty_hero.png", "shifty_run.gif", 2, LEFT),
    "digby": ("digby", "digby_hero.png", "digby_run.gif", 3, LEFT),
    "molly": ("molly", "molly_hero.png", "molly_run.gif", 3, LEFT),
    "loco": ("loco", "loco_hero.png", "loco_drive.gif", 1, None),
    "mojo": ("mojo", "mojo_hero.png", "mojo_dance.gif", 1, None),
    "hipster": ("hipster/mk2", "hipster_mk2_hero.png", "hipster_mk2_walk.gif", 1, None),
    "majestic": ("majestic", "majestic_hero.png", "majestic_run.gif", 3, None),
    "wag": ("wag", "wag_hero.png", "wag_drive.gif", 1, None),
    "buzz": ("buzz", "buzz_hero.png", "buzz_run.gif", 2, None),
    "skitter": ("skitter", "skitter_hero.png", "skitter_run.gif", 2, None),
    "augie": ("augie", "augie_hero.png", "augie_fly.gif", 1, None),
    "limpet": ("limpet", "limpet_hero.png", "limpet_fly.gif", 1, None),
    "hula": ("hula", "hula_hero.png", "hula_drive.png", 1, None),
    "jab": ("jab", "jab_hero.png", "jab_punch.gif", 1, None),
    "mochi": ("mochi", "mochi_hero.png", "mochi_hop.gif", 1, None),
    "rumble": ("rumble", "rumble_hero.png", "rumble_ride.gif", 1, None),
    "vesper": ("vesper", "vesper_hero.png", "vesper_fly.gif", 1, None),
    "flipcrab": ("flipcrab", "flipcrab_hero.png", "flipcrab_moves.gif", 1, None),
    "teeter": ("teeter", "teeter_hero.png", "teeter_balance.gif", 1, None),
    "zephyr": ("zephyr", "zephyr_hero.png", "zephyr_fly.gif", 1, None),
    "talon": ("talon", "talon_hero.png", "talon_moves.gif", 1, None),
    "battlebots": ("battle_bots", "battlebots_hero.png", "battlebots_moves.gif", 1, None),
}
FEATURED = ("scuttle", "rollo", "wriggle", "tumble", "tiltwhirl", "bloom")
NOT_SHOWN = {"cybot"}        # a fan-made design, so not shown as an original
# Robots whose picture is too tall or wide for a bench card, so its backdrop gets extended
EXTEND = ("limpet", "augie", "wag", "loco", "hipster", "mojo", "skitter", "kip", "hurdle", "scritch", "sproing")
# Site pictures rendered straight from the Blender models
MODELS = {n: os.path.join("pull", n, "00.webp") for n in FEATURED}
MODELS.update({n: os.path.join("roam", n + ".webp") for n in ("mochi", "rumble", "loco", "vesper", "zephyr")})


def extend(i):
    """Fit a picture to 8:7 by stretching out the plain backdrop at its edges."""
    s = min(W / i.width, H / i.height)
    i = i.resize((round(i.width * s), round(i.height * s)), Image.LANCZOS)
    w, h = i.size
    x, y = (W - w) // 2, (H - h) // 2
    c = Image.new("RGB", (W, H))
    if x:
        c.paste(i.crop((2, 0, 3, h)).resize((x + 1, h)), (0, 0))
        c.paste(i.crop((w - 3, 0, w - 2, h)).resize((W - w - x + 1, h)), (x + w - 1, 0))
    if y:
        c.paste(i.crop((0, 2, w, 3)).resize((w, y + 1)), (0, 0))
        c.paste(i.crop((0, h - 3, w, h - 2)).resize((w, H - h - y + 1)), (0, y + h - 1))
    c.paste(i, (x, y))
    return c


def still(name):
    folder, hero = PICTURES[name][:2]
    i = Image.open(os.path.join(ROBOTS, folder, hero)).convert("RGB")
    if name in EXTEND:
        i = extend(i)
    i.save(os.path.join(OUT, "studio", name + ".webp"), quality=84, method=6)
    return name + " picture"


def moving(name):
    folder, _, anim, step, crop = PICTURES[name]
    g = Image.open(os.path.join(ROBOTS, folder, anim))
    out = os.path.join(OUT, "motion", name)
    if not getattr(g, "is_animated", False):
        g = g.convert("RGB")
        g.thumbnail((900, 900))
        g.save(out + ".webp", quality=82)
        return name + " second picture"
    frames, times = [], []
    for k, f in enumerate(ImageSequence.Iterator(g)):
        ms = f.info.get("duration", 50)
        if k % step:
            times[-1] += ms
            continue
        f = f.convert("RGB")
        frames.append(f.crop(crop) if crop else f)
        times.append(ms)
    frames[0].save(out + ".webp", save_all=True, append_images=frames[1:], duration=times, loop=0, quality=66, method=3)
    if name in FEATURED:
        frames[len(frames) // 2 if name in ("bloom", "wriggle") else 0].save(out + "-still.webp", quality=80)
    return f"{name} animation, {os.path.getsize(out + '.webp') // 1024} KB"


def newer(src, dst):
    return not os.path.exists(dst) or os.path.getmtime(src) > os.path.getmtime(dst)


def main():
    if not os.path.isdir(ROBOTS):
        sys.exit("Can't find the robots folder: " + ROBOTS)
    force, jobs, notes = set(sys.argv[1:]), [], []
    for n, (folder, hero, anim, *_) in PICTURES.items():
        for make, f, kind in ((still, hero, "studio"), (moving, anim, "motion")):
            src = os.path.join(ROBOTS, folder, f)
            if not os.path.exists(src):
                notes.append(f"{n}: {folder}/{f} has gone, so the site keeps its old copy")
            elif n in force or newer(src, os.path.join(OUT, kind, n + ".webp")):
                jobs.append((make, n))
    with ProcessPoolExecutor(3) as pool:
        for r in [pool.submit(f, n) for f, n in jobs]:
            print("updated", r.result(), flush=True)
    if not jobs:
        print("pictures: nothing new")

    sys.path.insert(0, HERE)
    import page  # noqa: F401  (importing it writes index.html)
    print("index.html rebuilt")

    with open(os.path.join(SOURCE, "README.md"), encoding="utf-8") as f:
        listed = set(re.findall(r"\]\(robots/([^/)]+)/", f.read()))
    folders = {d for d in os.listdir(ROBOTS) if os.path.isdir(os.path.join(ROBOTS, d))}
    shown = {v[0].split("/")[0] for v in PICTURES.values()} | NOT_SHOWN
    for n in sorted(listed - shown):
        print("NOT ON THE SITE:", n)
    for n in sorted(shown - listed):
        print("ON THE SITE BUT NO LONGER LISTED:", n)
    for n in sorted(folders - listed - shown):
        print("idea only, not in the robots README:", n)
    for n, f in MODELS.items():
        blend = os.path.join(ROBOTS, PICTURES[n][0], n + ".blend")
        if os.path.exists(blend) and newer(blend, os.path.join(OUT, f)):
            notes.append(f"{n}: the Blender model is newer than {f}")
    for t in notes:
        print("note:", t)


if __name__ == "__main__":
    main()
