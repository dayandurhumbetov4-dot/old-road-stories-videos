import sys, math, random, cairocffi as cairo
S=800; C=400
OUT=(0.1,0.09,0.09)
def fs(cx,col,lw=8):
    cx.set_source_rgb(*col); cx.fill_preserve(); cx.set_source_rgb(*OUT); cx.set_line_width(lw); cx.set_line_join(cairo.LINE_JOIN_ROUND); cx.stroke()
s=cairo.ImageSurface(cairo.FORMAT_ARGB32,S,S); cx=cairo.Context(s)
g=cairo.RadialGradient(C,C,80,C,C,560); g.add_color_stop_rgb(0,0.16,0.22,0.4); g.add_color_stop_rgb(1,0.03,0.05,0.12); cx.set_source(g); cx.paint()
r=random.Random(9); cx.set_source_rgba(1,1,1,0.85)
for i in range(90):
    x,y=r.random()*S,r.random()*S; cx.arc(x,y,r.random()*2.4+0.5,0,2*math.pi); cx.fill()
# moon halo + moon
g=cairo.RadialGradient(C,C,200,C,C,390); g.add_color_stop_rgba(0,1,0.82,0.42,0.5); g.add_color_stop_rgba(1,1,0.8,0.4,0); cx.set_source(g); cx.arc(C,C,390,0,2*math.pi); cx.fill()
cx.set_source_rgb(0.99,0.82,0.42); cx.arc(C,C,300,0,2*math.pi); cx.fill()
EY=385  # göz xətti
# ---------- SOL: canavar üzü (öndən) ----------
cx.save(); cx.rectangle(0,0,C,S); cx.clip()
GR=(0.55,0.54,0.52); LT=(0.88,0.85,0.8); DK=(0.36,0.35,0.34)
# qulaq
cx.move_to(C-95,250); cx.line_to(C-205,95); cx.line_to(C-235,300); cx.close_path(); fs(cx,GR)
cx.move_to(C-130,245); cx.line_to(C-200,145); cx.line_to(C-215,275); cx.close_path(); cx.set_source_rgb(*DK); cx.fill()
# baş
cx.move_to(C,205); cx.curve_to(C-120,205,C-235,260,C-255,360); cx.curve_to(C-270,450,C-215,520,C-150,560)
cx.curve_to(C-100,600,C-55,640,C,650); cx.close_path(); fs(cx,GR)
# yanaq tükləri (ağ)
cx.move_to(C-250,400); cx.line_to(C-275,455); cx.line_to(C-225,450); cx.line_to(C-240,505); cx.line_to(C-180,520); cx.curve_to(C-120,560,C-60,600,C,610); cx.line_to(C,470); cx.curve_to(C-90,470,C-170,430,C-250,400); cx.close_path(); fs(cx,LT,6)
# burun körpüsü
cx.move_to(C,300); cx.curve_to(C-40,330,C-55,430,C-60,500); cx.line_to(C,500); cx.close_path(); cx.set_source_rgb(0.68,0.66,0.63); cx.fill()
# göz
cx.save(); cx.translate(C-120,EY); cx.rotate(-0.25)
cx.scale(1.6,1); cx.arc(0,0,24,0,2*math.pi); cx.restore(); fs(cx,(0.98,0.75,0.2),6)
cx.set_source_rgb(*OUT); cx.arc(C-118,EY,11,0,2*math.pi); cx.fill()
cx.set_source_rgb(1,1,1); cx.arc(C-111,EY-7,4,0,2*math.pi); cx.fill()
cx.set_source_rgb(*OUT); cx.set_line_width(7); cx.move_to(C-170,EY-42); cx.line_to(C-75,EY-28); cx.stroke()
# burun
cx.move_to(C,520); cx.curve_to(C-30,515,C-55,525,C-55,545); cx.curve_to(C-50,575,C-20,590,C,595); cx.close_path(); cx.set_source_rgb(*OUT); cx.fill()
cx.restore()
# ---------- SAĞ: vəhşi uşaq üzü ----------
cx.save(); cx.rectangle(C,0,C,S); cx.clip()
HR=(0.17,0.13,0.11); SK=(0.97,0.94,0.9)
cx.set_source_rgb(*HR)
pts=[(C,150)]
for i in range(9):
    a=-math.pi/2+i*(math.pi*0.62/8)
    R1=250 if i%2==0 else 205
    pts.append((C+math.cos(a)*R1*1.05, 400+math.sin(a)*R1*1.05))
pts.append((C+235,470)); pts.append((C,470))
cx.move_to(*pts[0])
for p in pts[1:]: cx.line_to(*p)
cx.close_path(); cx.fill()
# tükləri yan tərəfdən sallansın
cx.move_to(C+215,390); cx.line_to(C+270,560); cx.line_to(C+190,500); cx.close_path(); cx.fill()
# üz
cx.move_to(C,215); cx.curve_to(C+130,215,C+215,300,C+215,410); cx.curve_to(C+215,540,C+120,640,C,650); cx.close_path(); fs(cx,SK)
# ön saç
cx.move_to(C,205); cx.curve_to(C+120,200,C+215,270,C+222,360); cx.curve_to(C+170,300,C+110,325,C+60,300); cx.curve_to(C+40,330,C+10,320,C,330); cx.close_path(); cx.set_source_rgb(*HR); cx.fill()
# göz (canavar gözü ilə eyni səviyyədə)
cx.set_source_rgb(*OUT); cx.arc(C+110,EY,20,0,2*math.pi); cx.fill()
cx.set_source_rgb(1,1,1); cx.arc(C+117,EY-7,6,0,2*math.pi); cx.fill()
cx.set_source_rgb(*OUT); cx.set_line_width(7); cx.move_to(C+60,EY-45); cx.line_to(C+160,EY-38); cx.stroke()
# burun və ağız
cx.set_line_width(6); cx.move_to(C+8,540); cx.curve_to(C+30,545,C+35,560,C+15,565); cx.stroke()
cx.set_line_width(7); cx.move_to(C,605); cx.line_to(C+70,598); cx.stroke()
# yanaqda cızıq (vəhşi həyat izi)
cx.set_line_width(4); cx.set_source_rgba(0.75,0.35,0.3,0.8)
for k in range(3): cx.move_to(C+150+k*12,450); cx.line_to(C+135+k*12,495); 
cx.stroke()
cx.restore()
# orta xətt
cx.set_source_rgb(*OUT); cx.set_line_width(8); cx.move_to(C,140); cx.line_to(C,660); cx.stroke()
s.write_to_png('/tmp/wolf/avatar_C.png')
