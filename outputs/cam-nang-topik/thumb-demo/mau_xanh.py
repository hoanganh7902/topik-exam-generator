#!/usr/bin/env python3
"""Tạo mẫu TOPIK I (xanh) từ mẫu TOPIK II (cam) của người dùng: mau-goc.png → mau-goc-t1.png.

  PYTHONPATH=.runtime/topik-macos-py39/lib /usr/bin/python3 outputs/cam-nang-topik/thumb-demo/mau_xanh.py

Làm hai việc:
  1. Đổi chữ "TOPIK II" thành "TOPIK I" ở ba chỗ: tiêu đề lớn, nhãn trên bìa sách, chữ nhỏ trên màn hình điện thoại.
  2. Đổi các mảng màu cam, hồng sang xanh ngọc. Giữ nguyên: chữ vàng ở tiêu đề, màu da, tóc, nét viền xanh đen,
     cờ Hàn Quốc, logo Miwiz (mũ cam). Nền kem thành trắng ngả xanh.
Module này cũng cung cấp doi_mau() để dung_thumb.py đổi màu thanh dạng câu cho cùng tông.
"""
import os
import sys
from collections import deque

import numpy as np
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))

# Vùng (x0, y0, x1, y1) trên mẫu 1344x756
BOX_SKIN = [(1150, 470, 1292, 600), (1230, 585, 1312, 668), (1055, 580, 1135, 652),     # cô gái: mặt, tay giơ ngón cái, tay cầm bút
            (1160, 310, 1260, 420), (810, 650, 880, 725)]                                  # hình dán cậu bé, cậu bé nhỏ phía dưới
BOX_BUT_CHI = (735, 160, 815, 245)                                                          # bút chì: giữ mọi màu đậm (thân vàng cam, đầu gỗ, tẩy)
BOX_GIU_NGUYEN = [(585, 510, 700, 605)]                       # cờ Hàn Quốc
BOX_LOGO = [(1090, 25, 1320, 98), (950, 180, 1030, 252)]      # logo Miwiz: giữ mũ cam và chữ xanh đen
BOX_TIEU_DE = (60, 130, 700, 345)                              # chữ vàng, chỉ đổi nền kem


def rgb2hsv(a):
    r, g, b = a[..., 0], a[..., 1], a[..., 2]
    mx, mn = a.max(-1), a.min(-1)
    d = mx - mn
    v = mx
    s = np.where(mx > 0, d / np.maximum(mx, 1e-9), 0)
    dd = np.maximum(d, 1e-9)
    h = np.zeros_like(mx)
    rc = (mx == r) & (d > 0)
    gc = (mx == g) & (d > 0) & ~rc
    bc = (mx == b) & (d > 0) & ~rc & ~gc
    h[rc] = (((g - b) / dd) % 6)[rc]
    h[gc] = ((b - r) / dd + 2)[gc]
    h[bc] = ((r - g) / dd + 4)[bc]
    return h * 60.0, s, v


def hsv2rgb(h, s, v):
    h = (h % 360) / 60.0
    i = np.floor(h).astype(int) % 6
    f = h - np.floor(h)
    p, q, t = v * (1 - s), v * (1 - f * s), v * (1 - (1 - f) * s)
    out = np.zeros(h.shape + (3,), dtype=np.float32)
    for k, (rr, gg, bb) in enumerate([(v, t, p), (q, v, p), (p, v, t), (p, q, v), (t, p, v), (v, p, q)]):
        m = i == k
        out[m] = np.stack([rr[m], gg[m], bb[m]], -1)
    return out


def _hue_moi(x):
    # x: hue lệch quanh đỏ-cam (-25..35) → xanh ngọc (183..160)
    return 183 - (x + 25) * (23 / 60)


def doi_mau_mau(rgb):
    """Đổi một màu (r,g,b 0..255) sang tông xanh, cùng quy tắc với doi_mau (cho thanh dạng câu)."""
    a = np.array([[rgb]], dtype=np.float32) / 255
    h, s, v = rgb2hsv(a)
    x = np.where(h > 180, h - 360, h)
    nh = _hue_moi(x)
    ns = s * 0.92
    nv = v * (1 - 0.38 * np.clip((s - 0.25) / 0.5, 0, 1))
    return tuple(int(round(c)) for c in hsv2rgb(nh, ns, nv)[0, 0] * 255)


def _in_box(shape, box):
    m = np.zeros(shape, dtype=bool)
    x0, y0, x1, y1 = box
    m[y0:y1, x0:x1] = True
    return m


def doi_mau(arr):
    f = arr.astype(np.float32) / 255
    h, s, v = rgb2hsv(f)
    x = np.where(h > 180, h - 360, h)
    H, W = h.shape
    cand = (x >= -25) & (x <= 35) & (s >= 0.04) & (v >= 0.5)
    w = np.clip((s - 0.04) / 0.10, 0, 1)
    nh = _hue_moi(x)
    ns = s * 0.92
    nv = v * (1 - 0.38 * np.clip((s - 0.25) / 0.5, 0, 1))
    new = hsv2rgb(nh, ns, nv)
    protect = np.zeros((H, W), dtype=bool)
    skin = (x >= 5) & (x <= 42) & (s >= 0.18) & (s <= 0.62) & (v > 0.62)
    for b in BOX_SKIN:
        protect |= _in_box((H, W), b) & skin
    protect |= _in_box((H, W), BOX_BUT_CHI) & (s >= 0.28)
    for b in BOX_GIU_NGUYEN:
        protect |= _in_box((H, W), b)
    logo_px = ((s >= 0.35) & (x >= 0) & (x <= 40)) | (v < 0.5)
    for b in BOX_LOGO:
        protect |= _in_box((H, W), b) & logo_px
    protect |= _in_box((H, W), BOX_TIEU_DE) & (s >= 0.25)       # chữ vàng và bóng cam của chữ
    use = cand & ~protect
    out = np.where(use[..., None], f * (1 - w[..., None]) + new * w[..., None], f)
    return (out * 255).round().clip(0, 255).astype(np.uint8)


# ---------------------------------------------------------------- sửa chữ
def inpaint(arr, mask, iters=1200):
    """Lấp vùng mask bằng nội suy điều hòa từ biên (trơn, không có nét)."""
    a = arr.astype(np.float32).copy()
    ys, xs = np.where(mask)
    y0, y1, x0, x1 = ys.min() - 2, ys.max() + 3, xs.min() - 2, xs.max() + 3
    sub = a[y0:y1, x0:x1]
    m = mask[y0:y1, x0:x1]
    sub[m] = sub[~m].mean(axis=0)
    for _ in range(iters):
        p = np.pad(sub, ((1, 1), (1, 1), (0, 0)), mode="edge")
        avg = (p[:-2, 1:-1] + p[2:, 1:-1] + p[1:-1, :-2] + p[1:-1, 2:]) / 4
        sub[m] = avg[m]
    a[y0:y1, x0:x1] = sub
    return a.round().clip(0, 255).astype(np.uint8)


def thanh_phan(mask):
    """Thành phần liên thông (4 hướng) của mask: trả về danh sách mảng toạ độ (y, x)."""
    H, W = mask.shape
    seen = np.zeros_like(mask)
    comps = []
    for y, x in zip(*np.where(mask)):
        if seen[y, x]:
            continue
        q = deque([(y, x)])
        seen[y, x] = True
        pts = []
        while q:
            cy, cx = q.popleft()
            pts.append((cy, cx))
            for ny, nx in ((cy - 1, cx), (cy + 1, cx), (cy, cx - 1), (cy, cx + 1)):
                if 0 <= ny < H and 0 <= nx < W and mask[ny, nx] and not seen[ny, nx]:
                    seen[ny, nx] = True
                    q.append((ny, nx))
        comps.append(np.array(pts))
    return comps


def _nong(mask, n=1):
    for _ in range(n):
        pad = np.pad(mask, 1)
        mask = np.maximum.reduce([pad[i:i + mask.shape[0], j:j + mask.shape[1]] for i in range(3) for j in range(3)])
    return mask


def bo_chu_I_cuoi_tieu_de(a):
    """Tiêu đề: bỏ thanh thứ hai của 'II'. Đo trên mẫu: thanh 1 rộng x=628..653 (viền trái 628-633, vàng 634-648,
    viền phải 649-653); viền chung 649-657; thanh 2 kết thúc ở x=678, sát mép tấm thẻ (viền thẻ từ x=679).
    Nền: màu kem của từng hàng, lấy ở khoảng trống sạch giữa chữ K và thanh 1 (x=618..624).
    Thanh 1: dựng lại nửa phải bằng cách lật nửa trái để hai viền cân đối."""
    H, W = a.shape[:2]
    Y0, Y1 = 250, 339
    f = a.astype(int)
    mx = f.max(-1)
    bg = a.copy()
    kem = a[:, 618:625].astype(float).mean(axis=1)                       # (H, 3): màu kem từng hàng
    kp = kem.copy()                                                      # màu kem phía phải (x=683..688), chỉ sạch ở các hàng phía trên thẻ
    ref = a[296, 683:689].astype(float).mean(axis=0)
    for y in range(H):
        kp[y] = a[y, 683:689].astype(float).mean(axis=0) if y <= 296 else kem[y] + (ref - kem[296])
    t = ((np.arange(622, 682) - 622) / 59.0)[None, :, None]
    bg[:, 622:682] = (kem[:, None, :] * (1 - t) + kp[:, None, :] * t).round().astype(np.uint8)
    c2 = 628 + 653
    sprite = a.copy()
    for x in range(641, 655):
        sprite[Y0:Y1, x] = a[Y0:Y1, c2 - x]
    d = np.abs(sprite.astype(int) - bg.astype(int)).max(-1)
    alpha = np.clip((d - 10) / 50.0, 0, 1)[..., None]
    out = a.copy()
    reg = (slice(Y0, Y1), slice(622, 655))
    out[reg] = (sprite[reg] * alpha[reg] + bg[reg] * (1 - alpha[reg])).round().astype(np.uint8)
    # x=655..678: bỏ thanh 2, chỉ giữ góc tấm thẻ phía sau (xanh nhạt, ở dưới-phải)
    xs = np.arange(W)[None, :]
    ys = np.arange(H)[:, None]
    navy = mx < 140
    the = (f[..., 2] > f[..., 0] + 4) & ~navy & (xs >= 666) & (ys >= 326)
    zone = (slice(Y0, Y1), slice(655, 679))
    out[zone] = np.where(the[zone][..., None], a[zone], bg[zone])
    return out


def sua_chu_trang(a, box, thr=215, dil=1, giu_giua=False, goc_nghieng=0.0, giu_han_x=10**6):
    """Trong box có chữ sáng trên nền màu: bỏ chữ cái cuối (thành phần liên thông phải nhất).
    giu_giua: chữ ban đầu căn giữa nên dịch phần còn lại sang phải nửa độ rộng đã bỏ (kèm độ nghiêng).
    Không giữ_giữa: chỉ xóa đúng chữ cái cuối, các chữ khác giữ nguyên điểm ảnh."""
    x0, y0, x1, y1 = box
    sub = a[y0:y1, x0:x1].astype(int)
    sang = sub.min(-1) >= thr
    h, w = sang.shape
    comps = [c for c in thanh_phan(sang)
             if len(c) >= 6 and not ((c[:, 0] == 0).any() or (c[:, 0] == h - 1).any() or (c[:, 1] == 0).any() or (c[:, 1] == w - 1).any())]
    comps.sort(key=lambda c: c[:, 1].mean())
    cuoi, giu = comps[-1], comps[:-1]

    def mask_of(cs):
        m = np.zeros((h, w), dtype=bool)
        for c in cs:
            m[c[:, 0], c[:, 1]] = True
        return _nong(m, dil)

    if not giu_giua:
        full = np.zeros(a.shape[:2], dtype=bool)
        ys_, xs_ = cuoi[:, 0] + y0, cuoi[:, 1] + x0
        top, bot = ys_.min() - 3, ys_.max() + 3
        out = a.copy()
        for xx in range(xs_.min() - 1, min(xs_.max() + 2, giu_han_x)):
            u, v = a[top - 1, xx].astype(float), a[bot + 1, xx].astype(float)
            n = bot - top + 1
            for i in range(n):
                t = (i + 1) / (n + 1)
                out[top + i, xx] = (u * (1 - t) + v * t).round().astype(np.uint8)
        return out
    m_all = mask_of(comps)
    full = np.zeros(a.shape[:2], dtype=bool)
    full[y0:y1, x0:x1] = m_all
    nen = inpaint(a, full)
    L_nen = nen[y0:y1, x0:x1].astype(float).mean(-1)
    al = np.clip((sub.mean(-1) - L_nen) / (255 - L_nen + 1e-6), 0, 1)
    raw = np.zeros((h, w), dtype=bool)
    raw[cuoi[:, 0], cuoi[:, 1]] = True
    keep = np.zeros((h, w), dtype=bool)
    for c in giu:
        keep[c[:, 0], c[:, 1]] = True
    al = np.where(_nong(keep, 2) & ~_nong(raw, 1), al, 0)
    xs_all = np.concatenate([c[:, 1] for c in comps])
    xs_giu = np.concatenate([c[:, 1] for c in giu])
    dx = int(round((xs_all.max() - xs_giu.max()) / 2))
    dy = int(round(dx * np.tan(np.radians(goc_nghieng))))
    out = nen.copy()
    for y, x in zip(*np.where(al > 0)):
        ty, tx = y + y0 + dy, x + x0 + dx
        out[ty, tx] = np.clip(out[ty, tx] * (1 - al[y, x]) + 255 * al[y, x], 0, 255)
    return out


def main():
    src = np.array(Image.open(HERE + "/mau-goc.png").convert("RGB"))
    a = bo_chu_I_cuoi_tieu_de(src)
    a = sua_chu_trang(a, (923, 386, 1000, 416), thr=215, dil=3, giu_giua=True, goc_nghieng=9.8)     # nhãn trên bìa sách
    a = sua_chu_trang(a, (684, 498, 731, 520), thr=175, dil=1, giu_han_x=729)                                        # chữ trên màn hình điện thoại
    Image.fromarray(a).save(HERE + "/mau-goc-t1-chu.png")
    Image.fromarray(doi_mau(a)).save(HERE + "/mau-goc-t1.png")
    print("ok: mau-goc-t1-chu.png (chỉ đổi chữ), mau-goc-t1.png (đổi chữ và màu)")


if __name__ == "__main__":
    main()
