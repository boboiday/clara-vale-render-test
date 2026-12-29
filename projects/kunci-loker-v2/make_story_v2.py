#!/usr/bin/env python3
"""V2 visual saja: cerita/audio/words/cast/subtitle sama v1.
Set/lighting/kamera/komposisi ditiru dari preview echo: clinicBorough eksterior
malam + room hangat, NIGHT_EMBER + lights persis preview, fov 47, push-in,
roll kecil, karakter besar lower-frame (aktor z~0, kamera z 7-13).
"""
import json, pathlib
HERE = pathlib.Path(__file__).parent
LIGHTS = {"lights": {"hemi": {"sky": "#c4d1ff", "ground": "#886e84", "intensity": 0.93},
                     "key": {"color": "#ffcd9a", "intensity": 1.94, "shadow": True,
                             "from": [-0.72, 0.48, 0.88]}}}

def ext():  return {"set": "clinicBorough", "look": "NIGHT_EMBER", "lookOverrides": LIGHTS,
                    "setParams": {"room": False, "night": True}}
def room(): return {"set": "clinicBorough", "look": "NIGHT_EMBER", "lookOverrides": LIGHTS,
                    "setParams": {"room": True, "night": True}}

def A(ch, x, z, yaw=0, face="neutralTalk", clips=None, faces=None, to=None):
    a = {"character": ch, "pos": [x, z], "yaw": yaw,
         "faces": faces or [{"f": 0, "v": face}], "contactShadow": 0.75}
    if clips: a["clips"] = clips
    if to: a["to"] = to
    return a

def cam(x, y, z, tx, ty, tz, roll=0, push=0.82, drift=0.15):
    p1 = [x + (tx - x) * drift, y - 0.3, z * push]
    return {"fov": 47, "roll": roll,
            "keys": [{"u": 0, "pos": [x, y, z], "target": [tx, ty, tz]},
                     {"u": 1, "pos": p1, "target": [tx, ty, tz], "ease": "linear"}]}

def track(p0, t0, p1, t1, roll=0):
    return {"fov": 47, "roll": roll,
            "keys": [{"u": 0, "pos": p0, "target": t0},
                     {"u": 1, "pos": p1, "target": t1, "ease": "linear"}]}

def props(*items): return [{"type": "props", "items": list(items)}]
def box(x, y, z, w, h, d, c, **kw):
    return {"shape": "box", "pos": [x, y, z], "size": [w, h, d], "color": c, **kw}
def cyl(x, y, z, r, h, c, **kw):
    return {"shape": "cyl", "pos": [x, y, z], "size": [r, h, r], "color": c, **kw}
def rain(n=420, op=0.3):
    return {"type": "rain", "count": n, "box": [26, 18, 8], "centre": [0, 9, -6],
            "opacity": op, "length": 1.25, "width": 0.02}

# --- properti berlapis (staging box/cyl, bukan prop enum) ---
def locker(x=-3.9, z=-3.2, open_door=False):
    items = [box(x, 3.4, z, 3.4, 6.8, 1.0, "#175e4c"),
             box(x - 0.85, 4.9, z + 0.53, 1.5, 3.0, 0.08, "#1d7260"),
             box(x + 0.85, 4.9, z + 0.53, 1.5, 3.0, 0.08, "#14503f"),
             box(x - 0.85, 1.7, z + 0.53, 1.5, 2.8, 0.08, "#14503f"),
             box(x + 0.85, 1.7, z + 0.53, 1.5, 2.8, 0.08, "#1d7260")]
    for dx in (-0.85, 0.85):
        for i in range(3):
            items.append(box(x + dx, 5.95 - i * 0.32, z + 0.59, 0.9, 0.11, 0.05, "#0b3329"))
        items.append(box(x + dx + (0.55 if dx < 0 else -0.55), 4.3, z + 0.63, 0.14, 0.8, 0.12, "#e8dcc0"))
    if open_door:
        items.append(box(x + 0.85, 4.9, z + 0.57, 1.4, 2.9, 0.06, "#10201c"))
        for i, c in enumerate(["#fff6e0", "#fbbf24", "#e07856"]):
            items.append(cyl(x + 0.42 + i * 0.45, 4.15, z + 0.68, 0.17, 0.8, c))
        items.append(box(x + 1.85, 4.9, z + 1.0, 0.09, 3.0, 1.5, "#1d7260", rotY=30))
    items += [box(x - 0.28, 4.05, z + 0.72, 0.55, 0.65, 0.2, "#f2c230"),
              cyl(x - 0.28, 4.52, z + 0.72, 0.18, 0.4, "#d8cfb8")]
    return items

def table(x=0, z=1.6, w=5.6):
    return [box(x, 2.25, z, w, 0.28, 2.2, "#7a3b2a"),
            box(x, 2.42, z, w - 0.3, 0.08, 1.95, "#9a5638"),
            box(x - w/2 + 0.35, 1.05, z - 0.8, 0.32, 2.1, 0.32, "#552722"),
            box(x + w/2 - 0.35, 1.05, z - 0.8, 0.32, 2.1, 0.32, "#552722"),
            box(x - w/2 + 0.35, 1.05, z + 0.8, 0.32, 2.1, 0.32, "#552722"),
            box(x + w/2 - 0.35, 1.05, z + 0.8, 0.32, 2.1, 0.32, "#552722")]

def book(x, y, z, s=1.0, rotY=0):
    items = [box(x, y, z, 3.4 * s, 0.22, 2.4 * s, "#7f1d2d", rotY=rotY),
             box(x - 0.82 * s, y + 0.16, z, 1.55 * s, 0.1, 2.15 * s, "#fff3d6", rotY=rotY),
             box(x + 0.82 * s, y + 0.16, z, 1.55 * s, 0.1, 2.15 * s, "#ffedb8", rotY=rotY),
             box(x, y + 0.2, z, 0.14 * s, 0.14, 2.15 * s, "#b45309", rotY=rotY)]
    for i in range(4):
        items.append(box(x - 0.82 * s, y + 0.23, z - 0.75 * s + i * 0.45 * s, 1.15 * s, 0.04, 0.12 * s, "#6b4a35", rotY=rotY))
        items.append(box(x + 0.82 * s, y + 0.23, z - 0.75 * s + i * 0.45 * s, 1.15 * s, 0.04, 0.12 * s, "#8a6a4a", rotY=rotY))
    items += [box(x + 0.75 * s, y + 0.25, z + 0.82 * s, 0.95 * s, 0.05, 0.14 * s, "#1e3a8a", rotY=rotY - 18),
              box(x + 0.85 * s, y + 0.25, z + 0.95 * s, 0.7 * s, 0.05, 0.12 * s, "#1e3a8a", rotY=rotY + 24)]
    return items

def key(x, y, z, s=1.0, glow=0.55):
    return [cyl(x - 0.55 * s, y, z, 0.42 * s, 0.14, "#fbbf24", glow=glow),
            cyl(x - 0.55 * s, y + 0.02, z, 0.2 * s, 0.16, "#92400e"),
            box(x + 0.25 * s, y, z, 1.25 * s, 0.16, 0.3 * s, "#f59e0b", glow=glow * 0.7),
            box(x + 0.65 * s, y, z + 0.3 * s, 0.24 * s, 0.16, 0.42 * s, "#f59e0b"),
            box(x + 0.95 * s, y, z + 0.26 * s, 0.22 * s, 0.16, 0.34 * s, "#f59e0b")]

def tray(x, y, z, tilt=0):
    return [box(x, y, z, 3.4, 0.16, 2.3, "#aebfd0", rotX=tilt),
            box(x, y + 0.18, z - 1.1, 3.4, 0.36, 0.14, "#b8a888", rotX=tilt),
            box(x, y + 0.18, z + 1.1, 3.4, 0.36, 0.14, "#d7e6f2", rotX=tilt),
            box(x - 1.65, y + 0.18, z, 0.14, 0.36, 2.3, "#c9b995", rotX=tilt),
            box(x + 1.65, y + 0.18, z, 0.14, 0.36, 2.3, "#c9b995", rotX=tilt)]

def door(x=3.6, z=-4.6, open_glow=False):
    items = [box(x, 3.1, z, 3.0, 6.2, 0.35, "#552722"),
             box(x, 3.1, z + 0.22, 2.4, 5.5, 0.12, "#ffcf7d" if open_glow else "#175e4c"),
             box(x, 3.1, z + 0.3, 0.16, 5.5, 0.1, "#552722"),
             box(x - 0.45, 3.0, z + 0.38, 0.14, 0.9, 0.12, "#d18e39")]
    return items

shots = []
def S(id, cue, scene, actors, camera, vfx=None, sound=None, shadow=None):
    s = {"id": id, "cue": cue, **scene, "actors": actors, "camera": camera, "motionBlur": "off"}
    if vfx: s["vfx"] = vfx
    if sound: s["sound"] = sound
    if shadow: s["shadow"] = shadow
    shots.append(s)

SH = {"focus": [0, 0, -2], "extent": 40}
# 1 hook: depan fasad klinik subuh, loker foreground kiri, konflik frame pertama
S("01_hook_loker", 0, ext(),
  [A("rani", -0.9, 0, yaw=18, faces=[{"f": 0, "v": "stunned"}, {"word": 3, "v": "worried"}]),
   A("ratna", 1.5, -0.4, yaw=-24, face="angryTalk", clips=[{"clip": "offer", "word": 1}])],
  cam(2.9, 5.7, 14.0, 0.1, 3.6, -0.2, roll=-1.15),
  vfx=props(*locker(-3.0, -2.8, open_door=True)), sound="hit", shadow=SH)
# 2 dituduh: lebih dekat, loker kanan
S("02_dituduh", 4, ext(),
  [A("rani", -1.1, 0, yaw=14, faces=[{"f": 0, "v": "worried"}, {"word": 6, "v": "nervous"}],
     clips=[{"clip": "deny", "word": 5}]),
   A("ratna", 1.3, -0.3, yaw=-20, face="angryFrown", clips=[{"clip": "reachForward", "word": 4}])],
  cam(-2.5, 5.4, 12.6, 0, 3.7, -0.2, roll=1.8),
  vfx=props(*locker(3.1, -3.0, open_door=True)), shadow=SH)
# 3 pulang malam: jalan depan fasad, hujan, tracking
S("03_pulang_malam", 9, ext(),
  [A("rani", -2.4, 0.6, yaw=72, face="dotSmile", to=[2.2, -0.6],
     clips=[{"clip": "walk", "at": -100}])],
  track([-3.8, 5.5, 13.4], [-2.0, 3.6, 0], [2.2, 5.2, 11.8], [1.6, 3.6, -0.4], roll=0),
  vfx=props(box(0, 0.04, 2.2, 10, 0.06, 2.6, "#5a6a8a"),
            box(-1.6, 0.08, 2.3, 2.2, 0.05, 0.7, "#ffcf7d")) + [rain(520, 0.34)],
  shadow=SH)
# 4 sepatu basah: medium-close, genangan amber foreground
S("04_sepatu_basah", 14, ext(),
  [A("rani", 0, 0, yaw=10, face="worried", clips=[{"clip": "look", "word": 15}])],
  cam(2.2, 5.0, 11.0, 0, 3.6, 0, roll=-1.8),
  vfx=props(box(0, 0.05, 2.3, 5.6, 0.07, 2.4, "#5a6a8a"),
            box(-1.2, 0.1, 2.4, 1.8, 0.05, 0.55, "#ffcf7d"),
            box(1.5, 0.1, 2.0, 1.2, 0.05, 0.45, "#ffe3aa"),
            box(-3.6, 0.5, 1.8, 1.1, 1.0, 1.1, "#7a3b2a")) + [rain(460, 0.3)],
  shadow=SH)
# 5 ganti gembok: room hangat, meja+gembok foreground
S("05_ganti_gembok", 19, room(),
  [A("ratna", -1.5, -0.6, yaw=20, face="angryTalk", clips=[{"clip": "offer", "word": 21}]),
   A("rani", 1.5, -0.6, yaw=-20, face="worried")],
  cam(0.5, 5.6, 13.0, 0, 3.6, -0.4, roll=1.15),
  vfx=props(*(table(0, 1.7) + [box(0, 3.1, 1.6, 1.1, 1.25, 0.36, "#f2c230"),
            cyl(0, 3.9, 1.6, 0.34, 0.65, "#d8cfb8"),
            box(-1.9, 2.68, 1.6, 1.7, 0.35, 1.3, "#fff3d6"),
            box(1.9, 2.72, 1.6, 1.3, 0.45, 1.0, "#e07856")])), shadow=SH)
# 6 sebelum dibuka: room, jam 05.00 + jendela amber
S("06_sebelum_dibuka", 23, room(),
  [A("rani", -1.3, 0, yaw=18, face="worried", clips=[{"clip": "look", "word": 24}])],
  cam(-2.2, 5.5, 12.6, -0.2, 3.8, -0.6, roll=-1.15),
  vfx=props(*door(3.9, -4.4)), shadow=SH)
# 7 tidak berteriak: close single depan fasad amber
S("07_tidak_berteriak", 26, ext(),
  [A("rani", 0, 0, yaw=8, faces=[{"f": 0, "v": "worried"}, {"word": 27, "v": "blank"}, {"word": 28, "v": "dotSmile"}],
     clips=[{"clip": "nod", "word": 27}])],
  cam(1.7, 5.3, 10.2, 0, 3.9, 0, roll=0),
  vfx=props(*locker(-3.0, -2.9)), shadow=SH)
# 8 buka buku: room, buku besar foreground di meja, wajah utuh di belakang
S("08_buka_buku", 29, room(),
  [A("rani", -1.9, -0.8, yaw=22, face="neutralTalk", clips=[{"clip": "hold", "word": 30}]),
   A("ratna", 1.9, -0.9, yaw=-20, face="angryFrown")],
  cam(0.7, 6.5, 12.2, 0, 3.5, 0.2, roll=1.8),
  vfx=props(*(table(0, 1.7) + book(0, 2.62, 1.65, 1.15))), shadow=SH)
# 9 tanda tangan: sisi meja, buku foreground
S("09_tanda_tangan", 34, room(),
  [A("rani", 1.9, -0.7, yaw=-26, face="neutralTalk", clips=[{"clip": "reachForward", "word": 34}]),
   A("ratna", -1.9, -0.9, yaw=24, faces=[{"f": 0, "v": "angryFrown"}, {"word": 37, "v": "stunned"}])],
  cam(-2.8, 6.1, 11.8, 0.1, 3.6, 0.1, roll=-1.15),
  vfx=props(*(table(0.1, 1.7) + book(0.1, 2.62, 1.65, 1.25, rotY=-8))), shadow=SH)
# 10 kolom kecil: insert buku, fasad amber background
S("10_kolom_kecil", 39, ext(), [],
  cam(2.0, 6.6, 9.8, 0.1, 3.0, 1.4, roll=0),
  vfx=props(*(table(0.1, 1.7, w=6.4) + book(0.4, 2.62, 1.6, 1.3, rotY=6) +
              [box(1.55, 2.95, 2.35, 1.4, 0.07, 0.8, "#fde68a", rotY=6)])),
  sound="whoosh", shadow=SH)
# 11 dimas bawa kunci: eksterior jalan ke loker
S("11_dimas_kunci", 43, ext(),
  [A("dimas", 2.6, 0.8, yaw=-62, face="neutralTalk", to=[-0.7, -0.6],
     clips=[{"clip": "walk", "at": -100}, {"clip": "hold", "at": 0}])],
  track([4.0, 5.4, 13.0], [1.8, 3.7, 0.2], [0.8, 5.2, 11.6], [-0.4, 3.7, -0.5], roll=1.15),
  vfx=props(*locker(-3.1, -3.0)), shadow=SH)
# 12 belum kembali: room, nampan di meja, dimas bergegas keluar
S("12_belum_kembali", 48, room(),
  [A("dimas", -1.8, -0.5, yaw=-42, faces=[{"f": 0, "v": "blank"}, {"word": 49, "v": "nervous"}],
     to=[3.2, 0.6], clips=[{"clip": "walk", "at": -100}])],
  track([-2.8, 5.6, 13.2], [-0.8, 3.7, -0.2], [-0.4, 5.3, 12.2], [1.9, 3.7, 0.2], roll=-1.8),
  vfx=props(*(table(-0.6, 1.8, w=4.6) + tray(-0.6, 2.6, 1.75))), shadow=SH)
# 13 ke ruang periksa: jalan sepanjang fasad ke pintu
S("13_ke_ruang_periksa", 50, ext(),
  [A("rani", -3.0, 0.6, yaw=78, face="neutralTalk", to=[2.4, -0.4],
     clips=[{"clip": "walk", "at": -100}])],
  track([3.2, 5.4, 13.2], [-1.8, 3.7, 0.2], [-0.6, 5.2, 12.0], [1.8, 3.7, -0.3], roll=0),
  vfx=props(*door(4.1, -4.8)), sound="whoosh", shadow=SH)
# 14 angkat nampan: depan fasad, nampan foreground
S("14_angkat_nampan", 55, ext(),
  [A("rani", 0, -0.4, yaw=6, faces=[{"f": 0, "v": "neutralTalk"}, {"word": 56, "v": "stunned"}],
     clips=[{"clip": "hold", "word": 55}])],
  cam(-2.9, 5.5, 11.8, 0, 3.8, -0.2, roll=1.8),
  vfx=props(*(table(0, 1.9, w=4.8) + tray(0, 3.55, 1.35, tilt=-10))), shadow=SH)
# 15 kunci berkilau: insert payoff, nampan terangkat + kunci di meja
S("15_kunci_berkilau", 57, ext(), [],
  cam(2.1, 6.2, 10.6, 0.1, 3.0, 1.4, roll=-1.15),
  vfx=props(*(table(0.1, 1.8, w=6.2) + tray(-0.95, 3.4, 1.05, tilt=-20) +
              key(0.85, 2.62, 2.05, 1.3, glow=0.8))),
  sound="hit", shadow=SH)
# 16 semua terdiam: grup depan fasad, kunci di meja foreground
S("16_semua_terdiam", 63, ext(),
  [A("ratna", -2.3, -0.7, yaw=16, face="stunned"),
   A("rekanA", -0.8, -0.9, yaw=-6, face="blank"),
   A("rekanB", 0.8, -0.9, yaw=-16, face="stunned"),
   A("rani", 2.3, -0.7, yaw=-26, face="dotSmile")],
  cam(0.2, 5.7, 15.6, 0, 3.7, -0.6, roll=0, push=0.86),
  vfx=props(*(table(0, 1.9, w=5.2) + key(0.2, 2.62, 2.15, 1.35))), shadow=SH)
# 17 minta maaf: dua tokoh depan, rekan di belakang fasad
S("17_minta_maaf", 65, ext(),
  [A("ratna", -1.4, -0.2, yaw=34, faces=[{"f": 0, "v": "worried"}, {"word": 67, "v": "dotSmile"}],
     clips=[{"clip": "offer", "word": 66}, {"clip": "nod", "word": 68}]),
   A("rani", 1.4, -0.2, yaw=-34, faces=[{"f": 0, "v": "blank"}, {"word": 68, "v": "happyArcs"}],
     clips=[{"clip": "offer", "word": 67}]),
   A("rekanA", 2.7, -2.2, yaw=-18, face="happyArcs"),
   A("rekanB", -2.7, -2.2, yaw=18, face="dotSmile")],
  cam(0.4, 5.4, 14.8, 0, 3.7, -0.4, roll=1.15),
  vfx=props(*locker(3.4, -3.4)), shadow=SH)
# 18 buku dibaca: room, tim di meja
S("18_buku_dibaca", 71, room(),
  [A("rani", -1.8, -0.8, yaw=22, face="neutralTalk", clips=[{"clip": "hold", "word": 74}]),
   A("ratna", 0.4, -1.0, yaw=-8, face="dotSmile"),
   A("rekanA", 2.3, -0.8, yaw=-22, face="happyArcs")],
  track([-3.8, 5.9, 13.0], [-0.8, 3.7, -0.4], [2.8, 5.6, 12.0], [0.6, 3.7, -0.5], roll=-1.15),
  vfx=props(*(table(0, 1.7) + book(-0.2, 2.62, 1.65, 1.2, rotY=-6))), shadow=SH)
# 19 keras-keras: grup eksterior, buku foreground
S("19_keras_keras", 77, ext(),
  [A("rani", 0, -0.5, yaw=6, faces=[{"f": 0, "v": "neutralTalk"}, {"word": 79, "v": "bigHappy"}],
     clips=[{"clip": "presentPlate", "word": 78}]),
   A("dimas", -2.2, -1.0, yaw=22, face="happyArcs", clips=[{"clip": "nod", "word": 78}]),
   A("rekanB", 2.2, -1.0, yaw=-22, face="dotSmile")],
  cam(0.8, 5.7, 14.6, 0, 3.7, -0.5, roll=1.8),
  vfx=props(*(table(0, 1.8, w=5.0) + book(0, 2.62, 1.75, 1.05))), shadow=SH)
# 20 sebelum tuduhan: dua tokoh + loker + gembok meja
S("20_sebelum_tuduhan", 80, ext(),
  [A("ratna", 1.5, -0.4, yaw=-20, face="dotSmile", clips=[{"clip": "nod", "word": 81}]),
   A("rani", -1.5, -0.4, yaw=20, face="happyArcs")],
  cam(-0.5, 5.5, 13.0, 0, 3.7, -0.4, roll=-1.8),
  vfx=props(*(locker(-3.2, -3.2) + table(0.6, 1.9, w=3.8) +
              [box(0.6, 2.9, 1.85, 0.8, 0.9, 0.3, "#f2c230"),
               cyl(0.6, 3.55, 1.85, 0.26, 0.5, "#d8cfb8")])), shadow=SH)
# 21 sarung tangan: close, kotak sarung foreground
S("21_sarung_tangan", 84, ext(),
  [A("rani", 0, -0.3, yaw=8, faces=[{"f": 0, "v": "bigHappy"}, {"word": 86, "v": "happyArcs"}],
     clips=[{"clip": "hold", "word": 86}])],
  cam(2.0, 5.4, 11.0, 0, 3.8, -0.2, roll=0),
  vfx=props(*(table(0, 1.8, w=4.4) +
              [box(0, 2.78, 1.75, 2.1, 0.55, 1.4, "#7dd3fc"),
               box(-0.45, 3.15, 1.75, 0.72, 0.22, 1.0, "#fff6e0"),
               box(0.45, 3.15, 1.75, 0.72, 0.22, 1.0, "#ffe3aa")])), shadow=SH)
# 22 buka klinik: pintu bercahaya amber, wave
S("22_buka_klinik", 89, ext(),
  [A("rani", -0.45, 0, yaw=16, face="bigHappy", clips=[{"clip": "wave", "word": 91}]),
   A("rekanA", 1.7, -0.8, yaw=-10, face="happyArcs")],
  cam(0.6, 5.3, 13.8, 0, 3.7, -0.4, roll=-1.15),
  vfx=props(*door(-3.9, -4.4, open_glow=True)), shadow=SH)
# 23 end card: grup depan fasad klinik, push-in pelan + hold
S("23_end_card", 94, ext(),
  [A("rani", -1.5, -0.4, yaw=12, faces=[{"f": 0, "v": "bigHappy"}, {"word": 97, "v": "happyArcs"}],
     clips=[{"clip": "wave", "word": 95}]),
   A("ratna", 0.6, -0.9, yaw=-10, face="dotSmile"),
   A("dimas", 2.35, -1.4, yaw=-20, face="happyArcs"),
   A("rekanA", -2.75, -1.3, yaw=18, face="happyArcs")],
  cam(0.2, 5.8, 17.2, 0, 3.7, -0.7, roll=1.15, push=0.88),
  vfx=props(*(table(3.6, 1.6, w=2.6) + key(3.6, 2.62, 1.55, 0.95, glow=0.4))),
  shadow=SH)

story = {"names": ["Rani"], "sfx": [], "endHoldFrames": 60,
         "width": 1080, "height": 1920, "shots": shots}
(HERE / "story.json").write_text(json.dumps(story, indent=1))
print(len(shots), "shots; cues", [s["cue"] for s in shots])
print("sets", sorted({s["set"] for s in shots}), "looks", sorted({s["look"] for s in shots}))
