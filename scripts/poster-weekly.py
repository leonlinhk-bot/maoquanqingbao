#!/usr/bin/env python3
"""
猫圈儿周报海报生成器（Pillow 渲染，1080×1350 朋友圈 4:5）
用法:
  python3 scripts/poster-weekly.py <config.json> [--out-dir DIR]

config.json schema:
{
  "kicker": "WEEKLY DIGEST",
  "title_pre": "周报摘要 · ",
  "title_hl": "2026-W39",
  "date_range": "9 月 21 日 — 9 月 27 日",
  "badge": "本周精选 13 条导读",
  "footer_count": "13",
  "items": [["条目标题", "一句话解读"], ...],
  "brand": "猫圈儿港险情报站",
  "brand_sub": "维港猫圈儿 · 持牌人情报台",
  "wx": "公众号：维港猫圈儿",
  "note": "专业参考 · 非销售/投资建议 · 数字请回原文",
  "domain": "hkmaoquanqingbao.com",
  "logo": "/Users/leonliang/maoquanqingbao/assets/logo-cat-256.jpg"
}
输出: <out-dir>/猫圈儿周报-<title_hl>-深色.png / -浅色.png
"""
import os, sys, json, argparse, re as _re
from PIL import Image, ImageDraw, ImageFont

W, H = 1350, 1080
S = 2
CANVAS = (W * S, H * S)

FONT_SERIF = '/System/Library/Fonts/Supplemental/Songti.ttc'
FONT_PING  = '/System/Library/Fonts/PingFang.ttc'
if not os.path.exists(FONT_PING):
    FONT_PING = '/System/Library/Fonts/Hiragino Sans GB.ttc'

def pick(path, size, want_bold):
    best = (0, '')
    for i in range(14):
        try:
            f = ImageFont.truetype(path, size, index=i)
        except Exception:
            break
        nm = ' '.join([x for x in f.getname() if x])
        if any(k in nm for k in ('Bold', 'Heavy', 'W6', 'Black')) == want_bold:
            return i, nm
        best = (i, nm)
    return best

IDX_SERIF_B = pick(FONT_SERIF, 40, True)[0]
IDX_SERIF_R = pick(FONT_SERIF, 40, False)[0]
IDX_SANS_B  = pick(FONT_PING, 40, True)[0]
IDX_SANS_R  = pick(FONT_PING, 40, False)[0]

def F(family, size, bold=False):
    if family == 'serif':
        return ImageFont.truetype(FONT_SERIF, size * S, index=IDX_SERIF_B if bold else IDX_SERIF_R)
    return ImageFont.truetype(FONT_PING, size * S, index=IDX_SANS_B if bold else IDX_SANS_R)

THEMES = {
  'dark': {
    'bg': [(13,20,32), (10,14,20), (8,11,16)],
    'gold': (232,165,75),
    'ink': (238,242,248), 'ink_dim': (150,158,172), 'ink_faint': (104,112,126),
    'frame': (232,165,75,72), 'line': (232,165,75,56), 'itemline': (232,165,75,30),
  },
  'light': {
    'bg': [(250,247,240), (244,239,227), (239,232,216)],
    'gold': (182,152,90),
    'ink': (16,51,101), 'ink_dim': (86,111,148), 'ink_faint': (128,148,176),
    'frame': (16,51,101,44), 'line': (16,51,101,40), 'itemline': (16,51,101,24),
  },
}

def gradient(size, colors):
    w, h = size
    base = Image.new('RGB', (1, h))
    d = ImageDraw.Draw(base)
    for y in range(h):
        t = y / max(1, h - 1)
        pos = t * (len(colors) - 1)
        i = min(int(pos), len(colors) - 2)
        f = pos - i
        c0, c1 = colors[i], colors[i + 1]
        d.point((0, y), tuple(int(c0[k] + (c1[k] - c0[k]) * f) for k in range(3)))
    return base.resize((w, h), Image.BILINEAR)

# token 化换行：连续 ASCII（含 +/-/% 等）视为整体，避免 «+5.2%» «2,524» 被拆断
_TOKEN_RE = _re.compile(r'[A-Za-z0-9+\-][A-Za-z0-9+\-.,:%/]*|\s+|[^\s]')
_CN_CHAR = _re.compile(r'[\u4e00-\u9fff]$')

def _merge_units(tokens):
    """数字与其后的中文单位（最多 2 字，可含空格）binding 成一个 token，
    避免「30 学时」「49 亿元」这类被换行拆开。"""
    out, i, n = [], 0, len(tokens)
    while i < n:
        tk = tokens[i]
        if _re.match(r'^[A-Za-z0-9+\-]', tk) and _re.search(r'[0-9]', tk):
            j, buf, cnt = i + 1, tk, 0
            while j < n and cnt < 2:
                nxt = tokens[j]
                if nxt.strip() == '':
                    if j + 1 < n and _CN_CHAR.match(tokens[j + 1]):
                        buf += nxt; j += 1; continue
                    break
                if _CN_CHAR.match(nxt):
                    buf += nxt; j += 1; cnt += 1; continue
                break
            out.append(buf); i = j; continue
        out.append(tk); i += 1
    return out

def wrap(draw, text, font, maxw):
    """token 化贪心换行 + 避免 widow（末行过短时从上一行回搬 token 做均衡）。"""
    tokens = _merge_units(_TOKEN_RE.findall(text))
    lines, line = [], ''
    for tk in tokens:
        if draw.textlength(line + tk, font=font) > maxw and line:
            lines.append(line); line = tk
        else:
            line += tk
    if line:
        lines.append(line)
    if len(lines) < 2:
        return lines
    # 末行过短（如只剩「责。」）时，把上一行末尾的 token 依次搬到末行，
    # 直到末行达到可接受的宽度下限——避免「负责」「导流」被拆且末行孤短。
    min_last = maxw * 0.30
    guard = 0
    while guard < 60:
        if draw.textlength(lines[-1], font=font) >= min_last:
            break
        prev_tokens = _merge_units(_TOKEN_RE.findall(lines[-2]))
        if len(prev_tokens) <= 1:
            break
        tk = prev_tokens[-1]
        if draw.textlength(tk + lines[-1], font=font) > maxw:
            break
        lines[-2] = ''.join(prev_tokens[:-1])
        lines[-1] = tk + lines[-1]
        guard += 1
    if not lines[-2] or not lines[-1]:
        lines = [l for l in lines if l]
    # 行首禁则：中文标点不得出现在行首（回搬至上一行末，允许标点悬挂）
    _NO_START = '。，、；：？！）〕】》」』〉·'
    for i in range(1, len(lines)):
        while len(lines[i]) > 1 and lines[i][0] in _NO_START:
            lines[i - 1] += lines[i][0]
            lines[i] = lines[i][1:]
    return lines

def circular_logo(path, size):
    img = Image.open(path).convert('RGBA').resize((size, size), Image.LANCZOS)
    mask = Image.new('L', (size, size), 0)
    ImageDraw.Draw(mask).ellipse((0, 0, size - 1, size - 1), fill=255)
    img.putalpha(mask)
    return img

def build(cfg, theme_name, out_path):
    C = THEMES[theme_name]
    img = gradient(CANVAS, C['bg']).convert('RGBA')
    d = ImageDraw.Draw(img, 'RGBA')
    P = lambda v: v * S

    # 顶部金线（两端渐隐）
    fade = Image.new('RGBA', (CANVAS[0], P(8)), (0, 0, 0, 0))
    fd = ImageDraw.Draw(fade)
    for x in range(CANVAS[0]):
        t = x / CANVAS[0]
        a = int(255 * (t / .28)) if t < .28 else (int(255 * ((1 - t) / .28)) if t > .72 else 255)
        fd.line([(x, 0), (x, P(8))], fill=C['gold'] + (max(0, min(255, a)),))
    img.alpha_composite(fade, (0, 0))

    d.rectangle([P(26), P(26), CANVAS[0] - P(26), CANVAS[1] - P(26)], outline=C['frame'], width=P(2))

    # ⚠ 双端适配：分享卡片看 5:4 全图；发现页把图居中裁成 1:1（左右各切 135px）
    # → 一切内容必须落在中央 1080×1080 安全区内；两侧只放装饰
    SAFE_L, SAFE_R = P(135), CANVAS[0] - P(135)
    d.line([SAFE_L, P(96), SAFE_L, CANVAS[1] - P(96)], fill=C['itemline'], width=P(1))
    d.line([SAFE_R, P(96), SAFE_R, CANVAS[1] - P(96)], fill=C['itemline'], width=P(1))

    # 侧边带竖排小字（只有 5:4 卡片视图看得到；1:1 裁切后自动消失）
    def _vlabel(text, cx, cy, size=11):
        fnt = F('sans', size, False)
        tw = int(d.textlength(text, font=fnt)) + 8
        tmp = Image.new('RGBA', (tw, size + 14), (0, 0, 0, 0))
        td = ImageDraw.Draw(tmp)
        td.text((4, 2), text, font=fnt, fill=C['ink_faint'])
        r = tmp.rotate(90, expand=True)
        img.alpha_composite(r, (int(cx - r.width / 2), int(cy - r.height / 2)))

    _vlabel("HONG KONG INSURANCE INTELLIGENCE", P(68), CANVAS[1] // 2, 11)
    _vlabel(f"WEEKLY · {cfg.get('title_hl', '')}", CANVAS[0] - P(68), CANVAS[1] // 2, 11)

    MX = SAFE_L + P(42)
    RIGHT = SAFE_R - P(42)
    COL = MX + P(306)                  # 左栏 / 右栏分界
    y = P(64)

    # 品牌行
    logo = cfg.get('logo')
    if logo and os.path.exists(logo):
        try:
            lg = circular_logo(logo, P(56))
            img.paste(lg, (MX, y), lg)
            d.ellipse([MX - P(1), y - P(1), MX + P(57), y + P(57)], outline=C['gold'], width=P(2))
        except Exception as e:
            print('logo fail:', e)
    d.text((MX + P(70), y + P(2)), cfg.get('brand', ''), font=F('sans', 22, True), fill=C['gold'])
    d.text((MX + P(70), y + P(36)), cfg.get('brand_sub', ''), font=F('sans', 12, False), fill=C['ink_faint'])

    # 标题区（左栏，竖排两行）—— 放在品牌与底栏之间居中偏上
    ty = P(268)
    d.text((MX, ty), cfg.get('kicker', ''), font=F('sans', 13, False), fill=C['gold'])
    ty += P(28)
    f_title = F('serif', 42, True)
    d.text((MX, ty), cfg.get('title_pre', '').rstrip(' ·'), font=f_title, fill=C['ink'])
    ty += P(54)
    d.text((MX, ty), cfg.get('title_hl', ''), font=f_title, fill=C['gold'])
    ty += P(60)
    d.text((MX, ty), cfg.get('date_range', ''), font=F('sans', 17, False), fill=C['ink_dim'])
    ty += P(27)
    d.text((MX, ty), cfg.get('badge', ''), font=F('sans', 13, False), fill=C['gold'])

    # 一句话导读（可选）
    lede = cfg.get('lede', '')
    if lede:
        ly = ty + P(54)
        d.line([MX, ly - P(18), MX + P(46), ly - P(18)], fill=C['gold'], width=P(2))
        f_lede = F('serif', 21, True)
        for ln in wrap(d, lede, f_lede, COL - MX - P(28))[:5]:
            d.text((MX, ly), ln, font=f_lede, fill=C['ink'])
            ly += P(32)

    # 左栏底部
    fy = P(H) - P(50)
    d.line([MX, fy - P(148), COL - P(24), fy - P(148)], fill=C['line'], width=P(1))
    d.text((MX, fy - P(126)), cfg.get('domain', ''), font=F('sans', 20, True), fill=C['gold'])
    d.text((MX, fy - P(88)), cfg.get('wx', ''), font=F('sans', 12, False), fill=C['ink_faint'])
    s1, s2, s3 = cfg.get('footer_label', '本周共') + " ", cfg.get('footer_count', ''), " 条导读"
    f_dig, f_num2 = F('sans', 15, False), F('sans', 18, True)
    dx = MX
    d.text((dx, fy - P(64)), s1, font=f_dig, fill=C['ink_dim']); dx += d.textlength(s1, font=f_dig)
    d.text((dx, fy - P(67)), s2, font=f_num2, fill=C['gold']); dx += d.textlength(s2, font=f_num2)
    d.text((dx, fy - P(64)), s3, font=f_dig, fill=C['ink_dim'])
    d.text((MX, fy - P(30)), cfg.get('note', ''), font=F('sans', 11, False), fill=C['ink_faint'])

    # 竖分割线
    d.line([COL, P(60), COL, CANVAS[1] - P(60)], fill=C['line'], width=P(1))

    # 右栏：条目
    RX = COL + P(28)
    f_num, f_it, f_id = F('serif', 26, True), F('sans', 24, True), F('sans', 18, False)
    TXT_X = RX + P(52)
    TXT_W = RIGHT - TXT_X
    items = cfg.get('items', [])

    measured = []
    for title, desc in items:
        tl = wrap(d, title, f_it, TXT_W)[:2]
        dl = wrap(d, desc, f_id, TXT_W)
        measured.append((tl, dl, len(tl) * P(33) + P(6) + len(dl) * P(27)))

    top = P(64)
    bot = CANVAS[1] - P(64)
    avail = bot - top
    total_h = sum(h for _, _, h in measured)
    gap = max(P(14), int((avail - total_h) / max(1, len(measured) - 0.35)))

    y = top
    for idx, (tl, dl, h) in enumerate(measured, 1):
        d.text((RX, y - P(2)), f"{idx:02d}", font=f_num, fill=C['gold'])
        yy = y
        for ln in tl:
            d.text((TXT_X, yy), ln, font=f_it, fill=C['ink']); yy += P(33)
        yy += P(6)
        for ln in dl:
            d.text((TXT_X, yy), ln, font=f_id, fill=C['ink_dim']); yy += P(27)
        y = yy + gap
        if idx < len(measured):
            d.line([RX, y - gap // 2, RIGHT, y - gap // 2], fill=C['itemline'], width=P(1))

    out = img.convert('RGB').resize((W, H), Image.LANCZOS)
    out.save(out_path, 'PNG', optimize=True)
    print("saved", out_path, out.size)

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('config')
    ap.add_argument('--out-dir', default=os.path.expanduser('~/Downloads'))
    a = ap.parse_args()
    cfg = json.load(open(a.config, encoding='utf-8'))
    os.makedirs(a.out_dir, exist_ok=True)
    tag = cfg.get('title_hl', 'weekly')
    for theme, label in (('dark', '深色'), ('light', '浅色')):
        build(cfg, theme, os.path.join(a.out_dir, f"猫圈儿周报-{tag}-{label}.png"))

if __name__ == '__main__':
    main()
