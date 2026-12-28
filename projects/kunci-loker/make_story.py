#!/usr/bin/env python3
"""Custom-shots story: Kunci Loker Obat yang Hilang (contoh Clara-Vale, orisinal).
Prop enum engine terbatas (spear/ticket/photo/coat/pencil/tickets/hat):
kunci/buku/gembok/nampan/loker TIDAK diklaim sebagai prop enum — digambarkan
lewat staging vfx 'props' (box/cyl) + insert shot + papan tanda salib klinik.
"""
import json, pathlib

HERE = pathlib.Path(__file__).parent
INTERIOR = {"lights": {"hemi": {"sky": "#e6f2ef", "ground": "#8a7a6a", "intensity": 1.9},
                       "key": {"color": "#fff0dc", "intensity": 1.8, "from": [0.5, 0.8, 0.7], "shadow": True}}}

def clinic(wall="#cfe3dd", tile="#2f7f86", floor="#e8ecea", table_x=0, table_z=-4.0,
           chairs=None, window_glow=0.75, sky="#bcd3e8", table=True):
    return {"set": "kitchen", "look": "INTERIOR_NEUTRAL", "lookOverrides": INTERIOR,
            "setParams": {"wall": wall, "wallDark": "#a9c4bc", "mortar": "#8fa8a0",
                          "tile": tile, "tileDark": "#1f5c63", "tileBand": [6.8, 8.8],
                          "stoneBand": None, "floor": floor, "floorDark": "#c9cfcb",
                          "ceiling": "#eef2f0",
                          "window": {"z": -5.5, "width": 5, "y0": 6.0, "y1": 9.8, "glow": window_glow, "sky": sky},
                          "table": ({"x": table_x, "z": table_z, "yaw": 0, "length": 6.2, "width": 2.3, "height": 2.55, "color": "#b9c9c4"} if table else None),
                          "chairs": chairs if chairs is not None else [], "chair": "#eef4f2"}}

def A(ch, x, z, yaw=0, face="neutralTalk", clips=None, faces=None, to=None, prop=None, look=None):
    a = {"character": ch, "pos": [x, z], "yaw": yaw,
         "faces": faces or [{"f": 0, "v": face}], "contactShadow": 0.75}
    if clips: a["clips"] = clips
    if to: a["to"] = to
    if prop: a["prop"] = prop
    if look: a["look"] = look
    return a

def cam(p0, t0, p1=None, t1=None, fov=47, ease="linear"):
    keys = [{"u": 0, "pos": p0, "target": t0}]
    if p1: keys.append({"u": 1, "pos": p1, "target": t1 or t0, "ease": ease})
    return {"fov": fov, "keys": keys}

def push(cx, cy, cz, tx, ty, tz, amt=0.14, fov=47):
    p1 = [cx + (tx - cx) * amt, cy + (ty - cy) * amt * 0.4, cz + (tz - cz) * amt]
    return cam([cx, cy, cz], [tx, ty, tz], p1, [tx, ty, tz], fov=fov)

def props(*items):
    return [{"type": "props", "items": list(items)}]

def box(x, y, z, w, h, d, c, **kw):
    return {"shape": "box", "pos": [x, y, z], "size": [w, h, d], "color": c, **kw}

def cyl(x, y, z, r, h, c, **kw):
    return {"shape": "cyl", "pos": [x, y, z], "size": [r, h, r], "color": c, **kw}

# --- staging helpers (box/cyl primitives, bukan prop enum) ---
def locker(x=-3.4, z=-9.2, open_door=False):
    items = [box(x, 3.6, z, 4.6, 7.2, 1.1, "#2f7f86"),
             box(x - 1.15, 5.2, z + 0.58, 2.0, 3.2, 0.08, "#35919a"),
             box(x + 1.15, 5.2, z + 0.58, 2.0, 3.2, 0.08, "#2a727b"),
             box(x - 1.15, 1.8, z + 0.58, 2.0, 3.0, 0.08, "#2a727b"),
             box(x + 1.15, 1.8, z + 0.58, 2.0, 3.0, 0.08, "#35919a")]
    for dx in (-1.15, 1.15):  # vents + handles
        for i in range(3):
            items.append(box(x + dx, 6.3 - i * 0.35, z + 0.64, 1.2, 0.12, 0.05, "#17484e"))
        items.append(box(x + dx + (0.75 if dx < 0 else -0.75), 4.6, z + 0.68, 0.16, 0.9, 0.12, "#d7dee2"))
    if open_door:  # pintu kanan atas terbuka: panel gelap + botol obat silinder
        items.append(box(x + 1.15, 5.2, z + 0.62, 1.9, 3.1, 0.06, "#10262b"))
        for i, c in enumerate(["#f8fafc", "#fbbf24", "#7dd3fc"]):
            items.append(cyl(x + 0.55 + i * 0.6, 4.35, z + 0.75, 0.22, 0.85, c))
        items.append(box(x + 2.45, 5.2, z + 1.15, 0.1, 3.2, 2.0, "#35919a", rotY=28))
    # gembok emas di pintu kiri atas
    items += [box(x - 0.35, 4.35, z + 0.78, 0.62, 0.72, 0.22, "#f2c230"),
              cyl(x - 0.35, 4.85, z + 0.78, 0.2, 0.42, "#cbd5e1")]
    return items

def cross_sign(x, y, z, s=1.0):
    return [box(x, y, z, 2.6 * s, 2.6 * s, 0.18, "#f8fafc"),
            box(x, y, z + 0.14, 0.62 * s, 1.8 * s, 0.1, "#0f766e"),
            box(x, y, z + 0.14, 1.8 * s, 0.62 * s, 0.1, "#0f766e")]

def book(x, y, z, s=1.0, rotY=0):
    items = [box(x, y, z, 3.4 * s, 0.22, 2.4 * s, "#1d4ed8", rotY=rotY),
             box(x - 0.82 * s, y + 0.16, z, 1.55 * s, 0.1, 2.15 * s, "#fff7e6", rotY=rotY),
             box(x + 0.82 * s, y + 0.16, z, 1.55 * s, 0.1, 2.15 * s, "#fffdf4", rotY=rotY),
             box(x, y + 0.2, z, 0.14 * s, 0.14, 2.15 * s, "#93c5fd", rotY=rotY)]
    for i in range(4):  # garis tulisan (bukan teks, tidak bisa terbalik)
        items.append(box(x - 0.82 * s, y + 0.23, z - 0.75 * s + i * 0.45 * s, 1.15 * s, 0.04, 0.12 * s, "#64748b", rotY=rotY))
        items.append(box(x + 0.82 * s, y + 0.23, z - 0.75 * s + i * 0.45 * s, 1.15 * s, 0.04, 0.12 * s, "#94a3b8", rotY=rotY))
    # coretan tanda tangan di halaman kanan bawah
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
    items = [box(x, y, z, 3.6, 0.16, 2.5, "#cbd5e1", rotX=tilt),
             box(x, y + 0.18, z - 1.2, 3.6, 0.36, 0.14, "#94a3b8", rotX=tilt),
             box(x, y + 0.18, z + 1.2, 3.6, 0.36, 0.14, "#e2e8f0", rotX=tilt),
             box(x - 1.75, y + 0.18, z, 0.14, 0.36, 2.5, "#aebac6", rotX=tilt),
             box(x + 1.75, y + 0.18, z, 0.14, 0.36, 2.5, "#aebac6", rotX=tilt)]
    return items

shots = []
def S(id, cue, scene, actors, camera, vfx=None, sound=None, shadow=None):
    s = {"id": id, "cue": cue, **scene, "actors": actors, "camera": camera, "motionBlur": "off"}
    if vfx: s["vfx"] = vfx
    if sound: s["sound"] = sound
    if shadow: s["shadow"] = shadow
    shots.append(s)

# 1a hook: loker + tuduhan (frame pertama konflik)
S("01_hook_loker", 0, clinic(wall="#d7e6e1", table=False),
  [A("rani", 0.9, -5.8, yaw=-18, faces=[{"f": 0, "v": "stunned"}, {"word": 3, "v": "worried"}]),
   A("ratna", 3.3, -5.4, yaw=-38, face="angryTalk",
     clips=[{"clip": "offer", "word": 1}])],
  push(0.5, 4.9, 11.0, 0.2, 4.0, -5.8, 0.11),
  vfx=props(*(locker(-2.7, -9.2, open_door=True) + cross_sign(3.0, 8.7, -10.6, 0.85))),
  sound="hit")
# 1b dituduh menghilangkan kunci
S("02_dituduh", 4, clinic(wall="#cfe0da", table=False),
  [A("rani", -0.7, -4.8, yaw=14, faces=[{"f": 0, "v": "worried"}, {"word": 6, "v": "nervous"}],
     clips=[{"clip": "deny", "word": 5}]),
   A("ratna", 2.2, -5.0, yaw=-30, face="angryFrown",
     clips=[{"clip": "reachForward", "word": 4}])],
  push(0.6, 4.7, 10.6, 0.4, 4.1, -5.2, 0.11),
  vfx=props(*locker(-3.9, -9.2, open_door=True)))
# 2 kilas balik: pulang malam, jalan basah
S("03_pulang_malam", 9,
  {"set": "waterStreet", "look": "NIGHT_EMBER",
   "setParams": {"flames": False, "houses": {"lit": 0.35, "wall": "#9db4c0", "roofColor": "#33566b"}}},
  [A("rani", -2.0, 2.0, yaw=90, face="dotSmile", to=[3.2, -3.0],
     clips=[{"clip": "walk", "at": -100}])],
  cam([-2.0, 4.8, 16.5], [-1.8, 3.8, -1], [2.2, 4.8, 13.5], [1.8, 3.8, -3.5]),
  vfx=props(box(0.5, 0.04, -0.5, 9, 0.06, 4.5, "#33566b")) + [{"type": "rain", "count": 500, "box": [26, 18, 8], "centre": [0, 9, -10], "opacity": 0.35, "length": 1.4, "width": 0.02}],
  shadow={"focus": [0, 0, -4], "extent": 40})
# 3 sepatu basah: low angle + genangan
S("04_sepatu_basah", 14,
  {"set": "waterCourtyard", "look": "RAIN_OVERCAST",
   "setParams": {"stone": "#b9c9c9", "floor": "#8fa5a8", "carpet": None, "banner": "#0f766e"}},
  [A("rani", 0, -2.0, yaw=8, face="worried", clips=[{"clip": "look", "word": 15}])],
  cam([3.2, 2.0, 8.6], [0, 2.6, -2], [2.8, 3.8, 9.6], [0, 3.8, -2], ease="easeOutQuad"),
  vfx=props(box(0, 0.05, 1.9, 5.2, 0.07, 2.4, "#5b8fa8"),
            box(-1.2, 0.1, 2.1, 1.6, 0.05, 0.5, "#bfe3f2"),
            box(1.4, 0.1, 1.6, 1.1, 0.05, 0.4, "#d9f2fc"))
    + [{"type": "rain", "count": 450, "box": [22, 16, 7], "centre": [0, 8, -10], "opacity": 0.32, "length": 1.3, "width": 0.02}],
  shadow={"focus": [0, 0, -4], "extent": 34})
# 4 atasan suruh ganti gembok: gembok baru di meja (insert staging)
S("05_ganti_gembok", 19, clinic(wall="#e3e0d2", tile="#7d8fae"),
  [A("ratna", -2.2, -5.4, yaw=24, face="angryTalk", clips=[{"clip": "offer", "word": 21}]),
   A("rani", 2.3, -5.6, yaw=-24, face="worried")],
  push(0.2, 5.8, 11.0, 0, 3.9, -4.8, 0.1),
  vfx=props(box(0, 3.08, -3.9, 0.95, 1.05, 0.34, "#f2c230"),
            cyl(0, 3.78, -3.9, 0.3, 0.6, "#cbd5e1"),
            box(-2.0, 2.85, -3.9, 2.2, 0.35, 1.6, "#f8fafc"),
            box(2.0, 2.9, -4.0, 1.5, 0.45, 1.1, "#7dd3fc")))
# 5 sebelum klinik dibuka: ruang tunggu + jam (borough room, tanpa label teks)
S("06_sebelum_dibuka", 23,
  {"set": "borough", "look": "INTERIOR_NEUTRAL", "lookOverrides": INTERIOR,
   "setParams": {"room": True, "noCoat": True}},
  [A("rani", -1.9, 0.6, yaw=20, face="worried", clips=[{"clip": "look", "word": 24}])],
  cam([-3.4, 5.0, 16.0], [-0.8, 4.2, -1], [2.4, 5.0, 16.0], [1.4, 4.2, -1]),
  vfx=props(*(cross_sign(4.0, 7.7, -4.55, 0.75) +
              [box(4.0, 3.1, -4.4, 3.2, 6.2, 0.35, "#33566b"),
               box(4.0, 3.1, -4.18, 2.5, 5.4, 0.12, "#9fc6d8")])))
# 6 Rani tidak berteriak: close-up tenang
S("07_tidak_berteriak", 26, clinic(wall="#d9e8e2", table=False),
  [A("rani", 0, -3.4, yaw=6, faces=[{"f": 0, "v": "worried"}, {"word": 27, "v": "blank"}, {"word": 28, "v": "dotSmile"}],
     clips=[{"clip": "nod", "word": 27}])],
  push(1.3, 4.9, 4.4, 0, 4.6, -3.4, 0.11),
  vfx=props(*(locker(3.9, -9.2) + cross_sign(-3.4, 8.7, -10.6, 0.8))))
# 7 membuka buku: insert meja, buku staging box
S("08_buka_buku", 29, clinic(wall="#e6ead9", tile="#5b8a72"),
  [A("rani", -2.0, -5.8, yaw=28, face="neutralTalk", clips=[{"clip": "hold", "word": 30}]),
   A("ratna", 2.1, -6.1, yaw=-26, face="angryFrown")],
  cam([0.4, 9.6, 4.2], [0, 3.2, -4.2], [0.1, 8.4, 2.8], [0, 3.2, -4.2], fov=42),
  vfx=props(*book(0, 2.78, -4.0, 1.25)))
# 8 menunjuk tanda tangan: over-shoulder samping
S("09_tanda_tangan", 34, clinic(wall="#dfe7dd", tile="#5b8a72"),
  [A("rani", 2.2, -5.6, yaw=-32, face="neutralTalk", clips=[{"clip": "reachForward", "word": 34}]),
   A("ratna", -2.2, -6.2, yaw=30, faces=[{"f": 0, "v": "angryFrown"}, {"word": 37, "v": "stunned"}])],
  push(-1.0, 6.6, 7.2, 0.2, 3.4, -4.2, 0.12, fov=42),
  vfx=props(*book(0.2, 2.78, -4.0, 1.35, rotY=-8)))
# 9 kolom kecil tertulis: insert halaman dekat
S("10_kolom_kecil", 39, clinic(wall="#e9e4d4", tile="#8a7f5c", table_x=0),
  [],
  cam([2.6, 7.4, 2.2], [0.2, 2.9, -4.0], [1.8, 6.6, 1.2], [0.2, 2.9, -4.0], fov=40),
  vfx=props(*(book(0.2, 2.78, -4.0, 1.7, rotY=6) +
              [box(1.65, 3.15, -3.15, 1.5, 0.07, 0.85, "#fde68a", rotY=6)])),
  sound="whoosh")
# 10 kilas balik Dimas bawa kunci koridor (kunci staging di tangan depan)
S("11_dimas_kunci", 43, clinic(wall="#cfdbe8", tile="#4a6b8a", table=False),
  [A("dimas", 3.0, 0.5, yaw=-55, face="neutralTalk", to=[-0.6, -5.8],
     clips=[{"clip": "walk", "at": -100}, {"clip": "hold", "at": 0}])],
  cam([5.2, 4.9, 12.5], [1.6, 3.8, -1.5], [3.2, 4.9, 9.0], [0.2, 3.8, -4.5]),
  vfx=props(*(locker(-3.9, -9.2) + cross_sign(3.6, 8.5, -10.6, 0.85))))
# 11 belum kembali: Dimas letakkan nampan, bergegas keluar
S("12_belum_kembali", 48, clinic(wall="#e2e8f0", tile="#64748b"),
  [A("dimas", -2.4, -5.2, yaw=55, faces=[{"f": 0, "v": "blank"}, {"word": 49, "v": "nervous"}],
     to=[4.8, -1.5], clips=[{"clip": "walk", "at": -100}])],
  cam([-5.0, 5.4, 11.0], [-1, 3.9, -4.4], [2.8, 5.4, 12.0], [1.6, 3.9, -3.6]),
  vfx=props(*tray(0.4, 2.8, -4.0)))
# 12 Rani berjalan ke ruang periksa
S("13_ke_ruang_periksa", 50,
  {"set": "borough", "look": "INTERIOR_NEUTRAL", "lookOverrides": INTERIOR,
   "setParams": {"room": True, "noCoat": True}},
  [A("rani", -4.2, 2.6, yaw=90, face="neutralTalk", to=[3.4, 0.2],
     clips=[{"clip": "walk", "at": -100}])],
  cam([4.2, 4.8, 14], [-2, 3.9, 1], [-1.2, 4.8, 14], [1.6, 3.9, 0]),
  vfx=props(*(cross_sign(4.9, 7.5, -4.55, 0.7) +
              [box(4.9, 3.0, -4.4, 3.0, 6.0, 0.35, "#0f766e"),
               box(4.9, 3.0, -4.18, 2.3, 5.2, 0.12, "#ccfbf1")])),
  sound="whoosh")
# 13 mengangkat nampan
S("14_angkat_nampan", 55, clinic(wall="#e0f2f1", tile="#2f7f86", table=False),
  [A("rani", 0, -5.7, yaw=4, faces=[{"f": 0, "v": "neutralTalk"}, {"word": 56, "v": "stunned"}],
     clips=[{"clip": "hold", "word": 55}])],
  cam([-6.4, 5.2, 8.2], [0, 4.0, -5.0], [6.0, 5.2, 8.6], [0, 4.0, -5.0], ease="easeInOutSine"),
  vfx=props(*tray(0, 3.6, -4.35, tilt=-14)))
# 14 kunci berkilau di bawah nampan: insert payoff
S("15_kunci_berkilau", 57, clinic(wall="#e8f4f1", tile="#2f7f86"),
  [],
  push(2.0, 7.0, 3.2, 0.0, 3.1, -4.0, 0.16, fov=40),
  vfx=props(*(tray(-1.1, 4.15, -4.7, tilt=-20) + key(0.55, 2.85, -3.85, 1.35, glow=0.8))),
  sound="hit")
# 15 semua terdiam: group reaction
S("16_semua_terdiam", 63, clinic(wall="#dfe9e4"),
  [A("ratna", -2.5, -5.0, yaw=16, face="stunned"),
   A("rekanA", -0.8, -5.8, yaw=-6, face="blank"),
   A("rekanB", 1.0, -5.8, yaw=-20, face="stunned"),
   A("rani", 2.7, -5.2, yaw=-34, face="dotSmile")],
  cam([0.1, 5.4, 8.0], [0.1, 4.0, -5.4], [0.1, 6.2, 13.0], [0.1, 3.9, -5.4], ease="easeOutQuad"),
  vfx=props(*key(0.4, 2.82, -3.9, 1.0)))
# 16 atasan meminta maaf
S("17_minta_maaf", 65, clinic(wall="#e7e2d6", tile="#8a6d4a", table=False),
  [A("ratna", -1.8, -4.8, yaw=42, faces=[{"f": 0, "v": "worried"}, {"word": 67, "v": "dotSmile"}],
     clips=[{"clip": "offer", "word": 66}, {"clip": "nod", "word": 68}]),
   A("rani", 1.6, -4.8, yaw=-42, faces=[{"f": 0, "v": "blank"}, {"word": 68, "v": "happyArcs"}],
     clips=[{"clip": "offer", "word": 67}]),
   A("rekanA", 3.3, -6.6, yaw=-24, face="happyArcs"),
   A("rekanB", -3.1, -6.6, yaw=24, face="dotSmile")],
  push(0.1, 4.9, 12.8, 0, 4.0, -5.2, 0.09),
  vfx=props(*locker(4.4, -9.2)))
# 17a buku dibaca: tim di meja
S("18_buku_dibaca", 71, clinic(wall="#eef3e4", tile="#6b8f5a", window_glow=1.0, sky="#ffe9c4"),
  [A("rani", -2.2, -5.7, yaw=26, face="neutralTalk", clips=[{"clip": "hold", "word": 74}]),
   A("ratna", 0.9, -6.1, yaw=-12, face="dotSmile"),
   A("rekanA", 2.9, -5.8, yaw=-28, face="happyArcs")],
  cam([-5.4, 6.0, 10.0], [-0.4, 3.9, -5.0], [3.6, 6.0, 10.8], [0.6, 3.9, -5.2]),
  vfx=props(*book(-0.4, 2.78, -4.0, 1.3, rotY=-6)))
# 17b selalu dibaca keras-keras
S("19_keras_keras", 77, clinic(wall="#f0ead8", tile="#8a7f5c", window_glow=1.0, sky="#ffe9c4"),
  [A("rani", 0, -5.5, yaw=5, faces=[{"f": 0, "v": "neutralTalk"}, {"word": 79, "v": "bigHappy"}],
     clips=[{"clip": "presentPlate", "word": 78}]),
   A("dimas", -3.1, -6.0, yaw=28, face="happyArcs", clips=[{"clip": "nod", "word": 78}]),
   A("rekanB", 3.1, -6.0, yaw=-28, face="dotSmile")],
  push(0.7, 5.6, 11.2, 0, 4.0, -5.4, 0.1),
  vfx=props(*book(0, 2.78, -4.0, 1.15)))
# 18 sebelum tuduhan apa pun: gembok cadangan masuk laci / loker tertutup rapi
S("20_sebelum_tuduhan", 80, clinic(wall="#dbe7e2"),
  [A("ratna", 1.7, -5.6, yaw=-22, face="dotSmile", clips=[{"clip": "nod", "word": 81}]),
   A("rani", -2.1, -5.8, yaw=24, face="happyArcs")],
  push(-0.2, 5.2, 10.8, -0.1, 4.0, -5.6, 0.1),
  vfx=props(*(locker(-4.2, -9.2) + [box(0.6, 3.05, -3.9, 0.8, 0.9, 0.3, "#f2c230"),
                                     cyl(0.6, 3.7, -3.9, 0.26, 0.5, "#cbd5e1")])))
# 19a tersenyum memakai sarung tangan (kotak sarung + tangan hold)
S("21_sarung_tangan", 84, clinic(wall="#e8f2ec", tile="#3d8a7a", window_glow=1.05, sky="#ffedb8"),
  [A("rani", 0, -4.9, yaw=6, faces=[{"f": 0, "v": "bigHappy"}, {"word": 86, "v": "happyArcs"}],
     clips=[{"clip": "hold", "word": 86}])],
  push(1.8, 5.2, 8.8, 0, 4.15, -5.0, 0.11),
  vfx=props(box(0, 2.98, -3.95, 2.2, 0.55, 1.5, "#7dd3fc"),
            box(-0.45, 3.35, -3.95, 0.75, 0.22, 1.05, "#f8fafc"),
            box(0.45, 3.35, -3.95, 0.75, 0.22, 1.05, "#e0f2fe")))
# 19b membuka klinik tepat waktu: pintu + cahaya pagi (street pale)
S("22_buka_klinik", 89,
  {"set": "waterStreet", "look": "PEACH_HIGHKEY",
   "setParams": {"flames": False, "houses": {"lit": 0.1, "wall": "#e8f0ec", "roofColor": "#2f7f86"}}},
  [A("rani", -1.5, -2.0, yaw=18, face="bigHappy", clips=[{"clip": "wave", "word": 91}]),
   A("rekanA", 1.3, -3.2, yaw=-8, face="happyArcs")],
  cam([0.4, 4.0, 15.5], [-0.8, 3.9, -2.8], [0.4, 7.6, 17.5], [-0.8, 4.3, -3.0], ease="easeOutQuad"),
  vfx=props(*(cross_sign(-4.2, 8.6, -8.5, 1.05) +
              [box(-4.2, 3.4, -8.7, 4.2, 6.8, 0.4, "#0f766e"),
               box(-4.2, 3.4, -8.45, 3.3, 5.9, 0.14, "#ccfbf1"),
               box(-4.2, 3.4, -8.36, 0.18, 5.9, 0.1, "#0f766e")])),
  shadow={"focus": [-2, 0, -4], "extent": 42})
# 20 end: fasad klinik buka, kunci di papan, pull-back + hold
S("23_end_card", 94,
  {"set": "waterCourtyard", "look": "DAY_SUN",
   "setParams": {"stone": "#dfe9e4", "floor": "#b7c9c2", "carpet": "#0f766e", "banner": "#0f766e", "emblem": "#f8fafc"}},
  [A("rani", -1.6, -1.8, yaw=10, faces=[{"f": 0, "v": "bigHappy"}, {"word": 97, "v": "happyArcs"}],
     clips=[{"clip": "wave", "word": 95}]),
   A("ratna", 1.2, -2.6, yaw=-12, face="dotSmile"),
   A("dimas", 3.1, -3.6, yaw=-24, face="happyArcs"),
   A("rekanA", -3.5, -3.4, yaw=22, face="happyArcs")],
  cam([0, 4.9, 14.0], [0, 4.1, -2.4], [0, 7.0, 20.5], [0, 4.2, -2.6], ease="easeOutQuad"),
  vfx=props(*(cross_sign(0, 10.6, -21.4, 1.5) + key(4.3, 5.4, -6.2, 1.05, glow=0.35) +
              [box(4.3, 5.4, -6.55, 2.3, 2.9, 0.22, "#8a6a42"),
               box(4.3, 2.0, -6.55, 0.35, 4.0, 0.35, "#6b4f30")])),
  shadow={"focus": [0, 0, -6], "extent": 46})

story = {"names": ["Rani"], "sfx": [], "endHoldFrames": 60,
         "width": 1080, "height": 1920, "shots": shots}
(HERE / "story.json").write_text(json.dumps(story, indent=1))
print(len(shots), "shots; cues", [s["cue"] for s in shots])
print("sets", sorted({s["set"] for s in shots}))
