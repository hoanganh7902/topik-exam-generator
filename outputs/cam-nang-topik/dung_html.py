#!/usr/bin/env python3
"""Dựng bài học HTML theo khuôn Miwiz (skill/miwiz/tham-khao/QT_Mau_Dinh_Dang_Bai_Hoc.md) từ tệp JSON mô tả bài.

  python3 outputs/cam-nang-topik/dung_html.py <bai.json> [<bai.html>]

JSON: {"hero": {"nhan","ten","thong_ke"}, "khoi": [ ... ]}. Mỗi khối có "loai":
  h3 {"chu"} · h4 {"chu"} · p {"chu"} · meo|tranh|nen|vidu|chuy|tim {"chu"} (ô màu)
  bang {"cot": [...], "rong": [...%], "dong": [[...]]} · hoithoai {"luot": [[người, câu]], "pa": [...]}
Chữ trong JSON là HTML an toàn do người soạn viết (cho phép <b>, <s>, <br>).
"""
import json, sys

H3 = 'font-size:17px;color:#0C447C;margin:26px 0 12px 0;border-bottom:2px solid #3250A3;padding-bottom:6px'
H4 = 'font-size:15px;font-weight:700;color:#0C447C;margin:16px 0 8px 0'
P = 'margin:8px 0;line-height:1.6'
O = {  # ô màu: chữ, nền, viền
    'meo': ('#854F0B', '#FAEEDA', '#BA7517'),
    'tranh': ('#A32D2D', '#FCEBEB', '#E24B4A'),
    'nen': ('#3B6D11', '#EAF3DE', '#639922'),
    'vidu': ('#185FA5', '#E6F1FB', '#378ADD'),
    'chuy': ('#993C1D', '#FAECE7', '#D85A30'),
    'tim': ('#534AB7', '#EEEDFE', '#7F77DD'),
}
TH = 'background:#E6F1FB;color:#0C447C;border:1px solid #CDD9EF;padding:9px 12px;text-align:left;font-size:14px'
TD = 'border:1px solid #CDD9EF;padding:9px 12px;vertical-align:top;font-size:14px;line-height:1.55'


def bang(k):
    cot, rong = k['cot'], k.get('rong') or [round(100 / len(k['cot']))] * len(k['cot'])
    if len(rong) != len(cot) or sum(rong) != 100:
        raise SystemExit(f"Bảng '{cot[0]}': độ rộng cột phải đủ cột và cộng đúng 100 (đang {rong})")
    th = ''.join(f'<th style="{TH}" width="{w}%">{c}</th>' for c, w in zip(cot, rong))
    rows = []
    for d in k['dong']:
        if len(d) != len(cot):
            raise SystemExit(f"Bảng '{cot[0]}': dòng {d[0]!r} có {len(d)} ô, cần {len(cot)}")
        rows.append('<tr>' + ''.join(f'<td style="{TD}">{x}</td>' for x in d) + '</tr>')
    return (f'<table style="width:100%;border-collapse:collapse;margin:10px 0 18px 0;table-layout:fixed">'
            f'<thead><tr>{th}</tr></thead><tbody>{"".join(rows)}</tbody></table>')


def hoithoai(k):
    luot = ''.join(f'<div style="margin:2px 0"><b>{a}:</b> {b}</div>' for a, b in k['luot'])
    pa = ''.join(f'<div style="margin:3px 0">{x}</div>' for x in k['pa'])
    return (f'<div style="background:#F7F9FD;border:1px solid #CDD9EF;border-radius:8px;padding:12px 16px;margin:10px 0;font-size:15px;line-height:1.6">'
            f'{luot}<div style="border-top:1px dashed #CDD9EF;margin:8px 0"></div>{pa}</div>')


def doan(k):
    """Đoạn đọc: {"tieu_de"?, "chu" (cho phép <br>), "hoi"?, "pa": [...]}."""
    td = f'<div style="font-weight:700;margin-bottom:6px">{k["tieu_de"]}</div>' if k.get('tieu_de') else ''
    hoi = f'<div style="margin:8px 0 4px 0;font-weight:600">{k["hoi"]}</div>' if k.get('hoi') else ''
    pa = ''.join(f'<div style="margin:3px 0">{x}</div>' for x in k.get('pa', []))
    return (f'<div style="background:#F7F9FD;border:1px solid #CDD9EF;border-radius:8px;padding:12px 16px;margin:10px 0;font-size:15px;line-height:1.7">'
            f'{td}<div>{k["chu"]}</div>{hoi}'
            + (f'<div style="border-top:1px dashed #CDD9EF;margin:8px 0"></div>{pa}' if pa else '') + '</div>')


def dung(spec):
    h = spec['hero']
    out = [f'<div style="background:#E6F1FB;padding:18px 20px;border-radius:10px;margin-bottom:16px;border-left:4px solid #185FA5">'
           f'<p style="font-size:11px;letter-spacing:1.2px;color:#185FA5;margin:0 0 4px 0;font-weight:600">{h["nhan"]}</p>'
           f'<h2 style="font-size:20px;color:#0C447C;margin:0 0 6px 0">{h["ten"]}</h2>'
           f'<p style="color:#185FA5;margin:0;font-size:14px">{h["thong_ke"]}</p></div>']
    for k in spec['khoi']:
        t = k['loai']
        if t == 'h3':
            out.append(f'<h3 style="{H3}">{k["chu"]}</h3>')
        elif t == 'h4':
            out.append(f'<p style="{H4}">{k["chu"]}</p>')
        elif t == 'p':
            out.append(f'<p style="{P}">{k["chu"]}</p>')
        elif t in O:
            c, n, v = O[t]
            out.append(f'<p style="background:{n};border-left:3px solid {v};color:{c};padding:10px 14px;border-radius:8px;font-size:14px;margin:10px 0">{k["chu"]}</p>')
        elif t == 'bang':
            out.append(bang(k))
        elif t == 'hoithoai':
            out.append(hoithoai(k))
        elif t == 'doan':
            out.append(doan(k))
        else:
            raise SystemExit(f'Loại khối không biết: {t}')
    return '\n'.join(out) + '\n'


if __name__ == '__main__':
    src = sys.argv[1]
    dst = sys.argv[2] if len(sys.argv) > 2 else src.rsplit('.', 1)[0] + '.html'
    html = dung(json.load(open(src, encoding='utf-8')))
    open(dst, 'w', encoding='utf-8').write(html)
    print(dst)
