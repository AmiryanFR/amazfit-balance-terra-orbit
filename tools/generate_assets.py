#!/usr/bin/env python3
"""
Asset Generator v3.0 for Amazfit Balance (480x480) Animated Space Watch Face: "TERRA ORBIT"
- Maximum-size centerpiece: 320x320px sprite with r=125px (250px diameter!) photorealistic Earth
  centered at (240, 240), filling the exact space between the top clock and bottom telemetry rows
  without colliding with any informational row.
- Slower, ultra-smooth rotation: 48 seamless frames @ 3 FPS (16.0 seconds per full 360-degree turn).
- Proportionally larger, realistic 3D-shaded Moon (r=10.5..13.5px) with lunar maria & craters
  orbiting smoothly around Earth.
- Low-power (<10% OPR) matching 250px crescent-wireframe Earth AOD mode.
"""

import math
import os
import random
from PIL import Image, ImageDraw, ImageFilter, ImageFont

ROOT = "/home/antigravity/amazfit-balance-terra-orbit"
OUT_DIR = os.path.join(ROOT, "assets", "480x480-amazfit-balance")
ANIM_DIR = os.path.join(OUT_DIR, "anim")
PREVIEW_DIR = os.path.join(ROOT, "previews")
os.makedirs(ANIM_DIR, exist_ok=True)
os.makedirs(PREVIEW_DIR, exist_ok=True)

FONT_BOLD = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"
FONT_REG = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"

BLACK = (0, 0, 0, 255)
TRANSPARENT = (0, 0, 0, 0)
WHITE = (255, 255, 255, 255)
GRAY_TRACK = (24, 24, 24, 255)
GRAY_TICK_MINOR = (38, 38, 38, 255)
GRAY_TICK_MAJOR = (78, 78, 78, 255)
GRAY_AOD = (150, 150, 150, 255)

SPACE_CYAN = (68, 224, 255, 255)      # #44E0FF
SPACE_CYAN_AOD = (34, 168, 198, 255)  # #22A8C6
ORBIT_GREEN = (0, 230, 118, 255)      # #00E676
HEART_CORAL = (255, 68, 102, 255)     # #FF4466

SS = 4


def draw_rounded_arc(draw, cx, cy, r, width, start_deg, end_deg, color):
    bbox = [cx - r, cy - r, cx + r, cy + r]
    draw.arc(bbox, start=start_deg - 90, end=end_deg - 90, fill=color, width=width)
    cap_r = width / 2.0
    for deg in (start_deg, end_deg):
        rad = math.radians(deg - 90)
        ex = cx + (r - width / 2.0) * math.cos(rad)
        ey = cy + (r - width / 2.0) * math.sin(rad)
        draw.ellipse([ex - cap_r, ey - cap_r, ex + cap_r, ey + cap_r], fill=color)


def build_earth_textures(tex_w=540, tex_h=270):
    """Build high-resolution equirectangular Earth maps with realistic geography & biomes."""
    land_img = Image.new("L", (tex_w, tex_h), 0)
    ld = ImageDraw.Draw(land_img)

    def poly(coords, fill=255):
        pts = [((lon + 180.0) / 360.0 * tex_w, (90.0 - lat) / 180.0 * tex_h) for lon, lat in coords]
        ld.polygon(pts, fill=fill)

    # North America
    poly([
        (-168, 65), (-160, 71), (-135, 70), (-110, 70), (-92, 68), (-82, 63), (-94, 59),
        (-86, 52), (-78, 53), (-79, 62), (-65, 60), (-55, 52), (-60, 46), (-67, 45),
        (-70, 41), (-76, 35), (-81, 31), (-80, 25), (-82, 26), (-83, 30), (-90, 29),
        (-97, 26), (-96, 19), (-87, 21), (-88, 16), (-83, 14), (-83, 9), (-78, 8),
        (-85, 11), (-92, 15), (-105, 19), (-110, 24), (-114, 31), (-112, 23), (-117, 32),
        (-123, 38), (-125, 48), (-132, 55), (-142, 60), (-154, 58), (-162, 56)
    ])
    poly([(-85, 22), (-79, 23), (-74, 20), (-77, 19), (-82, 21)])
    poly([(-74, 19), (-68, 18), (-69, 17), (-73, 18)])
    poly([(-54, 60), (-42, 60), (-32, 68), (-18, 76), (-22, 82), (-46, 83), (-62, 78), (-56, 70)])
    poly([(-82, 64), (-70, 62), (-64, 68), (-78, 73), (-86, 70)])
    poly([(-118, 70), (-102, 70), (-104, 74), (-116, 74)])
    poly([(-24, 64), (-14, 64), (-14, 66), (-23, 66)])
    # South America
    poly([
        (-78, 9), (-72, 12), (-62, 10), (-50, 1), (-41, -3), (-35, -6), (-38, -14),
        (-41, -22), (-49, -27), (-54, -35), (-62, -40), (-67, -50), (-68, -55),
        (-74, -52), (-73, -40), (-71, -30), (-71, -18), (-78, -12), (-81, -5), (-79, 2)
    ])
    # Europe
    poly([
        (-9, 37), (-5, 36), (0, 39), (3, 43), (8, 44), (10, 44), (15, 40), (18, 40),
        (16, 42), (13, 45), (17, 43), (22, 37), (25, 41), (29, 41), (28, 44), (32, 46),
        (38, 46), (40, 44), (48, 47), (58, 55), (60, 66), (44, 68), (36, 69), (28, 71),
        (18, 69), (12, 65), (5, 61), (6, 58), (11, 59), (14, 56), (19, 60), (22, 65),
        (25, 65), (21, 60), (28, 60), (22, 57), (18, 54), (10, 54), (8, 57), (8, 54),
        (3, 51), (-4, 48), (-2, 43), (-9, 43)
    ])
    poly([(-6, 50), (1, 51), (1, 53), (-2, 56), (-5, 58), (-6, 55), (-3, 52)])
    poly([(-10, 52), (-6, 52), (-6, 55), (-9, 55)])
    # Africa
    poly([
        (-17, 15), (-16, 21), (-10, 31), (-6, 36), (3, 37), (11, 37), (11, 33), (20, 31),
        (25, 32), (32, 31), (34, 28), (38, 21), (43, 12), (51, 11), (48, 4), (41, -2),
        (40, -11), (40, -17), (35, -25), (28, -33), (18, -34), (15, -26), (12, -16),
        (12, -6), (9, 4), (2, 6), (-8, 5), (-15, 11)
    ])
    poly([(44, -25), (47, -25), (50, -13), (48, -12), (44, -19)])
    # Asia
    poly([
        (26, 40), (36, 36), (36, 31), (35, 29), (43, 13), (53, 16), (59, 22), (56, 26),
        (50, 29), (56, 27), (66, 25), (70, 22), (73, 18), (77, 8), (80, 12), (86, 20),
        (91, 22), (96, 16), (99, 13), (101, 5), (104, 1), (103, 7), (100, 13), (106, 10),
        (109, 12), (108, 17), (106, 21), (114, 22), (121, 25), (122, 31), (120, 36),
        (122, 37), (118, 39), (124, 40), (127, 35), (129, 36), (129, 41), (135, 44),
        (141, 52), (138, 57), (148, 60), (160, 60), (157, 52), (162, 57), (170, 62),
        (178, 66), (160, 70), (135, 72), (105, 76), (82, 72), (68, 70), (60, 68),
        (56, 54), (48, 46), (40, 43), (36, 41)
    ])
    poly([(28, 42), (34, 41), (41, 41), (41, 44), (36, 45), (30, 46)], fill=0)  # Black Sea
    poly([(48, 37), (53, 37), (54, 42), (51, 46), (48, 45), (49, 41)], fill=0)  # Caspian Sea
    poly([(80, 6), (82, 7), (81, 10), (79, 8)])
    poly([(130, 31), (133, 33), (137, 35), (141, 38), (141, 41), (145, 44), (142, 45), (139, 41), (135, 36), (130, 33)])
    poly([(120, 22), (122, 25), (121, 25), (120, 23)])
    poly([(120, 14), (123, 18), (122, 12), (126, 7), (123, 6), (120, 11)])
    poly([(95, 5), (102, 0), (106, -6), (104, -6), (98, 1)])
    poly([(106, -6), (114, -8), (114, -7), (106, -6)])
    poly([(109, 1), (116, 6), (119, 1), (116, -3), (111, -3)])
    poly([(131, -2), (141, -3), (150, -10), (146, -9), (138, -6), (133, -4)])
    # Australia & New Zealand
    poly([
        (114, -22), (122, -18), (130, -12), (136, -12), (137, -15), (141, -16), (143, -11),
        (146, -18), (153, -26), (151, -35), (146, -38), (138, -35), (131, -32), (122, -34),
        (115, -34), (113, -26)
    ])
    poly([(145, -41), (148, -41), (147, -43), (145, -43)])
    poly([(167, -46), (171, -43), (174, -41), (178, -37), (175, -35), (172, -39), (168, -44)])
    # Antarctica
    poly([
        (-180, -71), (-140, -74), (-95, -72), (-62, -64), (-55, -69), (-20, -71),
        (20, -70), (70, -68), (120, -67), (165, -71), (180, -71), (180, -90), (-180, -90)
    ])

    coast_blur = land_img.filter(ImageFilter.GaussianBlur(radius=3.5)).load()
    land_blur = land_img.filter(ImageFilter.GaussianBlur(radius=1.1)).load()

    def hash2(ix, iy):
        n = (ix * 374761393 + iy * 668265263) ^ 0x5BF03635
        n = (n ^ (n >> 13)) * 1274126177
        return ((n ^ (n >> 16)) & 0xFFFF) / 65535.0

    def vnoise(x, y, wrap_x):
        x0 = int(math.floor(x))
        y0 = int(math.floor(y))
        fx = x - x0
        fy = y - y0
        ux = fx * fx * (3.0 - 2.0 * fx)
        uy = fy * fy * (3.0 - 2.0 * fy)
        x1 = (x0 + 1) % wrap_x
        x0 = x0 % wrap_x
        a = hash2(x0, y0)
        b = hash2(x1, y0)
        c = hash2(x0, y0 + 1)
        d = hash2(x1, y0 + 1)
        return a + (b - a) * ux + (c - a) * uy + (a - b - c + d) * ux * uy

    def fbm(x, y, base_wrap):
        v = 0.0
        amp = 0.52
        freq = 1.0
        for _ in range(4):
            v += amp * vnoise(x * freq, y * freq, int(base_wrap * freq))
            freq *= 2.0
            amp *= 0.48
        return v

    cities = [
        (-74, 41, 7, 1.0), (-84, 39, 8, 0.85), (-96, 33, 6, 0.75), (-118, 34, 6, 0.9),
        (-99, 19, 5, 0.85), (-46, -23, 5, 0.8), (-58, -34, 4, 0.7),
        (0, 51, 7, 1.0), (4, 49, 8, 0.95), (11, 45, 7, 0.9), (14, 52, 7, 0.85),
        (-3, 40, 5, 0.75), (37, 55, 7, 0.9), (30, 41, 5, 0.8), (31, 30, 5, 0.95),
        (44, 40, 4, 0.85), (51, 35, 5, 0.75), (46, 24, 5, 0.7), (55, 25, 4, 0.8),
        (77, 28, 9, 1.0), (73, 19, 7, 0.9), (88, 22, 6, 0.85),
        (116, 39, 9, 1.0), (121, 31, 9, 1.0), (114, 23, 7, 0.95), (127, 37, 5, 0.95),
        (139, 36, 7, 1.0), (106, -6, 5, 0.75), (151, -33, 4, 0.7),
    ]

    mountains = [
        (86, 31, 16, 6), (-70, -18, 5, 22), (-112, 44, 8, 14), (10, 46, 8, 3), (44, 42, 6, 3),
    ]

    day_tex, elev_tex, cloud_tex, city_tex = [], [], [], []
    for y in range(tex_h):
        lat = 90.0 - (y + 0.5) / tex_h * 180.0
        abs_lat = abs(lat)
        row_day, row_elev, row_cld, row_city = [], [], [], []
        for x in range(tex_w):
            lon = (x + 0.5) / tex_w * 360.0 - 180.0
            n_f = fbm(x / 27.0, y / 27.0, 20)
            n_fine = vnoise(x / 6.0, y / 6.0, 90)
            coast_val = land_blur[x, y] + (n_f - 0.5) * 66.0 + (n_fine - 0.5) * 18.0
            is_land = coast_val > 124.0

            elev = 0.0
            if is_land:
                elev = max(0.0, min(1.0, (coast_val - 124.0) / 130.0)) * (0.4 + 0.6 * n_f)
                for mlon, mlat, rlo, rla in mountains:
                    d2 = ((lon - mlon) / rlo) ** 2 + ((lat - mlat) / rla) ** 2
                    if d2 < 1.0:
                        elev = min(1.4, elev + (1.0 - d2) * (0.55 + 0.45 * n_fine))

            if abs_lat > 78.0 + (n_f - 0.5) * 8.0 or (is_land and abs_lat > 70.0 and -60 <= lon <= -18):
                ice = 222 + int(n_fine * 26)
                col = (ice - 6, ice, min(255, ice + 8))
            elif is_land:
                tropical = math.exp(-(abs_lat / 13.0) ** 2)
                n_lat = lat + (n_f - 0.5) * 7.5
                n_lon = lon + (n_fine - 0.5) * 6.0
                desert = math.exp(-((abs(n_lat) - 24.0) / 9.5) ** 2) * (0.35 + 0.55 * n_f)
                sahara = math.exp(-((n_lat - 23.5) / 7.5) ** 2 - ((n_lon - 20.0) / 34.0) ** 2)
                gobi = math.exp(-((n_lat - 41.0) / 5.5) ** 2 - ((n_lon - 78.0) / 22.0) ** 2)
                outback = math.exp(-((n_lat + 24.5) / 6.0) ** 2 - ((n_lon - 130.0) / 14.0) ** 2)
                sw_us = math.exp(-((n_lat - 31.0) / 6.0) ** 2 - ((n_lon + 111.0) / 9.0) ** 2)
                desert = min(1.0, desert + 0.85 * sahara + 0.55 * gobi + 0.72 * outback + 0.50 * sw_us)

                r = 38 * (1 - tropical) + 22 * tropical
                g = 94 * (1 - tropical) + 74 * tropical
                b = 46 * (1 - tropical) + 36 * tropical

                r = r * (1 - desert) + 194 * desert
                g = g * (1 - desert) + 166 * desert
                b = b * (1 - desert) + 116 * desert

                if abs_lat > 56:
                    tund = min(1.0, (abs_lat - 56.0) / 18.0)
                    r = r * (1 - tund * 0.45) + 128 * tund * 0.45
                    g = g * (1 - tund * 0.45) + 132 * tund * 0.45
                    b = b * (1 - tund * 0.45) + 122 * tund * 0.45

                if elev > 0.88:
                    sn = min(1.0, (elev - 0.88) / 0.35)
                    r = r * (1 - sn) + 232 * sn
                    g = g * (1 - sn) + 238 * sn
                    b = b * (1 - sn) + 244 * sn

                mv = (n_fine - 0.5) * 26.0
                col = (
                    max(0, min(255, int(r + mv))),
                    max(0, min(255, int(g + mv * 0.9))),
                    max(0, min(255, int(b + mv * 0.7))),
                )
            else:
                shelf = max(0.0, min(1.0, (coast_blur[x, y] / 145.0))) ** 1.6
                depth_var = (n_f - 0.5) * 14.0
                r = int(6 + 22 * shelf + depth_var * 0.3)
                g = int(28 + 86 * shelf + depth_var * 0.7)
                b = int(84 + 98 * shelf + depth_var)
                col = (max(0, min(255, r)), max(0, min(255, g)), max(0, min(255, b)))

            warp_x = x / 30.0 + math.sin(lat * 0.11) * 1.6 + (n_f - 0.5) * 1.3
            warp_y = y / 18.0 + math.cos(lon * 0.06) * 0.8
            c_base = fbm(warp_x, warp_y, 18)
            lat_band = 0.08 * math.exp(-(abs_lat / 10.0) ** 2) + 0.07 * math.exp(-((abs_lat - 50.0) / 12.0) ** 2)
            cld = min(0.90, max(0.0, (c_base + lat_band - 0.58) * 3.1))

            clight = 0.0
            if is_land and abs_lat < 66:
                for clon, clat, crad, cint in cities:
                    dlon = min(abs(lon - clon), 360.0 - abs(lon - clon))
                    d2 = (dlon / crad) ** 2 + ((lat - clat) / (crad * 0.75)) ** 2
                    if d2 < 1.0:
                        spark = 0.35 + 0.65 * (n_fine ** 1.4)
                        clight = max(clight, ((1.0 - d2) ** 1.3) * spark * cint)

            row_day.append(col)
            row_elev.append(elev)
            row_cld.append(cld)
            row_city.append(clight)
        day_tex.append(row_day)
        elev_tex.append(row_elev)
        cloud_tex.append(row_cld)
        city_tex.append(row_city)

    return day_tex, elev_tex, cloud_tex, city_tex, tex_w, tex_h


def generate_earth_frames(num_frames=48, frame_size=320):
    """Render 48 seamless photorealistic rotating Earth frames (r=125px) + large realistic 3D Moon."""
    day_tex, elev_tex, cloud_tex, city_tex, tex_w, tex_h = build_earth_textures()

    cx = cy = frame_size / 2.0
    r_earth = 125.0  # 250px diameter! Fits cleanly between y=108 (clock) and y=374 (bottom HUD)

    lx, ly, lz = -0.62, -0.26, 0.74
    ln = math.sqrt(lx * lx + ly * ly + lz * lz)
    lx, ly, lz = lx / ln, ly / ln, lz / ln

    hx, hy, hz = lx, ly, lz + 1.0
    hn = math.sqrt(hx * hx + hy * hy + hz * hz)
    hx, hy, hz = hx / hn, hy / hn, hz / hn

    tilt = math.radians(18.0)
    cos_t, sin_t = math.cos(tilt), math.sin(tilt)

    sphere_pixels = []
    glow_pixels = []

    for py in range(frame_size):
        dy = (py - cy + 0.5) / r_earth
        for px in range(frame_size):
            dx = (px - cx + 0.5) / r_earth
            r2 = dx * dx + dy * dy
            if r2 <= 1.0:
                nz = math.sqrt(1.0 - r2)
                ty = dy * cos_t - nz * sin_t * 0.22
                lat = math.asin(max(-1.0, min(1.0, -ty)))
                lon0 = math.atan2(dx, nz)
                ndotl = dx * lx + dy * ly + nz * lz
                spec = max(0.0, dx * hx + dy * hy + nz * hz) ** 34
                rim = (1.0 - nz) ** 2.8
                dist = math.sqrt(r2)
                edge_a = 1.0 if dist < 0.984 else max(0.0, (1.0 - dist) / 0.016)
                sphere_pixels.append((px, py, lat, lon0, ndotl, spec, rim, edge_a))
            elif r2 <= 1.15 * 1.15:
                dist = math.sqrt(r2)
                t = max(0.0, 1.0 - (dist - 1.0) / 0.15)
                sun_bias = 0.25 + 0.75 * max(0.0, (dx * lx + dy * ly) * 0.85 + 0.45)
                a = int(155 * (t ** 2.5) * sun_bias)
                if a > 2:
                    glow_pixels.append((px, py, a))

    def draw_realistic_moon(img, mx, my, mr):
        """Draw a proportionally larger, realistic 3D-shaded Moon with lunar maria & craters."""
        ov = Image.new("RGBA", (frame_size, frame_size), TRANSPARENT)
        op = ov.load()
        x0, x1 = max(0, int(mx - mr - 5)), min(frame_size - 1, int(mx + mr + 5))
        y0, y1 = max(0, int(my - mr - 5)), min(frame_size - 1, int(my + mr + 5))
        # Subtle lunar maria patches (dark basalt plains)
        maria = [(-0.28, -0.18, 0.34), (0.18, -0.05, 0.28), (-0.05, 0.28, 0.24), (0.32, 0.22, 0.20)]
        craters = [(-0.42, 0.30, 0.14), (0.05, -0.45, 0.12), (0.38, -0.32, 0.11), (-0.15, 0.05, 0.10)]
        for y in range(y0, y1 + 1):
            for x in range(x0, x1 + 1):
                dx = (x - mx) / mr
                dy = (y - my) / mr
                d2 = dx * dx + dy * dy
                if d2 <= 1.0:
                    nz = math.sqrt(1.0 - d2)
                    nl = dx * lx + dy * ly + nz * lz
                    shade = 0.08 + 0.92 * max(0.0, nl) ** 0.88
                    # Lunar regolith albedo (bright highlands vs darker maria)
                    albedo = 0.88
                    for mcx, mcy, mrad in maria:
                        md2 = ((dx - mcx) / mrad) ** 2 + ((dy - mcy) / mrad) ** 2
                        if md2 < 1.0:
                            albedo -= 0.26 * (1.0 - md2)
                    for ccx, ccy, crad in craters:
                        cd = math.hypot(dx - ccx, dy - ccy) / crad
                        if cd < 1.0:
                            albedo -= 0.12 * (1.0 - cd)
                        elif cd < 1.35:
                            albedo += 0.08 * (1.35 - cd) / 0.35
                    # Fine lunar surface texture
                    tex = 0.94 + 0.06 * math.sin(dx * 11.0 + dy * 9.0) * math.cos(dx * 7.0 - dy * 13.0)
                    v = max(0, min(255, int(248 * shade * albedo * tex)))
                    edge = 1.0 if d2 < 0.90 else max(0.0, (1.0 - math.sqrt(d2)) / 0.055)
                    op[x, y] = (v, v, min(255, int(v * 1.03)), int(255 * min(1.0, edge)))
                elif d2 <= 1.45 * 1.45:
                    t = 1.0 - (math.sqrt(d2) - 1.0) / 0.45
                    op[x, y] = (170, 220, 255, int(38 * t * t))
        return Image.alpha_composite(img, ov)

    frames = []
    for f in range(num_frames):
        rot_lon = (f / num_frames) * 2.0 * math.pi
        img = Image.new("RGBA", (frame_size, frame_size), TRANSPARENT)
        pix = img.load()

        for px, py, a in glow_pixels:
            pix[px, py] = (46, 184, 255, a)

        # Orbiting 3D Moon position (tilted ellipse r_x=143, stays cleanly inside 320x320)
        moon_ang = (f / num_frames) * 2.0 * math.pi
        mx = cx + 143.0 * math.cos(moon_ang)
        my = cy + 44.0 * math.sin(moon_ang) * math.cos(0.30) - 28.0 * math.cos(moon_ang) * 0.24
        moon_front = math.sin(moon_ang) > 0
        # Subtle perspective scaling as Moon passes behind vs in front of Earth
        moon_r = 10.5 + 3.0 * (0.5 + 0.5 * math.sin(moon_ang))

        if not moon_front:
            img = draw_realistic_moon(img, mx, my, moon_r)
            pix = img.load()

        for px, py, lat, lon0, ndotl, spec, rim, edge_a in sphere_pixels:
            lon = lon0 - rot_lon
            u = ((lon / (2.0 * math.pi)) % 1.0) * tex_w
            v = ((0.5 - lat / math.pi) % 1.0) * tex_h
            tx = int(u) % tex_w
            ty = max(0, min(tex_h - 1, int(v)))

            dr, dg, db = day_tex[ty][tx]
            cld = cloud_tex[ty][tx]
            clight = city_tex[ty][tx]

            el_l = elev_tex[ty][(tx - 1) % tex_w]
            el_r = elev_tex[ty][(tx + 1) % tex_w]
            el_u = elev_tex[max(0, ty - 1)][tx]
            el_d = elev_tex[min(tex_h - 1, ty + 1)][tx]
            bump = (el_l - el_r) * 0.44 + (el_u - el_d) * 0.26

            sx = (tx - 2) % tex_w
            sy = max(0, ty - 1)
            cld_shadow = cloud_tex[sy][sx] * 0.42 if ndotl > 0.05 else 0.0

            sr = dr * (1.0 - cld_shadow)
            sg = dg * (1.0 - cld_shadow)
            sb = db * (1.0 - cld_shadow)

            cr = sr * (1.0 - cld) + 248 * cld
            cg = sg * (1.0 - cld) + 252 * cld
            cb = sb * (1.0 - cld) + 255 * cld

            ndotl_b = ndotl + bump * (1.0 - cld)
            day_k = max(0.0, min(1.0, (ndotl_b + 0.12) / 0.30))
            diffuse = 0.05 + 0.95 * max(0.0, ndotl_b) * day_k

            r = cr * diffuse
            g = cg * diffuse
            b = cb * diffuse

            twilight = math.exp(-((ndotl + 0.01) / 0.09) ** 2)
            r += 42 * twilight * (0.4 + 0.6 * cld)
            g += 16 * twilight * (0.4 + 0.6 * cld)

            if db > dg + 22 and cld < 0.35 and ndotl > 0.22:
                r += 110 * spec
                g += 145 * spec
                b += 175 * spec

            night_k = max(0.0, 1.0 - day_k * 1.45)
            if clight > 0.04 and night_k > 0.08:
                gl = clight * night_k * (1.0 - cld * 0.72)
                r += 255 * gl
                g += 192 * gl
                b += 84 * gl

            rim_sun = 0.18 + 0.82 * day_k
            r += 42 * rim * rim_sun
            g += 188 * rim * rim_sun
            b += 255 * rim * rim_sun

            pix[px, py] = (
                max(0, min(255, int(r))),
                max(0, min(255, int(g))),
                max(0, min(255, int(b))),
                int(255 * edge_a),
            )

        if moon_front:
            img = draw_realistic_moon(img, mx, my, moon_r)

        img.save(os.path.join(ANIM_DIR, f"earth_{f}.png"), "PNG", optimize=True)
        frames.append(img)

    return frames


def generate_background():
    """Generate 480x480 deep-space AMOLED background with rich stars, nebula halo & orbital arcs."""
    size = 480 * SS
    cx = cy = size // 2
    img = Image.new("RGBA", (size, size), BLACK)

    halo = Image.new("RGBA", (480, 480), TRANSPARENT)
    hp = halo.load()
    for y in range(480):
        for x in range(480):
            d = math.hypot(x - 240, y - 240)
            if d < 205:
                t = max(0.0, 1.0 - d / 205.0)
                a = int(54 * (t ** 2.4))
                if a > 0:
                    hp[x, y] = (14, 76, 148, a)
    img = Image.alpha_composite(img, halo.resize((size, size), Image.Resampling.BILINEAR))

    rng = random.Random(20261224)
    star_ov = Image.new("RGBA", (size, size), TRANSPARENT)
    sd = ImageDraw.Draw(star_ov)
    for _ in range(165):
        ang = rng.uniform(0, 2 * math.pi)
        rad = rng.uniform(134 * SS, 226 * SS)
        sx = cx + rad * math.cos(ang)
        sy = cy + rad * math.sin(ang)
        sr = rng.choice([0.65, 0.85, 1.05, 1.35, 1.75]) * SS
        br = rng.randint(105, 250)
        tint = rng.choice([
            (br, br, br, 225),
            (int(br * 0.72), int(br * 0.90), br, 235),
            (br, int(br * 0.92), int(br * 0.76), 210),
        ])
        sd.ellipse([sx - sr, sy - sr, sx + sr, sy + sr], fill=tint)

    # Subtle tilted orbital trajectory ring matching Moon orbit (rx=143)
    orb_pts = []
    for deg in range(0, 361, 4):
        rad = math.radians(deg)
        ox = cx + 143 * SS * math.cos(rad)
        oy = cy + 44 * SS * math.sin(rad) * math.cos(0.30) - 28 * SS * math.cos(rad) * 0.24
        orb_pts.append((ox, oy))
    sd.line(orb_pts, fill=(68, 224, 255, 50), width=int(1.1 * SS))

    img = Image.alpha_composite(img, star_ov)
    draw = ImageDraw.Draw(img)

    r_bezel = 234 * SS
    draw.ellipse([cx - r_bezel, cy - r_bezel, cx + r_bezel, cy + r_bezel], outline=(22, 22, 22, 255), width=1 * SS)

    r_arc = 226 * SS
    w_arc = 6 * SS
    draw_rounded_arc(draw, cx, cy, r_arc, w_arc, 218, 322, GRAY_TRACK)
    draw_rounded_arc(draw, cx, cy, r_arc, w_arc, 38, 142, GRAY_TRACK)

    r_out = 212 * SS
    for i in range(60):
        rad = math.radians(i * 6 - 90)
        is_card = (i % 15 == 0)
        is_maj = (i % 5 == 0)
        r_in = (203 if is_card else 207 if is_maj else 209) * SS
        col = (94, 94, 94, 255) if is_card else GRAY_TICK_MAJOR if is_maj else GRAY_TICK_MINOR
        w = int((1.6 if is_card else 1.1 if is_maj else 0.8) * SS)
        draw.line(
            [(cx + r_in * math.cos(rad), cy + r_in * math.sin(rad)),
             (cx + r_out * math.cos(rad), cy + r_out * math.sin(rad))],
            fill=col,
            width=w,
        )

    # Bottom telemetry micro-labels & vertical separators (y=374..432)
    ov = Image.new("RGBA", (size, size), TRANSPARENT)
    ovd = ImageDraw.Draw(ov)
    lbl_font = ImageFont.truetype(FONT_BOLD, int(10 * SS))
    for lx, txt in [(156 * SS, "BPM"), (240 * SS, "STEPS"), (324 * SS, "BATT")]:
        lb = ovd.textbbox((0, 0), txt, font=lbl_font)
        lw = lb[2] - lb[0]
        ovd.text((lx - lw / 2.0 - lb[0], 422 * SS), txt, font=lbl_font, fill=(108, 108, 108, 255))

    for sx in (198 * SS, 282 * SS):
        for dy in range(376 * SS, 422 * SS):
            t = (dy - 376 * SS) / (46.0 * SS)
            a = int(55 * (math.sin(t * math.pi) ** 1.4))
            if a > 1:
                ovd.line([(sx, dy), (sx + SS - 1, dy)], fill=(120, 120, 120, a), width=1)

    img = Image.alpha_composite(img, ov)
    out = img.resize((480, 480), Image.Resampling.LANCZOS)
    out.save(os.path.join(OUT_DIR, "bg.png"), "PNG", optimize=True)
    return out


def generate_aod_earth():
    """Minimalist low-power (<10% OPR) glowing crescent + wireframe Earth for AOD (320x320, r=123px)."""
    s = 320
    img = Image.new("RGBA", (s * SS, s * SS), TRANSPARENT)
    d = ImageDraw.Draw(img)
    cx = cy = (s * SS) // 2
    r = int(123 * SS)
    d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=(24, 96, 120, 210), width=int(1.6 * SS))
    d.arc([cx - r, cy - r, cx + r, cy + r], start=115, end=275, fill=(44, 188, 224, 255), width=int(2.6 * SS))
    d.ellipse([cx - r, cy - int(r * 0.26), cx + r, cy + int(r * 0.26)], outline=(20, 78, 98, 175), width=int(1.1 * SS))
    d.ellipse([cx - int(r * 0.42), cy - r, cx + int(r * 0.42), cy + r], outline=(20, 78, 98, 175), width=int(1.1 * SS))
    out = img.resize((s, s), Image.Resampling.LANCZOS)
    out.save(os.path.join(OUT_DIR, "aod_earth.png"), "PNG", optimize=True)
    return out


def render_digit(char, color, glow_color=None, outline_only=False, width=34, height=52, font_size=46):
    w_ss, h_ss = width * SS, height * SS
    img = Image.new("RGBA", (w_ss, h_ss), TRANSPARENT)
    font = ImageFont.truetype(FONT_BOLD, int(font_size * SS))
    tmp = ImageDraw.Draw(img)
    bbox = tmp.textbbox((0, 0), char, font=font)
    tw, th = bbox[2] - bbox[0], bbox[3] - bbox[1]
    tx = (w_ss - tw) / 2.0 - bbox[0]
    ty = (h_ss - th) / 2.0 - bbox[1]

    if outline_only:
        d = ImageDraw.Draw(img)
        d.text((tx, ty), char, font=font, fill=(0, 0, 0, 0), stroke_width=int(1.8 * SS), stroke_fill=color)
    else:
        if glow_color:
            gl = Image.new("RGBA", (w_ss, h_ss), TRANSPARENT)
            gd = ImageDraw.Draw(gl)
            gd.text((tx, ty), char, font=font, fill=glow_color)
            gl = gl.filter(ImageFilter.GaussianBlur(radius=3.0 * SS))
            r, g, b, a = gl.split()
            a = a.point(lambda p: int(p * 0.42))
            img = Image.alpha_composite(img, Image.merge("RGBA", (r, g, b, a)))
        d = ImageDraw.Draw(img)
        d.text((tx, ty), char, font=font, fill=color)
    return img.resize((width, height), Image.Resampling.LANCZOS)


def generate_typography_and_icons():
    for d in range(10):
        ch = str(d)
        render_digit(ch, WHITE, glow_color=(255, 255, 255, 150)).save(os.path.join(OUT_DIR, f"time_h_{d}.png"), "PNG")
        render_digit(ch, SPACE_CYAN, glow_color=SPACE_CYAN).save(os.path.join(OUT_DIR, f"time_m_{d}.png"), "PNG")
        render_digit(ch, GRAY_AOD, outline_only=True).save(os.path.join(OUT_DIR, f"aod_h_{d}.png"), "PNG")
        render_digit(ch, SPACE_CYAN_AOD, outline_only=True).save(os.path.join(OUT_DIR, f"aod_m_{d}.png"), "PNG")

    cw, ch_h = 16, 52
    c_img = Image.new("RGBA", (cw * SS, ch_h * SS), TRANSPARENT)
    cd = ImageDraw.Draw(c_img)
    cx = (cw * SS) // 2
    rd = int(3.2 * SS)
    for dy in (16 * SS, 36 * SS):
        cd.ellipse([cx - rd, dy - rd, cx + rd, dy + rd], fill=SPACE_CYAN)
    c_img.resize((cw, ch_h), Image.Resampling.LANCZOS).save(os.path.join(OUT_DIR, "time_colon.png"), "PNG")

    ac_img = Image.new("RGBA", (cw * SS, ch_h * SS), TRANSPARENT)
    acd = ImageDraw.Draw(ac_img)
    for dy in (16 * SS, 36 * SS):
        acd.ellipse([cx - rd, dy - rd, cx + rd, dy + rd], outline=SPACE_CYAN_AOD, width=int(1.4 * SS))
    ac_img.resize((cw, ch_h), Image.Resampling.LANCZOS).save(os.path.join(OUT_DIR, "aod_colon.png"), "PNG")

    def small_glyph(ch, col, w=13, h=20, fs=18, fp=FONT_BOLD):
        im = Image.new("RGBA", (w * SS, h * SS), TRANSPARENT)
        dr = ImageDraw.Draw(im)
        fnt = ImageFont.truetype(fp, int(fs * SS))
        bb = dr.textbbox((0, 0), ch, font=fnt)
        tw, th = bb[2] - bb[0], bb[3] - bb[1]
        dr.text(((w * SS - tw) / 2.0 - bb[0], (h * SS - th) / 2.0 - bb[1]), ch, font=fnt, fill=col)
        return im.resize((w, h), Image.Resampling.LANCZOS)

    for d in range(10):
        small_glyph(str(d), WHITE, w=13, h=20, fs=18).save(os.path.join(OUT_DIR, f"num_w_{d}.png"), "PNG")
        small_glyph(str(d), GRAY_AOD, w=12, h=18, fs=15, fp=FONT_REG).save(os.path.join(OUT_DIR, f"num_aod_{d}.png"), "PNG")

    for name, ch, w in [("dash", "-", 9), ("dot", ".", 6), ("deg", "°", 8), ("pct", "%", 15)]:
        small_glyph(ch, WHITE, w=w, h=20, fs=18).save(os.path.join(OUT_DIR, f"sym_w_{name}.png"), "PNG")
    small_glyph("%", GRAY_AOD, w=14, h=18, fs=15, fp=FONT_REG).save(os.path.join(OUT_DIR, "sym_aod_pct.png"), "PNG")
    small_glyph(".", GRAY_AOD, w=6, h=18, fs=15, fp=FONT_REG).save(os.path.join(OUT_DIR, "sym_aod_dot.png"), "PNG")

    for idx, label in enumerate(["MON", "TUE", "WED", "THU", "FRI", "SAT", "SUN"]):
        w, h = 50, 20
        im = Image.new("RGBA", (w * SS, h * SS), TRANSPARENT)
        dr = ImageDraw.Draw(im)
        fnt = ImageFont.truetype(FONT_BOLD, int(15 * SS))
        bb = dr.textbbox((0, 0), label, font=fnt)
        tw, th = bb[2] - bb[0], bb[3] - bb[1]
        dr.text(((w * SS - tw) / 2.0 - bb[0], (h * SS - th) / 2.0 - bb[1]), label, font=fnt, fill=SPACE_CYAN)
        im.resize((w, h), Image.Resampling.LANCZOS).save(os.path.join(OUT_DIR, f"week_{idx}.png"), "PNG")

    def nc(s=20):
        im = Image.new("RGBA", (s * SS, s * SS), TRANSPARENT)
        return im, ImageDraw.Draw(im), s * SS

    im, d, S = nc(20)
    pts = []
    for t_deg in range(0, 360, 4):
        t = math.radians(t_deg)
        x = 16 * (math.sin(t) ** 3)
        y = -(13 * math.cos(t) - 5 * math.cos(2 * t) - 2 * math.cos(3 * t) - math.cos(4 * t))
        pts.append((S / 2 + x * (S / 42.0), S / 2 + y * (S / 42.0) - S * 0.03))
    d.polygon(pts, fill=HEART_CORAL)
    im.resize((20, 20), Image.Resampling.LANCZOS).save(os.path.join(OUT_DIR, "icon_hr.png"), "PNG")

    im, d, S = nc(20)
    d.ellipse([S * 0.18, S * 0.14, S * 0.44, S * 0.50], fill=SPACE_CYAN)
    d.ellipse([S * 0.22, S * 0.56, S * 0.42, S * 0.74], fill=SPACE_CYAN)
    d.ellipse([S * 0.56, S * 0.28, S * 0.82, S * 0.64], fill=SPACE_CYAN)
    d.ellipse([S * 0.58, S * 0.70, S * 0.78, S * 0.88], fill=SPACE_CYAN)
    im.resize((20, 20), Image.Resampling.LANCZOS).save(os.path.join(OUT_DIR, "icon_steps.png"), "PNG")

    im, d, S = nc(20)
    d.polygon([(S * 0.56, S * 0.10), (S * 0.24, S * 0.54), (S * 0.48, S * 0.54),
               (S * 0.42, S * 0.90), (S * 0.76, S * 0.44), (S * 0.52, S * 0.44)], fill=ORBIT_GREEN)
    im.resize((20, 20), Image.Resampling.LANCZOS).save(os.path.join(OUT_DIR, "icon_batt.png"), "PNG")

    for code in range(29):
        im, d, S = nc(22)
        if code in (0, 26):
            r = S * 0.20
            d.ellipse([S * 0.5 - r, S * 0.5 - r, S * 0.5 + r, S * 0.5 + r], outline=SPACE_CYAN, width=int(2 * SS))
            for deg in range(0, 360, 45):
                rad = math.radians(deg)
                d.line([(S * 0.5 + (r + 2.5 * SS) * math.cos(rad), S * 0.5 + (r + 2.5 * SS) * math.sin(rad)),
                        (S * 0.5 + (r + 5 * SS) * math.cos(rad), S * 0.5 + (r + 5 * SS) * math.sin(rad))],
                       fill=SPACE_CYAN, width=int(1.8 * SS))
        elif code in (1, 2, 27, 28):
            r = S * 0.14
            d.ellipse([S * 0.64 - r, S * 0.34 - r, S * 0.64 + r, S * 0.34 + r], outline=SPACE_CYAN, width=int(1.8 * SS))
            d.ellipse([S * 0.18, S * 0.46, S * 0.50, S * 0.76], fill=WHITE)
            d.ellipse([S * 0.34, S * 0.32, S * 0.70, S * 0.68], fill=WHITE)
            d.ellipse([S * 0.54, S * 0.48, S * 0.82, S * 0.76], fill=WHITE)
        elif code in (4, 5, 6, 7, 8, 9, 10, 11):
            d.ellipse([S * 0.18, S * 0.30, S * 0.50, S * 0.60], fill=WHITE)
            d.ellipse([S * 0.34, S * 0.18, S * 0.70, S * 0.54], fill=WHITE)
            d.ellipse([S * 0.54, S * 0.32, S * 0.82, S * 0.60], fill=WHITE)
            for rx in (0.32, 0.50, 0.68):
                d.line([(S * rx, S * 0.66), (S * (rx - 0.06), S * 0.86)], fill=SPACE_CYAN, width=int(2 * SS))
        else:
            d.ellipse([S * 0.18, S * 0.36, S * 0.50, S * 0.66], fill=(210, 210, 210, 255))
            d.ellipse([S * 0.34, S * 0.24, S * 0.70, S * 0.60], fill=(210, 210, 210, 255))
            d.ellipse([S * 0.54, S * 0.38, S * 0.82, S * 0.66], fill=(210, 210, 210, 255))
        im.resize((22, 22), Image.Resampling.LANCZOS).save(os.path.join(OUT_DIR, f"weather_{code}.png"), "PNG")


def composite_previews(bg_img, earth_frames, aod_earth):
    p = bg_img.copy()
    ov = Image.new("RGBA", (480 * SS, 480 * SS), TRANSPARENT)
    od = ImageDraw.Draw(ov)
    cx = cy = 240 * SS
    draw_rounded_arc(od, cx, cy, 226 * SS, 6 * SS, 218, 218 + int(104 * 0.86), ORBIT_GREEN)
    draw_rounded_arc(od, cx, cy, 226 * SS, 6 * SS, 142 - int(104 * 0.84), 142, SPACE_CYAN)
    p = Image.alpha_composite(p, ov.resize((480, 480), Image.Resampling.LANCZOS))

    def paste(name, x, y):
        im = Image.open(os.path.join(OUT_DIR, name)).convert("RGBA")
        p.alpha_composite(im, (int(x), int(y)))

    # Massive 320x320 Earth sprite centered at (240, 240 -> x=80, y=80)
    # Frame 24 shows Europe, Africa, Mediterranean, Armenia, Atlantic & larger 3D Moon on the left!
    p.alpha_composite(earth_frames[24], (80, 80))

    # Top row: THU 24·12  ☀ 22° (y=32)
    paste("week_3.png", 148, 32)
    paste("num_w_2.png", 202, 32)
    paste("num_w_4.png", 215, 32)
    paste("sym_w_dot.png", 228, 32)
    paste("num_w_1.png", 234, 32)
    paste("num_w_2.png", 247, 32)
    paste("weather_0.png", 268, 31)
    paste("num_w_2.png", 294, 32)
    paste("num_w_2.png", 307, 32)
    paste("sym_w_deg.png", 320, 32)

    # Hero Time (10:08) cleanly above Earth (y=56..108, Earth top edge at y=115)
    paste("time_h_1.png", 162, 56)
    paste("time_h_0.png", 196, 56)
    paste("time_colon.png", 232, 56)
    paste("time_m_0.png", 250, 56)
    paste("time_m_8.png", 284, 56)

    # Bottom Telemetry Bar cleanly below Earth (Earth bottom edge at y=365, icons at y=374)
    paste("icon_hr.png", 146, 374)
    paste("num_w_7.png", 143, 398)
    paste("num_w_2.png", 156, 398)

    paste("icon_steps.png", 230, 374)
    paste("num_w_8.png", 214, 398)
    paste("num_w_4.png", 227, 398)
    paste("num_w_5.png", 240, 398)
    paste("num_w_0.png", 253, 398)

    paste("icon_batt.png", 314, 374)
    paste("num_w_8.png", 304, 398)
    paste("num_w_6.png", 317, 398)
    paste("sym_w_pct.png", 330, 398)

    p.save(os.path.join(PREVIEW_DIR, "preview_normal.png"), "PNG")
    p.resize((324, 324), Image.Resampling.LANCZOS).save(os.path.join(OUT_DIR, "icon.png"), "PNG")

    # AOD Preview
    aod = Image.new("RGBA", (480, 480), BLACK)
    aod.alpha_composite(aod_earth, (80, 80))
    def pa(name, x, y):
        aod.alpha_composite(Image.open(os.path.join(OUT_DIR, name)).convert("RGBA"), (int(x), int(y)))
    pa("aod_h_1.png", 162, 56)
    pa("aod_h_0.png", 196, 56)
    pa("aod_colon.png", 232, 56)
    pa("aod_m_0.png", 250, 56)
    pa("aod_m_8.png", 284, 56)
    pa("num_aod_2.png", 212, 384)
    pa("num_aod_4.png", 224, 384)
    pa("sym_aod_dot.png", 236, 384)
    pa("num_aod_1.png", 242, 384)
    pa("num_aod_2.png", 254, 384)
    pa("num_aod_8.png", 221, 408)
    pa("num_aod_6.png", 233, 408)
    pa("sym_aod_pct.png", 245, 408)
    aod.save(os.path.join(PREVIEW_DIR, "preview_aod.png"), "PNG")


if __name__ == "__main__":
    print("Rendering 48 photorealistic 320x320 rotating Earth + larger 3D Moon frames...")
    frames = generate_earth_frames(num_frames=48, frame_size=320)
    print("Rendering deep space AMOLED background...")
    bg = generate_background()
    aod_e = generate_aod_earth()
    print("Rendering typography & icons...")
    generate_typography_and_icons()
    print("Compositing previews...")
    composite_previews(bg, frames, aod_e)
    print("Done! All Terra Orbit v3.0 assets generated.")
