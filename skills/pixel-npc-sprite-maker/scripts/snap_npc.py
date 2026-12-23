"""Snap a chunky-pixel concept onto its own grid and pack one NPC.

The standing frame is the concept, sampled one color per block. Later poses
use that same palette. The script checks height, palette, and alpha. The
four silhouette locks stay in locks.json for the agent to judge by eye.
"""

from __future__ import annotations

import argparse
import json
import sys
from collections import Counter
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont


def autocorr(vals, lag):
    n = len(vals) - lag
    if n < 8:
        return 0.0
    a = vals[:n]
    b = vals[lag : lag + n]
    ma = sum(a) / n
    mb = sum(b) / n
    num = da = db = 0.0
    for i in range(n):
        va = a[i] - ma
        vb = b[i] - mb
        num += va * vb
        da += va * va
        db += vb * vb
    return num / ((da * db) ** 0.5 + 1e-9)


def best_block(vals):
    scores = [(lag, autocorr(vals, lag)) for lag in range(6, 19)]
    scores.sort(key=lambda t: t[1], reverse=True)
    return scores[0][0], scores


def best_phase(energy, block):
    best = (0, -1)
    for phase in range(block):
        score = sum(energy[i] for i in range(phase, len(energy), block))
        if score > best[1]:
            best = (phase, score)
    return best[0]


def matte_rgb(px, w, h):
    corners = [px[0, 0][:3], px[w - 1, 0][:3], px[0, h - 1][:3], px[w - 1, h - 1][:3]]
    channels = []
    for i in range(3):
        vals = sorted(c[i] for c in corners)
        channels.append(vals[len(vals) // 2])
    return tuple(channels)


def dist(a, b):
    return abs(a[0] - b[0]) + abs(a[1] - b[1]) + abs(a[2] - b[2])


def near_matte(rgb, matte, tol=48):
    return dist(rgb, matte) < tol and abs(rgb[0] - rgb[1]) < 28 and abs(rgb[1] - rgb[2]) < 28


def flood_matte(im, matte):
    w, h = im.size
    px = im.load()
    seen = bytearray(w * h)
    bg = bytearray(w * h)
    stack = [(x, 0) for x in range(w)] + [(x, h - 1) for x in range(w)]
    stack += [(0, y) for y in range(h)] + [(w - 1, y) for y in range(h)]
    while stack:
        x, y = stack.pop()
        i = y * w + x
        if seen[i]:
            continue
        seen[i] = 1
        if not near_matte(px[x, y][:3], matte):
            continue
        bg[i] = 1
        if x > 0:
            stack.append((x - 1, y))
        if x + 1 < w:
            stack.append((x + 1, y))
        if y > 0:
            stack.append((x, y - 1))
        if y + 1 < h:
            stack.append((x, y + 1))
    return bg


def content_bbox(px, w, h, matte):
    minx, miny, maxx, maxy = w, h, 0, 0
    found = False
    for y in range(0, h, 2):
        for x in range(0, w, 2):
            if near_matte(px[x, y][:3], matte, tol=64):
                continue
            found = True
            minx = min(minx, x)
            miny = min(miny, y)
            maxx = max(maxx, x)
            maxy = max(maxy, y)
    if not found:
        return 0, 0, w - 1, h - 1
    pad = 8
    return max(0, minx - pad), max(0, miny - pad), min(w - 1, maxx + pad), min(h - 1, maxy + pad)


def energy_rows(px, y0, y1, x0, x1):
    out = []
    for y in range(y0 + 1, y1):
        s = 0
        for x in range(x0, x1, 2):
            a = px[x, y]
            b = px[x, y - 1]
            s += dist(a[:3], b[:3])
        out.append(s)
    return out


def energy_cols(px, x0, x1, y0, y1):
    out = []
    for x in range(x0 + 1, x1):
        s = 0
        for y in range(y0, y1, 2):
            a = px[x, y]
            b = px[x - 1, y]
            s += dist(a[:3], b[:3])
        out.append(s)
    return out


def snap_image(path):
    src = Image.open(path).convert("RGBA")
    w, h = src.size
    px = src.load()
    matte = matte_rgb(px, w, h)
    x0, y0, x1, y1 = content_bbox(px, w, h, matte)
    re = energy_rows(px, y0, y1, x0, x1)
    ce = energy_cols(px, x0, x1, y0, y1)
    block, row_scores = best_block(re)
    block_x, col_scores = best_block(ce)
    if row_scores[0][1] < col_scores[0][1]:
        block = block_x
    phase_y = best_phase(re, block)
    phase_x = best_phase(ce, block)
    origin_y = y0 + 1 + phase_y
    origin_x = x0 + 1 + phase_x
    while origin_y - block >= 0:
        origin_y -= block
    while origin_x - block >= 0:
        origin_x -= block
    cols = (w - origin_x + block - 1) // block
    rows = (h - origin_y + block - 1) // block
    native = Image.new("RGBA", (cols, rows), (0, 0, 0, 0))
    npx = native.load()
    bg = flood_matte(src, matte)
    for gy in range(rows):
        for gx in range(cols):
            sx0 = origin_x + gx * block
            sy0 = origin_y + gy * block
            colors = []
            opaque = total = 0
            inset = max(1, block // 4)
            for yy in range(sy0 + inset, sy0 + block - inset):
                if yy < 0 or yy >= h:
                    continue
                for xx in range(sx0 + inset, sx0 + block - inset):
                    if xx < 0 or xx >= w:
                        continue
                    total += 1
                    if bg[yy * w + xx]:
                        continue
                    if src.getpixel((xx, yy))[3] < 128:
                        continue
                    opaque += 1
                    colors.append(px[xx, yy][:3])
            if total == 0 or opaque * 2 < total or not colors:
                continue
            mid = len(colors) // 2
            rs = sorted(c[0] for c in colors)
            gs = sorted(c[1] for c in colors)
            bs = sorted(c[2] for c in colors)
            npx[gx, gy] = (rs[mid], gs[mid], bs[mid], 255)
    bb = native.getbbox()
    cropped = native.crop(bb) if bb else native
    meta = {"block": block, "block_x": block_x, "matte": list(matte), "size": list(cropped.size)}
    return cropped, meta


def opaque_colors(im):
    px = im.load()
    w, h = im.size
    count = Counter()
    for y in range(h):
        for x in range(w):
            r, g, b, a = px[x, y]
            if a:
                count[(r, g, b)] += 1
    return count


def build_palette(im, cap, min_dist):
    kept = []
    for rgb, _n in opaque_colors(im).most_common():
        if all(dist(rgb, k) > min_dist for k in kept):
            kept.append(rgb)
        if len(kept) >= cap:
            break
    return kept


def nearest(rgb, palette):
    best = palette[0]
    best_d = 10**9
    for p in palette:
        d = dist(rgb, p)
        if d < best_d:
            best = p
            best_d = d
    return best


def quantize(im, palette):
    w, h = im.size
    px = im.load()
    out = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    op = out.load()
    for y in range(h):
        for x in range(w):
            r, g, b, a = px[x, y]
            if a < 128:
                continue
            op[x, y] = (*nearest((r, g, b), palette), 255)
    return out


def despeckle(im):
    w, h = im.size
    src = im.copy()
    sp = src.load()
    px = im.load()
    for y in range(h):
        for x in range(w):
            if sp[x, y][3] == 0:
                continue
            around = []
            for yy in range(max(0, y - 1), min(h, y + 2)):
                for xx in range(max(0, x - 1), min(w, x + 2)):
                    if (xx, yy) == (x, y):
                        continue
                    if sp[xx, yy][3]:
                        around.append(sp[xx, yy][:3])
            if len(around) < 5:
                continue
            common, n = Counter(around).most_common(1)[0]
            if n >= len(around) - 1 and common != sp[x, y][:3]:
                px[x, y] = (*common, 255)
    return im


def load_palette(path):
    data = json.loads(Path(path).read_text())
    return [tuple(c) for c in data["palette"]]


def save_palette(path, palette, meta):
    Path(path).write_text(
        json.dumps({"palette": [list(c) for c in palette], **meta}, indent=2) + "\n"
    )


def apply_image(path, palette):
    native, meta = snap_image(path)
    return despeckle(quantize(native, palette)), meta


def cmd_apply(args):
    if args.write_palette:
        native, meta = snap_image(args.input)
        palette = build_palette(native, args.cap, args.min_dist)
        out = despeckle(quantize(native, palette))
        save_palette(args.write_palette, palette, {"source": str(args.input), **meta})
    else:
        palette = load_palette(args.palette)
        out, meta = apply_image(args.input, palette)
    out.save(args.output)
    colors = len(opaque_colors(out))
    print(
        f"PASS apply {out.size[0]}x{out.size[1]} colors={colors} "
        f"block={meta.get('block', '?')} -> {args.output}"
    )


def cmd_lock(args):
    im = Image.open(args.master)
    hw, hh = args.head.split("x")
    data = {
        "height": im.size[1],
        "width": im.size[0],
        "head": [int(hw), int(hh)],
        "hem": args.hem,
        "mark": args.mark,
        "thick": args.thick,
        "note": args.note,
    }
    Path(args.output).write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n")
    print(
        f"LOCKS height={data['height']} head={hw}x{hh} hem={args.hem} "
        f"mark={args.mark} thick={args.thick} note={args.note}"
    )


def binary_alpha(im):
    px = im.load()
    w, h = im.size
    for y in range(h):
        for x in range(w):
            a = px[x, y][3]
            if a not in (0, 255):
                return False
    return True


def outside_palette(im, palette):
    bad = 0
    allowed = set(palette)
    for rgb in opaque_colors(im):
        if rgb not in allowed:
            bad += 1
    return bad


def cmd_check(args):
    im = Image.open(args.frame)
    locks = json.loads(Path(args.locks).read_text())
    fails = []
    if not binary_alpha(im):
        fails.append("alpha")
    if args.palette:
        n = outside_palette(im, load_palette(args.palette))
        if n:
            fails.append(f"palette+{n}")
    if args.upright and abs(im.size[1] - locks["height"]) > 2:
        fails.append(f"height {im.size[1]}!={locks['height']}")
    print(
        f"LOCKS height={locks['height']} head={locks['head'][0]}x{locks['head'][1]} "
        f"hem={locks['hem']} mark={locks['mark']} thick={locks['thick']} note={locks['note']}"
    )
    if fails:
        print(f"FAIL {' '.join(fails)} size={im.size[0]}x{im.size[1]}")
        sys.exit(1)
    print(f"PASS numbers size={im.size[0]}x{im.size[1]}")


def body_x(im):
    w, h = im.size
    px = im.load()
    xs = []
    for y in range(int(h * 0.28), max(int(h * 0.72), 1)):
        for x in range(w):
            if px[x, y][3]:
                xs.append(x)
    if not xs:
        return w // 2
    xs.sort()
    return xs[len(xs) // 2]


def foot_row(im):
    w, h = im.size
    px = im.load()
    for y in range(h - 1, -1, -1):
        if sum(1 for x in range(w) if px[x, y][3]) >= 2:
            return y
    return h - 1


def place(im, cell, pivot, lift):
    out = Image.new("RGBA", cell, (0, 0, 0, 0))
    ox = pivot[0] - body_x(im)
    oy = pivot[1] - foot_row(im) - lift
    out.paste(im, (ox, oy), im)
    return out


def touches_edge(im):
    w, h = im.size
    px = im.load()
    for x in range(w):
        if px[x, 0][3] or px[x, h - 1][3]:
            return True
    for y in range(h):
        if px[0, y][3] or px[w - 1, y][3]:
            return True
    return False


def plate_color(palette):
    options = [(0, 48, 112), (32, 122, 48), (150, 24, 120), (140, 32, 32)]
    best = options[0]
    best_d = -1
    for opt in options:
        d = min(dist(opt, p) for p in palette) if palette else 999
        if d > best_d:
            best = opt
            best_d = d
    return best


def save_gif(path, frames, ms, scale, plate):
    pics = []
    for fr in frames:
        big = fr.resize((fr.size[0] * scale, fr.size[1] * scale), Image.NEAREST)
        canvas = Image.new("RGBA", big.size, (*plate, 255))
        canvas.paste(big, (0, 0), big)
        pics.append(canvas.convert("RGB"))
    pics[0].save(path, save_all=True, append_images=pics[1:], duration=ms, loop=0, disposal=2)


def cmd_pack(args):
    manifest = json.loads(Path(args.manifest).read_text())
    palette = load_palette(manifest["palette"]) if "palette" in manifest else []
    out = Path(args.output)
    right = out / "frames" / "right"
    left = out / "frames" / "left"
    right.mkdir(parents=True, exist_ok=True)
    left.mkdir(parents=True, exist_ok=True)
    raw = []
    for spec in manifest["frames"]:
        im = Image.open(spec["file"]).convert("RGBA")
        raw.append((spec["name"], im, int(spec.get("lift", 0))))
    margin = 2
    pad_right = int(manifest.get("pad_right", 0))
    pad_top = int(manifest.get("pad_top", 0))
    lefts, rights, tops, belows = [], [], [], []
    for _name, im, lift in raw:
        ax = body_x(im)
        fy = foot_row(im)
        lefts.append(ax)
        rights.append(im.size[0] - ax)
        tops.append(fy + lift)
        belows.append(im.size[1] - 1 - fy)
    pivot = (max(lefts) + margin, max(tops) + margin + pad_top)
    cell = (pivot[0] + max(rights) + margin + pad_right, pivot[1] + max(belows) + margin)
    placed = {}
    for name, im, lift in raw:
        fr = place(im, cell, pivot, lift)
        if touches_edge(fr):
            print(f"FAIL edge {name}")
            sys.exit(1)
        placed[name] = fr
        fr.save(right / f"{name}.png")
        fr.transpose(Image.FLIP_LEFT_RIGHT).save(left / f"{name}.png")
    feet = {name: foot_row(fr) for name, fr in placed.items()}
    grounded = [feet[n] for n, _im, lift in raw if lift == 0]
    if grounded and len(set(grounded)) != 1:
        print(f"FAIL feet {feet}")
        sys.exit(1)
    plate = plate_color(palette)
    font = ImageFont.load_default()
    names = [n for n, _im, _lift in raw]
    cols = min(4, len(names))
    rows = (len(names) + cols - 1) // cols
    scale = 2
    label_h = 14
    sheet = Image.new(
        "RGB",
        (cols * cell[0] * scale, rows * (cell[1] * scale + label_h)),
        plate,
    )
    draw = ImageDraw.Draw(sheet)
    for i, name in enumerate(names):
        big = placed[name].resize((cell[0] * scale, cell[1] * scale), Image.NEAREST)
        x = (i % cols) * cell[0] * scale
        y = (i // cols) * (cell[1] * scale + label_h) + label_h
        sheet.paste(big, (x, y), big)
        draw.text((x + 2, y - label_h), name, fill=(255, 220, 120), font=font)
    sheet.save(out / "sheet@2.png")
    anims = {}
    for spec in manifest.get("animations", []):
        frames = [placed[n] for n in spec["frames"]]
        anims[spec["name"]] = {
            "loop": bool(spec.get("loop", False)),
            "ms": int(spec.get("ms", 120)),
            "frames": [f"frames/right/{n}.png" for n in spec["frames"]],
            "mirror_frames": [f"frames/left/{n}.png" for n in spec["frames"]],
        }
        if spec.get("loop"):
            save_gif(out / f"{spec['name']}.gif", frames, anims[spec["name"]]["ms"], 3, plate)
    atlas = {
        "cell": list(cell),
        "pivot": list(pivot),
        "mirror_pivot": [cell[0] - 1 - pivot[0], pivot[1]],
        "display": "nearest-neighbor only",
        "left_facing": "horizontal mirror of the right cell",
        "palette": [list(c) for c in palette],
        "animations": anims,
        "sheet": "sheet@2.png",
    }
    if "locks" in manifest:
        atlas["locks"] = json.loads(Path(manifest["locks"]).read_text())
    (out / "atlas.json").write_text(json.dumps(atlas, indent=2) + "\n")
    print(f"PASS pack cell={cell[0]}x{cell[1]} pivot={pivot[0]},{pivot[1]} frames={len(placed)} -> {out}")


def main():
    parser = argparse.ArgumentParser(description="Snap and pack one pixel NPC from a concept.")
    sub = parser.add_subparsers(dest="cmd", required=True)

    apply = sub.add_parser("apply", help="Snap onto the concept grid and quantize.")
    apply.add_argument("input")
    apply.add_argument("-o", "--output", required=True)
    apply.add_argument("--palette")
    apply.add_argument("--write-palette")
    apply.add_argument("--cap", type=int, default=12)
    apply.add_argument("--min-dist", type=int, default=36)
    apply.set_defaults(func=cmd_apply)

    lock = sub.add_parser("lock", help="Record the four silhouette measurements.")
    lock.add_argument("master")
    lock.add_argument("-o", "--output", required=True)
    lock.add_argument("--head", required=True, help="WxH of the head box, e.g. 16x14")
    lock.add_argument("--hem", type=int, required=True, help="Rows from the top of the head to the hem")
    lock.add_argument("--mark", type=int, required=True, help="Pixel length of the identifying silhouette")
    lock.add_argument("--thick", type=int, required=True, help="Thickness of the weapon or prop in pixels")
    lock.add_argument("--note", required=True, help="What the mark is, e.g. scarf tail")
    lock.set_defaults(func=cmd_lock)

    check = sub.add_parser("check", help="Palette, alpha, and upright height.")
    check.add_argument("frame")
    check.add_argument("--locks", required=True)
    check.add_argument("--palette")
    check.add_argument("--upright", action="store_true")
    check.set_defaults(func=cmd_check)

    pack = sub.add_parser("pack", help="One cell, one foot line, mirrored facing.")
    pack.add_argument("manifest")
    pack.add_argument("-o", "--output", required=True)
    pack.set_defaults(func=cmd_pack)

    args = parser.parse_args()
    if args.cmd == "apply" and not args.palette and not args.write_palette:
        parser.error("apply needs --palette or --write-palette")
    args.func(args)


if __name__ == "__main__":
    main()
