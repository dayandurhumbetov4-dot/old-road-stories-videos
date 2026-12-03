import json
A = lambda i, f=None: f"https://archive.org/download/{i}/{f or i + '_512kb.mp4'}"
SRC = {"O": A("Oldsmobi1941_4"), "D": A("DefenseC1941"), "X2": A("ARC-38922", "ARC-38922.mp4"),
       "X9": A("ARC-38919", "ARC-38919.mp4"), "DD": A("1944-05-08_The_Arsenal_For_D-Day"), "CH": A("Chevrole1938"),
       "AO": A("AllOutfo1943"), "AB": A("ArmBehin1942"), "MP": A("Manpower1943"), "SV": A("Supervis1944"),
       "N": A("NPC-4370", "NPC-4370.mp4"), "W": A("way_you_want_it"), "H": A("Homesfor1946"),
       "LL": A("1941-03-11_Lend-Lease_Bill_Passed")}
L = "../_lib/"
def clip(k, ss, mx, **kw): return dict(kind="clip", src=SRC[k], ss=ss, max=mx, film=True, fade_in=0.2, fade_out=0.2, **kw)
def html(f, dur, **p): return dict(kind="html", src=L + f, dur=dur, params=p, fade_in=0.3, fade_out=0.3)
def card(dur, title, kicker="", sub="", style="title"): return html("card.html", dur, title=title, kicker=kicker, sub=sub, style=style)
NPCcrop = [0, 0, 1, 0.76]
shots = {
 0: [card(5, "FEBRUARY 10, 1942", "MICHIGAN", "", "date"), clip("O", 9, 12), clip("X2", 212, 12), clip("X2", 238, 8), clip("N", 2, 12, crop=NPCcrop), card(7, "THE DAY DETROIT STOPPED MAKING CARS", "OLD ROAD STORIES", "1942")],
 1: [clip("D", 21, 3), clip("D", 24, 8), clip("CH", 128, 14), clip("O", 30, 12)],
 2: [clip("D", 33, 13), card(7, "BLACKOUT CARS", "WINTER 1941 – 1942", "PAINTED TRIM INSTEAD OF CHROME"), clip("O", 20, 9)],
 3: [card(5, "DECEMBER 7, 1941", "PEARL HARBOR", "", "date"), clip("AB", 403, 19)],
 4: [clip("AO", 216, 14), html("map.html", 8, title="THE ARSENAL OF DEMOCRACY", focus=[-85, 41.5], zoom=1.8, points=[{"name": "DETROIT", "lon": -83.05, "lat": 42.33, "at": 1.5}]), card(7, "WE MUST BE THE GREAT ARSENAL OF DEMOCRACY", "PRESIDENT ROOSEVELT", "DECEMBER 29, 1940", "quote")],
 5: [clip("X9", 14, 14), clip("D", 42, 5), card(9, "LAST CIVILIAN CARS", "FEBRUARY 1942", "BUICK FEB 3  ·  PACKARD FEB 9  ·  FORD FEB 10"), clip("O", 39, 9), clip("MP", 39, 14)],
 6: [clip("MP", 91, 12), clip("MP", 147, 12), html("sign.html", 8, kind="poster", lines=["1942", "NEW CARS", "RATIONED", ""])],
 7: [clip("AO", 64, 8), clip("X2", 280, 14)],
 8: [html("map.html", 8, title="DETROIT TANK ARSENAL", focus=[-83.1, 42.4], zoom=7, points=[{"name": "DETROIT", "lon": -83.05, "lat": 42.33, "at": 1.5}, {"name": "WARREN · TANK ARSENAL", "lon": -83.03, "lat": 42.49, "at": 2.3}]), clip("X2", 73, 32), card(8, "22,234 TANKS", "DETROIT ARSENAL · 1941–1945", "MORE THAN THE THIRD REICH BUILT")],
 9: [clip("X2", 294, 14), clip("X2", 322, 12), clip("X9", 280, 20)],
 10: [clip("LL", 0, 6), clip("X2", 364, 11), card(6, "“STUDER”", "RED ARMY NICKNAME", "STUDEBAKER US6 TRUCK"), clip("DD", 72, 18)],
 11: [html("map.html", 7, title="WILLOW RUN", focus=[-83.4, 42.3], zoom=7, points=[{"name": "DETROIT", "lon": -83.05, "lat": 42.33, "at": 1.2}, {"name": "WILLOW RUN", "lon": -83.53, "lat": 42.24, "at": 2, "left": True}]), clip("X9", 258, 12), clip("AO", 128, 14)],
 12: [clip("X9", 364, 14), clip("AO", 990, 9), card(8, "ONE B-24 EVERY 63 MINUTES", "WILLOW RUN · 1944", "8,685 BOMBERS BUILT"), clip("X9", 476, 10)],
 13: [clip("N", 0, 14, crop=NPCcrop), clip("N", 26, 14, crop=NPCcrop)],
 14: [clip("DD", 52, 12), html("sign.html", 7, kind="sticker", lines=["GASOLINE RATIONING · 1942"]), clip("CH", 128, 14)],
 15: [html("sign.html", 8, kind="speed", lines=["VICTORY SPEED"]), html("sign.html", 8, kind="poster", lines=["1943", "IS THIS TRIP", "NECESSARY?", ""]), clip("CH", 129, 13)],
 16: [clip("W", 156, 14), clip("MP", 189, 14)],
 17: [clip("MP", 16, 12), clip("X9", 196, 10), clip("H", 1482, 10)],
 18: [html("stat.html", 12, title="NEW PASSENGER CARS BUILT IN AMERICA", rows=[{"label": "1941", "value": 3600000, "text": "3.6 MILLION"}, {"label": "1943", "value": 139, "text": "139"}, {"label": "1944", "value": 610, "text": "610"}], note="Source: auto industry production figures"), clip("O", 37, 12)],
 19: [clip("SV", 128, 12), clip("AO", 864, 12), clip("MP", 312, 12)],
 20: [card(6, "JULY 3, 1945", "FORD · DEARBORN", "FIRST POSTWAR PASSENGER CAR", "date"), clip("W", 26, 19)],
 21: [clip("O", 9, 14), clip("W", 52, 13), clip("W", 130, 12)],
 22: [card(7, "KAISER-FRAZER", "1945", "A WARTIME SHIPBUILDER BUILDS CARS"), clip("W", 13, 14), card(7, "TUCKER 48", "1948", "PRESTON TUCKER’S CAR OF THE FUTURE"), clip("W", 455, 16)],
 23: [clip("H", 507, 12), clip("H", 117, 10), clip("W", 478, 8)],
 24: [clip("D", 24, 7), clip("O", 40, 7)],
 25: [clip("W", 486, 8), card(14, "SUBSCRIBE", "OLD ROAD STORIES", "MORE STORIES FROM THE OLD AMERICAN ROAD")],
}
tl = json.load(open("audio/timeline.json")); S = tl["starts"]; END = 721.5
segs = []
for i in range(len(S)):
    t0 = 0 if i == 0 else S[i]; t1 = END if i == len(S) - 1 else S[i + 1]; D = round(t1 - t0, 3)
    sh = shots[i]; fixed = sum(s["dur"] for s in sh if s["kind"] == "html"); clips = [s for s in sh if s["kind"] == "clip"]
    rest = D - fixed; assert rest > 0, (i, D, fixed)
    # klip vaxtlarını bərabər böl, max-ı aşanı növbətilərə ver
    need = rest; out = {}
    pool = list(clips)
    while pool:
        share = need / len(pool); over = [c for c in pool if c["max"] < share]
        if not over:
            for c in pool: out[id(c)] = share
            break
        for c in over: out[id(c)] = c["max"]; need -= c["max"]; pool.remove(c)
    assert abs(sum(out.values()) - rest) < 0.01, ("not enough footage", i, rest, sum(out.values()))
    for x in sh:
        y = dict(x)
        if y["kind"] == "clip": y["dur"] = round(out[id(x)], 3)
        y.pop("max", None); segs.append(y)
# dəqiq cəmi düzəlt (yuvarlaqlaşdırma)
tot = sum(s["dur"] for s in segs); segs[-1]["dur"] = round(segs[-1]["dur"] + (END - tot), 3)
sfx = lambda n, at, g: {"src": f"audio/{n}.mp3", "at": at, "gain": g}
plan = {"title": "The Day Detroit Stopped Making Cars (1942)", "out": "OldRoadStories_Detroit_1942.mp4", "target_mb": 94, "chunk_seconds": 110,
        "segments": segs,
        "audio": [{"src": "audio/narration.mp3", "at": 0, "gain": 2.0}, sfx("engine", 6.0, 0.30), sfx("siren", 97.6, 0.28), sfx("factory", 222.0, 0.22),
                  sfx("machine", 259.0, 0.18), sfx("plane", 344.0, 0.30), sfx("static", 432.6, 0.22), sfx("crowd", 563.0, 0.28)],
        "music": {"src": "audio/music_bed.mp3", "gain": 0.28, "loop": False}}
json.dump(plan, open("plan.json", "w"), indent=1)
print(len(segs), "segments, total", round(sum(s["dur"] for s in segs), 2))
