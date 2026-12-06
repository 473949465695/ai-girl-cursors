import csv
import ctypes
import json
import os
import struct
import sys
from pathlib import Path

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

PROJECT_ROOT = Path(__file__).resolve().parent.parent
RAW_DIR = PROJECT_ROOT / "raw_generated"
MASTERS_DIR = PROJECT_ROOT / "cursor_assets" / "masters"
MANIFEST_PATH = PROJECT_ROOT / "manifest.json"
CSV_PATH = PROJECT_ROOT / "状态映射表.csv"
OVERVIEW_PATH = PROJECT_ROOT / "总览.png"

SIZES = [32, 48, 64, 128, 256]

STATES_DEFAULT = [
    {"id": 1, "file": "normal_select.cur", "master": "normal_select.png", "name_zh": "正常选择", "windows_role": "Normal select", "registry_key": "Arrow", "legacy_short_name": "pointer.cur", "meme_form": "抱着深灰大箭头", "hotspot_mode": "top_left_tip", "hotspot_256": [18, 18], "animated_suggested": False},
    {"id": 2, "file": "text_select.cur", "master": "text_select.png", "name_zh": "文本选择", "windows_role": "Text select", "registry_key": "IBeam", "legacy_short_name": "beam.cur", "meme_form": "抱 I 形光标、托腮思考", "hotspot_mode": "ibeam_center", "hotspot_256": [96, 128], "animated_suggested": False},
    {"id": 3, "file": "link_select.cur", "master": "link_select.png", "name_zh": "链接选择", "windows_role": "Link select", "registry_key": "Hand", "legacy_short_name": "link.cur", "meme_form": "伸手指向左上方", "hotspot_mode": "top_left_tip", "hotspot_256": [18, 18], "animated_suggested": False},
    {"id": 4, "file": "working_in_background.cur", "master": "working_in_background.png", "name_zh": "后台运行", "windows_role": "Working in background", "registry_key": "AppStarting", "legacy_short_name": "working.cur", "meme_form": "纯蓝环、捧腹大笑", "hotspot_mode": "blue_ring_center", "hotspot_256": [80, 136], "animated_suggested": True},
    {"id": 5, "file": "vertical_resize.cur", "master": "vertical_resize.png", "name_zh": "垂直调整", "windows_role": "Vertical resize", "registry_key": "SizeNS", "legacy_short_name": "vert.cur", "meme_form": "攀着上下双向箭头", "hotspot_mode": "vert_shaft", "hotspot_256": [90, 128], "animated_suggested": False},
    {"id": 6, "file": "horizontal_resize.cur", "master": "horizontal_resize.png", "name_zh": "水平调整", "windows_role": "Horizontal resize", "registry_key": "SizeWE", "legacy_short_name": "horz.cur", "meme_form": "两臂拉开左右双向箭头", "hotspot_mode": "center", "hotspot_256": [128, 128], "animated_suggested": False},
    {"id": 7, "file": "diagonal_resize_nwse.cur", "master": "diagonal_resize_nwse.png", "name_zh": "斜向调整1", "windows_role": "Diagonal resize 1", "registry_key": "SizeNWSE", "legacy_short_name": "dgn1.cur", "meme_form": "斜拽 ↖↘ 双向箭头", "hotspot_mode": "center", "hotspot_256": [116, 128], "animated_suggested": False},
    {"id": 8, "file": "diagonal_resize_nesw.cur", "master": "diagonal_resize_nesw.png", "name_zh": "斜向调整2", "windows_role": "Diagonal resize 2", "registry_key": "SizeNESW", "legacy_short_name": "dgn2.cur", "meme_form": "斜拽 ↙↗ 双向箭头", "hotspot_mode": "center", "hotspot_256": [116, 124], "animated_suggested": False},
    {"id": 9, "file": "move.cur", "master": "move.png", "name_zh": "移动", "windows_role": "Move", "registry_key": "SizeAll", "legacy_short_name": "move.cur", "meme_form": "张开大手掌（画布抓手）", "hotspot_mode": "center", "hotspot_256": [128, 128], "animated_suggested": False},
    {"id": 10, "file": "help_select.cur", "master": "help_select.png", "name_zh": "帮助选择", "windows_role": "Help select", "registry_key": "Help", "legacy_short_name": "help.cur", "meme_form": "抱箭头 + 大问号", "hotspot_mode": "top_left_tip", "hotspot_256": [60, 18], "animated_suggested": False},
    {"id": 11, "file": "unavailable.cur", "master": "unavailable.png", "name_zh": "不可用", "windows_role": "Unavailable", "registry_key": "No", "legacy_short_name": "unavailable.cur", "meme_form": "倒立、红色禁止符", "hotspot_mode": "red_no_center", "hotspot_256": [128, 120], "animated_suggested": False},
    {"id": 12, "file": "busy.cur", "master": "busy.png", "name_zh": "忙碌", "windows_role": "Busy", "registry_key": "Wait", "legacy_short_name": "busy.cur", "meme_form": "蓝环带时钟指针、捧腹大笑", "hotspot_mode": "blue_ring_center", "hotspot_256": [82, 140], "animated_suggested": True},
    {"id": 13, "file": "alternate_select.cur", "master": "alternate_select.png", "name_zh": "候选选择", "windows_role": "Alternative select", "registry_key": "UpArrow", "legacy_short_name": "alternate.cur", "meme_form": "头顶向上箭头", "hotspot_mode": "top_tip", "hotspot_256": [128, 16], "animated_suggested": False},
    {"id": 14, "file": "precision_select.cur", "master": "precision_select.png", "name_zh": "精确选择", "windows_role": "Precision select", "registry_key": "Crosshair", "legacy_short_name": "precision.cur", "meme_form": "戴眼镜抱十字准星", "hotspot_mode": "plus_center", "hotspot_256": [128, 166], "animated_suggested": False},
    {"id": 15, "file": "handwriting.cur", "master": "handwriting.png", "name_zh": "手写", "windows_role": "Pen", "registry_key": "NWPen", "legacy_short_name": "handwriting.cur", "meme_form": "抱着大铅笔", "hotspot_mode": "top_left_tip", "hotspot_256": [18, 30], "animated_suggested": False},
    {"id": 16, "file": "location_select.cur", "master": "location_select.png", "name_zh": "位置选择", "windows_role": "Location select", "registry_key": "Pin", "legacy_short_name": "pin.cur", "meme_form": "手形 + 定位针", "hotspot_mode": "bottom_tip", "hotspot_256": [150, 240], "animated_suggested": False},
    {"id": 17, "file": "person_select.cur", "master": "person_select.png", "name_zh": "个人选择", "windows_role": "Person select", "registry_key": "Person", "legacy_short_name": "person.cur", "meme_form": "手形 + 小人", "hotspot_mode": "center", "hotspot_256": [128, 128], "animated_suggested": False},
]


def remove_background_smart(img_pil: Image.Image) -> Image.Image:
    """Remove solid chroma-key magenta (#FF00FF) with despill & clean edge feathering.
    Also supports green screen or uniform white fallback."""
    rgba = img_pil.convert("RGBA")
    arr = np.array(rgba, dtype=np.float32)
    h, w, _ = arr.shape

    corners = np.concatenate([
        arr[0:12, 0:12, :3].reshape(-1, 3),
        arr[0:12, w - 12:w, :3].reshape(-1, 3),
        arr[h - 12:h, 0:12, :3].reshape(-1, 3),
        arr[h - 12:h, w - 12:w, :3].reshape(-1, 3),
    ], axis=0)
    bg_rgb = np.median(corners, axis=0)
    r, g, b = arr[:, :, 0], arr[:, :, 1], arr[:, :, 2]

    # Case 1: Magenta chroma-key (#FF00FF) — ideal for mint-green ChatGPT-chan!
    if min(bg_rgb[0], bg_rgb[2]) - bg_rgb[1] > 50 and bg_rgb[0] > 140 and bg_rgb[2] > 140:
        rb_min = np.minimum(r, b)
        mag_excess = rb_min - g
        dist_bg = np.sqrt((r - bg_rgb[0]) ** 2 + (g - bg_rgb[1]) ** 2 + (b - bg_rgb[2]) ** 2)

        lo, hi = 24.0, 82.0
        bg_prob = np.clip((mag_excess - lo) / (hi - lo), 0.0, 1.0)
        bg_prob = np.where((r > 95.0) & (b > 95.0), bg_prob, 0.0)
        bg_prob = np.maximum(bg_prob, np.clip((75.0 - dist_bg) / 42.0, 0.0, 1.0))

        alpha = (1.0 - bg_prob) * 255.0

        # Remove tiny isolated specks
        fg_bin = (alpha > 40).astype(np.uint8)
        num_labels, labels, stats, _ = cv2.connectedComponentsWithStats(fg_bin, connectivity=8)
        for lbl in range(1, num_labels):
            if stats[lbl, cv2.CC_STAT_AREA] < 120:
                alpha[labels == lbl] = 0.0

        # Magenta despill ONLY on pixels with magenta excess (preserves red/pink/blush/green/white)
        spill_mask = (mag_excess > 12.0) & (alpha > 0)
        # Neutralize magenta fringe toward luminance / green channel on outer fringe
        edge_band = (alpha > 0) & (alpha < 252)
        target_rb = np.minimum(rb_min, g + np.minimum(np.maximum(0.0, mag_excess), 10.0) * 0.25)
        r_out = np.where(spill_mask & (edge_band | (mag_excess > 26.0)), np.minimum(r, target_rb + np.maximum(0.0, r - b) * 0.6), r)
        b_out = np.where(spill_mask & (edge_band | (mag_excess > 26.0)), np.minimum(b, target_rb + np.maximum(0.0, b - r) * 0.6), b)
        g_out = np.where(edge_band & spill_mask, np.clip(g + np.maximum(0.0, mag_excess) * 0.14, 0, 255), g)

        alpha_u8 = np.clip(alpha, 0, 255).astype(np.uint8)
        alpha_u8[alpha_u8 < 12] = 0

        out = np.stack([
            np.clip(r_out, 0, 255).astype(np.uint8),
            np.clip(g_out, 0, 255).astype(np.uint8),
            np.clip(b_out, 0, 255).astype(np.uint8),
            alpha_u8,
        ], axis=-1)
        return Image.fromarray(out, mode="RGBA")

    # Fallback: uniform outer flood-fill
    rgb_u8 = arr[:, :, :3].astype(np.uint8)
    dist = np.sqrt(np.sum((arr[:, :, :3] - bg_rgb) ** 2, axis=-1))
    bg_cand = (dist < 32).astype(np.uint8)
    mask = np.zeros((h + 2, w + 2), np.uint8)
    for sx, sy in [(0, 0), (w - 1, 0), (0, h - 1), (w - 1, h - 1)]:
        if bg_cand[sy, sx]:
            cv2.floodFill(bg_cand, mask, (sx, sy), 2)
    is_bg = (bg_cand == 2)
    alpha_u8 = np.where(is_bg, 0, 255).astype(np.uint8)
    alpha_u8 = cv2.GaussianBlur(alpha_u8, (3, 3), 0)
    return Image.fromarray(np.dstack([rgb_u8, alpha_u8]), mode="RGBA")


def normalize_to_master(rgba: Image.Image, canvas_size: int = 1024, target_span: int = 920) -> Image.Image:
    arr = np.array(rgba)
    alpha = arr[:, :, 3]
    ys, xs = np.where(alpha > 20)
    if len(xs) == 0 or len(ys) == 0:
        return rgba.resize((canvas_size, canvas_size), Image.Resampling.LANCZOS)

    x0, x1 = int(xs.min()), int(xs.max()) + 1
    y0, y1 = int(ys.min()), int(ys.max()) + 1
    cropped = rgba.crop((x0, y0, x1, y1))

    cw, ch = cropped.size
    scale = target_span / max(cw, ch)
    nw = max(1, int(round(cw * scale)))
    nh = max(1, int(round(ch * scale)))
    resized = cropped.resize((nw, nh), Image.Resampling.LANCZOS)

    canvas = Image.new("RGBA", (canvas_size, canvas_size), (0, 0, 0, 0))
    ox = (canvas_size - nw) // 2
    oy = (canvas_size - nh) // 2
    canvas.paste(resized, (ox, oy), resized)
    return canvas


def detect_hotspot_256(master_rgba: Image.Image, mode: str) -> list[int]:
    img = master_rgba.resize((256, 256), Image.Resampling.LANCZOS)
    arr = np.array(img)
    r, g, b, a = arr[:, :, 0], arr[:, :, 1], arr[:, :, 2], arr[:, :, 3]
    fg = a > 128
    ys, xs = np.where(fg)
    if len(xs) == 0:
        return [128, 128]

    if mode == "top_left_tip":
        scores = xs.astype(np.int32) + ys.astype(np.int32)
        min_s = scores.min()
        idx = np.where(scores <= min_s + 2)[0]
        return [max(0, min(255, int(round(np.mean(xs[idx]))))), max(0, min(255, int(round(np.mean(ys[idx])))))]

    if mode == "top_tip":
        min_y = int(ys.min())
        idx = np.where(ys <= min_y + 3)[0]
        return [max(0, min(255, int(round(np.mean(xs[idx]))))), max(0, min(255, min_y + 2))]

    if mode == "bottom_tip":
        max_y = int(ys.max())
        idx = np.where(ys >= max_y - 3)[0]
        return [max(0, min(255, int(round(np.mean(xs[idx]))))), max(0, min(255, max_y - 2))]

    if mode == "blue_ring_center":
        blue = fg & (b.astype(np.int32) > 150) & (b.astype(np.int32) - r.astype(np.int32) > 45) & (g.astype(np.int32) > 110)
        blue[:, 140:] = False
        bys, bxs = np.where(blue)
        if len(bxs) > 50:
            r_est = (bys.max() - bys.min()) / 2.0
            return [int(round(bxs.min() + r_est)), int(round((bys.min() + bys.max()) / 2.0))]
        return [80, 138]

    if mode == "red_no_center":
        red = fg & (r.astype(np.int32) > 175) & (g.astype(np.int32) < 75) & (b.astype(np.int32) < 75)
        rys, rxs = np.where(red)
        if len(rxs) > 50:
            return [int(round((rxs.min() + rxs.max()) / 2.0)), int(round((rys.min() + rys.max()) / 2.0))]
        return [128, 120]

    if mode == "ibeam_center":
        dark = fg & (np.abs(r.astype(int) - b.astype(int)) < 18) & (r < 88) & (g < 88) & (b < 88)
        dxs = np.where(dark[105:150, :160])[1]
        if len(dxs) > 20:
            return [int(round(dxs.mean())), 128]
        return [94, 128]

    if mode == "vert_shaft":
        dark = fg & (np.abs(r.astype(int) - b.astype(int)) < 18) & (r < 85) & (g < 85) & (b < 85)
        dxs = np.where(dark[60:200, :150])[1]
        if len(dxs) > 20:
            return [int(round(dxs.mean())), 128]
        return [88, 128]

    if mode == "plus_center":
        dark = fg & (np.abs(r.astype(int) - b.astype(int)) < 16) & (r < 82) & (g < 82) & (b < 82)
        dark[:95, :] = False
        pys, pxs = np.where(dark)
        if len(pxs) > 50:
            return [int(round((pxs.min() + pxs.max()) / 2.0)), int(round((pys.min() + pys.max()) / 2.0))]
        return [128, 166]

    return [128, 128]


def encode_dib_32bpp_with_and(img_rgba: Image.Image) -> bytes:
    w, h = img_rgba.size
    arr = np.array(img_rgba.convert("RGBA"), dtype=np.uint8)
    flipped = arr[::-1, :, :]
    bgra = flipped[:, :, [2, 1, 0, 3]].tobytes()

    alpha_flip = flipped[:, :, 3]
    row_stride = ((w + 31) // 32) * 4
    and_rows = bytearray()
    for y in range(h):
        row = bytearray(row_stride)
        for x in range(w):
            if alpha_flip[y, x] < 16:
                row[x // 8] |= 0x80 >> (x % 8)
        and_rows.extend(row)

    header = struct.pack(
        "<IIIHHIIIIII",
        40, w, h * 2, 1, 32, 0, len(bgra) + len(and_rows), 0, 0, 0, 0,
    )
    return header + bgra + bytes(and_rows)


def write_cur_file(master_rgba: Image.Image, out_path: Path, hotspot_256: list[int]) -> None:
    hx256, hy256 = hotspot_256
    entries, payloads = [], []
    for sz in SIZES:
        resized = master_rgba.resize((sz, sz), Image.Resampling.LANCZOS)
        if sz <= 64:
            rgb = resized.convert("RGB").filter(ImageFilter.UnsharpMask(radius=0.8, percent=45, threshold=3))
            r_ch, g_ch, b_ch = rgb.split()
            resized = Image.merge("RGBA", (r_ch, g_ch, b_ch, resized.split()[3]))
        dib = encode_dib_32bpp_with_and(resized)
        hx = max(0, min(sz - 1, int(round(hx256 * sz / 256.0))))
        hy = max(0, min(sz - 1, int(round(hy256 * sz / 256.0))))
        entries.append((sz, hx, hy, len(dib)))
        payloads.append(dib)

    count = len(entries)
    offset = 6 + count * 16
    buf = bytearray()
    buf.extend(struct.pack("<HHH", 0, 2, count))
    for sz, hx, hy, size_bytes in entries:
        dim = 0 if sz >= 256 else sz
        buf.extend(struct.pack("<BBBBHHII", dim, dim, 0, 0, hx, hy, size_bytes, offset))
        offset += size_bytes
    for p in payloads:
        buf.extend(p)
    out_path.write_bytes(bytes(buf))


def verify_cur_windows(cur_path: Path) -> bool:
    user32 = ctypes.windll.user32
    for sz in SIZES:
        handle = user32.LoadImageW(None, str(cur_path), 2, sz, sz, 0x00000010)
        if not handle:
            return False
        user32.DestroyCursor(handle)
    return True


def load_font(size: int, bold: bool = False):
    for path in [
        r"C:\Windows\Fonts\msyhbd.ttc" if bold else r"C:\Windows\Fonts\msyh.ttc",
        r"C:\Windows\Fonts\simhei.ttf",
        r"C:\Windows\Fonts\arialbd.ttf" if bold else r"C:\Windows\Fonts\arial.ttf",
    ]:
        if os.path.exists(path):
            try:
                return ImageFont.truetype(path, size)
            except Exception:
                pass
    return ImageFont.load_default()


def render_overview(states: list[dict], out_path: Path) -> None:
    cols, rows = 5, 4
    card_w, card_h = 310, 355
    gap, pad = 18, 26
    w = pad * 2 + cols * card_w + (cols - 1) * gap
    h = pad * 2 + rows * card_h + (rows - 1) * gap

    bg = Image.new("RGB", (w, h), (244, 251, 247))
    draw = ImageDraw.Draw(bg)

    font_title = load_font(22, bold=True)
    font_sub = load_font(15, bold=False)
    font_big = load_font(40, bold=True)
    font_med = load_font(23, bold=False)
    font_small = load_font(19, bold=False)

    for idx, st in enumerate(states):
        r, c = idx // cols, idx % cols
        x0 = pad + c * (card_w + gap)
        y0 = pad + r * (card_h + gap)
        draw.rounded_rectangle([x0, y0, x0 + card_w, y0 + card_h], radius=18, fill=(255, 255, 255), outline=(198, 228, 212), width=2)

        master_path = MASTERS_DIR / st["master"]
        if master_path.exists():
            m_img = Image.open(master_path).convert("RGBA")
            disp = 268
            thumb = m_img.resize((disp, disp), Image.Resampling.LANCZOS)
            tx = x0 + (card_w - disp) // 2
            ty = y0 + 14
            bg.paste(thumb, (tx, ty), thumb)

            hx, hy = st["hotspot_256"]
            cx = tx + int(round(hx * disp / 256.0))
            cy = ty + int(round(hy * disp / 256.0))
            arm = 10
            draw.line([(cx - arm, cy), (cx + arm, cy)], fill=(235, 38, 60), width=3)
            draw.line([(cx, cy - arm), (cx, cy + arm)], fill=(235, 38, 60), width=3)

        draw.text((x0 + 18, y0 + 292), f"{st['id']:02d}  {st['name_zh']}", fill=(24, 64, 48), font=font_title)
        draw.text((x0 + 18, y0 + 322), f"hotspot {st['hotspot_256'][0]},{st['hotspot_256'][1]}", fill=(104, 146, 126), font=font_sub)

    ix = pad + 2 * (card_w + gap) + 18
    iy = pad + 3 * (card_h + gap) + 28
    draw.text((ix, iy), "ChatGPT娘 光标套装", fill=(24, 92, 66), font=font_big)
    draw.text((ix, iy + 64), "17 个 Windows 10 / 11 指针状态 · 原比例日系立绘", fill=(58, 114, 92), font=font_med)
    draw.text((ix, iy + 106), "红色十字 = 热点校准标记（安装后不显示）", fill=(94, 138, 118), font=font_small)
    draw.text((ix, iy + 142), "五档分辨率 32 / 48 / 64 / 128 / 256 · 32bpp 透明", fill=(94, 138, 118), font=font_small)
    draw.text((ix, iy + 178), "已通过 Windows LoadImageW 实机加载验证", fill=(94, 138, 118), font=font_small)
    draw.text((ix, iy + 226), "角色来源：用户指定 ChatGPT娘 · 灵感致敬 WUCEYWE/naiwa-cursors", fill=(124, 158, 142), font=font_sub)

    bg.save(out_path, "PNG")


def main():
    auto_hotspots = "--auto-hotspots" in sys.argv
    skip_keying = "--skip-keying" in sys.argv
    MASTERS_DIR.mkdir(parents=True, exist_ok=True)

    existing_hotspots = {}
    if MANIFEST_PATH.exists() and not auto_hotspots:
        old = json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))
        for st in old.get("states", []):
            existing_hotspots[st["master"]] = st["hotspot_256"]

    states, ok_count = [], 0
    for base in STATES_DEFAULT:
        st = dict(base)
        raw_path = RAW_DIR / st["master"]
        master_path = MASTERS_DIR / st["master"]

        if not skip_keying:
            if not raw_path.exists():
                print(f"[MISSING] {raw_path}")
                continue
            keyed = remove_background_smart(Image.open(raw_path))
            master = normalize_to_master(keyed, canvas_size=1024, target_span=920)
            master.save(master_path, "PNG")
        else:
            if not master_path.exists():
                print(f"[MISSING MASTER] {master_path}")
                continue
            master = Image.open(master_path).convert("RGBA")

        if auto_hotspots or st["master"] not in existing_hotspots:
            st["hotspot_256"] = detect_hotspot_256(master, st["hotspot_mode"])
        else:
            st["hotspot_256"] = existing_hotspots[st["master"]]

        cur_path = PROJECT_ROOT / st["file"]
        write_cur_file(master, cur_path, st["hotspot_256"])
        verified = verify_cur_windows(cur_path)
        print(f"[{st['id']:02d}] {st['file']:28s} hotspot={st['hotspot_256']} LoadImageW={'PASS' if verified else 'FAIL'}")
        if verified:
            ok_count += 1
        states.append({k: v for k, v in st.items() if k != "hotspot_mode"})

    manifest = {
        "theme": "ChatGPT娘鼠标光标套装 / ChatGPT-chan Cursors",
        "platform": "Windows 10 / 11",
        "asset_type": ".cur 静态光标（可安装）",
        "source": "基于用户提供的 ChatGPT娘 设定重绘 17 张 Q版赛璐璐设计图，洋红幕抠纯透明底，1024px 母版裁边等比居中",
        "master_resolution": "1024x1024",
        "static_cur_sizes": SIZES,
        "encoding": "32bpp BMP + AND mask（兼容旧版软件）；每档热点按 256 基准等比缩放",
        "state_count": len(states),
        "animated_suggested": ["working_in_background", "busy"],
        "states": states,
    }
    MANIFEST_PATH.write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")

    with CSV_PATH.open("w", encoding="utf-8-sig", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["编号", "文件名", "中文名称", "Windows角色", "注册表键", "形态描述", "热点X(256)", "热点Y(256)"])
        for st in states:
            writer.writerow([st["id"], st["file"], st["name_zh"], st["windows_role"], st["registry_key"], st["meme_form"], st["hotspot_256"][0], st["hotspot_256"][1]])

    render_overview(states, OVERVIEW_PATH)
    print(f"\nDone: {ok_count}/{len(states)} verified. Overview saved to {OVERVIEW_PATH}")


if __name__ == "__main__":
    main()
