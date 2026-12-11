"""Shot list. Each shot starts at an anchor phrase in a script part (first occurrence after the previous anchor in that part)."""
import math, random
from core import W, H
from scenes import *
from gfx import *
from chars import walk, run, crawl
from scenes import berrybush
from sets import glow, WARM, WARM2, hx, mixc, campfire, speedlines, flakes


class Shot:
    def __init__(self, name, part, at, set=None, push=0.012, pan=(0, 0), shake=0.0, act=None, over=None, tight=None,
                 trans='cut', post=None, cam_fn=None, off=0.0, after=0.0, frame=True, zmax=1.7):
        self.name, self.part, self.at, self.set = name, part, at, set
        self.push, self.pan, self.shake, self.act, self.over = push, pan, shake, act, over
        self.tight, self.trans, self.post, self.cam_fn, self.off, self.after = tight, trans, post or {}, cam_fn, off, after
        self.frame, self.zmax = frame, zmax

    def set_key(self):
        n, a = self.set if isinstance(self.set, tuple) else (self.set, {})
        return (n, tuple(sorted(a.items())))

    def tight_spans(self, d):
        if not self.tight: return []
        if self.tight is True: return [(0.0, d)]
        return [(a, (b if b > 0 else d + b)) for a, b in self.tight]


S = []
def shot(*a, **k): S.append(Shot(*a, **k))

# ---------- actor helpers ----------
def kid(g, x, u=44, pose=None, expr='smile', look=.35, flip=False, who=None, blink=0, y=GROUND, rot=0.0):
    (who or KID).draw(g, x, y, u, pose=pose or {}, face={'expr': expr, 'look': look, 'blink': blink}, flip=flip, rot=rot)

def gsit(arms=None, lean=5, head=0, legs=None):
    """sitting on the ground: hips low, legs forward"""
    return dict(hipY=-1.7, legs=legs or [[84, 6], [90, -6]], lean=lean, head=head, arms=arms or [[60, 40], [40, 30]])

def kid_sleep(g, x, y=GROUND, u=50, flip=True, breathe=0.0, expr='sleep', who=None):
    """asleep sitting on the ground, leaning back (against the bear when flip=True and the bear is on the right)"""
    pose = dict(hipY=-1.7, legs=[[84, 6], [90, -6]], lean=-22 + breathe * .8, head=-30, arms=[[60, 70], [50, 80]])
    (who or KID).draw(g, x, y, u, pose=pose, face={'expr': expr, 'look': .2}, flip=flip)

def kid_lie(g, x, y=GROUND - 6, u=44, flip=False, expr='sleep', who=None):
    pose = dict(sit=.85, lean=10, head=-20, arms=[[150, 40], [140, 50]], legs=[[0, 0], [10, 0]])
    (who or KID).draw(g, x, y, u, pose=pose, face={'expr': expr, 'look': .2}, flip=flip, rot=(-1 if flip else 1) * math.pi / 2 * .96)

def den(g, t, bx=1150, bu=190, ku=50, rate=.1, expr='sleep', breathe=0.0, beye='closed'):
    bear(g, bx, t, bu, 'sleep', eye=beye, rate=rate)
    kid_sleep(g, bx - bu * .98, u=ku, expr=expr, breathe=breathe)

def blink_at(t, every=3.1): return 1.0 if (t % every) < .12 else 0.0

def walker(g, x0, v, t, u=44, who=None, expr='smile', flip=False, rate=1.6, amp=1.0, look=.35):
    x = x0 + v * t; who = who or KID
    who.draw(g, x, GROUND, u, pose=walk(t * rate, amp), face={'expr': expr, 'look': look, 'blink': blink_at(t)}, flip=flip)
    return x

def bear(g, x, t, u=150, pose='walk', speed=0.0, flip=False, eye='open', cub=False, rate=.7, y=GROUND):
    (CUB if cub else BEAR).draw(g, x + speed * t * (-1 if flip else 1), y, u, pose=pose, ph=t * rate, flip=flip, eye=eye)

BBOX = [False]  # True while auto-framing measures the actors (smell lines are ignored)

def scent(g, x0, y0, x1, y1, t, col=hx('#f3c27a'), n=3, a=.55):
    """wavy smell lines drifting from (x0,y0) to (x1,y1)"""
    if BBOX[0]: return
    g.save(); g.set_line_cap(1)
    for k in range(n):
        g.set_line_width(5 - k); g.set_source_rgba(*col, a * (1 - k * .25))
        g.move_to(x0, y0 + k * 18)
        steps = 24
        for i in range(1, steps + 1):
            q = i / steps; x = x0 + (x1 - x0) * q; y = y0 + (y1 - y0) * q + k * 18 * (1 - q) + math.sin(q * 9 + t * 3 + k) * 16
            g.line_to(x, y)
        g.stroke()
    g.restore()

def heart_over(bpm=8, y=880):
    return lambda g, t, d: heartbeat(g, t, 360, y, 1200, 70, bpm=bpm, a=.9)


# =========================== P1 — HOOK ===========================
shot('h_snow', 'p1', '@start', ('winter_night', {'blizzard': True}), push=.015, act=None, over=lambda g, t, d: label(g, 'MONTANA  ·  FEBRUARY', t))
shot('h_den1', 'p1', "You haven't eaten", 'den_inside', push=.02,
     act=lambda g, t, d: den(g, t, 1150, 190, 50, rate=.12, breathe=math.sin(t * 1.2) * 2),
     over=lambda g, t, d: hud(g, '90 DAYS', 1450, 330, 120, t, 'WITHOUT FOOD'))
shot('h_den2', 'p1', "You haven't had a single", 'den_inside', push=-.01, pan=(8, 0),
     act=lambda g, t, d: (den(g, t, 1250, 190, 50, rate=.12)),
     over=lambda g, t, d: hud(g, '0', 520, 380, 200, t, 'SIPS OF WATER'))
shot('h_face', 'p1', 'And you are not', 'den_inside', push=.03, cam_fn=lambda c, t, d: c,
     act=lambda g, t, d: den(g, t, 1150, 190, 50, rate=.05, breathe=math.sin(t * 1.2) * 2))
shot('h_heart', 'p1', 'Your heart is barely', 'den_inside', push=.01, tight=True,
     act=lambda g, t, d: (den(g, t, 1150, 190, 50, rate=.05)),
     over=lambda g, t, d: (heartbeat(g, t, 360, 300, 1200, 80, bpm=6), hud(g, '6', 1640, 330, 90, t, 'BEATS / MIN')))
shot('h_blizz', 'p1', 'Above you,', ('winter_night', {'blizzard': True}), push=.02, shake=3, trans='glitch')
shot('h_noh', 'p1', "You don't hear it.", 'den_inside', push=.015,
     act=lambda g, t, d: (den(g, t, 1150, 190, 50, rate=.1)))
shot('h_reveal', 'p1', "You're asleep.", 'den_inside', push=-.03,
     act=lambda g, t, d: (bear(g, 1150, t, 190, 'sleep', eye='closed', rate=.1), bear(g, 1500, t, 80, 'sleep', cub=True, eye='closed'), bear(g, 1680, t, 76, 'sleep', cub=True, eye='closed'), kid_sleep(g, 1150 - 190 * .98, u=50)))
def _maya_pole(g, t, d):
    x = 820 + min(t, 2) * 30
    MAYA.draw(g, x, GROUND, 56, pose=dict(arms=[[95, -10], [80, -5]], lean=8), face={'expr': 'neutral', 'look': .5})
    g.set_source_rgb(*INK); g.set_line_width(6); hx0 = x + 60; g.move_to(hx0, GROUND - 170); g.line_to(1180 + min(t, 2) * 30, GROUND - 60); g.stroke()
    g.rectangle(1172 + min(t, 2) * 30, GROUND - 72, 26, 18); g.fill(); glow(g, 1196 + min(t, 2) * 30, GROUND - 64, 22, (1, .3, .25), .9)
shot('h_pole', 'p1', 'April.', 'spring_den', push=.015, act=_maya_pole, trans='flash', over=lambda g, t, d: label(g, 'APRIL', t))
shot('h_feed', 'p1', 'Okay. Big mama', 'camera_feed', push=.01, post={'tint': (.93, .98, .95)},
     act=lambda g, t, d: (bear(g, 900, t, 210, 'sleep', eye='closed', rate=.1), bear(g, 1350, t, 85, 'sleep', cub=True, eye='closed'), bear(g, 1530, t, 80, 'sleep', cub=True, eye='closed'),
                          kid_sleep(g, 900 - 210 * .98, u=52) if t < d * .6 else kid(g, 900 - 210 * .98, 52, gsit(lean=-5), expr='o', look=.6, flip=True)),
     over=lambda g, t, d: rec_frame(g, t))
shot('h_maya', 'p1', 'Hey, buddy.', 'spring_den', push=.03,
     act=lambda g, t, d: (MAYA.draw(g, 900, GROUND, 56, pose=dict(arms=[[60, 40], [20, 10]], lean=12), face={'expr': 'surprised', 'look': .6})))
shot('h_sniff', 'p1', 'You sniff the camera.', 'camera_feed', push=.04, post={'tint': (.93, .98, .95)},
     act=lambda g, t, d: (
                          kid(g, 900, 52, gsit(lean=20, head=30), expr=('yawn' if t > d * .45 else 'o'), look=.8)),
     over=lambda g, t, d: rec_frame(g, t))
shot('h_sleep2', 'p1', 'And you go back', 'camera_feed', push=-.01, post={'tint': (.93, .98, .95)},
     act=lambda g, t, d: (den(g, t, 900, 210, 52, rate=.1)), over=lambda g, t, d: rec_frame(g, t))
def _card_person(g, t, d):
    gtext(g, 'A PERSON', 520, 300, 56, TEAL, FONT_M, ease(t / .4), track=.12)
    figure_row(g, 1, 520, 640, 0, 60, TEAL)
    figure_row(g, 3, 400, 820, 120, 60, ORANGE, kind='day', a=ease(t / .6))
    hud(g, '~3 DAYS', 520, 960, 80, t - .3, pop=False)
shot('h_card3', 'p1', 'A person can last', 'card', push=.008, act=None, over=_card_person, trans='glitch')
def _card_bear(g, t, d):
    _card_person(g, 3, d)
    gtext(g, 'A BLACK BEAR', 1380, 300, 56, TEAL, FONT_M, ease(t / .4), track=.12)
    BLACKBEAR.draw(g, 1300, 650, 120, pose='sleep', eye='closed', rim=None) if False else BLACKBEAR.draw(g, 1300, 650, 120, pose='sleep', eye='closed')
    n = int(min(180, t * 90))
    for i in range(n): g.set_source_rgba(*ORANGE, .9); g.rectangle(1000 + (i % 30) * 26, 700 + (i // 30) * 26, 18, 18); g.fill()
    hud(g, '~6 MONTHS', 1380, 960, 80, t - .6, pop=False)
shot('h_card6', 'p1', 'A black bear in its', 'card', push=.006, over=_card_bear)
def _card_none(g, t, d):
    for i, (kind, lab) in enumerate((('burger', 'FOOD'), ('drop', 'WATER'), ('person', 'BATHROOM'))):
        a = ease((t - i * .55) / .3); x = 560 + i * 400
        figure_row(g, 1, x, 600, 0, 110, TEAL, kind=kind, a=a)
        gtext(g, lab, x, 760, 44, TEAL, FONT_M, a, track=.12)
        if t > i * .55 + .3:
            g.set_source_rgba(*ORANGE, 1); g.set_line_width(16); g.set_line_cap(1); g.move_to(x - 110, 400); g.line_to(x + 110, 640); g.stroke()
shot('h_none', 'p1', 'No food.', 'card', push=.01, over=_card_none)
shot('h_since', 'p1', 'You? Since', 'den_inside', push=.03, tight=[(0, -0.2)],
     act=lambda g, t, d: (den(g, t, 1150, 190, 50, rate=.1)),
     over=lambda g, t, d: hud(g, 'NOV  →  APR', 960, 330, 110, t, 'AND COUNTING'))
shot('title', 'p1', 'So... what if', 'title', push=.01, trans='glitch',
     act=lambda g, t, d: (bear(g, 1250, t, 120, 'stand4', flip=True), kid(g, 760, 40, {}, expr='smile', look=.6)),
     over=lambda g, t, d: title_card(g, t))

# =========================== P2 ===========================
shot('p2_rewind', 'p2', '@start', 'campsite', push=-.015, trans='glitch', over=lambda g, t, d: label(g, 'MONTANA  ·  SEPTEMBER', t))
def _fam(g, t, d, kidx=820):
    campfire(g, 1180, GROUND, 1.0, t)
    for lx, lu in ((1010, 56), (1380, 58)):
        g.set_source_rgb(*hx('#3b2c2a')); g.save(); g.translate(lx, GROUND - .95 * lu / 2 - 2); g.scale(70, .95 * lu / 2 + 2); g.arc(0, 0, 1, 0, 7); g.restore(); g.fill()
    MOM.draw(g, 1010, GROUND, 56, pose=dict(sit=.9, arms=[[70, 20], [60, 10]]), face={'expr': 'happy', 'look': .4})
    DAD.draw(g, 1380, GROUND, 58, pose=dict(sit=.9, arms=[[80, 30], [70, -10]]), face={'expr': 'grin', 'look': -.4}, flip=True)
    kid(g, kidx, 40, dict(arms=[[110, -20], [40, 10]]), expr='happy', look=.5)
    g.set_source_rgb(*INK); g.set_line_width(3); g.move_to(kidx + 30, GROUND - 160); g.line_to(1120, GROUND - 120); g.stroke(); g.set_source_rgb(*CREAMT); g.arc(1125, GROUND - 118, 9, 0, 7); g.fill()
shot('p2_fam', 'p2', "You're four", 'campsite', push=.012, act=_fam, over=lambda g, t, d: hud(g, 'AGE 4', 1640, 260, 80, t))
shot('p2_fam2', 'p2', "Your family's", 'campsite', push=.02, pan=(10, 0), act=_fam)
shot('p2_smell', 'p2', 'And then, a smell.', 'huckleberry', push=.02, tight=[(.2, -0.1)],
     act=lambda g, t, d: (scent(g, 1900, 600, 900, 760, t, hx('#c79ae8')), kid(g, 760, 44, dict(head=30, lean=-6), expr='o', look=.9)))
shot('p2_follow', 'p2', 'You follow it.', 'huckleberry', push=.0, pan=(40, 0),
     act=lambda g, t, d: walker(g, 300, 90, t, 44, look=.6))
shot('p2_gone', 'p2', 'And then the campfire', ('huckleberry', {'dark': .55}), push=-.02,
     act=lambda g, t, d: kid(g, 960, 44, dict(arms=[[20, 10], [-20, 10]]), expr='o', look=-.8, flip=t > d * .5))
shot('p2_same', 'p2', 'At that same moment,', ('forest_day', {'season': 'autumn'}), push=.015,
     act=lambda g, t, d: (scent(g, 1700, 620, 1100, 780, t, hx('#c79ae8')), bear(g, 700, t, 150, 'sniff', speed=40)))
def _hyper(g, t, d):
    gtext(g, 'HYPERPHAGIA', 960, 230, 70, TEAL, FONT_B, ease(t / .4), track=.1)
    gtext(g, 'late summer & fall: the hungry season', 960, 300, 36, TEAL, FONT_M, ease((t - .3) / .4), glow_r=4)
    BEAR.draw(g, 420, 760, 160, pose='walk', ph=t * .4)
    hud(g, '20,000', 1250, 560, 150, t - .4, 'CALORIES A DAY')
shot('p2_hyper', 'p2', 'Scientists call it', 'card', over=_hyper)
def _burgers(g, t, d):
    n = int(min(30, t * 14))
    for i in range(30):
        figure_row(g, 1, 470 + (i % 10) * 110, 460 + (i // 10) * 150, 0, 70, ORANGE if i < n else TEAL, kind='burger', a=1 if i < n else .2)
    hud(g, '= 30 BURGERS', 960, 950, 80, t - .2, pop=False)
shot('p2_burger', 'p2', "That's about thirty", 'card', over=_burgers)
shot('p2_mother', 'p2', 'A mother grizzly', ('huckleberry', {'dark': .3}), push=.02,
     act=lambda g, t, d: (bear(g, 1600, min(t, 2.5), 160, 'walk', speed=110, flip=True),
                          bear(g, 1900, max(0, t - 1.2), 70, 'run', speed=260, flip=True, cub=True, rate=1.4),
                          bear(g, 2050, max(0, t - 1.6), 66, 'run', speed=280, flip=True, cub=True, rate=1.5),
                          kid(g, 520, 44, {}, expr='surprised', look=.9)))
shot('p2_look', 'p2', 'They look at you.', ('huckleberry', {'dark': .3}), push=.05,
     act=lambda g, t, d: (g.translate(960, 540), g.scale(1.6, 1.6), g.translate(-1100, -620), bear(g, 1250, 0, 160, 'stand4', flip=True), bear(g, 1530, 0, 70, 'stand4', cub=True, flip=True), kid(g, 900, 44, {}, expr='surprised', look=.9)))
def _berry(g, t, d):
    g.translate(960, 540); g.scale(3.0, 3.0); g.translate(-930, -820)
    kid(g, 860, 44, dict(arms=[[100, -10], [10, 10]]), expr='smile', look=.9)
    g.set_source_rgb(*hx('#6c5fb8')); g.arc(960, GROUND - 160, 7, 0, 7); g.fill()
    bear(g, 1180, 0, 70, 'sniff', cub=True, flip=True)
shot('p2_berry', 'p2', 'And you hold', ('huckleberry', {'dark': .3}), push=.03, act=_berry)
def _rule(g, t, d):
    gtext(g, 'THE ONE RULE', 960, 300, 60, TEAL, FONT_M, ease(t / .4), track=.14)
    gtext(g, 'THIS STORY BENDS', 960, 420, 96, ORANGE, FONT_B, ease((t - .3) / .4))
    BEAR.draw(g, 760, 860, 150, pose='huff', flip=False); CUB.draw(g, 540, 860, 66, pose='stand4')
    KID.draw(g, 1300, 860, 40, face={'expr': 'surprised', 'look': -.6}, flip=True)
shot('p2_rule', 'p2', "Now, here's the one", 'card', over=_rule, trans='glitch')
shot('p2_protect', 'p2', 'She protects her', ('forest_day', {'season': 'autumn'}), push=.02, shake=2,
     act=lambda g, t, d: (bear(g, 900, t, 170, 'huff', flip=True), bear(g, 1250, t, 70, 'stand4', cub=True, flip=True), bear(g, 1400, t, 66, 'stand4', cub=True, flip=True)))
shot('p2_stay', 'p2', 'She lets you stay.', ('huckleberry', {'dark': .4}), push=.02,
     act=lambda g, t, d: (bear(g, 1250, t, 160, 'sit', flip=True), bear(g, 1000, t, 68, 'stand4', cub=True), kid(g, 820, 42, gsit(), expr='happy', look=.6)))
shot('p2_science', 'p2', 'Everything after that', 'card', over=lambda g, t, d: (gtext(g, 'EVERYTHING ELSE', 960, 450, 64, TEAL, FONT_M, ease(t / .4), track=.12), gtext(g, '= REAL BEAR SCIENCE', 960, 600, 100, ORANGE, FONT_B, ease((t - .3) / .4))))
shot('p2_take', 'p2', 'Here is my honest', ('forest_day', {'season': 'autumn'}), push=.01, pan=(-20, 0),
     act=lambda g, t, d: (bear(g, 1050, t, 160, 'walk', speed=60), bear(g, 830, t, 70, 'walk', speed=60, cub=True, rate=1.1), walker(g, 560, 60, t, 42, rate=1.8)))
shot('p2_inside', 'p2', "Because once you're", 'den_inside', push=.025,
     act=lambda g, t, d: (bear(g, 1150, t, 190, 'sit'), bear(g, 1500, t, 80, 'stand4', cub=True, flip=True), kid(g, 760, 44, gsit(), expr='smile', look=.6)))

# =========================== P3 ===========================
def _nose(g, t, d):
    gtext(g, 'INSIDE A BLACK BEAR\'S NOSE', 960, 230, 52, TEAL, FONT_M, ease(t / .4), track=.1)
    bar(g, 460, 420, 1000, 60, min(1, t / 1.2) * .01 + .0, TEAL, 'YOU', None)
    bar(g, 460, 620, 1000, 60, min(1, t / 1.2), ORANGE, 'BEAR', None)
    hud(g, '100×', 960, 900, 140, t - .9, 'MORE SURFACE')
shot('p3_nose', 'p3', '@start', 'card', over=_nose, trans='glitch')
def _blood(g, t, d):
    gtext(g, 'SENSE OF SMELL', 960, 230, 56, TEAL, FONT_M, ease(t / .4), track=.12)
    bar(g, 460, 440, 1000, 60, 1 / 7 * min(1, t / 1.0), TEAL, 'BLOODHOUND', None)
    bar(g, 460, 640, 1000, 60, min(1, t / 1.0), ORANGE, 'BLACK BEAR', None)
    hud(g, '~7×', 960, 900, 140, t - .8, 'PARK RANGERS\' ESTIMATE')
shot('p3_blood', 'p3', 'Park rangers estimate', 'card', over=_blood)
shot('p3_learn', 'p3', "You'll never have", ('forest_day', {'season': 'summer'}), push=.015,
     act=lambda g, t, d: (bear(g, 1250, t, 160, 'sniff'), kid(g, 800, 44, dict(head=10), expr='neutral', look=.7)))
shot('p3_wind', 'p3', 'You learn to stop.', ('forest_day', {'season': 'summer'}), push=.05, tight=[(.4, -0.1)],
     act=lambda g, t, d: (g.translate(960, 540), g.scale(2.4, 2.4), g.translate(-880, -720), kid(g, 880, 44, dict(head=40, lean=-10), expr='happy' if t > 1 else 'neutral', look=.9),
                          scent(g, 1300, 650, 960, 760, t, hx('#f3c27a'), 3, .7)))
shot('p3_smells', 'p3', 'Pine sap.', ('forest_day', {'season': 'summer'}), push=.0, pan=(30, 0), tight=True,
     act=lambda g, t, d: (scent(g, 1900, 500, 700, 700, t, hx('#9fd0a8'), 2), scent(g, 1900, 800, 700, 760, t, hx('#9fb6d8'), 2), kid(g, 620, 44, dict(head=40, lean=-10), expr='happy', look=.9)),
     over=lambda g, t, d: [gtext(g, w, 1500, 300 + i * 120, 56, CREAMT, FONT_M, ease((t - i * .8) / .3), glow_r=10, track=.1) for i, w in enumerate(('PINE SAP', 'WET STONE', 'ELK · 3 MILES'))])
shot('p3_bacon', 'p3', 'And on Sunday', ('cabin_ext', {'time': 'morning'}), push=.02,
     act=lambda g, t, d: scent(g, 1330, 600, 300, 760, t, WARM, 3, .7), over=lambda g, t, d: hud(g, 'BACON', 1500, 300, 110, t - .5))
shot('p3_walt', 'p3', 'Two miles down', ('cabin_ext', {'time': 'morning'}), push=.015,
     act=lambda g, t, d: WALT.draw(g, 1100, 893, 58, pose=dict(arms=[[40, 60], [20, 20]]), face={'expr': 'neutral', 'look': -.4}, flip=True),
     over=lambda g, t, d: label(g, 'WALT  ·  30 YEARS ALONE', t))
def _fence(g, t, d):
    kid(g, 450, 40, dict(sit=.9, arms=[[50, 30], [30, 20]]), expr='smile', look=.6, y=830)
    bear(g, 230, t, 140, 'sit'); bear(g, 650, t, 60, 'stand4', cub=True, flip=False); bear(g, 760, t, 58, 'dig', cub=True, flip=False)
    WALT.draw(g, 1160, 893, 58, pose=dict(arms=[[70, 20], [20, 20]]), face={'expr': 'smug', 'look': -.6}, flip=True)
    g.set_source_rgb(*INK); g.set_line_width(5); g.move_to(1090, 893 - 165); g.line_to(1030, 893 - 170); g.stroke(); g.arc(1015, 893 - 170, 20, 0, 7); g.fill()
shot('p3_fence', 'p3', 'Every Sunday.', ('cabin_ext', {'time': 'morning'}), push=.012, act=_fence)
shot('p3_sheriff', 'p3', 'like a little sheriff', ('cabin_ext', {'time': 'morning'}), push=.04,
     act=lambda g, t, d: (kid(g, 450, 40, dict(sit=.9, arms=[[50, 30], [30, 20]]), expr='smug', look=.6, y=830)))
shot('p3_never', 'p3', 'Walt never calls', ('cabin_ext', {'time': 'morning'}), push=.02,
     act=lambda g, t, d: (WALT.draw(g, 1160, 893, 58, pose=dict(arms=[[10, 20], [-10, 10]]), face={'expr': 'neutral', 'look': .0}, flip=True)))
shot('p3_believe', 'p3', "Who'd believe me?", ('cabin_ext', {'time': 'morning'}), push=.03,
     act=lambda g, t, d: (WALT.draw(g, 1160, 893, 58, pose=dict(arms=[[60, 80], [-60, -80]]), face={'expr': 'grin', 'look': -.3}, flip=True)))
def _rocks(g, t, d):
    k = ease((t - .5) / .6)
    g.save(); g.translate(1010, GROUND - 6); g.rotate(-1.4 * k); g.scale(95, 62); g.arc(0, -.35, 1, math.pi, 0); g.restore(); g.set_source_rgb(*hx('#262634')); g.fill_preserve(); g.set_source_rgba(*hx('#f3c27a'), .8); g.set_line_width(5); g.stroke()
    if k > .5:
        r = random.Random(1)
        for i in range(24): g.set_source_rgb(*INK); g.arc(960 + r.uniform(-60, 60) + math.sin(t * 6 + i) * 4, GROUND - r.uniform(0, 10), 3, 0, 7); g.fill()
    kid(g, 880, 44, dict(lean=40, arms=[[120, 10], [100, 20]], legs=[[30, -40], [-10, -40]], hipY=-.3), expr='happy', look=.8)
    bear(g, 1350, t, 150, 'dig')
shot('p3_rocks', 'p3', 'Your days with', ('forest_day', {'season': 'summer'}), push=.02, act=_rocks)
def _dig(g, t, d):
    ph = math.sin(t * 8)
    kid(g, 760, 44, dict(sit=.6, lean=45, arms=[[130 + ph * 20, 20], [120 - ph * 20, 30]], head=20), expr='smile', look=.8)
    r = random.Random(2)
    for i in range(10): g.set_source_rgb(*hx('#5a4a4c')); g.arc(880 + r.uniform(-30, 80) + ph * 5, GROUND - 20 - r.uniform(0, 60) * abs(math.sin(t * 4 + i)), 6, 0, 7); g.fill()
    bear(g, 1250, t, 150, 'dig', rate=1.2)
shot('p3_dig', 'p3', 'You dig up roots', ('forest_day', {'season': 'summer'}), push=.015, act=_dig)
def _climb(g, t, d):
    y = 1000 - min(t, d) * 75
    CUB.draw(g, 1000, y - 330, 80, pose='stand', ph=t * 2, flip=False)
    KID.draw(g, 1040, y + 40, 66, pose=dict(arms=[[170 + 20 * math.sin(t * 6), 0], [170 - 20 * math.sin(t * 6), 0]], legs=[[40, -60], [-20, -30]], lean=-5), face={'expr': 'happy', 'look': .3}, flip=True)
shot('p3_climb', 'p3', 'You climb.', 'climb_tree', push=.0, pan=(0, -60), act=_climb, frame=False)
def _hands(g, t, d):
    g.translate(960, 540); g.scale(4.0, 4.0); g.translate(-880, -800)
    kid(g, 880, 44, dict(arms=[[100, 30], [80, 50]]), expr='neutral', look=.6)
shot('p3_hands', 'p3', 'Your hands get rough.', ('forest_day', {'season': 'summer'}), push=.03, act=_hands)
shot('p3_shoes', 'p3', 'You stop wearing', ('forest_day', {'season': 'summer'}), push=.01,
     act=lambda g, t, d: (walker(g, 600, 80, t, 44, who=KID_RAG, look=.5), [g.set_source_rgb(*INK), g.save(), g.translate(1450, GROUND - 6), g.rotate(.5), g.scale(28, 12), g.arc(0, 0, 1, 0, 7), g.restore(), g.fill()]))
shot('p3_take', 'p3', 'My take?', ('forest_day', {'season': 'summer'}), push=-.012, pan=(-30, 0),
     act=lambda g, t, d: (bear(g, 720, t, 150, 'run', speed=55, rate=.8), bear(g, 470, t, 66, 'run', speed=55, rate=1.1, cub=True), KID_RAG.draw(g, 220 + 55 * t, GROUND, 44, pose=run(t * 1.0), face={'expr': 'grin', 'look': .6})))
def _calendar(g, t, d):
    g.set_source_rgb(*hx('#e6dccb')); g.rectangle(710, 240, 500, 600); g.fill(); g.set_source_rgb(*hx('#c4563c')); g.rectangle(710, 240, 500, 130); g.fill()
    m = 'OCTOBER' if t < d * .5 else 'NOVEMBER'
    gtext(g, m, 960, 330, 64, (1, 1, 1), FONT_B, 1, glow_r=4)
    g.set_source_rgba(.2, .2, .25, .5)
    for i in range(30): g.rectangle(750 + (i % 7) * 64, 420 + (i // 7) * 80, 44, 44); g.fill()
    if t > d * .4:
        k = ease((t - d * .4) / .4); g.set_source_rgba(*hx('#e6dccb'), 1 - k); g.rectangle(710, 240 - k * 300, 500, 600); g.fill()
shot('p3_cal', 'p3', 'But the forest has', 'card', over=_calendar, push=.01)

# =========================== P4 ===========================
shot('p4_dig', 'p4', '@start', 'spruce_dig', push=.012, trans='flash',
     act=lambda g, t, d: (bear(g, 1240, t, 150, 'dig', rate=1.4, flip=True), bear(g, 1600, t, 66, 'stand4', cub=True, flip=True), kid(g, 1760, 42, {}, expr='smile', look=-.6, flip=True)),
     over=lambda g, t, d: label(g, 'NOVEMBER', t))
shot('p4_room', 'p4', 'Just big enough', 'den_inside', push=.02,
     act=lambda g, t, d: (bear(g, 1150, t, 190, 'sit'), bear(g, 1450, t, 80, 'sleep', cub=True), bear(g, 1620, t, 78, 'sleep', cub=True), kid(g, 720, 44, gsit(), expr='smile', look=.6)))
shot('p4_snow', 'p4', 'Then the snow comes.', ('winter_night', {}), push=.02)
shot('p4_off', 'p4', 'And the bears simply', 'den_inside', push=.01, tight=True,
     act=lambda g, t, d: (bear(g, 1150, t, 190, 'sleep', eye='closed' if t > .8 else 'open', rate=.08), bear(g, 1500, t, 80, 'sleep', cub=True, eye='closed'), kid(g, 720, 44, gsit(lean=-10), expr='o', look=.6)),
     over=lambda g, t, d: hud(g, 'OFF', 960, 300, 120, t - .8))
def _lab(g, t, d):
    BLACKBEAR.draw(g, 820, 905, 180, pose='sleep', eye='closed', ph=t * .05)
shot('p4_lab', 'p4', 'In 2011,', 'lab_den', push=.012, trans='glitch', act=_lab,
     over=lambda g, t, d: (label(g, 'ALASKA  ·  2011', t), heartbeat(g, t, 1510, 520, 300, 60, bpm=8, col=hx('#7fe0b0'))))
def _meta(g, t, d):
    gtext(g, 'METABOLISM', 960, 240, 60, TEAL, FONT_M, ease(t / .4), track=.14)
    k = 1 - .75 * ease((t - .4) / 1.4)
    bar(g, 460, 480, 1000, 80, k, ORANGE, 'HIBERNATING BLACK BEAR', None)
    hud(g, f'{int(round(k * 100))}%', 960, 800, 150, t, 'OF NORMAL', pop=False)
shot('p4_meta', 'p4', 'What they measured', 'card', over=_meta)
shot('p4_pause', 'p4', 'Their hearts sometimes', 'lab_den', push=.03, tight=True, act=_lab,
     over=lambda g, t, d: (heartbeat(g, t, 360, 300, 1200, 80, bpm=3, pause=True), hud(g, '20 SEC', 1500, 520, 110, t - .4, 'BETWEEN BEATS')))
shot('p4_months', 'p4', "For months, they", 'card', over=_card_none)
def _bones(g, t, d):
    gtext(g, 'AFTER ~6 MONTHS LYING STILL', 960, 230, 52, TEAL, FONT_M, ease(t / .4), track=.1)
    BEAR.draw(g, 560, 800, 170, pose='stand4'); gtext(g, 'STRONG', 560, 920, 60, ORANGE, FONT_B, ease((t - .5) / .3))
    if t > d * .45:
        k = ease((t - d * .45) / .4)
        g.set_source_rgba(*TEAL, k); g.rectangle(1150, 720, 420, 30); g.fill(); g.rectangle(1150, 640, 20, 110); g.fill()
        KID.draw(g, 1260, 715, 36, pose=dict(sit=0), face={'expr': 'tired', 'look': .3}, rot=math.pi / 2, alpha=k) if False else SCI.draw(g, 1240, 712, 40, face={'expr': 'tired'}, rot=math.pi / 2 * .98, alpha=k)
        gtext(g, 'WEAK', 1360, 920, 60, TEAL, FONT_B, k)
shot('p4_bones', 'p4', "And here's the part doctors", 'card', over=_bones)
shot('p4_wake', 'p4', 'And when the bears', ('spring_den', {}), push=.01,
     act=lambda g, t, d: bear(g, 1250, t, 150, 'walk', speed=30, rate=.35), over=lambda g, t, d: hud(g, '2–3 WEEKS', 520, 330, 100, t, 'TO GET BACK TO NORMAL'))
shot('p4_notbear', 'p4', 'But you are not', 'den_inside', push=.02, trans='glitch',
     act=lambda g, t, d: (den(g, t, 1150, 190, 50, rate=.06, expr='sleep' if t < d * .6 else 'tired')))
def _awake(g, t, d):
    bear(g, 1150, t, 190, 'sleep', eye='closed', rate=.06); bear(g, 1480, t, 80, 'sleep', cub=True, eye='closed')
    sh = math.sin(t * 30) * 2 if t < d * .5 else 0
    kid(g, 700 + sh, 44, gsit(arms=[[150, 60], [140, 60]]), expr='tired', look=.4, blink=blink_at(t, 2.5))
shot('p4_awake', 'p4', 'So every few days', 'den_inside', push=.025, act=_awake,
     over=lambda g, t, d: [gtext(g, w, 1500 + 0, 330 + i * 110, 62, CREAMT, FONT_B, ease((t - .6 - i * .7) / .3), glow_r=12) for i, w in enumerate(('COLD.', 'HUNGRY.', 'BORED.'))])
shot('p4_only', 'p4', "You're the only one", 'den_inside', push=-.02,
     act=lambda g, t, d: (bear(g, 1150, t, 190, 'sleep', eye='closed', rate=.06), bear(g, 1480, t, 80, 'sleep', cub=True, eye='closed'), bear(g, 1650, t, 76, 'sleep', cub=True, eye='closed'), kid(g, 700, 44, gsit(), expr='neutral', look=-.3, blink=blink_at(t))))
def _nuts(g, t, d):
    kid(g, 720, 44, gsit( arms=[[75, 95], [20, 20]], head=10), expr='smile', look=.4)
    for i in range(5): g.set_source_rgb(*hx('#a8794a')); g.arc(790 + i * 12, GROUND - 6, 5, 0, 7); g.fill()
shot('p4_nuts', 'p4', 'You nibble', 'den_inside', push=.02, act=_nuts)
shot('p4_curl', 'p4', 'and you curl back', 'den_inside', push=.01,
     act=lambda g, t, d: (den(g, t, 1100, 190, 50, rate=.06)))
def _hosp(g, t, d):
    SCI.draw(g, 560, 749, 44, face={'expr': 'tired', 'look': .3}, rot=math.pi / 2 * .98)
    DOCTOR.draw(g, 1050, 930, 56, pose=dict(arms=[[60, 60], [10, 10]]), face={'expr': 'neutral', 'look': -.6}, flip=True)
shot('p4_take', 'p4', "Here's what I find", 'hospital', push=.012, act=_hosp, over=lambda g, t, d: heartbeat(g, t, 1416, 640, 218, 50, bpm=60, col=hx('#7fe0b0')))
shot('p4_study', 'p4', "That's why scientists", 'lab_den', push=.015,
     act=lambda g, t, d: (_lab(g, t, d), SCI.draw(g, 1480, 930, 56, pose=dict(arms=[[80, 30], [30, 20]]), face={'expr': 'smile', 'look': -.6}, flip=True)))

# =========================== P5 ===========================
shot('p5_q', 'p5', '@start', 'card', trans='glitch',
     over=lambda g, t, d: (gtext(g, 'CAN A HUMAN HIBERNATE?', 960, 430, 80, TEAL, FONT_B, ease(t / .4)), gtext(g, 'OFFICIALLY: NO', 960, 620, 110, ORANGE, FONT_B, ease((t - 1.6) / .3))))
def _bbq(g, t, d):
    UCHI.draw(g, 900, GROUND - 60, 56, pose=walk(t * 1.4), face={'expr': 'happy', 'look': .3})
shot('p5_japan', 'p5', 'But in 2006,', ('rokko', {'night': False}), push=.012, act=lambda g, t, d: UCHI.draw(g, 700 + t * 50, 860, 50, pose=walk(t * 1.4), face={'expr': 'happy', 'look': .4}),
     over=lambda g, t, d: label(g, 'MOUNT ROKKO, NEAR KOBE  ·  2006', t))
shot('p5_down', 'p5', 'On the way down,', ('rokko', {'night': True}), push=.02,
     act=lambda g, t, d: UCHI.draw(g, 900, 880 + 40 * ease((t - .8) / .5), 50, pose=(walk(t * 1.4) if t < .8 else dict(arms=[[150, 0], [-150, 0]], legs=[[60, 0], [-40, 0]])), face={'expr': 'surprised' if t > .6 else 'neutral', 'look': .4}, rot=ease((t - .8) / .5) * math.pi / 2))
shot('p5_lie', 'p5', 'and blacked out', ('rokko', {'night': True}), push=-.01,
     act=lambda g, t, d: UCHI.draw(g, 900, 930, 50, pose=dict(arms=[[100, 0], [80, 0]]), face={'expr': 'sleep'}, rot=math.pi / 2 + .1))
shot('p5_found', 'p5', 'He was found', ('rokko', {'night': False}), push=.015,
     act=lambda g, t, d: UCHI.draw(g, 900, 930, 50, pose=dict(arms=[[100, 0], [80, 0]]), face={'expr': 'sleep'}, rot=math.pi / 2 + .1),
     over=lambda g, t, d: hud(g, '24 DAYS', 1450, 330, 120, t, 'LATER'))
def _temp(g, t, d):
    gtext(g, 'BODY TEMPERATURE', 960, 220, 56, TEAL, FONT_M, ease(t / .4), track=.12)
    for x, v, lab, col in ((620, .95, '37°C · NORMAL', TEAL), (1300, .45, '22°C / 71°F', ORANGE)):
        g.set_source_rgba(*col, .2); g.rectangle(x - 30, 320, 60, 500); g.fill(); g.arc(x, 860, 60, 0, 7); g.fill()
        k = v * ease((t - (.3 if col is TEAL else .9)) / .8)
        g.set_source_rgba(*col, 1); g.rectangle(x - 20, 820 - 480 * k, 40, 480 * k); g.fill(); g.arc(x, 860, 48, 0, 7); g.fill()
        gtext(g, lab, x, 990, 52, col, FONT_B, ease((t - .5) / .3))
shot('p5_temp', 'p5', 'His body temperature', 'card', over=_temp)
shot('p5_pulse', 'p5', 'His pulse was almost', 'hospital', push=.02, tight=True,
     act=lambda g, t, d: UCHI.draw(g, 560, 749, 44, face={'expr': 'sleep'}, rot=math.pi / 2 * .98),
     over=lambda g, t, d: heartbeat(g, t, 360, 300, 1200, 70, bpm=12))
shot('p5_recover', 'p5', 'But he recovered,', 'hospital', push=.012,
     act=lambda g, t, d: (UCHI.draw(g, 760, 930, 56, pose=dict(arms=[[30, 20], [150, 20]]), face={'expr': 'happy', 'look': .4}), DOCTOR.draw(g, 1100, 930, 56, pose=dict(arms=[[60, 20], [10, 10]]), face={'expr': 'smile', 'look': -.5}, flip=True)))
shot('p5_state', 'p5', 'His doctors said', 'hospital', push=.02,
     act=lambda g, t, d: DOCTOR.draw(g, 1000, 930, 56, pose=dict(arms=[[80, 60], [10, 10]]), face={'expr': 'neutral', 'look': -.3}, flip=True),
     over=lambda g, t, d: gtext(g, '"SIMILAR TO HIBERNATION"', 960, 300, 70, ORANGE, FONT_B, ease((t - .5) / .4)))
shot('p5_take', 'p5', "Here's my honest take.", ('rokko', {'night': True}), push=-.012, pan=(20, 0),
     over=lambda g, t, d: gtext(g, 'LUCKY.', 960, 520, 150, ORANGE, FONT_B, ease((t - 2.2) / .4)))
shot('p5_space', 'p5', 'But stories like', 'space', push=.015, trans='glitch',
     act=lambda g, t, d: [SCI.draw(g, x - 80, 870, 34, face={'expr': 'sleep'}, rot=math.pi / 2 * .98) for x in (420, 960, 1500)],
     over=lambda g, t, d: label(g, 'NEXT STOP: MARS?', t))
shot('p5_agency', 'p5', 'Space agencies', 'space', push=.03,
     act=lambda g, t, d: [SCI.draw(g, x - 80, 870, 34, face={'expr': 'sleep'}, rot=math.pi / 2 * .98) for x in (420, 960, 1500)])
shot('p5_boring', 'p5', 'For now,', ('winter_night', {}), push=.012, trans='flash')
shot('p5_boring2', 'p5', 'And in your den,', 'den_inside', push=.02,
     act=lambda g, t, d: (bear(g, 1150, t, 190, 'sleep', eye='closed', rate=.06), kid(g, 700, 44, gsit(head=-10), expr='tired', look=.0, blink=blink_at(t, 2))))

# =========================== P6 ===========================
shot('p6_q', 'p6', '@start', 'card', trans='glitch',
     over=lambda g, t, d: (gtext(g, 'HAS IT EVER', 960, 430, 70, TEAL, FONT_M, ease(t / .4), track=.14), gtext(g, 'REALLY HAPPENED?', 960, 580, 110, ORANGE, FONT_B, ease((t - .4) / .4))))
shot('p6_forest', 'p6', 'It comes from', 'old_forest', push=.012, over=lambda g, t, d: label(g, 'LITHUANIA  ·  1660s', t))
def _hunters(g, t, d):
    for i, x in enumerate((300, 470)): HUNTER.draw(g, x + t * 40, GROUND, 58, pose=walk(t * 1.3 + i * .3), face={'expr': 'surprised' if t > d * .5 else 'neutral', 'look': .5})
    bear(g, 1250, t, 70, 'stand4', cub=True, flip=True); bear(g, 1450, t, 66, 'stand4', cub=True, flip=True)
    JOZEF.draw(g, 1050, GROUND, 46, pose=crawl(t * .3), face={'expr': 'o', 'look': -.6}, flip=True)
shot('p6_hunt', 'p6', 'Hunters chasing', 'old_forest', push=.015, act=_hunters)
shot('p6_boy', 'p6', 'He was about', 'old_forest', push=.04,
     act=lambda g, t, d: (g.translate(960, 540), g.scale(2.2, 2.2), g.translate(-1050, -760), JOZEF.draw(g, 1050, GROUND, 46, pose=crawl(t * .4), face={'expr': 'neutral', 'look': -.6}, flip=True)),
     over=lambda g, t, d: hud(g, '~8 YEARS OLD', 1500, 280, 80, t))
def _court(g, t, d, name=False):
    QUEEN.draw(g, 1550, 930, 58, face={'expr': 'surprised' if not name else 'smile', 'look': -.6}, flip=True)
    COURT.draw(g, 1250, 930, 56, face={'expr': 'o', 'look': -.6}, flip=True)
    JOZEF.draw(g, 760, 930, 46, pose=crawl(t * .3) if not name else dict(), face={'expr': 'neutral', 'look': .6})
shot('p6_court', 'p6', 'He was taken to', 'court', push=.012, act=_court, over=lambda g, t, d: label(g, 'WARSAW  ·  ROYAL COURT', t))
shot('p6_name', 'p6', 'He was baptized', 'court', push=.02, act=lambda g, t, d: _court(g, t, d, True),
     over=lambda g, t, d: (hud(g, 'JÓZEF', 760, 330, 110, t), gtext(g, '"THE LITTLE BEAR"', 760, 470, 52, CREAMT, FONT_M, ease((t - 1.8) / .3), glow_r=8)))
def _lesson(g, t, d):
    TEACHER.draw(g, 1250, 930, 56, pose=dict(arms=[[90, 40], [10, 10]]), face={'expr': 'neutral', 'look': -.5}, flip=True)
    JOZEF.draw(g, 820, 930, 46, pose=dict(sit=.0), face={'expr': 'o' if int(t * 2) % 2 else 'neutral', 'look': .4})
shot('p6_lesson', 'p6', 'After six months', 'court', push=.02, act=_lesson, over=lambda g, t, d: hud(g, '6 MONTHS', 520, 300, 100, t, 'OF LESSONS'))
shot('p6_sounds', 'p6', 'He made bear-like', 'court', push=.03, act=lambda g, t, d: (JOZEF.draw(g, 820, 930, 46, pose=crawl(t * .5), face={'expr': 'grin', 'look': .6}), COURT.draw(g, 1300, 930, 56, face={'expr': 'surprised', 'look': -.6}, flip=True)))
shot('p6_kitchen', 'p6', 'Later, he worked', 'kitchen', push=.015,
     act=lambda g, t, d: JOZEF.draw(g, 760, 930, 50, pose=dict(arms=[[100, 30], [90, 30]]), face={'expr': 'neutral', 'look': .6}))
shot('p6_slip', 'p6', 'And according to', 'kitchen', push=.05,
     act=lambda g, t, d: JOZEF.draw(g, 960 - t * 30, 930, 50, pose=walk(t), face={'expr': 'smile', 'look': .2}, flip=False))
shot('p6_slip2', 'p6', 'to meet the bears.', 'old_forest', push=.012, trans='flash',
     act=lambda g, t, d: (JOZEF.draw(g, 500 + t * 60, GROUND, 50, pose=walk(t * 1.2), face={'expr': 'smile', 'look': .6}), bear(g, 1350, t, 150, 'stand4', flip=True)))
def _sources(g, t, d):
    gtext(g, 'WHERE THE STORY COMES FROM', 960, 230, 52, TEAL, FONT_M, ease(t / .4), track=.1)
    for i, w in enumerate(('SECONDHAND LETTERS', 'RUMORS', 'BELIEFS OF THE TIME')):
        a = ease((t - .4 - i * .5) / .3); y = 420 + i * 160
        g.set_source_rgba(*TEAL, .15 * a); g.rectangle(560, y - 70, 800, 100); g.fill()
        gtext(g, w, 960, y, 56, CREAMT, FONT_B, a, glow_r=8)
shot('p6_take', 'p6', 'So, was he', 'card', over=_sources)
shot('p6_alone', 'p6', 'More likely,', 'old_forest', push=-.01, act=lambda g, t, d: JOZEF.draw(g, 960, GROUND, 46, pose=gsit(lean=15), face={'expr': 'sad', 'look': .0}))
shot('p6_true', 'p6', 'But one part', 'court', push=.02, act=lambda g, t, d: JOZEF.draw(g, 900, 930, 46, pose=dict(), face={'expr': 'sad', 'look': .7}))

# =========================== P7 ===========================
def _seasons(g, t, d):
    pass
shot('p7_spring', 'p7', '@start', 'meadow_spring', push=.0, pan=(30, 0), trans='flash',
     act=lambda g, t, d: (bear(g, 1200, t, 150, 'walk', speed=50), bear(g, 960, t, 80, 'walk', speed=50, cub=True), walker(g, 650, 50, t, 46, who=KID_RAG)))
shot('p7_summer', 'p7', 'Another winter.', ('winter_night', {'den': True}), push=.02,
     act=lambda g, t, d: (bear(g, 900, t, 160, 'walk', speed=40), kid(g, 600 + t * 40, 46, walk(t * 1.4), who=KID_RAG)))
shot('p7_age', 'p7', "You're six now.", 'meadow_spring', push=.02,
     act=lambda g, t, d: kid(g, 900, 50, {}, who=KID_RAG, expr='smile', look=.4),
     over=lambda g, t, d: hud(g, 'AGE 6' if t < d * .5 else 'AGE 7', 1450, 330, 110, t if t < d * .5 else t - d * .5))
shot('p7_june', 'p7', 'And then, one', 'meadow_spring', push=.012, over=lambda g, t, d: label(g, 'JUNE', t),
     act=lambda g, t, d: (bear(g, 1300, t, 170, 'stand4', flip=True), bear(g, 900, t, 95, 'stand4', cub=True), bear(g, 760, t, 92, 'dig', cub=True), kid(g, 560, 52, {}, who=KID_RAG, expr='smile', look=.5)))
def _cubcard(g, t, d):
    gtext(g, 'GRIZZLY CUBS STAY WITH MOM', 960, 230, 52, TEAL, FONT_M, ease(t / .4), track=.1)
    for i in range(3):
        k = ease((t - .4 - i * .5) / .3) * (.5 if i == 2 else 1)
        g.set_source_rgba(*ORANGE, .95); g.rectangle(460, 430 + i * 140, 1000 * k, 90); g.fill()
        gtext(g, f'YEAR {i + 1}', 420, 500 + i * 140, 40, TEAL, FONT_M, ease((t - .4 - i * .5) / .3), align='right', glow_r=4)
    hud(g, '~2.5 YEARS', 960, 960, 90, t - 1.8, pop=False)
shot('p7_card', 'p7', 'Grizzly cubs usually', 'card', over=_cubcard)
shot('p7_chase0', 'p7', 'Then she chases', 'meadow_spring', push=.0, shake=3,
     act=lambda g, t, d: (bear(g, 1250, t, 170, 'huff', flip=True), bear(g, 900, t, 95, 'run', speed=-200, cub=True, flip=True, rate=1.6)))
def _solo(g, t, d):
    gtext(g, 'WOLVES', 520, 260, 64, TEAL, FONT_B, ease(t / .3)); gtext(g, 'BEARS', 1400, 260, 64, ORANGE, FONT_B, ease((t - .6) / .3))
    gtext(g, 'LIVE IN PACKS', 520, 330, 34, TEAL, FONT_M, ease(t / .3), glow_r=4, track=.1); gtext(g, 'LIVE ALONE', 1400, 330, 34, ORANGE, FONT_M, ease((t - .6) / .3), glow_r=4, track=.1)
    figure_row(g, 6, 300, 650, 85, 40, TEAL, a=ease(t / .3)); BEAR.draw(g, 1400, 720, 140, pose='walk', ph=t * .5)
shot('p7_solo', 'p7', 'And unlike wolves,', 'card', over=_solo)
shot('p7_huff', 'p7', 'She huffs.', 'meadow_spring', push=.06, shake=4, tight=[(0, -0.1)],
     act=lambda g, t, d: (g.translate(960, 540), g.scale(1.5, 1.5), g.translate(-1150, -720), bear(g, 1250, t, 170, 'huff' if int(t * 3) % 2 == 0 else 'stand4', flip=True), bear(g, 820, t, 95, 'run', speed=-260, cub=True, flip=True, rate=1.8)))
shot('p7_look', 'p7', 'Then she looks', 'meadow_spring', push=.08,
     act=lambda g, t, d: (g.translate(960, 540), g.scale(2.4, 2.4), g.translate(-1200, -760), bear(g, 1250, 0, 170, 'stand4', flip=True)))
shot('p7_you', 'p7', 'at you.', 'meadow_spring', push=.06,
     act=lambda g, t, d: (kid(g, 620, 52, {}, who=KID_RAG, expr='surprised', look=.6)), off=.2)
shot('p7_run', 'p7', 'You run too.', 'meadow_spring', push=-.01, pan=(-80, 0),
     act=lambda g, t, d: KID_RAG.draw(g, 1300 - t * 260, GROUND, 50, pose=run(t * 1.8), face={'expr': 'sad', 'look': -.6}, flip=True))
def _expiry(g, t, d):
    gtext(g, 'A WOLF PACK', 520, 300, 60, TEAL, FONT_B, ease(t / .3)); gtext(g, 'FAMILY FOR LIFE', 520, 380, 40, TEAL, FONT_M, ease(t / .3), glow_r=4, track=.1)
    gtext(g, 'A BEAR FAMILY', 1400, 300, 60, ORANGE, FONT_B, ease((t - .8) / .3)); gtext(g, 'EXPIRY DATE', 1400, 380, 40, ORANGE, FONT_M, ease((t - .8) / .3), glow_r=4, track=.1)
    g.set_source_rgba(*ORANGE, ease((t - 1.2) / .3)); g.set_line_width(8); g.rectangle(1180, 520, 440, 300); g.stroke()
    gtext(g, 'BEST BEFORE', 1400, 620, 44, ORANGE, FONT_M, ease((t - 1.2) / .3), glow_r=4); gtext(g, 'AGE 2.5', 1400, 740, 90, ORANGE, FONT_B, ease((t - 1.4) / .3))
    figure_row(g, 6, 300, 760, 85, 40, TEAL, a=ease(t / .3))
shot('p7_take', 'p7', 'This is where I think', 'card', over=_expiry, trans='glitch')
shot('p7_alone', 'p7', "For the first time,", ('forest_day', {'season': 'autumn'}), push=-.015,
     act=lambda g, t, d: kid(g, 960, 46, gsit(arms=[[75, 55], [65, 45]], lean=18, head=-15), who=KID_RAG, expr='sad', look=.0, blink=blink_at(t)))
def _speed(g, t, d):
    gtext(g, 'TOP SPEED', 960, 230, 56, TEAL, FONT_M, ease(t / .4), track=.14)
    bar(g, 460, 430, 1000, 70, min(1, t / 1.0), ORANGE, 'GRIZZLY', '35 MPH')
    bar(g, 460, 640, 1000, 70, .3 * min(1, t / 1.0), TEAL, 'A 7-YEAR-OLD KID', '~10 MPH')
shot('p7_speed', 'p7', 'A grizzly can run', 'card', over=_speed)
shot('p7_bacon', 'p7', 'So you go where', ('cabin_ext', {'time': 'winter'}), push=.012,
     act=lambda g, t, d: (scent(g, 1330, 600, 400, 760, t, WARM, 3, .7), walker(g, 200, 70, t, 46, who=KID_RAG, look=.5)))
shot('p7_walt', 'p7', 'Well. Look who', ('cabin_ext', {'time': 'winter'}), push=.025,
     act=lambda g, t, d: (WALT.draw(g, 1050, 893, 58, pose=dict(arms=[[40, 60], [20, 20]]), face={'expr': 'smug', 'look': -.6}, flip=True), kid(g, 760, 46, {}, who=KID_RAG, expr='neutral', look=.6)))
def _stool(g, x, u):
    y = GROUND - .95 * u + 2
    g.set_source_rgb(*hx('#3a2a28')); g.rectangle(x - 34, y, 68, 12); g.fill(); g.rectangle(x - 28, y, 9, GROUND - y); g.fill(); g.rectangle(x + 19, y, 9, GROUND - y); g.fill()

def _inside(g, t, d, plate=True):
    _stool(g, 780, 46); _stool(g, 1210, 58)
    KID_RAG.draw(g, 780, 930, 46, pose=dict(sit=.9, arms=[[110, 40], [100, 50]]), face={'expr': 'happy' if plate else 'tired', 'look': .4})
    sh = 930 - 46 * (.95 + 1.25) + 4   # shoulder line
    g.set_source_rgba(*hx('#7a8aa6'), .95); g.move_to(790, sh - 4); g.curve_to(770, sh - 8, 756, sh, 750, sh + 14); g.line_to(738, sh + 66); g.curve_to(760, sh + 72, 780, sh + 70, 792, sh + 62); g.close_path(); g.fill()
    WALT.draw(g, 1210, 930, 58, pose=dict(sit=.9, arms=[[60, 20], [10, 30]]), face={'expr': 'smile', 'look': -.5}, flip=True)
shot('p7_blanket', 'p7', 'Walt gives you', 'cabin_int', push=.015, act=_inside)
shot('p7_stay', 'p7', 'You can stay till', 'cabin_int', push=.03,
     act=lambda g, t, d: _inside(g, t, d))

# =========================== P8 ===========================
shot('p8_night', 'p8', '@start', ('cabin_ext', {'time': 'night'}), push=.012, trans='fade')
shot('p8_claws', 'p8', 'Claws on the porch.', ('cabin_ext', {'time': 'night'}), push=.06,
     act=lambda g, t, d: bear(g, 1400 + t * 20, t, 140, 'walk', rate=.5, y=893))
shot('p8_her', 'p8', "It's her.", ('cabin_ext', {'time': 'night'}), push=.02,
     act=lambda g, t, d: (bear(g, 1500, t, 150, 'sniff', y=905), kid(g, 1100, 40, {}, who=KID_RAG, expr='surprised', look=.6, y=905)))
shot('p8_trash', 'p8', "Now she's sniffing", ('cabin_ext', {'time': 'night'}), push=.03,
     act=lambda g, t, d: (bear(g, 1520, t, 150, 'dig', y=905, rate=1.2), [g.set_source_rgb(*hx('#454a56')), g.save(), g.translate(1640, 893), g.rotate(1.3), g.rectangle(-40, -80, 60, 80), g.restore(), g.fill()]))
def _fedcard(g, t, d):
    gtext(g, 'WILDLIFE MANAGERS SAY', 960, 300, 52, TEAL, FONT_M, ease(t / .4), track=.1)
    gtext(g, '"A FED BEAR', 960, 480, 110, ORANGE, FONT_B, ease((t - .5) / .4))
    gtext(g, 'IS A DEAD BEAR."', 960, 620, 110, ORANGE, FONT_B, ease((t - 1.0) / .4))
shot('p8_rule', 'p8', 'Here is a hard', 'card', over=_fedcard, trans='glitch')
def _again(g, t, d):
    for i in range(3):
        a = ease((t - i * .6) / .3) * (1 - .25 * i)
        BEAR.draw(g, 400 + i * 520, 760, 120, pose='walk', ph=t * .5, alpha=max(.01, a))
    gtext(g, 'AGAIN.   AND AGAIN.', 960, 940, 60, TEAL, FONT_B, ease((t - 1.0) / .3))
shot('p8_again', 'p8', 'A bear that learns', 'card', over=_again)
shot('p8_moved', 'p8', 'And many of those', ('cabin_ext', {'time': 'night'}), push=-.012,
     act=lambda g, t, d: bear(g, 1500, t, 150, 'walk', speed=-90, flip=True, y=905, rate=.5))
shot('p8_truck', 'p8', 'The next morning,', 'forest_edge', push=.012, trans='flash',
     act=lambda g, t, d: MAYA.draw(g, 900, 930, 56, pose=walk(t * 1.2), face={'expr': 'neutral', 'look': .4}))
shot('p8_maya', 'p8', "Walt. We've", 'forest_edge', push=.02,
     act=lambda g, t, d: (MAYA.draw(g, 560, 930, 56, pose=dict(arms=[[60, 40], [10, 10]]), face={'expr': 'neutral', 'look': .5}), WALT.draw(g, 940, 930, 58, face={'expr': 'neutral', 'look': -.5}, flip=True), kid(g, 780, 46, {}, who=KID_RAG, expr='neutral', look=-.5, flip=True)))
shot('p8_protect', 'p8', 'If she keeps', 'forest_edge', push=.05,
     act=lambda g, t, d: (MAYA.draw(g, 850, 930, 56, pose=dict(arms=[[20, 20], [10, 10]]), face={'expr': 'sad', 'look': .6})))
def _choice(g, t, d):
    gtext(g, 'YOUR CHOICE', 960, 220, 60, CREAMT, FONT_B, ease(t / .4), track=.14)
    kid(g, 720, 50, {}, who=KID_RAG, expr='neutral', look=-.8 if int(t / 1.6) % 2 == 0 else .8)
shot('p8_choice', 'p8', "So here's your choice.", 'forest_edge', push=.015, act=_choice, tight=None)
shot('p8_forest', 'p8', 'You could slip', 'forest_edge', push=.02, pan=(-60, 0),
     act=lambda g, t, d: kid(g, 760, 50, walk(t * 1.2), who=KID_RAG, expr='neutral', look=-.6, flip=True), over=lambda g, t, d: gtext(g, 'GO BACK', 480, 300, 80, ORANGE, FONT_B, ease(t / .3)))
shot('p8_stayhum', 'p8', 'Or you could stay', 'forest_edge', push=.02, pan=(60, 0),
     act=lambda g, t, d: kid(g, 700, 50, walk(t * 1.2), who=KID_RAG, expr='neutral', look=.6), over=lambda g, t, d: gtext(g, 'STAY', 1460, 300, 80, TEAL, FONT_B, ease(t / .3)))
def _scales(g, t, d):
    gtext(g, 'STAY', 560, 330, 80, TEAL, FONT_B, ease(t / .3)); gtext(g, 'SHE FORGETS YOU', 560, 430, 44, TEAL, FONT_M, ease((t - .3) / .3), glow_r=4, track=.08)
    gtext(g, 'GO BACK', 1360, 330, 80, ORANGE, FONT_B, ease((t - 1.6) / .3)); gtext(g, 'SHE MIGHT NOT SURVIVE', 1360, 430, 44, ORANGE, FONT_M, ease((t - 1.9) / .3), glow_r=4, track=.08)
    BEAR.draw(g, 1360, 820, 120, pose='walk', ph=t * .3, alpha=max(.01, ease((t - 1.9) / .4) * .9))
    KID_RAG.draw(g, 560, 820, 44, face={'expr': 'sad', 'look': .6}, alpha=max(.01, ease((t - .3) / .4)))
shot('p8_cost', 'p8', 'Staying means', 'card', over=_scales)
shot('p8_long', 'p8', 'You look at the forest', 'forest_edge', push=.02,
     act=lambda g, t, d: kid(g, 760, 50, {}, who=KID_RAG, expr='sad', look=-.9, flip=True, blink=blink_at(t, 3.5)))
def _hand(g, t, d):
    k = ease((t - .5) / 1.5)
    MAYA.draw(g, 900, 930, 56, pose=dict(arms=[[20, 10], [70 - 20 * k, 10]]), face={'expr': 'smile', 'look': -.5}, flip=True)
    KID_RAG.draw(g, 600 + 120 * k, 930, 46, pose=dict(arms=[[20, 10], [40 + 30 * k, 10]]), face={'expr': 'neutral', 'look': .6})
shot('p8_hand', 'p8', "Then you take Maya's", 'forest_edge', push=.025, act=_hand)

# =========================== P9 ===========================
shot('p9_town', 'p9', '@start', ('town', {'time': 'day'}), push=.0, shake=2, trans='flash',
     act=lambda g, t, d: kid(g, 760, 46, {}, expr='surprised', look=.6),
     over=lambda g, t, d: [gtext(g, w, 1300 + i * 160, 330 + i * 120, 70, CREAMT, FONT_B, ease((t - i * .5) / .2)) for i, w in enumerate(('SLAM!', 'VROOM!'))])
shot('p9_smell', 'p9', 'Everyone smells like', ('town', {'time': 'day'}), push=.02,
     act=lambda g, t, d: (kid(g, 760, 46, dict(head=40, lean=-8), expr='o', look=.7), scent(g, 1500, 700, 860, 760, t, hx('#bcd8f0'), 3)))
shot('p9_teacher', 'p9', 'You sniff your teacher.', 'classroom', push=.02,
     act=lambda g, t, d: (TEACHER.draw(g, 1150, 930, 56, face={'expr': 'surprised' if t > d * .5 else 'neutral', 'look': -.6}, flip=True), kid(g, 980, 44, dict(lean=-15, head=30), expr='o', look=.8)))
def _novcal(g, t, d):
    k = ease(t / .6); x0, y0 = 960 - 300, 170 + (1 - k) * 40
    g.set_source_rgba(0, 0, 0, .35); g.rectangle(x0 + 14, y0 + 18, 600, 700); g.fill()
    g.set_source_rgb(*hx('#bdb4a6')); g.rectangle(x0, y0, 600, 700); g.fill(); g.set_source_rgb(*hx('#c4563c')); g.rectangle(x0, y0, 600, 150); g.fill()
    gtext(g, 'NOVEMBER', 960, y0 + 100, 72, (1, 1, 1), FONT_B, 1, glow_r=4)
    for i in range(30):
        cx, cy = x0 + 50 + (i % 7) * 76, y0 + 200 + (i // 7) * 96
        g.set_source_rgba(.2, .2, .25, .45); g.rectangle(cx, cy, 52, 52); g.fill()
    a = ease((t - .9) / .5)
    if a > 0:
        g.set_source_rgba(*WARM, a); g.set_line_width(11); g.save(); g.translate(x0 + 50 + 3 * 76 + 26, y0 + 200 + 26); g.scale(48, 42); g.arc(0, 0, 1, 0, 7 * a); g.restore(); g.stroke()
shot('p9_bed', 'p9', 'You sleep under the bed,', 'bedroom', push=.015,
     act=lambda g, t, d: kid_lie(g, 1000, u=40, y=GROUND - 4))
shot('p9_nov', 'p9', 'And every November,', 'bedroom', push=.05,
     act=lambda g, t, d: _novcal(g, t, d), frame=False)
shot('p9_learn', 'p9', 'But you learn.', 'classroom', push=.012,
     act=lambda g, t, d: (_stool(g, 620, 44), kid(g, 620, 44, dict(sit=.9, arms=[[110, 40], [90, 40]]), expr='smile', look=.6), TEACHER.draw(g, 1300, 930, 56, face={'expr': 'smile', 'look': -.6}, flip=True)))
shot('p9_doc', 'p9', 'A doctor once asked', 'hospital', push=.02,
     act=lambda g, t, d: (DOCTOR.draw(g, 1150, 930, 56, pose=dict(arms=[[60, 40], [10, 10]]), face={'expr': 'smile', 'look': -.6}, flip=True), kid(g, 800, 44, dict(sit=.9), expr='neutral', look=.6, y=802)))
shot('p9_baconw', 'p9', 'Bacon.', 'hospital', push=.06,
     act=lambda g, t, d: (kid(g, 800, 44, dict(sit=.9), expr='grin', look=.6, y=802)),
     over=lambda g, t, d: hud(g, 'BACON.', 1450, 330, 120, t))
shot('p9_laugh', 'p9', 'Walt still laughs', 'cabin_int', push=.02,
     act=lambda g, t, d: WALT.draw(g, 1000, 930 - 8 * abs(math.sin(t * 9)), 58, pose=dict(arms=[[60, 80], [-60, -80]]), face={'expr': 'happy', 'look': .0}))
shot('p9_drive', 'p9', 'Some Sundays,', ('forest_day', {'season': 'summer'}), push=.0, pan=(-40, 0),
     act=lambda g, t, d: [g.set_source_rgb(*hx('#2c3040')), g.rectangle(700 + t * 70, 850, 300, 75), g.fill(), g.rectangle(780 + t * 70, 805, 150, 55), g.fill(), g.set_source_rgb(*INK), g.arc(760 + t * 70, 930, 26, 0, 7), g.fill(), g.arc(940 + t * 70, 930, 26, 0, 7), g.fill()])
shot('p9_slope', 'p9', 'Far away,', 'green_slope', push=.02,
     act=lambda g, t, d: (bear(g, 980, t, 38, 'dig', y=700, rate=1.0), bear(g, 1080, t, 18, 'walk', cub=True, y=702), bear(g, 1130, t, 17, 'stand4', cub=True, y=703),
                          kid(g, 600, 46, {}, expr='smile', look=.6), WALT.draw(g, 420, 930, 58, face={'expr': 'smile', 'look': .5})))
shot('p9_noup', 'p9', "She doesn't look up.", 'green_slope', push=.06,
     act=lambda g, t, d: (g.translate(960, 540), g.scale(3, 3), g.translate(-1060, -690), bear(g, 980, t, 38, 'dig', y=700, rate=1.0), bear(g, 1080, t, 18, 'walk', cub=True, y=702), bear(g, 1130, t, 17, 'stand4', cub=True, y=703)))
shot('p9_right', 'p9', "And that's how", 'green_slope', push=.03,
     act=lambda g, t, d: (g.translate(960, 540), g.scale(2.0, 2.0), g.translate(-600, -760), kid(g, 600, 46, {}, expr='smile', look=.6, blink=blink_at(t))))
shot('p9_bye', 'p9', 'Bye, Mom.', 'green_slope', push=.02,
     act=lambda g, t, d: kid(g, 900, 46, dict(arms=[[95 + 8 * math.sin(t * 8), 70 + 18 * math.sin(t * 8)], [10, 10]]), expr='smile', look=.6))
def _final(g, t, d):
    gtext(g, 'WOLVES', 560, 360, 110, TEAL, FONT_B, ease(t / .4)); gtext(g, 'OR', 960, 360, 60, CREAMT, FONT_M, ease((t - .3) / .3), glow_r=6)
    gtext(g, 'BEARS?', 1360, 360, 110, ORANGE, FONT_B, ease((t - .6) / .4))
    figure_row(g, 5, 380, 700, 90, 40, TEAL, a=ease(t / .4)); BEAR.draw(g, 1360, 760, 140, pose='walk', ph=t * .4)
shot('p9_final', 'p9', "Here's my final", 'card', over=_final, trans='glitch')
shot('p9_comments', 'p9', 'So what about you?', 'card', over=lambda g, t, d: (_final(g, 5, d), gtext(g, 'TELL ME IN THE COMMENTS', 960, 960, 56, CREAMT, FONT_B, ease((t - .6) / .3), track=.08)))
def _cold(g, t, d):
    pass
shot('p9_colder', 'p9', 'And next time...', ('winter_night', {'den': False, 'blizzard': True}), push=.025, trans='flash',
     over=lambda g, t, d: gtext(g, 'NEXT TIME: MUCH, MUCH COLDER', 960, 540, 64, CREAMT, FONT_B, ease((t - 1.5) / .5), track=.06))

SHOTS = S


# ---------- framing overrides (zmax = how close auto-framing may go) ----------
for _n, _z in {'p8_claws': 2.2, 'p9_bye': 2.2, 'h_face': 3.0, 'h_maya': 2.0, 'h_sniff': 2.4, 'p3_sheriff': 2.4, 'p3_never': 1.9, 'p4_nuts': 2.6,
               'p7_stay': 1.7, 'p8_protect': 2.0, 'p9_baconw': 2.4}.items():
    if _n in [x.name for x in S]: S[[x.name for x in S].index(_n)].zmax = _z
