#!/usr/bin/env python3
"""
Asset Generator for Amazfit Balance (480x480) Animated Space Watch Face: "TERRA ORBIT"
- Deep AMOLED space background with procedural starfield, cosmic halo & orbital rings
- 24-frame seamless 360-degree rotating Planet Earth (188x188 centered at 240,240)
  with continents, oceans, drifting clouds, sunlit shading, night-side city lights,
  atmospheric blue rim glow, and a tiny orbiting moon!
- High-contrast space telemetry typography + low-power (<10% OPR) AOD mode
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

# Palette (RGB565-safe neutrals)
BLACK = (0, 0, 0, 255)
TRANSPARENT = (0, 0, 0, 0)
WHITE = (255, 255, 255, 255)
GRAY_TRACK = (26, 26, 26, 255)
GRAY_TICK_MINOR = (40, 40, 40, 255)
GRAY_TICK_MAJOR = (82, 82, 82, 255)
GRAY_AOD = (148, 148, 148, 255)

SPACE_CYAN = (56, 232, 255, 255)     # #38E8FF
SPACE_CYAN_AOD = (32, 168, 196, 255) # #20A8C4
ORBIT_GREEN = (0, 230, 118, 255)     # #00E676
HEART_CORAL = (255, 68, 102, 255)    # #FF4466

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


def build_earth_texture(tex_w=360, tex_h=180):
    """
    Build a rich equirectangular Earth texture (land, biome shading, polar caps,
    cloud layer, and night city-light mask) using approximate continent polygons
    + deterministic fractal fBm coastline perturbation.
    """
    land_img = Image.new("L", (tex_w, tex_h), 0)
    ld = ImageDraw.Draw(land_img)

    def poly(coords):
        # coords: list of (lon_deg [-180..180], lat_deg [90..-90])
        pts = [((lon + 180.0) / 360.0 * tex_w, (90.0 - lat) / 180.0 * tex_h) for lon, lat in coords]
        ld.polygon(pts, fill=255)

    # North America
    poly([(-166, 66), (-140, 70), (-110, 69), (-82, 63), (-64, 52), (-68, 42), (-77, 35),
          (-81, 25), (-88, 21), (-83, 10), (-92, 14), (-105, 20), (-117, 32), (-125, 42),
          (-132, 54), (-152, 60)])
    # Greenland
    poly([(-52, 61), (-42, 60), (-22, 70), (-18, 81), (-46, 82), (-60, 74)])
    # South America
    poly([(-80, 10), (-62, 11), (-48, 0), (-35, -6), (-39, -18), (-48, -26), (-58, -38),
          (-68, -54), (-74, -48), (-72, -30), (-78, -12), (-81, -2)])
    # Europe
    poly([(-9, 37), (0, 38), (5, 43), (12, 44), (18, 40), (26, 41), (36, 46), (48, 48),
          (55, 62), (40, 68), (28, 71), (15, 68), (5, 61), (8, 54), (2, 51), (-5, 48), (-9, 43)])
    # UK & Ireland
    poly([(-6, 50), (2, 51), (1, 58), (-5, 58)])
    # Africa
    poly([(-17, 15), (-12, 28), (-5, 36), (10, 37), (25, 32), (34, 31), (43, 12), (51, 11),
          (42, -2), (40, -15), (34, -26), (26, -34), (18, -34), (14, -22), (10, -4),
          (9, 4), (-5, 5), (-15, 11)])
    # Madagascar
    poly([(44, -25), (47, -25), (50, -13), (47, -14)])
    # Asia
    poly([(36, 42), (48, 44), (56, 54), (68, 68), (95, 73), (135, 71), (168, 66), (160, 56),
          (142, 50), (136, 36), (122, 38), (121, 24), (108, 21), (109, 12), (100, 13),
          (96, 16), (89, 22), (80, 10), (77, 8), (72, 20), (66, 25), (56, 26), (50, 29),
          (44, 14), (36, 28), (28, 37)])
    # Japan
    poly([(130, 32), (136, 34), (142, 41), (145, 44), (140, 42), (135, 36)])
    # Indonesia / SE Asia islands
    poly([(96, 5), (106, -6), (118, -8), (114, -4), (104, 1)])
    poly([(110, 2), (118, 5), (118, -3), (110, -3)])
    # Australia
    poly([(114, -22), (126, -14), (136, -12), (143, -11), (153, -26), (150, -37),
          (138, -35), (124, -33), (115, -34), (113, -26)])
    # New Zealand
    poly([(167, -46), (173, -41), (178, -37), (174, -36), (170, -43)])
    # Antarctica
    poly([(-180, -72), (-120, -74), (-60, -68), (0, -71), (60, -69), (120, -70), (180, -72),
          (180, -90), (-180, -90)])

    # Smooth coastlines slightly for organic look
    land_img = land_img.filter(ImageFilter.GaussianBlur(radius=1.2))
    land_px = land_img.load()

    # Deterministic smooth value noise for biome variation & swirling clouds
    def hash2(ix, iy):
        n = (ix * 374761393 + iy * 668265263) ^ 0x5BF03635
        n = (n ^ (n >> 13)) * 1274126177
        return ((n ^ (n >> 16)) & 0xFFFF) / 65535.0

    def vnoise(x, y, px_wrap):
        x0 = int(math.floor(x))
        y0 = int(math.floor(y))
        fx = x - x0
        fy = y - y0
        ux = fx * fx * (3 - 2 * fx)
        uy = fy * fy * (3 - 2 * fy)
        x1 = (x0 + 1) % px_wrap
        x0 = x0 % px_wrap
        a = hash2(x0, y0)
        b = hash2(x1, y0)
        c = hash2(x0, y0 + 1)
        d = hash2(x1, y0 + 1)
        return a + (b - a) * ux + (c - a) * uy + (a - b - c + d) * ux * uy

    # Major city light clusters (lon, lat, radius_deg)
    cities = [
        (-74, 41, 6), (-87, 42, 5), (-118, 34, 5), (-99, 19, 4), (-46, -23, 4),
        (2, 48, 7), (12, 45, 6), (37, 55, 5), (30, 31, 4), (44, 40, 3),  # includes Yerevan!
        (77, 28, 7), (73, 19, 6), (116, 39, 7), (121, 31, 7), (139, 36, 5), (127, 37, 4),
    ]

    day_tex = []
    cloud_tex = []
    city_tex = []

    for y in range(tex_h):
        lat = 90.0 - (y + 0.5) / tex_h * 180.0
        abs_lat = abs(lat)
        row_day = []
        row_cld = []
        row_city = []
        for x in range(tex_w):
            lon = (x + 0.5) / tex_w * 360.0 - 180.0
            n1 = vnoise(x / 18.0, y / 18.0, 20)
            n2 = vnoise(x / 9.0, y / 9.0, 40)
            coast_noise = (n1 * 0.65 + n2 * 0.35 - 0.5) * 48.0
            is_land = (land_px[x, y] + coast_noise) > 122

            # Polar ice caps
            if abs_lat > 76 + (n1 - 0.5) * 8:
                col = (228, 240, 250)
            elif is_land:
                # Biome: desert belt around 15-32 deg (Sahara/Arabia/Australia), lush green elsewhere
                desert = math.exp(-((abs_lat - 23.0) / 11.0) ** 2) * (0.55 + 0.45 * n1)
                if -18 <= lon <= 65 and 12 <= lat <= 33:
                    desert = min(1.0, desert + 0.45)
                if 112 <= lon <= 145 and -30 <= lat <= -18:
                    desert = min(1.0, desert + 0.35)
                # Lush emerald-forest vs warm golden-ochre desert
                r = int(34 * (1 - desert) + 178 * desert + (n2 - 0.5) * 24)
                g = int(124 * (1 - desert) + 154 * desert + (n2 - 0.5) * 22)
                b = int(68 * (1 - desert) + 98 * desert + (n2 - 0.5) * 16)
                col = (max(0, min(255, r)), max(0, min(255, g)), max(0, min(255, b)))
            else:
                # Deep sapphire ocean with subtle bathymetry near coasts
                shallow = max(0.0, min(1.0, (land_px[x, y] / 140.0)))
                r = int(8 + 18 * shallow + n1 * 8)
                g = int(42 + 68 * shallow + n1 * 14)
                b = int(112 + 78 * shallow + n1 * 18)
                col = (r, g, b)

            # Wispy swirling clouds
            swirl_x = x / 24.0 + math.sin(lat * 0.08) * 1.4
            cn = vnoise(swirl_x, y / 14.0, 15) * 0.6 + vnoise(swirl_x * 2.0, y / 7.0, 30) * 0.4
            cld = max(0.0, (cn - 0.56) * 2.6)
            cld = min(0.82, cld)

            # Night city lights
            clight = 0.0
            if is_land and abs_lat < 65:
                for clon, clat, crad in cities:
                    dlon = min(abs(lon - clon), 360 - abs(lon - clon))
                    d2 = (dlon / crad) ** 2 + ((lat - clat) / (crad * 0.8)) ** 2
                    if d2 < 1.0:
                        sparkle = 0.4 + 0.6 * vnoise(x / 3.0, y / 3.0, 120)
                        clight = max(clight, (1.0 - d2) * sparkle)

            row_day.append(col)
            row_cld.append(cld)
            row_city.append(clight)
        day_tex.append(row_day)
        cloud_tex.append(row_cld)
        city_tex.append(row_city)

    return day_tex, cloud_tex, city_tex, tex_w, tex_h


def generate_earth_frames(num_frames=24, frame_size=188):
    """Render 24 seamless rotating Earth frames + subtle orbiting moon."""
    day_tex, cloud_tex, city_tex, tex_w, tex_h = build_earth_texture()

    cx = cy = frame_size / 2.0
    r_earth = 76.0  # leaves 18px on each side for atmospheric glow + orbiting moon!
    # Sun direction (lit from upper-left-front for dramatic crescent shadow)
    lx, ly, lz = -0.58, -0.30, 0.76
    ln = math.sqrt(lx * lx + ly * ly + lz * lz)
    lx, ly, lz = lx / ln, ly / ln, lz / ln
    # Half-vector for specular highlight (view is 0, 0, 1)
    hx, hy, hz = lx, ly, lz + 1.0
    hn = math.sqrt(hx * hx + hy * hy + hz * hz)
    hx, hy, hz = hx / hn, hy / hn, hz / hn

    # Precompute sphere pixel geometry once
    sphere_pixels = []
    glow_pixels = []
    tilt = math.radians(16.0)  # realistic axial tilt
    cos_t, sin_t = math.cos(tilt), math.sin(tilt)

    for py in range(frame_size):
        dy = (py - cy + 0.5) / r_earth
        for px in range(frame_size):
            dx = (px - cx + 0.5) / r_earth
            r2 = dx * dx + dy * dy
            if r2 <= 1.0:
                nz = math.sqrt(1.0 - r2)
                # Axial tilt rotation around X/Z
                ty = dy * cos_t - nz * sin_t * 0.25
                lat = math.asin(max(-1.0, min(1.0, -ty)))
                lon0 = math.atan2(dx, nz)
                ndotl = dx * lx + dy * ly + nz * lz
                spec = max(0.0, dx * hx + dy * hy + nz * hz) ** 28
                rim = (1.0 - nz) ** 2.6
                # Smooth anti-aliased edge
                dist = math.sqrt(r2)
                edge_a = 1.0 if dist < 0.975 else max(0.0, (1.0 - dist) / 0.025)
                sphere_pixels.append((px, py, lat, lon0, ndotl, spec, rim, edge_a))
            elif r2 <= 1.24 * 1.24:
                # Atmospheric outer blue halo
                dist = math.sqrt(r2)
                t = max(0.0, 1.0 - (dist - 1.0) / 0.24)
                # Brighter on sunlit left side
                sun_bias = 0.45 + 0.55 * max(0.0, (dx * lx + dy * ly) * 0.8 + 0.4)
                a = int(145 * (t ** 2.4) * sun_bias)
                if a > 2:
                    glow_pixels.append((px, py, a))

    frames = []
    for f in range(num_frames):
        rot_lon = (f / num_frames) * 2.0 * math.pi
        cloud_rot = rot_lon * 1.12  # clouds drift subtly relative to surface (seamless? keep integer multiple -> 1.0)
        cloud_rot = rot_lon

        img = Image.new("RGBA", (frame_size, frame_size), TRANSPARENT)
        pix = img.load()

        # Draw outer atmospheric glow
        for px, py, a in glow_pixels:
            pix[px, py] = (38, 198, 255, a)

        # Draw tilted subtle orbital ring BEHIND Earth (upper half)
        orbit_ov = Image.new("RGBA", (frame_size, frame_size), TRANSPARENT)
        od = ImageDraw.Draw(orbit_ov)
        moon_ang = (f / num_frames) * 2.0 * math.pi
        mx = cx + 88.0 * math.cos(moon_ang)
        my = cy + 28.0 * math.sin(moon_ang) * math.cos(0.35) - 18.0 * math.cos(moon_ang) * 0.25
        moon_front = math.sin(moon_ang) > 0

        if not moon_front:
            mr = 3.8
            od.ellipse([mx - mr, my - mr, mx + mr, my + mr], fill=(185, 210, 230, 210))
            img = Image.alpha_composite(img, orbit_ov)
            pix = img.load()

        # Render Earth sphere pixels
        for px, py, lat, lon0, ndotl, spec, rim, edge_a in sphere_pixels:
            lon = lon0 - rot_lon
            u = ((lon / (2.0 * math.pi)) % 1.0) * tex_w
            v = ((0.5 - lat / math.pi) % 1.0) * tex_h
            tx = int(u) % tex_w
            ty = max(0, min(tex_h - 1, int(v)))

            dr, dg, db = day_tex[ty][tx]
            cld = cloud_tex[ty][tx]
            clight = city_tex[ty][tx]

            # Blend clouds onto day color
            cr = dr * (1.0 - cld) + 245 * cld
            cg = dg * (1.0 - cld) + 250 * cld
            cb = db * (1.0 - cld) + 255 * cld

            # Smooth day/night terminator
            day_k = max(0.0, min(1.0, (ndotl + 0.14) / 0.34))
            diffuse = 0.07 + 0.93 * max(0.0, ndotl) * day_k

            r = cr * diffuse
            g = cg * diffuse
            b = cb * diffuse

            # Subtle ocean specular glint on sunlit side
            if db > dg + 20 and cld < 0.35 and ndotl > 0.2:
                r += 90 * spec
                g += 130 * spec
                b += 160 * spec

            # Warm golden city lights on night side
            night_k = max(0.0, 1.0 - day_k * 1.4)
            if clight > 0.05 and night_k > 0.1:
                gl = clight * night_k * (1.0 - cld * 0.7)
                r += 255 * gl
                g += 196 * gl
                b += 92 * gl

            # Inner atmospheric blue Fresnel rim
            rim_sun = 0.25 + 0.75 * day_k
            r += 48 * rim * rim_sun
            g += 195 * rim * rim_sun
            b += 255 * rim * rim_sun

            ri = max(0, min(255, int(r)))
            gi = max(0, min(255, int(g)))
            bi = max(0, min(255, int(b)))
            ai = int(255 * edge_a)
            pix[px, py] = (ri, gi, bi, ai)

        # If moon is in front of Earth, composite moon + tiny glow on top
        if moon_front:
            m_ov = Image.new("RGBA", (frame_size, frame_size), TRANSPARENT)
            md = ImageDraw.Draw(m_ov)
            mr = 4.6
            md.ellipse([mx - mr - 3, my - mr - 3, mx + mr + 3, my + mr + 3], fill=(120, 220, 255, 70))
            md.ellipse([mx - mr, my - mr, mx + mr, my + mr], fill=(235, 245, 255, 255))
            img = Image.alpha_composite(img, m_ov)

        img.save(os.path.join(ANIM_DIR, f"earth_{f}.png"), "PNG")
        frames.append(img)

    return frames


def generate_background():
    """Generate 480x480 AMOLED deep-space background with stars, nebula glow, and orbital arcs."""
    size = 480 * SS
    cx = cy = size // 2
    img = Image.new("RGBA", (size, size), BLACK)
    draw = ImageDraw.Draw(img)

    # Subtle radial deep-space cosmic blue halo behind Earth
    halo = Image.new("RGBA", (480, 480), TRANSPARENT)
    hp = halo.load()
    for y in range(480):
        for x in range(480):
            d = math.hypot(x - 240, y - 240)
            if d < 165:
                t = max(0.0, 1.0 - d / 165.0)
                a = int(52 * (t ** 2.2))
                if a > 0:
                    hp[x, y] = (14, 72, 138, a)
    img = Image.alpha_composite(img, halo.resize((size, size), Image.Resampling.BILINEAR))
    draw = ImageDraw.Draw(img)

    # Procedural crisp starfield (avoid center Earth zone)
    rng = random.Random(20261221)
    star_ov = Image.new("RGBA", (size, size), TRANSPARENT)
    sd = ImageDraw.Draw(star_ov)
    for _ in range(130):
        ang = rng.uniform(0, 2 * math.pi)
        rad = rng.uniform(96 * SS, 226 * SS)
        sx = cx + rad * math.cos(ang)
        sy = cy + rad * math.sin(ang)
        sr = rng.choice([0.7, 0.9, 1.1, 1.4, 1.8]) * SS
        br = rng.randint(110, 245)
        tint = rng.choice([(br, br, br, 220), (int(br * 0.75), int(br * 0.92), br, 230), (br, int(br * 0.95), int(br * 0.82), 200)])
        sd.ellipse([sx - sr, sy - sr, sx + sr, sy + sr], fill=tint)

    # Subtle tilted orbital trajectory ring around Earth
    orb_pts = []
    for deg in range(0, 361, 4):
        rad = math.radians(deg)
        ox = cx + 104 * SS * math.cos(rad)
        oy = cy + 36 * SS * math.sin(rad) * math.cos(0.35) - 22 * SS * math.cos(rad) * 0.25
        orb_pts.append((ox, oy))
    sd.line(orb_pts, fill=(56, 232, 255, 58), width=int(1.2 * SS))

    img = Image.alpha_composite(img, star_ov)
    draw = ImageDraw.Draw(img)

    # Outer bezel safe ring + dual orbital progress tracks
    r_bezel = 234 * SS
    draw.ellipse([cx - r_bezel, cy - r_bezel, cx + r_bezel, cy + r_bezel], outline=(24, 24, 24, 255), width=1 * SS)

    r_arc = 226 * SS
    w_arc = 6 * SS
    draw_rounded_arc(draw, cx, cy, r_arc, w_arc, 214, 326, GRAY_TRACK)
    draw_rounded_arc(draw, cx, cy, r_arc, w_arc, 34, 146, GRAY_TRACK)

    # Subtle 60-minute precision compass ticks
    r_out = 212 * SS
    for i in range(60):
        rad = math.radians(i * 6 - 90)
        is_card = (i % 15 == 0)
        is_maj = (i % 5 == 0)
        r_in = (202 if is_card else 206 if is_maj else 209) * SS
        col = (96, 96, 96, 255) if is_card else GRAY_TICK_MAJOR if is_maj else GRAY_TICK_MINOR
        w = int((1.8 if is_card else 1.2 if is_maj else 0.9) * SS)
        draw.line(
            [(cx + r_in * math.cos(rad), cy + r_in * math.sin(rad)),
             (cx + r_out * math.cos(rad), cy + r_out * math.sin(rad))],
            fill=col,
            width=w,
        )

    # Subtle micro-labels under bottom telemetry bar (y=404)
    ov = Image.new("RGBA", (size, size), TRANSPARENT)
    ovd = ImageDraw.Draw(ov)
    lbl_font = ImageFont.truetype(FONT_BOLD, int(10 * SS))
    for lx, txt in [(142 * SS, "BPM"), (240 * SS, "STEPS"), (338 * SS, "BATT")]:
        lb = ovd.textbbox((0, 0), txt, font=lbl_font)
        lw = lb[2] - lb[0]
        ovd.text((lx - lw / 2.0 - lb[0], 404 * SS), txt, font=lbl_font, fill=(108, 108, 108, 255))

    # Subtle vertical dividers between bottom telemetry columns
    for sx in (186 * SS, 294 * SS):
        for dy in range(350 * SS, 404 * SS):
            t = (dy - 350 * SS) / (54.0 * SS)
            a = int(55 * (math.sin(t * math.pi) ** 1.4))
            if a > 1:
                ovd.line([(sx, dy), (sx + SS - 1, dy)], fill=(120, 120, 120, a), width=1)

    img = Image.alpha_composite(img, ov)
    out = img.resize((480, 480), Image.Resampling.LANCZOS)
    out.save(os.path.join(OUT_DIR, "bg.png"), "PNG")
    return out


def generate_aod_earth():
    """Generate a minimalist low-power (<10% OPR) glowing wireframe crescent Earth for AOD."""
    s = 188
    img = Image.new("RGBA", (s * SS, s * SS), TRANSPARENT)
    d = ImageDraw.Draw(img)
    cx = cy = (s * SS) // 2
    r = int(74 * SS)
    # Thin circular outline + subtle latitude/longitude meridians
    d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=(36, 152, 184, 255), width=int(2 * SS))
    # Equator & one tilted meridian
    d.ellipse([cx - r, cy - int(r * 0.28), cx + r, cy + int(r * 0.28)], outline=(24, 96, 120, 200), width=int(1.2 * SS))
    d.ellipse([cx - int(r * 0.42), cy - r, cx + int(r * 0.42), cy + r], outline=(24, 96, 120, 200), width=int(1.2 * SS))
    out = img.resize((s, s), Image.Resampling.LANCZOS)
    out.save(os.path.join(OUT_DIR, "aod_earth.png"), "PNG")
    return out


def render_digit(char, color, glow_color=None, outline_only=False, width=42, height=64, font_size=56):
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
        d.text((tx, ty), char, font=font, fill=(0, 0, 0, 0), stroke_width=int(2.0 * SS), stroke_fill=color)
    else:
        if glow_color:
            gl = Image.new("RGBA", (w_ss, h_ss), TRANSPARENT)
            gd = ImageDraw.Draw(gl)
            gd.text((tx, ty), char, font=font, fill=glow_color)
            gl = gl.filter(ImageFilter.GaussianBlur(radius=3.2 * SS))
            r, g, b, a = gl.split()
            a = a.point(lambda p: int(p * 0.42))
            img = Image.alpha_composite(img, Image.merge("RGBA", (r, g, b, a)))
        d = ImageDraw.Draw(img)
        d.text((tx, ty), char, font=font, fill=color)
    return img.resize((width, height), Image.Resampling.LANCZOS)


def generate_typography_and_icons():
    # Hero Time digits (above Earth: y=78, height=64)
    for d in range(10):
        ch = str(d)
        render_digit(ch, WHITE, glow_color=(255, 255, 255, 160), width=42, height=64, font_size=56).save(
            os.path.join(OUT_DIR, f"time_h_{d}.png"), "PNG"
        )
        render_digit(ch, SPACE_CYAN, glow_color=SPACE_CYAN, width=42, height=64, font_size=56).save(
            os.path.join(OUT_DIR, f"time_m_{d}.png"), "PNG"
        )
        render_digit(ch, GRAY_AOD, outline_only=True, width=42, height=64, font_size=56).save(
            os.path.join(OUT_DIR, f"aod_h_{d}.png"), "PNG"
        )
        render_digit(ch, SPACE_CYAN_AOD, outline_only=True, width=42, height=64, font_size=56).save(
            os.path.join(OUT_DIR, f"aod_m_{d}.png"), "PNG"
        )

    # Colon (18x64)
    cw, ch_h = 18, 64
    c_img = Image.new("RGBA", (cw * SS, ch_h * SS), TRANSPARENT)
    cd = ImageDraw.Draw(c_img)
    cx = (cw * SS) // 2
    rd = int(3.8 * SS)
    for dy in (20 * SS, 44 * SS):
        cd.ellipse([cx - rd, dy - rd, cx + rd, dy + rd], fill=SPACE_CYAN)
    c_img.resize((cw, ch_h), Image.Resampling.LANCZOS).save(os.path.join(OUT_DIR, "time_colon.png"), "PNG")

    ac_img = Image.new("RGBA", (cw * SS, ch_h * SS), TRANSPARENT)
    acd = ImageDraw.Draw(ac_img)
    for dy in (20 * SS, 44 * SS):
        acd.ellipse([cx - rd, dy - rd, cx + rd, dy + rd], outline=SPACE_CYAN_AOD, width=int(1.6 * SS))
    ac_img.resize((cw, ch_h), Image.Resampling.LANCZOS).save(os.path.join(OUT_DIR, "aod_colon.png"), "PNG")

    # Small metric & date digits
    def small_glyph(ch, col, w=14, h=22, fs=19, fp=FONT_BOLD):
        im = Image.new("RGBA", (w * SS, h * SS), TRANSPARENT)
        dr = ImageDraw.Draw(im)
        fnt = ImageFont.truetype(fp, int(fs * SS))
        bb = dr.textbbox((0, 0), ch, font=fnt)
        tw, th = bb[2] - bb[0], bb[3] - bb[1]
        dr.text(((w * SS - tw) / 2.0 - bb[0], (h * SS - th) / 2.0 - bb[1]), ch, font=fnt, fill=col)
        return im.resize((w, h), Image.Resampling.LANCZOS)

    for d in range(10):
        small_glyph(str(d), WHITE, w=14, h=22, fs=19).save(os.path.join(OUT_DIR, f"num_w_{d}.png"), "PNG")
        small_glyph(str(d), GRAY_AOD, w=12, h=18, fs=16, fp=FONT_REG).save(os.path.join(OUT_DIR, f"num_aod_{d}.png"), "PNG")

    for name, ch, w in [("dash", "-", 10), ("dot", ".", 7), ("deg", "°", 9), ("pct", "%", 16)]:
        small_glyph(ch, WHITE, w=w, h=22, fs=19).save(os.path.join(OUT_DIR, f"sym_w_{name}.png"), "PNG")
    small_glyph("%", GRAY_AOD, w=14, h=18, fs=16, fp=FONT_REG).save(os.path.join(OUT_DIR, "sym_aod_pct.png"), "PNG")
    small_glyph(".", GRAY_AOD, w=6, h=18, fs=16, fp=FONT_REG).save(os.path.join(OUT_DIR, "sym_aod_dot.png"), "PNG")

    # Weekdays
    for idx, label in enumerate(["MON", "TUE", "WED", "THU", "FRI", "SAT", "SUN"]):
        w, h = 58, 22
        im = Image.new("RGBA", (w * SS, h * SS), TRANSPARENT)
        dr = ImageDraw.Draw(im)
        fnt = ImageFont.truetype(FONT_BOLD, int(17 * SS))
        bb = dr.textbbox((0, 0), label, font=fnt)
        tw, th = bb[2] - bb[0], bb[3] - bb[1]
        dr.text(((w * SS - tw) / 2.0 - bb[0], (h * SS - th) / 2.0 - bb[1]), label, font=fnt, fill=SPACE_CYAN)
        im.resize((w, h), Image.Resampling.LANCZOS).save(os.path.join(OUT_DIR, f"week_{idx}.png"), "PNG")

    # Icons (24x24)
    def nc(s=24):
        im = Image.new("RGBA", (s * SS, s * SS), TRANSPARENT)
        return im, ImageDraw.Draw(im), s * SS

    # Heart
    im, d, S = nc(24)
    pts = []
    for t_deg in range(0, 360, 4):
        t = math.radians(t_deg)
        x = 16 * (math.sin(t) ** 3)
        y = -(13 * math.cos(t) - 5 * math.cos(2 * t) - 2 * math.cos(3 * t) - math.cos(4 * t))
        pts.append((S / 2 + x * (S / 42.0), S / 2 + y * (S / 42.0) - S * 0.03))
    d.polygon(pts, fill=HEART_CORAL)
    im.resize((24, 24), Image.Resampling.LANCZOS).save(os.path.join(OUT_DIR, "icon_hr.png"), "PNG")

    # Steps
    im, d, S = nc(24)
    d.ellipse([S * 0.18, S * 0.14, S * 0.44, S * 0.50], fill=SPACE_CYAN)
    d.ellipse([S * 0.22, S * 0.56, S * 0.42, S * 0.74], fill=SPACE_CYAN)
    d.ellipse([S * 0.56, S * 0.28, S * 0.82, S * 0.64], fill=SPACE_CYAN)
    d.ellipse([S * 0.58, S * 0.70, S * 0.78, S * 0.88], fill=SPACE_CYAN)
    im.resize((24, 24), Image.Resampling.LANCZOS).save(os.path.join(OUT_DIR, "icon_steps.png"), "PNG")

    # Battery
    im, d, S = nc(24)
    d.polygon([(S * 0.56, S * 0.10), (S * 0.24, S * 0.54), (S * 0.48, S * 0.54),
               (S * 0.42, S * 0.90), (S * 0.76, S * 0.44), (S * 0.52, S * 0.44)], fill=ORBIT_GREEN)
    im.resize((24, 24), Image.Resampling.LANCZOS).save(os.path.join(OUT_DIR, "icon_batt.png"), "PNG")

    # Weather icons (29 states, 26x26)
    for code in range(29):
        im, d, S = nc(26)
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
        im.resize((26, 26), Image.Resampling.LANCZOS).save(os.path.join(OUT_DIR, f"weather_{code}.png"), "PNG")


def composite_previews(bg_img, earth_frames, aod_earth):
    p = bg_img.copy()
    ov = Image.new("RGBA", (480 * SS, 480 * SS), TRANSPARENT)
    od = ImageDraw.Draw(ov)
    cx = cy = 240 * SS
    draw_rounded_arc(od, cx, cy, 226 * SS, 6 * SS, 214, 214 + int(112 * 0.86), ORBIT_GREEN)
    draw_rounded_arc(od, cx, cy, 226 * SS, 6 * SS, 146 - int(112 * 0.84), 146, SPACE_CYAN)
    p = Image.alpha_composite(p, ov.resize((480, 480), Image.Resampling.LANCZOS))

    def paste(name, x, y):
        im = Image.open(os.path.join(OUT_DIR, name)).convert("RGBA")
        p.alpha_composite(im, (int(x), int(y)))

    # Center Animated Planet Earth (frame 4 -> Europe/Africa/Middle East facing nicely!)
    p.alpha_composite(earth_frames[4], (146, 146))

    # Top row: MON 21.12  ☀ 22°
    paste("week_0.png", 136, 46)
    paste("num_w_2.png", 198, 46)
    paste("num_w_1.png", 212, 46)
    paste("sym_w_dot.png", 226, 46)
    paste("num_w_1.png", 233, 46)
    paste("num_w_2.png", 247, 46)
    paste("weather_0.png", 272, 44)
    paste("num_w_2.png", 302, 46)
    paste("num_w_2.png", 316, 46)
    paste("sym_w_deg.png", 330, 46)

    # Hero Time (10:08) cleanly above Earth
    paste("time_h_1.png", 144, 78)
    paste("time_h_0.png", 186, 78)
    paste("time_colon.png", 231, 78)
    paste("time_m_0.png", 252, 78)
    paste("time_m_8.png", 294, 78)

    # Bottom Telemetry Bar (HR, Steps, Battery)
    paste("icon_hr.png", 130, 346)
    paste("num_w_7.png", 128, 376)
    paste("num_w_2.png", 142, 376)

    paste("icon_steps.png", 228, 346)
    paste("num_w_8.png", 212, 376)
    paste("num_w_4.png", 226, 376)
    paste("num_w_5.png", 240, 376)
    paste("num_w_0.png", 254, 376)

    paste("icon_batt.png", 326, 346)
    paste("num_w_8.png", 316, 376)
    paste("num_w_6.png", 330, 376)
    paste("sym_w_pct.png", 344, 376)

    p.save(os.path.join(PREVIEW_DIR, "preview_normal.png"), "PNG")
    p.resize((324, 324), Image.Resampling.LANCZOS).save(os.path.join(OUT_DIR, "icon.png"), "PNG")

    # AOD Preview
    aod = Image.new("RGBA", (480, 480), BLACK)
    aod.alpha_composite(aod_earth, (146, 146))
    def pa(name, x, y):
        aod.alpha_composite(Image.open(os.path.join(OUT_DIR, name)).convert("RGBA"), (int(x), int(y)))
    pa("aod_h_1.png", 144, 78)
    pa("aod_h_0.png", 186, 78)
    pa("aod_colon.png", 231, 78)
    pa("aod_m_0.png", 252, 78)
    pa("aod_m_8.png", 294, 78)
    pa("num_aod_2.png", 212, 356)
    pa("num_aod_1.png", 224, 356)
    pa("sym_aod_dot.png", 236, 356)
    pa("num_aod_1.png", 242, 356)
    pa("num_aod_2.png", 254, 356)
    pa("num_aod_8.png", 221, 384)
    pa("num_aod_6.png", 233, 384)
    pa("sym_aod_pct.png", 245, 384)
    aod.save(os.path.join(PREVIEW_DIR, "preview_aod.png"), "PNG")


if __name__ == "__main__":
    print("Rendering 24-frame rotating Earth animation...")
    frames = generate_earth_frames(num_frames=24, frame_size=188)
    print("Rendering deep space AMOLED background...")
    bg = generate_background()
    aod_e = generate_aod_earth()
    print("Rendering typography & telemetry icons...")
    generate_typography_and_icons()
    print("Compositing previews...")
    composite_previews(bg, frames, aod_e)
    print("Done! All Terra Orbit assets generated.")
