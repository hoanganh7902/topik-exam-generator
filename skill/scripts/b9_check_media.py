#!/usr/bin/env python3
"""Evals vòng 2 (phần máy): kiểm audio, ảnh và PDF đã tạo của một đề TOPIK I. Dùng lại cho mọi đề. Mô tả mục kiểm: skill/evals/evals-vong2.md.

  python3 skill/scripts/b9_check_media.py <mã đề> [--asr] [--asr-tep 1-02,1-07] [--bo-asr] [--so-de <thư mục exams/pbt>]

Mặc định chạy mọi kiểm nhanh (M1, M2, M3, M6, M8, M9, M10). --asr thêm M4 (phiên âm bằng faster-whisper rồi so với kịch bản; chậm, kết quả lưu ở
vong2/asr/<tệp>.json nên chạy lại chỉ làm tệp chưa có; --asr-tep chỉ làm vài tệp). Ghi exams/pbt/<mã>/bao-cao-vong2.md. Mã thoát 1 nếu có CHẶN.
Mức: CHẶN (thiếu tệp, sai định dạng, ảnh sai kích thước, PDF thiếu câu, đáp án lệch khung), CẢNH BÁO (cần người nghe hoặc xem), GHI CHÚ.
Những mục máy không làm được (nghe bằng tai, xem tranh AI có vẽ đúng chi tiết, Miwiz U1–U3) được ghi riêng ở cuối báo cáo, không tính là đạt.
Cần: ffmpeg/ffprobe, Pillow, pdftotext (poppler) và pypdf; --asr cần faster-whisper; kiểm chữ trong ảnh cần tesseract (có thì dùng, không thì bỏ qua).
"""
import argparse, csv, glob, json, os, re, subprocess, sys, datetime

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, HERE)
HG = re.compile(r"[가-힣]")
VIET = re.compile(r"[ăâêôơưđĂÂÊÔƠƯĐàáảãạằắẳẵặầấẩẫậèéẻẽẹềếểễệìíỉĩịòóỏõọồốổỗộờớởỡợùúủũụừứửữựỳýỷỹỵ]")
GIO_MIN, GIO_MAX = 40.0, 42.5       # phút (media-standard 1.9: 40–42; chừa 0,5 phút sai số)
VOL_MEAN = (-30.0, -17.0)           # dB trung bình của phần có tiếng (đề thật -24 đến -28; chừa dư vì tệp mở đầu có nhạc)
VOL_PEAK_MAX = -1.0


class Rep:
    def __init__(self):
        self.rows = []

    def add(self, ma, muc, mo_ta):
        self.rows.append((ma, muc, mo_ta))

    def n(self, muc):
        return sum(1 for r in self.rows if r[1] == muc)


def run(cmd):
    p = subprocess.run(cmd, capture_output=True, text=True)
    return p.returncode, p.stdout, p.stderr


def bigrams(s):
    s = "".join(HG.findall(s))
    return {s[i:i + 2] for i in range(len(s) - 1)}


# ---------------------------------------------------------------- M1 M2 M3
def check_audio(d, rep, files):
    ad = os.path.join(d, "audio")
    need = [f["name"] for f in files]
    have = {os.path.basename(p)[:-4] for p in glob.glob(os.path.join(ad, "*.mp3"))}
    miss = [n for n in need if n not in have]
    if miss:
        rep.add("M1", "CHẶN", f"thiếu tệp audio: {', '.join(miss)}")
    extra = sorted(have - set(need))
    if extra:
        rep.add("M1", "CẢNH BÁO", f"tệp audio thừa không có trong kịch bản: {', '.join(extra)}")
    tot, dur_by = 0.0, {}
    vols = {}
    for n in need:
        p = os.path.join(ad, n + ".mp3")
        if not os.path.exists(p):
            continue
        rc, out, _ = run(["ffprobe", "-v", "error", "-show_entries", "stream=sample_rate,channels,bit_rate:format=duration", "-of", "json", p])
        j = json.loads(out)
        st, fm = j["streams"][0], j["format"]
        if (int(st["sample_rate"]), int(st["channels"])) != (44100, 2) or abs(int(st.get("bit_rate", 0) or fm.get("bit_rate", 0)) - 128000) > 8000:
            rep.add("M1", "CHẶN", f"{n}.mp3 sai định dạng (cần 44,1 kHz stereo 128 kbps): {st['sample_rate']} Hz, {st['channels']} kênh, {st.get('bit_rate')} bps")
        dur_by[n] = float(fm["duration"])
        tot += dur_by[n]
        rc, _, err = run(["ffmpeg", "-hide_banner", "-nostats", "-i", p, "-af", "silenceremove=stop_periods=-1:stop_duration=0.8:stop_threshold=-45dB,volumedetect", "-f", "null", "-"])
        mm, mp = re.search(r"mean_volume:\s*(-?[\d.]+) dB", err), re.search(r"max_volume:\s*(-?[\d.]+) dB", err)
        if mm and mp:
            vols[n] = (float(mm.group(1)), float(mp.group(1)))
    phut = tot / 60
    if dur_by:
        g0, g1 = GIO_T2 if LOAI == "T2" else (GIO_MIN, GIO_MAX)
        # TOPIK I: từ 2026-12-04 voice tốc độ bình thường, không còn chuẩn 40–42,5 (người dùng chốt); chỉ ghi nhận thời lượng
        if LOAI != "T2" and not (g0 <= phut <= g1):
            rep.add("M2", "GHI CHÚ", f"tổng thời lượng {phut:.1f} phút (TOPIK I không còn chuẩn thời lượng bắt buộc từ 2026-12-04)")
        elif not (g0 <= phut <= g1):
            rep.add("M2", "CẢNH BÁO", f"tổng thời lượng {phut:.1f} phút, ngoài khoảng {g0:.0f}–{g1:.1f} phút")
        else:
            rep.add("M2", "GHI CHÚ", f"tổng thời lượng {phut:.1f} phút, trong khoảng {g0:.0f}–{g1:.1f} phút")
        short = [n for n, s in dur_by.items() if s < 8]
        if short:
            rep.add("M2", "CẢNH BÁO", f"tệp quá ngắn (< 8 giây): {', '.join(short)}")
    # M3: âm lượng. Tệp toàn lời đọc: so khoảng chung; ghi tệp lệch
    bad_m = [f"{n} (trung bình {v[0]:.0f} dB)" for n, v in vols.items() if not (VOL_MEAN[0] <= v[0] <= VOL_MEAN[1])]
    bad_p = [f"{n} (đỉnh {v[1]:.1f} dB)" for n, v in vols.items() if v[1] > VOL_PEAK_MAX]
    if bad_m:
        rep.add("M3", "CẢNH BÁO", "âm lượng trung bình (phần có tiếng) ngoài khoảng: " + "; ".join(bad_m[:8]))
    if bad_p:
        rep.add("M3", "CHẶN", "đỉnh âm lượng gần ngưỡng méo (> -1 dB): " + "; ".join(bad_p[:8]))
    if vols and not bad_m and not bad_p:
        rep.add("M3", "GHI CHÚ", f"âm lượng trong khoảng ở cả {len(vols)} tệp (trung bình {min(v[0] for v in vols.values()):.0f} đến {max(v[0] for v in vols.values()):.0f} dB)")
    return dur_by


# ---------------------------------------------------------------- M4 ASR
def expected_lines(f):
    return [it[2] for it in f["items"] if it[0] == "noi"]


def check_asr(d, rep, files, only):
    try:
        from faster_whisper import WhisperModel
    except Exception:
        rep.add("M4", "CẢNH BÁO", "chưa kiểm ASR: thiếu faster-whisper (pip install faster-whisper)")
        return
    vd = os.path.join(d, "vong2", "asr")
    os.makedirs(vd, exist_ok=True)
    model = None
    done = 0
    for f in files:
        n = f["name"]
        if only and n not in only:
            continue
        cache = os.path.join(vd, n + ".json")
        if not os.path.exists(cache):
            p = os.path.join(d, "audio", n + ".mp3")
            if not os.path.exists(p):
                continue
            if model is None:
                model = WhisperModel("base", device="cpu", compute_type="int8")
            segs, _ = model.transcribe(p, language="ko", beam_size=1, vad_filter=True)
            txt = " ".join(s.text.strip() for s in segs)
            json.dump({"text": txt}, open(cache, "w", encoding="utf-8"), ensure_ascii=False)
            done += 1
    # đánh giá từ các tệp đã có; tệp khớp thấp được phiên âm lại bằng mô hình lớn hơn (small) trước khi báo
    import b7_make_audio as A2
    norm = lambda t: re.sub(r"(\d+)\s*번", lambda m: A2.sino(int(m.group(1))) + " 번", t)

    def score(f, text):
        heard = bigrams(norm(text))
        lines = [l for l in expected_lines(f) if len(HG.findall(l)) >= 4]
        if not lines:
            return 1.0, 0, 0
        rec = [len(bigrams(l) & heard) / max(len(bigrams(l)), 1) for l in lines]
        return sum(rec) / len(rec), sum(1 for r in rec if r < 0.45), len(rec)

    def passes(m, low, tot):
        return not (m < 0.6 or low > max(1, tot // 3))

    bad, n_checked, retried = [], 0, []
    big = None
    for f in files:
        n = f["name"]
        cache = os.path.join(vd, n + ".json")
        if not os.path.exists(cache):
            continue
        n_checked += 1
        j = json.load(open(cache, encoding="utf-8"))
        m, low, tot = score(f, j["text"])
        if not passes(m, low, tot):
            if "text_small" not in j:
                try:
                    from faster_whisper import WhisperModel
                    big = big or WhisperModel("small", device="cpu", compute_type="int8")
                    segs, _ = big.transcribe(os.path.join(d, "audio", n + ".mp3"), language="ko", beam_size=5)
                    j["text_small"] = " ".join(x.text.strip() for x in segs)
                    json.dump(j, open(cache, "w", encoding="utf-8"), ensure_ascii=False)
                except Exception:
                    pass
            if "text_small" in j:
                m2, low2, tot2 = score(f, j["text_small"])
                if passes(m2, low2, tot2):
                    retried.append(n)
                    continue
                m, low, tot = m2, low2, tot2
            bad.append(f"{n} (khớp {m:.2f}, {low}/{tot} câu khớp thấp)")
    if n_checked == 0:
        rep.add("M4", "CẢNH BÁO", "chưa có kết quả ASR (chạy với --asr)")
    elif bad:
        rep.add("M4", "CẢNH BÁO", f"ASR (base rồi small) khớp thấp với kịch bản ở {len(bad)}/{n_checked} tệp, cần nghe lại: " + "; ".join(bad))
    else:
        rep.add("M4", "GHI CHÚ", f"ASR khớp kịch bản ở cả {n_checked} tệp đã phiên âm (ngưỡng khớp bigram trung bình ≥ 0,6)" + (f"; {len(retried)} tệp ({', '.join(retried)}) khớp thấp với ASR base nhưng khớp với ASR small" if retried else ""))
    if n_checked < len(files):
        rep.add("M4", "GHI CHÚ", f"mới phiên âm {n_checked}/{len(files)} tệp")


# ---------------------------------------------------------------- M6 M8
def check_images(d, rep):
    import b7_make_text_images as T
    from PIL import Image
    text = open(os.path.join(d, "de-nhap.md"), encoding="utf-8").read().split("<!-- BẮT ĐẦU TỰ SINH -->")[0]
    heads = re.findall(r"\[HÌNH \| câu (\d+) \| loại ([A-E]) \| tệp ([^\s|]+) \| (\d+)x(\d+) px\]", text)
    if not heads:
        rep.add("M6", "GHI CHÚ", "đề không có hình")
        return
    idir = os.path.join(d, "images")
    ocr = bool(run(["which", "tesseract"])[1].strip())
    tess = os.environ.get("TESSDATA_PREFIX") or os.path.join(ROOT, "skill", "tessdata")
    layers = {b["tep"]: b["layers"] for b in T.parse(text)}
    bad = 0
    for cau, loai, tep, w, h in heads:
        p = os.path.join(idir, tep)
        if not os.path.exists(p):
            rep.add("M6", "CHẶN", f"thiếu hình {tep} (câu {cau})")
            bad += 1
            continue
        im = Image.open(p)
        if im.size != (int(w), int(h)) or im.mode != "RGB":
            rep.add("M6", "CHẶN", f"{tep}: {im.size} {im.mode}, cần {w}x{h} RGB")
            bad += 1
            continue
        if not ocr:
            continue
        env = dict(os.environ, TESSDATA_PREFIX=tess)
        o = subprocess.run(["tesseract", p, "-", "-l", "kor+eng", "--psm", "6"], capture_output=True, text=True, env=env).stdout
        if loai == "A":
            words = [x for x in re.findall(r"[가-힣]{3,}", o)]
            if words:
                rep.add("M6", "CẢNH BÁO", f"{tep}: OCR thấy chữ Hàn trong tranh ({' '.join(words[:3])}); cần xem có lọt chữ không")
        elif loai in "BCD" and tep in layers:
            oh = bigrams(o)
            low = []
            for l in layers[tep]:
                b = bigrams(l["text"])
                if b and len(b & oh) / len(b) < 0.6:
                    low.append(l["text"][:20])
            if low:
                rep.add("M8", "GHI CHÚ", f"{tep}: OCR khớp thấp ở {len(low)} dòng ({'; '.join(low)}). Chữ do code vẽ từ bản nháp nên đúng theo cách dựng; OCR nhiễu khi lẫn chữ Latin")
    if not bad:
        rep.add("M6", "GHI CHÚ", f"cả {len(heads)} hình đúng kích thước khối [HÌNH] và hệ RGB")


# ---------------------------------------------------------------- U1 (kết quả kiểm trên Miwiz do các spec Playwright ghi vào vong2/)
def pix(path):
    """Ảnh xám 128x85 để so từng điểm (ahash 16x16 không phân biệt được các đồ thị tròn gần giống nhau, TOPIK II Nghe 3)."""
    from PIL import Image
    return list(Image.open(path).convert("L").resize((128, 85)).getdata())


def ahash(path):
    from PIL import Image
    im = Image.open(path).convert("L").resize((16, 16))
    px = list(im.getdata())
    m = sum(px) / len(px)
    return [1 if v >= m else 0 for v in px]


def check_u1(d, rep, ma_de):
    """Đưa kết quả U1 (vong2/u1-*.json do exam-u1-lesson.spec.ts và deck-exam-verify.spec.ts ghi) vào báo cáo; so nội dung ảnh Miwiz với ảnh gốc."""
    vd = os.path.join(d, "vong2")
    files = sorted(glob.glob(os.path.join(vd, "u1-*.json")))
    if not files:
        rep.add("U1", "CẢNH BÁO", "chưa kiểm trên Miwiz (chưa có vong2/u1-*.json; chạy exam-u1-lesson.spec.ts và deck-exam-verify.spec.ts)")
        return
    for f in files:
        for r in json.load(open(f, encoding="utf-8")).get("rows", []):
            rep.add(r["ma"], r["muc"], r["mo_ta"])
    import t2num as T2N
    out = T2N.ouput_dir(ROOT, ma_de)
    for key in ("nghe", "doc"):
        dump = os.path.join(vd, "miwiz-anh", key)
        jf = os.path.join(out, f"bo-the-{key}.json")
        if not (os.path.isdir(dump) and os.path.exists(jf)):
            continue
        ok = bad = 0
        for c in json.load(open(jf, encoding="utf-8"))["cards"]:
            want = [a["image"] for a in c["answers"] if "image" in a] if c["type"] == 8 else ([c["image"]] if c.get("image") else [])
            if not want:
                continue
            loc = [pix(os.path.join(out, w)) for w in want]
            for k, w in enumerate(want, 1):
                p = os.path.join(dump, f"{c['cau']}_{k}.bin")
                if not os.path.exists(p):
                    rep.add("U1", "CẢNH BÁO", f"bộ {key}: chưa có ảnh tải về của câu {c['cau']} ảnh {k}")
                    bad += 1
                    continue
                try:
                    h = pix(p)
                except Exception as e:  # noqa
                    rep.add("U1", "CHẶN", f"bộ {key}: câu {c['cau']} ảnh {k} tải về không đọc được ({e})")
                    bad += 1
                    continue
                dist = [round(sum(abs(x - y) for x, y in zip(h, l)) / len(h), 1) for l in loc]   # độ lệch điểm ảnh trung bình (0-255)
                best = dist.index(min(dist))
                if best != k - 1 or dist[k - 1] > 12:
                    rep.add("U1", "CHẶN", f"bộ {key}: câu {c['cau']} ảnh {k} trên Miwiz không khớp ảnh gốc {w} (lệch {dist[k - 1]}/255, giống nhất ảnh {best + 1})")
                    bad += 1
                else:
                    ok += 1
        if ok + bad:
            rep.add("U1", "GHI CHÚ" if not bad else "CHẶN", f"bộ {key}: so nội dung hình trên Miwiz với ảnh gốc, đúng {ok}/{ok + bad} ảnh (đúng thứ tự)")


# ---------------------------------------------------------------- M9 M10
LOAI = "T1"        # đặt trong main(): "T1" | "T2"
GIO_T2 = (50.0, 64.0)   # phút, TOPIK II (đề thật 62,0; chuẩn hạ về ~50–62 ngày 2026-12-03 vì đọc tốc độ bình thường, media-standard 1.9)


def check_pdf_t2(d, rep, khung):
    """TOPIK II: hai tệp đề, hai bảng đáp án, một script Nghe. khung khóa theo số phẳng; số thật ở '_so_that'."""
    import b8_build_pdf as B
    import t2num as T
    pd = os.path.join(d, "pdf")
    names = ("de-thi-nghe-viet.pdf", "dap-an-nghe-viet.pdf", "de-thi-doc.pdf", "dap-an-doc.pdf", "script-nghe.pdf")
    miss_f = [n for n in names if not os.path.exists(os.path.join(pd, n))]
    for n in miss_f:
        rep.add("M9", "CHẶN", f"thiếu {n}")
    if miss_f:
        return
    txt = {}
    for n in names:
        rc, out, _ = run(["pdftotext", "-layout", os.path.join(pd, n), "-"])
        txt[n] = out
        rc, fo, _ = run(["pdffonts", os.path.join(pd, n)])
        unemb = [l for l in fo.splitlines()[2:] if l.split() and l.split()[-5:-4] and " no " in l[-30:] and "Helvetica" not in l]
        if unemb:
            rep.add("M9", "CẢNH BÁO", f"{n}: font chưa nhúng: {unemb[0].strip()[:60]}")
    want = {"de-thi-nghe-viet.pdf": ("nghe", "viet"), "de-thi-doc.pdf": ("doc",)}
    leak, lost_n = [], []
    for f, parts in want.items():
        de = txt[f]
        nums = {int(x) for x in re.findall(r"(?m)^\s*(\d{1,2})\.\s", de) if 1 <= int(x) <= 54}
        miss = [k["_so_that"] for k in khung.values() if k["_part"] in parts and k["_so_that"] not in nums]
        if miss:
            rep.add("M9", "CHẶN", f"{f}: đề in thiếu câu: {miss}")
        leak += [l.strip() for l in de.splitlines() if VIET.search(l) and not re.search(r"Đề tham khảo|Nghe|Đọc|Viết|Tổng", l)]
    if leak:
        rep.add("M9", "CHẶN", f"đề in có chữ Việt của ghi chú soạn: {leak[0][:60]}")
    flat = {f: re.sub(r"\s+", "", txt[f]) for f in want}
    groups = B.parse(open(os.path.join(d, "de-nhap.md"), encoding="utf-8").read(), "T2")
    lost = []
    for g in groups:
        f = "de-thi-doc.pdf" if g["part"] == "doc" else "de-thi-nghe-viet.pdf"
        for c in g["items"]:
            for _, t in c["opts"]:
                if re.sub(r"\s+", "", t) not in flat[f]:
                    lost.append(f"{g['part']} {c['n']}")
                    break
    if lost:
        rep.add("M9", "CHẶN", f"phương án không có trong đề in: {', '.join(lost[:10])}")
    if not leak and not lost:
        rep.add("M9", "GHI CHÚ", "hai tệp đề in đủ câu, đủ phương án, không lọt chữ ghi chú soạn")
    # M10: đáp án trong hai bảng khớp khung (bảng đáp án ghi số thật)
    for f, parts in (("dap-an-nghe-viet.pdf", ("nghe",)), ("dap-an-doc.pdf", ("doc",))):
        rows = re.findall(r"(?m)(?:(\d{1,2})\s+([①②③④])\s+(\d))", txt[f])
        got = {int(a): (b, int(c)) for a, b, c in rows}
        errs = [f"{k['_part']} {k['_so_that']}: PDF {got.get(k['_so_that'])} khác khung ({k['dap_an_dung']}, {k['diem']})"
                for k in khung.values() if k["_part"] in parts and got.get(k["_so_that"]) != (k["dap_an_dung"], int(k["diem"]))]
        if errs:
            rep.add("M10", "CHẶN", f"{f}: " + "; ".join(errs[:6]))
        else:
            rep.add("M10", "GHI CHÚ", f"{f}: đáp án và điểm khớp khung.tsv")
    vi = [k for k in khung.values() if k["_part"] == "viet"]
    miss_v = [k["_so_that"] for k in vi if f"{k['_so_that']}번" not in txt["dap-an-nghe-viet.pdf"]]
    if miss_v:
        rep.add("M10", "CHẶN", f"dap-an-nghe-viet.pdf thiếu đáp án mẫu Viết: {miss_v}")
    sc = txt["script-nghe.pdf"]
    nghe = [k["_so_that"] for k in khung.values() if k["_part"] == "nghe"]
    lacking = [n for n in nghe if f"{n}번" not in sc]
    if lacking:
        rep.add("M10", "CHẶN", f"script Nghe thiếu câu: {lacking}")
    else:
        rep.add("M10", "GHI CHÚ", f"script Nghe đủ {len(nghe)} câu")


def check_pdf(d, rep, khung):
    if LOAI == "T2":
        return check_pdf_t2(d, rep, khung)
    import b8_build_pdf as B
    pd = os.path.join(d, "pdf")
    names = ("de-thi.pdf", "dap-an.pdf", "script-nghe.pdf")
    for n in names:
        if not os.path.exists(os.path.join(pd, n)):
            rep.add("M9", "CHẶN", f"thiếu {n}")
    if any(not os.path.exists(os.path.join(pd, n)) for n in names):
        return
    txt = {}
    for n in names:
        rc, out, _ = run(["pdftotext", "-layout", os.path.join(pd, n), "-"])
        txt[n] = out
        rc, fo, _ = run(["pdffonts", os.path.join(pd, n)])
        unemb = [l for l in fo.splitlines()[2:] if l.split() and l.split()[-5:-4] and " no " in l[-30:] and "Helvetica" not in l]
        if unemb:
            rep.add("M9", "CẢNH BÁO", f"{n}: font chưa nhúng: {unemb[0].strip()[:60]}")
    de = txt["de-thi.pdf"]
    nums = sorted({int(x) for x in re.findall(r"(?m)^\s*(\d{1,2})\.\s", de) if 1 <= int(x) <= 70})
    miss = [n for n in khung if n not in nums]
    if miss:
        rep.add("M9", "CHẶN", f"đề in thiếu câu: {miss}")
    leak = [l.strip() for l in de.splitlines() if VIET.search(l) and not re.search(r"Đề tham khảo|Nghe|Đọc|Tổng", l)]
    if leak:
        rep.add("M9", "CHẶN", f"đề in có chữ Việt của ghi chú soạn: {leak[0][:60]}")
    groups = B.parse(open(os.path.join(d, "de-nhap.md"), encoding="utf-8").read())
    flat = re.sub(r"\s+", "", de)
    lost = []
    for g in groups:
        for c in g["items"]:
            for _, t in c["opts"]:
                if re.sub(r"\s+", "", t) not in flat:
                    lost.append(f"câu {c['n']}")
                    break
    if lost:
        rep.add("M9", "CHẶN", f"phương án không có trong đề in: {', '.join(lost[:10])}")
    rc, pi, _ = run(["pdfinfo", os.path.join(pd, "de-thi.pdf")])
    pages = int(re.search(r"Pages:\s+(\d+)", pi).group(1))
    if not miss and not leak and not lost:
        rep.add("M9", "GHI CHÚ", f"đề in {pages} trang, đủ {len(nums)} câu, đủ phương án, không lọt chữ ghi chú soạn")
    # M10: đáp án trong dap-an.pdf khớp khung
    da = txt["dap-an.pdf"]
    rows = re.findall(r"(?m)(?:(\d{1,2})\s+([①②③④])\s+(\d))", da)
    got = {int(a): (b, int(c)) for a, b, c in rows}
    errs = [f"câu {n}: PDF {got.get(n)} khác khung ({k['dap_an_dung']}, {k['diem']})" for n, k in khung.items() if got.get(n) != (k["dap_an_dung"], int(k["diem"]))]
    if errs:
        rep.add("M10", "CHẶN", "; ".join(errs[:6]))
    else:
        rep.add("M10", "GHI CHÚ", f"đáp án và điểm của {len(khung)} câu trong dap-an.pdf khớp khung.tsv")
    sc = txt["script-nghe.pdf"]
    nghe = [n for n in khung if n <= 30]
    lacking = [n for n in nghe if f"{n}번" not in sc]
    if lacking:
        rep.add("M10", "CHẶN", f"script Nghe thiếu câu: {lacking}")
    else:
        rep.add("M10", "GHI CHÚ", f"script Nghe đủ {len(nghe)} câu")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("ma_de")
    ap.add_argument("--asr", action="store_true", help="chạy ASR cho mọi tệp chưa có kết quả")
    ap.add_argument("--asr-tep", default=None, help="chỉ phiên âm các tệp này")
    ap.add_argument("--so-de", default=None)
    a = ap.parse_args()
    root = os.path.normpath(a.so_de or os.path.join(ROOT, "exams", "pbt"))
    d = os.path.join(root, a.ma_de)
    import b7_make_audio as A
    files = A.parse(open(os.path.join(d, "de-nhap.md"), encoding="utf-8").read())
    global LOAI
    LOAI = "T2" if "-T2-" in a.ma_de else "T1"
    import t2num as T2N
    khung = T2N.load_khung(os.path.join(d, "khung.tsv"), LOAI)
    rep = Rep()
    check_audio(d, rep, files)
    if a.asr or a.asr_tep:
        check_asr(d, rep, files, set(a.asr_tep.split(",")) if a.asr_tep else None)
    elif os.path.isdir(os.path.join(d, "vong2", "asr")):
        check_asr(d, rep, files, set())
    check_images(d, rep)
    check_pdf(d, rep, khung)
    check_u1(d, rep, a.ma_de)
    ch, cb = rep.n("CHẶN"), rep.n("CẢNH BÁO")
    L = [f"# Báo cáo evals vòng 2 (phần máy): {a.ma_de}", "", f"Ngày: {datetime.date.today().isoformat()}", "",
         f"## Kết luận: {'ĐẠT phần máy' if ch == 0 else 'CHƯA ĐẠT phần máy'} | CHẶN {ch} | CẢNH BÁO {cb} | ghi chú {rep.n('GHI CHÚ')}", "",
         "Phần máy chỉ kiểm các điều đo được. Các mục ở cuối báo cáo cần người hoặc hệ thống ngoài; chưa tính là đạt.", "",
         "| Mục | Mức | Kết quả |", "|---|---|---|"]
    for ma, muc, mo in sorted(rep.rows, key=lambda r: ({"CHẶN": 0, "CẢNH BÁO": 1, "GHI CHÚ": 2}[r[1]], r[0])):
        L.append(f"| {ma} | {muc} | {mo.replace('|', '/')} |")
    L += ["", "## Chưa kiểm bằng máy (cần người hoặc hệ thống ngoài)", "",
          "- M5: nghe lại từ khó phát âm, đồng âm; chuông và nhạc đúng vị trí (cần nghe bằng tai).",
          "- M7: tranh loại A đúng một tranh khớp lời đọc, chi tiết cần đo vẽ đúng (cần xem từng tranh).",
          "- U2: bài học và bộ thẻ khớp đề về nội dung giảng dạy (cần người xem). U1 (kiểm tự động trên Miwiz) nằm ở bảng trên.",
          "- U3: dữ liệu làm bài thật (độ khó thực, độ phân biệt, nhiễu bị chọn bất thường), chỉ có khi đủ lượt làm.", ""]
    open(os.path.join(d, "bao-cao-vong2.md"), "w", encoding="utf-8").write("\n".join(L))
    print(f"Vòng 2 phần máy: {'ĐẠT' if ch == 0 else 'CHƯA ĐẠT'} | CHẶN {ch} | CẢNH BÁO {cb}  ->  {os.path.join(d, 'bao-cao-vong2.md')}")
    sys.exit(1 if ch else 0)


if __name__ == "__main__":
    main()
