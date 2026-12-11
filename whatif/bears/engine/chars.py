"""Silhouette characters for cairo: Stick (stickman in a hoodie) and Bear.
Port of siluet-stili engine/src/stick.js (MIT) to Python/cairo, plus a bear in the same style.
Units: 1 = one head diameter. Origin between the feet, y up, faces +x. Drawn with a rim light:
the silhouette repeated behind itself, shifted toward the light, in a warm cream-orange."""
import math, cairo

D = math.pi / 180
L = dict(thigh=.95, shin=.95, torso=1.25, up=.68, fore=.64, neck=.22)
INK = (0.035, 0.03, 0.045)
FACE = (0.985, 0.965, 0.93)
RIM = (0.965, 0.77, 0.54)


def hexc(h, a=1.0):
    h = h.lstrip('#'); return (int(h[0:2], 16) / 255, int(h[2:4], 16) / 255, int(h[4:6], 16) / 255)


def mix(a, b, k): return tuple(a[i] + (b[i] - a[i]) * k for i in range(3))


def joints(p):
    sit = p.get('sit', 0)
    hip = [p.get('hipX', 0), (L['thigh'] + L['shin']) * (1 - .47 * sit) + p.get('hipY', 0)]
    lean = p.get('lean', 0) * D
    neck = [hip[0] + math.sin(lean) * L['torso'], hip[1] + math.cos(lean) * L['torso']]
    head = [neck[0] + math.sin(lean + p.get('head', 0) * D * .3) * (L['neck'] + .5), neck[1] + math.cos(lean) * (L['neck'] + .5)]
    sh = [neck[0] - math.sin(lean) * .14, neck[1] - math.cos(lean) * .14]

    def limb(o, a1, a2, l1, l2):
        k = [o[0] + math.sin(a1 * D) * l1, o[1] - math.cos(a1 * D) * l1]
        e = [k[0] + math.sin((a1 + a2) * D) * l2, k[1] - math.cos((a1 + a2) * D) * l2]
        return [o, k, e]
    arms = [limb(sh, a + p.get('lean', 0), b, L['up'], L['fore']) for a, b in p.get('arms', [[8, 4], [-8, -4]])]
    legs = [limb(hip, a + sit * 88, b - sit * 88, L['thigh'], L['shin']) for a, b in p.get('legs', [[4, 0], [-4, 0]])]
    return dict(hip=hip, neck=neck, head=head, sh=sh, arms=arms, legs=legs)


def walk(ph, amp=1.0):
    s, c = math.sin(ph * 2 * math.pi), math.cos(ph * 2 * math.pi)
    return dict(arms=[[-22 * s * amp, 18 + 8 * c], [22 * s * amp, 18 - 8 * c]],
                legs=[[26 * s * amp, -max(0, -c) * 40 * amp], [-26 * s * amp, -max(0, c) * 40 * amp]], hipY=abs(c) * .04)


def run(ph):
    s, c = math.sin(ph * 2 * math.pi), math.cos(ph * 2 * math.pi)
    return dict(lean=14, arms=[[-50 * s, 70 + 10 * c], [50 * s, 70 - 10 * c]],
                legs=[[42 * s, -max(0, -c) * 75], [-42 * s, -max(0, c) * 75]], hipY=abs(c) * .1)


def crawl(ph):
    """on all fours (the bear-kid gait)"""
    s, c = math.sin(ph * 2 * math.pi), math.cos(ph * 2 * math.pi)
    return dict(lean=78, hipY=-0.55, head=40, arms=[[-6 + 18 * s, -4], [-6 - 18 * s, -4]], legs=[[70 - 14 * s, -95 + 10 * c], [70 + 14 * s, -95 - 10 * c]])


class Stick:
    def __init__(self, hood='#d9583b', hood_dark=None, hat=None, hat_color='#f08a3c', strings=True, hood_back=True,
                 rim=RIM, rim_dir=(1, -.35), rim_w=.05, beard=False, hair=None, dress=None, crown=False, coat=None):
        self.hood = hexc(hood) if hood else None
        self.hood_dark = hexc(hood_dark) if hood_dark else (mix(self.hood, (0, 0, 0), .32) if self.hood else None)
        self.hat, self.hat_color = hat, hexc(hat_color)
        self.strings, self.hood_back = strings, hood_back
        self.rim, self.rim_dir, self.rim_w = rim, rim_dir, rim_w
        self.beard, self.hair, self.dress, self.crown = beard, hair, (hexc(dress) if dress else None), crown

    def draw(self, g, x, y, u, pose=None, face=None, flip=False, alpha=1.0, rot=0.0):
        """x,y = feet position in the context's units; u = head diameter in those units."""
        pose = pose or {}; face = dict(dict(look=.35, expr='smile', blink=0), **(face or {}))
        J = joints(pose)
        g.save(); g.translate(x, y); g.rotate(rot); g.scale(-u if flip else u, -u)  # y up, head units
        if alpha < 1: g.push_group()
        if self.rim_w > 0 and self.rim:
            dx, dy = self.rim_dir
            g.save(); g.translate(dx * self.rim_w * (-1 if flip else 1), -dy * self.rim_w); self._fig(g, J, face, sil=self.rim); g.restore()
        self._fig(g, J, face, sil=None)
        if alpha < 1: g.pop_group_to_source(); g.paint_with_alpha(alpha)
        g.restore()
        return J

    def _fig(self, g, J, f, sil):
        ink = sil or INK
        C = (lambda c: sil) if sil else (lambda c: c)

        def line(pts, w, col, cap=cairo.LINE_CAP_ROUND):
            g.set_source_rgb(*col); g.set_line_width(w); g.set_line_cap(cap); g.set_line_join(cairo.LINE_JOIN_ROUND)
            g.move_to(*pts[0])
            for p in pts[1:]: g.line_to(*p)
            g.stroke()

        def dot(p, r, col): g.set_source_rgb(*col); g.arc(p[0], p[1], r, 0, 7); g.fill()
        along = lambda a, b, k: [a[0] + (b[0] - a[0]) * k, a[1] + (b[1] - a[1]) * k]

        def shoe(leg):
            k, e = leg[1], leg[2]; a = max(-1.1, min(1.1, math.atan2(e[0] - k[0], k[1] - e[1])))
            g.save(); g.translate(*e); g.rotate(a); g.set_source_rgb(*ink)
            g.move_to(-.085, -.075); g.line_to(-.085, .01); g.curve_to(-.083, .06, -.06, .075, 0, .075)
            g.curve_to(.12, .075, .2, .07, .235, -.02); g.curve_to(.25, -.075, .22, -.075, .19, -.075); g.close_path(); g.fill(); g.restore()

        def hand(arm):
            el, h = arm[1], arm[2]; a = math.atan2(h[1] - el[1], h[0] - el[0])
            g.save(); g.translate(*h); g.rotate(a); g.set_source_rgb(*ink)
            g.save(); g.translate(.035, 0); g.scale(.135, .112); g.arc(0, 0, 1, 0, 7); g.restore(); g.fill()
            g.save(); g.translate(.02, .1); g.rotate(.45); g.scale(.07, .05); g.arc(0, 0, 1, 0, 7); g.restore(); g.fill(); g.restore()

        def sleeve(arm, back):
            line(arm, .14, ink); hand(arm)
            if not (self.hood or self.dress): return
            base = self.hood or self.dress
            dark = self.hood_dark if self.hood else mix(base, (0, 0, 0), .3)
            s, e, h = arm
            col = C(dark if back else base); cuff = sil or (mix(dark, (0, 0, 0), .28) if back else dark)
            dot(s, .185, ink); line([s, e, along(e, h, .9)], .37, ink, cairo.LINE_CAP_BUTT)
            dot(s, .152, col); line([s, e, along(e, h, .8)], .30, col, cairo.LINE_CAP_BUTT)
            line([along(e, h, .745), along(e, h, .925)], .41, ink, cairo.LINE_CAP_BUTT); line([along(e, h, .765), along(e, h, .905)], .34, cuff, cairo.LINE_CAP_BUTT)

        line(J['legs'][1], .14, ink); shoe(J['legs'][1])
        sleeve(J['arms'][1], True)
        line([J['neck'], J['head']], .14, ink)
        if self.dress:  # long dress / robe down to the ankles (queen, nun)
            n, h = J['neck'], J['hip']
            g.save(); g.translate(*h); g.rotate(-math.atan2(n[0] - h[0], n[1] - h[1]))
            H = L['torso']
            g.move_to(-.3, H + .02); g.line_to(.3, H + .02); g.curve_to(.45, .6, .7, -.8, .8, -1.75); g.line_to(-.8, -1.75); g.curve_to(-.7, -.8, -.45, .6, -.3, H + .02); g.close_path()
            g.set_source_rgb(*C(self.dress)); g.fill_preserve(); g.set_source_rgb(*ink); g.set_line_width(.06); g.stroke()
            g.restore()
        elif self.hood:
            n, h = J['neck'], J['hip']; lean = math.atan2(n[0] - h[0], n[1] - h[1])
            g.save(); g.translate(*h); g.rotate(-lean)
            H, tw, bw, hem = L['torso'], .62, .58, -.15
            if self.hood_back:
                g.move_to(.06, H + .09); g.curve_to(-.12, H + .17, -.3, H + .14, -.41, H - .02)
                g.curve_to(-.5, H - .2, -.48, H - .4, -.34, H - .47); g.curve_to(-.24, H - .43, -.18, H - .32, -.16, H - .2); g.close_path()
                g.set_source_rgb(*C(self.hood_dark)); g.fill_preserve(); g.set_source_rgb(*ink); g.set_line_width(.055); g.stroke()

            def body():
                g.move_to(-bw / 2 + .08, hem); g.curve_to(-bw / 2 + .03, hem, -bw / 2, hem + .03, -bw / 2, hem + .08)
                g.line_to(-tw / 2, H - .22); g.curve_to(-tw / 2, H - .05, -.25, H + .04, -.13, H + .05)
                g.line_to(.13, H + .05); g.curve_to(.25, H + .04, tw / 2, H - .05, tw / 2, H - .22)
                g.line_to(bw / 2, hem + .08); g.curve_to(bw / 2, hem + .03, bw / 2 - .03, hem, bw / 2 - .08, hem); g.close_path()
            body()
            if sil: g.set_source_rgb(*sil)
            else:
                gr = cairo.LinearGradient(-tw / 2, 0, tw / 2, 0)
                gr.add_color_stop_rgb(0, *mix(self.hood, self.hood_dark, .85)); gr.add_color_stop_rgb(.55, *self.hood); gr.add_color_stop_rgb(1, *mix(self.hood, (1, 1, 1), .1))
                g.set_source(gr)
            g.fill()
            if not sil:
                g.save(); body(); g.clip()
                g.set_source_rgba(0, 0, 0, .2); g.rectangle(-bw, hem - .04, 2 * bw, .2); g.fill(); g.restore()
                g.set_source_rgba(0, 0, 0, .3); g.set_line_width(.028); g.move_to(bw / 2 - .03, .52); g.curve_to(.05, .44, .03, .3, .03, .06); g.stroke()
                if self.strings:
                    g.set_source_rgba(*FACE, .92); g.set_line_width(.03)
                    for xx, l in ((.1, .38), (.2, .3)):
                        g.move_to(xx, H - .05); g.line_to(xx, H - .05 - l); g.stroke(); g.arc(xx, H - .07 - l, .028, 0, 7); g.fill()
            body(); g.set_source_rgb(*ink); g.set_line_width(.06); g.stroke()
            g.save(); g.translate(.01, H + .035); g.scale(.2, .075); g.arc(0, 0, 1, 0, 7); g.restore()
            g.set_source_rgb(*C(self.hood_dark)); g.fill_preserve(); g.set_source_rgb(*ink); g.set_line_width(.045); g.stroke()
            g.restore()
        else:
            line([J['hip'], J['neck']], .14, ink)
        line(J['legs'][0], .14, ink); shoe(J['legs'][0])
        hx, hy = J['head']
        dot(J['head'], .5, ink)
        if self.hair == 'bun':
            dot([hx - .35, hy + .32], .2, ink)
        if self.hair == 'pony':
            g.set_source_rgb(*ink); g.move_to(hx - .4, hy + .1); g.curve_to(hx - .8, hy, hx - .75, hy - .5, hx - .6, hy - .7); g.curve_to(hx - .55, hy - .4, hx - .5, hy - .1, hx - .3, hy - .05); g.close_path(); g.fill()
        if self.beard:
            g.set_source_rgb(*ink); g.move_to(hx - .3, hy - .15); g.curve_to(hx - .25, hy - .75, hx + .35, hy - .75, hx + .42, hy - .1); g.close_path(); g.fill()
        hc = C(self.hat_color); hd = sil or mix(self.hat_color, (0, 0, 0), .2)
        if self.hat == 'beanie':
            g.set_source_rgb(*hc); g.save(); g.translate(hx, hy + .14); g.scale(.535, .46); g.arc(0, 0, 1, 0, math.pi); g.restore(); g.close_path(); g.fill()
            g.arc(hx - .04, hy + .64, .11, 0, 7); g.fill()
            g.set_source_rgb(*hd); g.rectangle(hx - .57, hy + .09, 1.14, .21); g.fill()
        elif self.hat == 'ranger':  # flat-brim campaign hat
            g.set_source_rgb(*hc); g.move_to(hx - .3, hy + .3); g.line_to(hx - .2, hy + .78); g.line_to(hx, hy + .9); g.line_to(hx + .2, hy + .78); g.line_to(hx + .3, hy + .3); g.close_path(); g.fill()
            g.set_source_rgb(*hd); g.save(); g.translate(hx, hy + .3); g.scale(.85, .1); g.arc(0, 0, 1, 0, 7); g.restore(); g.fill()
        elif self.hat == 'cap':
            g.set_source_rgb(*hc); g.save(); g.translate(hx - .02, hy + .1); g.scale(.535, .45); g.arc(0, 0, 1, 0, math.pi); g.restore(); g.close_path(); g.fill()
            g.set_source_rgb(*hd); g.move_to(hx + .2, hy + .2); g.curve_to(hx + .5, hy + .26, hx + .8, hy + .2, hx + .92, hy + .08); g.curve_to(hx + .6, hy + .1, hx + .4, hy + .09, hx + .2, hy + .08); g.close_path(); g.fill()
        elif self.hat == 'hunter':  # wide brim hat (17th c. hunters)
            g.set_source_rgb(*hc); g.save(); g.translate(hx, hy + .25); g.scale(.95, .14); g.arc(0, 0, 1, 0, 7); g.restore(); g.fill()
            g.rectangle(hx - .38, hy + .25, .76, .5); g.fill(); g.arc(hx, hy + .75, .38, math.pi, 0); g.fill()
        elif self.hat == 'cowboy':
            g.set_source_rgb(*hc); g.save(); g.translate(hx, hy + .3); g.scale(.9, .13); g.arc(0, 0, 1, 0, 7); g.restore(); g.fill()
            g.move_to(hx - .38, hy + .3); g.curve_to(hx - .42, hy + .85, hx + .42, hy + .85, hx + .38, hy + .3); g.close_path(); g.fill()
        if self.crown:
            g.set_source_rgb(*C(hexc('#e7b14a'))); g.move_to(hx - .32, hy + .38); g.line_to(hx - .36, hy + .78); g.line_to(hx - .18, hy + .6); g.line_to(hx, hy + .85)
            g.line_to(hx + .18, hy + .6); g.line_to(hx + .36, hy + .78); g.line_to(hx + .32, hy + .38); g.close_path(); g.fill()
        sleeve(J['arms'][0], False)
        if not sil: self._face(g, J, f)

    def _face(self, g, J, f):
        hx, hy = J['head']; look = f.get('look', 0)
        ex = hx + look * .22; sep = .29 * (1 - .32 * abs(look)); ey = hy + .03; bl = 1 - f.get('blink', 0)
        e = f.get('expr', 'smile')
        g.set_source_rgb(*FACE); g.set_line_cap(cairo.LINE_CAP_ROUND)
        for x in (ex - sep / 2, ex + sep / 2):
            if e == 'surprised':
                g.set_source_rgb(*FACE); g.arc(x, ey, .115, 0, 7); g.fill(); g.set_source_rgb(0, 0, 0); g.arc(x + look * .03, ey, .048, 0, 7); g.fill(); g.set_source_rgb(*FACE)
            elif e in ('happy', 'yawn', 'sleep') or bl < .15:
                up = e == 'happy'; g.set_line_width(.058)
                g.save(); g.scale(1, -1)
                if up: g.arc(x, -(ey + .045), .082, math.pi * 1.12, math.pi * 1.88)
                else: g.arc(x, -(ey - .03), .082, math.pi * .12, math.pi * .88)
                g.restore(); g.stroke()
            else:
                ry = .1 * bl * (.55 if e in ('tired', 'sad') else 1)
                g.save(); g.translate(x, ey - (.03 if e in ('tired', 'sad') else 0)); g.scale(.068, ry); g.arc(0, 0, 1, 0, 7); g.restore(); g.fill()
        mx, my = ex + look * .03, hy - .2
        g.set_line_width(.06)
        if e in ('surprised', 'o'):
            g.set_line_width(.05); g.save(); g.translate(mx, my - .02); g.scale(.065, .085); g.arc(0, 0, 1, 0, 7); g.restore(); g.stroke()
        elif e == 'yawn':
            g.save(); g.translate(mx, my - .03); g.scale(.105, .15); g.arc(0, 0, 1, 0, 7); g.restore(); g.fill()
        elif e in ('neutral', 'tired', 'sleep'):
            g.move_to(mx - .09, my); g.line_to(mx + .09, my); g.stroke()
        elif e == 'sad':
            g.save(); g.translate(mx, my - .12); g.scale(1, -1); g.arc(0, -.1, .13, math.pi * .25, math.pi * .75); g.restore(); g.stroke()
        else:
            w = .21 if e == 'grin' else .16
            g.save(); g.translate(mx, my + .02); g.rotate(look * .28); g.scale(1, -1); g.arc(0, -.1, w, math.pi * .2, math.pi * .8); g.restore(); g.stroke()


class Bear:
    """Grizzly / black bear silhouette, side view facing +x. size u = body height unit (shoulder height ~ 1.0)."""
    def __init__(self, cub=False, rim=RIM, rim_w=.035, rim_dir=(1, -.35), hump=True):
        self.cub, self.rim, self.rim_w, self.rim_dir, self.hump = cub, rim, rim_w, rim_dir, hump

    def draw(self, g, x, y, u, pose='walk', ph=0.0, flip=False, look=0.0, eye='open', alpha=1.0):
        g.save(); g.translate(x, y); g.scale(-u if flip else u, -u)
        if alpha < 1: g.push_group()
        if self.rim and self.rim_w > 0:
            dx, dy = self.rim_dir
            g.save(); g.translate(dx * self.rim_w * (-1 if flip else 1), -dy * self.rim_w); self._fig(g, pose, ph, look, eye, self.rim); g.restore()
        self._fig(g, pose, ph, look, eye, None)
        if alpha < 1: g.pop_group_to_source(); g.paint_with_alpha(alpha)
        g.restore()

    def _fig(self, g, pose, ph, look, eye, sil):
        ink = sil or INK
        g.set_source_rgb(*ink)
        cub = self.cub
        s, c = math.sin(ph * 2 * math.pi), math.cos(ph * 2 * math.pi)
        hs = 1.25 if cub else 1.0  # head scale
        if pose == 'sleep':  # lying curled: haunch, low body, head resting on front paws
            br = .012 * s
            g.save(); g.translate(-.08, .36); g.scale(.98, .36 + br); g.arc(0, 0, 1, 0, 7); g.restore(); g.fill()
            g.arc(-.58, .38, .36 + br, 0, 7); g.fill()                      # haunch
            if self.hump and not cub: g.arc(.3, .58 + br, .26, 0, 7); g.fill()  # shoulder hump
            g.set_line_cap(cairo.LINE_CAP_ROUND); g.set_line_width(.2)
            g.move_to(.45, .14); g.line_to(1.18, .1); g.stroke()            # front leg along the ground
            g.save(); g.translate(1.22, .08); g.scale(.17, .08); g.arc(0, 0, 1, 0, 7); g.restore(); g.fill()
            g.set_line_width(.38); g.move_to(.45, .4); g.line_to(.86, .3); g.stroke()  # neck
            hx, hy = .98, .3
        upright = pose == 'stand'
        if pose == 'sleep': pass
        elif upright:
            # standing on hind legs
            g.set_line_cap(cairo.LINE_CAP_ROUND); g.set_line_width(.34)
            for lx in (-.12, .12):
                g.move_to(lx, .35); g.line_to(lx + .03, .02); g.stroke()
            g.save(); g.translate(0, 1.05); g.scale(.48, .78); g.arc(0, 0, 1, 0, 7); g.restore(); g.fill()
            g.set_line_width(.26)
            for k in (-1, 1):
                g.move_to(.05, 1.45); g.line_to(.38, 1.2 + .1 * k + .08 * s); g.line_to(.52, 1.35 + .12 * k); g.stroke()
            hx, hy = .14, 1.98
            g.arc(hx, hy, .36, 0, 7); g.fill()
            g.save(); g.translate(hx + .3, hy - .08); g.scale(.25, .15); g.arc(0, 0, 1, 0, 7); g.restore(); g.fill()
            g.arc(hx - .2, hy + .3, .12, 0, 7); g.fill(); g.arc(hx + .14, hy + .33, .12, 0, 7); g.fill()
            if not sil:
                g.set_source_rgb(*FACE); g.arc(hx + .2, hy + .05, .045, 0, 7); g.fill()
            return
        # four-legged: body
        walkamp = {'walk': 1.0, 'run': 1.7, 'stand4': 0.0, 'dig': 0.25, 'sniff': 0.0, 'sit': 0}.get(pose, 1)
        bob = .025 * abs(c) * walkamp
        bodyY = .78 + bob
        # legs (back pair drawn darker = same ink)
        g.set_line_cap(cairo.LINE_CAP_ROUND)
        lw = .26 if not cub else .22
        legs = [(.62, 0), (-.55, .5), (.55, .5), (-.62, 0)]  # x, phase offset
        if pose == 'sleep':
            pass
        elif pose == 'sit':  # sitting on haunches, front legs straight, chest up
            g.arc(-.25, .42, .44, 0, 7); g.fill()                           # haunch
            g.save(); g.translate(.02, .82); g.rotate(-.35); g.scale(.4, .66); g.arc(0, 0, 1, 0, 7); g.restore(); g.fill()  # chest/torso
            if self.hump and not cub: g.arc(-.12, 1.18, .22, 0, 7); g.fill()
            g.save(); g.translate(.2, .07); g.scale(.3, .09); g.arc(0, 0, 1, 0, 7); g.restore(); g.fill()  # hind foot
            g.set_line_width(lw); g.move_to(.22, .9); g.line_to(.34, .08); g.stroke(); g.move_to(.08, .9); g.line_to(.14, .08); g.stroke()
            for fx_ in (.38, .18): g.save(); g.translate(fx_ + .04, .05); g.scale(.13, .07); g.arc(0, 0, 1, 0, 7); g.restore(); g.fill()
            g.set_line_width(.36); g.move_to(.05, 1.15); g.line_to(.28, 1.42); g.stroke()
            hx, hy = .34, 1.5
        else:
            for lx, off in legs:
                a = math.sin((ph + off) * 2 * math.pi) * .32 * walkamp
                lift = max(0, math.cos((ph + off) * 2 * math.pi)) * .1 * walkamp
                kx = lx + math.sin(a) * .2
                g.set_line_width(lw); g.move_to(lx, bodyY - .15); g.line_to(kx, .38 + lift); g.line_to(lx + math.sin(a) * .42 + .04, .07 + lift); g.stroke()
                g.save(); g.translate(lx + math.sin(a) * .42 + .1, .05 + lift); g.scale(.17, .08); g.arc(0, 0, 1, 0, 7); g.restore(); g.fill()
            # torso with shoulder hump
            g.move_to(-.95, bodyY + .05)
            g.curve_to(-1.0, bodyY + .45, -.55, bodyY + .52, -.1, bodyY + .45)
            if self.hump and not cub: g.curve_to(.25, bodyY + .62, .55, bodyY + .6, .7, bodyY + .38)
            else: g.curve_to(.25, bodyY + .5, .55, bodyY + .5, .7, bodyY + .35)
            g.curve_to(.85, bodyY + .2, .85, bodyY - .22, .6, bodyY - .3)
            g.curve_to(.2, bodyY - .38, -.5, bodyY - .36, -.8, bodyY - .25)
            g.curve_to(-.98, bodyY - .15, -.98, bodyY - .02, -.95, bodyY + .05); g.close_path(); g.fill()
            g.arc(-.98, bodyY + .12, .07, 0, 7); g.fill()  # tail
            if pose == 'dig': hx, hy = 1.0, bodyY - .2 + .03 * s
            elif pose == 'sniff': hx, hy = .98, bodyY + .45
            elif pose == 'huff': hx, hy = 1.02, bodyY + .05
            else: hx, hy = .98, bodyY + .18 + .02 * c
            # neck
            g.set_line_width(.42); g.move_to(.55, bodyY + .12); g.line_to(hx - .1, hy); g.stroke()
        R = .27 * hs
        g.arc(hx, hy, R, 0, 7); g.fill()
        ang = {'dig': -.5, 'sniff': .45, 'sleep': -.12}.get(pose, 0.0)
        g.save(); g.translate(hx, hy); g.rotate(ang)
        g.save(); g.translate(R * .95, -R * .18); g.scale(R * .9, R * .52); g.arc(0, 0, 1, 0, 7); g.restore(); g.fill()
        g.arc(R * 1.72, -R * .12, R * .2, 0, 7); g.fill()  # nose
        g.arc(-R * .45, R * .85, R * .32, 0, 7); g.fill(); g.arc(R * .05, R * .95, R * .3, 0, 7); g.fill()  # ears
        if pose == 'huff':
            g.move_to(R * 1.1, -R * .45); g.line_to(R * 1.7, -R * .6); g.line_to(R * 1.2, -R * .7); g.close_path(); g.fill()
        if not sil:
            g.set_source_rgb(*FACE)
            if eye == 'closed':
                g.set_line_width(R * .14); g.set_line_cap(cairo.LINE_CAP_ROUND); g.move_to(R * .3, R * .2); g.line_to(R * .62, R * .2); g.stroke()
            else:
                g.save(); g.translate(R * .48, R * .22); g.scale(R * .14 * (1.25 if cub else 1), R * .19 * (1.25 if cub else 1)); g.arc(0, 0, 1, 0, 7); g.restore(); g.fill()
        g.restore()
