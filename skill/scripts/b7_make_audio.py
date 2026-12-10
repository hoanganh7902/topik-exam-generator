#!/usr/bin/env python3
"""Bước 7a: tạo audio cho một đề từ phần kịch bản voice tự sinh trong de-nhap.md (dùng lại cho mọi đề).

  python3 skill/scripts/b7_make_audio.py <mã đề> [--tep 1-00,1-07] [--out <thư mục>] [--so-de <thư mục exams/pbt>] [--song-song 4]

Đọc khối "```[TỆP N-NN | rate -30% | ...]```" giữa hai dấu <!-- BẮT ĐẦU/HẾT TỰ SINH --> (do b4_gen_scripts.py sinh), mỗi dòng:
  (dẫn) …   giọng dẫn đề ko-KR-HyunsuMultilingualNeural      (nam) …  ko-KR-InJoonNeural      (nữ) …  ko-KR-SunHiNeural
  (nghỉ … s) / (nghỉ chọn đáp án … s) / (nghỉ giữa lượt … s)  im lặng        (chuông 딩동댕)  chuông      (nhạc … s)  nhạc mở đầu
Giữa hai dòng nói liên tiếp: nghỉ giữa lượt (ghi ở đầu tệp) nếu cùng là nam/nữ, 0,6 s nếu là lời dẫn.
Xuất MP3 44,1 kHz stereo 128 kbps (standard/media-standard.md 1.8) vào exams/pbt/<mã>/audio/<N-NN>.mp3, kèm audio/bao-cao-audio.md
(thời lượng từng tệp và tổng; TOPIK I không có chuẩn thời lượng bắt buộc từ 2026-12-04, TOPIK II chuẩn 50–62 phút). Đoạn đã tổng hợp được lưu ở audio/_cache (chạy lại không tổng hợp lại).
Mỗi lần chạy tối đa --gioi-han-giay (mặc định 100 s), tệp đã có và mới hơn de-nhap.md được bỏ qua: chạy lại cùng lệnh tới khi hết.
Cần: edge-tts (pip install edge-tts), ffmpeg, numpy. Giọng dẫn đề hay lỗi NoAudioReceived lần đầu nên tự thử lại.
Chuông, nhạc: tự tạo bằng b7_make_signals.py nếu chưa có trong audio/_signals.
"""
import argparse, asyncio, hashlib, os, re, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, "..", ".."))
VOICE = {"dẫn": "ko-KR-HyunsuMultilingualNeural", "nam": "ko-KR-InJoonNeural", "nữ": "ko-KR-SunHiNeural"}
SR, CH = 44100, 2
BYTES_PER_SEC = SR * CH * 2
GAP_DAN = 0.6
BD, HD = "<!-- BẮT ĐẦU TỰ SINH -->", "<!-- HẾT TỰ SINH -->"
FILE_BLOCK = re.compile(r"```\n(\[TỆP[^\n]*\])\n(.*?)\n```", re.S)


SINO = ["", "일", "이", "삼", "사", "오", "육", "칠", "팔", "구"]


def sino(n):
    """1–99 đọc Hán Hàn: 1 -> 일, 30 -> 삼십, 42 -> 사십이."""
    t, o = divmod(n, 10)
    return ("" if t == 0 else ("십" if t == 1 else SINO[t] + "십")) + SINO[o]


def doc_duoc(text):
    """Chuẩn hóa lời dẫn cho giọng đọc: '1번' -> '일 번' (tránh đọc '한 번'), 'TOPIK II/I' -> '토픽 투/원'."""
    text = re.sub(r"(\d+)\s*번", lambda m: sino(int(m.group(1))) + " 번", text)
    return text.replace("TOPIK II", "토픽 투").replace("TOPIK I", "토픽 원")


def num(s):
    return float(s.replace(",", "."))


def parse(text):
    if BD not in text or HD not in text:
        sys.exit("de-nhap.md chưa có phần kịch bản tự sinh: chạy b4_gen_scripts.py trước")
    seg = text[text.index(BD):text.index(HD)]
    out = []
    for m in FILE_BLOCK.finditer(seg):
        head, body = m.group(1), m.group(2)
        name = re.search(r"TỆP\s+(\d+-\d+)", head).group(1)
        rate = re.search(r"rate\s*([+-]?\d+%)", head)
        gap = re.search(r"nghỉ giữa lượt\s*([\d,\.]+)\s*s", head)
        items, prev = [], None
        for l in body.splitlines():
            l = l.rstrip()
            if not l:
                continue
            mm = re.match(r"\((dẫn|nam|nữ)\)\s*(.+)", l)
            if mm:
                who = mm.group(1)
                if prev:
                    g = num(gap.group(1)) if gap and prev in ("nam", "nữ") and who in ("nam", "nữ") else GAP_DAN
                    items.append(("nghi", g))
                items.append(("noi", who, doc_duoc(mm.group(2).strip()) if who == "dẫn" else mm.group(2).strip()))
                prev = who
                continue
            prev = None
            mm = re.match(r"\(nghỉ(?: chọn đáp án| giữa lượt)?\s*([\d,\.]+)\s*s\)", l)
            if mm:
                items.append(("nghi", num(mm.group(1))))
            elif l.startswith("(chuông"):
                items.append(("chuong",))
            elif l.startswith("(nhạc"):
                items.append(("nhac",))
            else:
                sys.exit(f"Dòng kịch bản không hiểu được trong tệp {name}: {l[:60]}")
        out.append(dict(name=name, rate=rate.group(1) if rate else "+0%", items=items))
    if not out:
        sys.exit("Không đọc được khối [TỆP ...] nào trong phần tự sinh")
    return out


def pcm_from(path):
    p = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-f", "s16le", "-ar", str(SR), "-ac", str(CH), "-"], capture_output=True)
    if p.returncode != 0 or not p.stdout:
        raise RuntimeError(f"ffmpeg không đọc được {path}: {p.stderr.decode()[:120]}")
    return p.stdout


def silence(sec):
    n = int(round(sec * SR)) * CH * 2
    return bytes(n)


async def synth(sem, cache, who, rate, text, tries=6):
    key = hashlib.sha1(f"{VOICE[who]}|{rate}|{text}".encode("utf-8")).hexdigest()[:20]
    path = os.path.join(cache, key + ".mp3")
    if os.path.exists(path) and os.path.getsize(path) > 0:
        return path
    import edge_tts
    async with sem:
        err = None
        for i in range(tries):
            try:
                await edge_tts.Communicate(text, VOICE[who], rate=rate).save(path + ".tmp")
                if os.path.getsize(path + ".tmp") > 0:
                    os.replace(path + ".tmp", path)
                    return path
            except Exception as e:  # NoAudioReceived, lỗi mạng
                err = e
            await asyncio.sleep(1.5 * (i + 1))
        raise RuntimeError(f"Tổng hợp giọng thất bại sau {tries} lần ({who}: {text[:30]}): {err}")


def ensure_signals(sig):
    ch, nh = os.path.join(sig, "chuong_dingdongdang.mp3"), os.path.join(sig, "nhac_mo_dau_24s.mp3")
    if not (os.path.exists(ch) and os.path.exists(nh)):
        os.makedirs(sig, exist_ok=True)
        subprocess.run([sys.executable, os.path.join(HERE, "b7_make_signals.py"), sig], check=True)
    return ch, nh


def encode(pcm, out):
    p = subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "s16le", "-ar", str(SR), "-ac", str(CH), "-i", "-", "-b:a", "128k", "-ar", str(SR), "-ac", str(CH), out],
                       input=pcm, capture_output=True)
    if p.returncode != 0:
        raise RuntimeError("ffmpeg mã hóa lỗi: " + p.stderr.decode()[:200])


def dur_mp3(path):
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "default=nw=1:nk=1", path],
                       capture_output=True, text=True)
    return float(r.stdout.strip())


async def build(files, out, cache, sig, par, moc=0.0, han=None, lam_lai=False):
    """moc: thời điểm sửa de-nhap.md; tệp mp3 mới hơn mốc thì bỏ qua (chạy tiếp lượt trước).
    han: số giây tối đa cho một lần chạy; hết thì dừng trước tệp kế (chạy lại cùng lệnh để làm tiếp)."""
    import time
    t0 = time.time()
    sem = asyncio.Semaphore(par)
    chuong, nhac = ensure_signals(sig)
    pcm_cache = {}
    res = []
    for f in files:
        dst0 = os.path.join(out, f["name"] + ".mp3")
        if not lam_lai and os.path.exists(dst0) and os.path.getmtime(dst0) >= moc:
            d0 = dur_mp3(dst0)
            res.append((f["name"], d0))
            print(f"  {f['name']}.mp3  {d0:6.1f} s (đã có, bỏ qua)", flush=True)
            continue
        if han is not None and time.time() - t0 > han:
            res.append((f["name"], None))     # chưa làm
            continue
        tasks = {}
        for it in f["items"]:
            if it[0] == "noi" and (it[1], it[2]) not in tasks:
                tasks[(it[1], it[2])] = asyncio.create_task(synth(sem, cache, it[1], f["rate"], it[2]))
        paths = {k: await t for k, t in tasks.items()}
        buf = bytearray()
        for it in f["items"]:
            if it[0] == "noi":
                p = paths[(it[1], it[2])]
                if p not in pcm_cache:
                    pcm_cache[p] = pcm_from(p)
                buf += pcm_cache[p]
            elif it[0] == "nghi":
                buf += silence(it[1])
            elif it[0] == "chuong":
                buf += pcm_from(chuong)
            elif it[0] == "nhac":
                buf += pcm_from(nhac)
        dst = os.path.join(out, f["name"] + ".mp3")
        encode(bytes(buf), dst)
        res.append((f["name"], len(buf) / BYTES_PER_SEC))
        print(f"  {f['name']}.mp3  {len(buf) / BYTES_PER_SEC:6.1f} s", flush=True)
    return res


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("ma_de")
    ap.add_argument("--tep", default=None, help="chỉ tạo các tệp này, ví dụ 1-00,1-07")
    ap.add_argument("--out", default=None)
    ap.add_argument("--so-de", default=None)
    ap.add_argument("--song-song", type=int, default=4)
    ap.add_argument("--gioi-han-giay", type=int, default=100, help="dừng trước tệp kế khi chạy quá số giây này (công cụ có giới hạn ~120 s); chạy lại cùng lệnh để làm tiếp, 0 = không giới hạn")
    ap.add_argument("--lam-lai", action="store_true", help="tạo lại cả các tệp đã có và mới hơn de-nhap.md")
    a = ap.parse_args()
    root = os.path.normpath(a.so_de or os.path.join(ROOT, "exams", "pbt"))
    d = os.path.join(root, a.ma_de)
    out = a.out or os.path.join(d, "audio")
    cache = os.path.join(out, "_cache")
    os.makedirs(cache, exist_ok=True)
    files = parse(open(os.path.join(d, "de-nhap.md"), encoding="utf-8").read())
    if a.tep:
        want = {x.strip() for x in a.tep.split(",")}
        files = [f for f in files if f["name"] in want]
        if not files:
            sys.exit("Không có tệp nào khớp --tep")
    print(f"Tạo {len(files)} tệp vào {out}")
    moc = os.path.getmtime(os.path.join(d, "de-nhap.md"))
    res = asyncio.run(build(files, out, cache, os.path.join(out, "_signals"), a.song_song, moc,
                            a.gioi_han_giay or None, a.lam_lai))
    chua = [n for n, sec in res if sec is None]
    if chua:
        print(f"CHƯA XONG: còn {len(chua)} tệp ({', '.join(chua[:6])}{'...' if len(chua) > 6 else ''}). Chạy lại đúng lệnh này để làm tiếp.")
        sys.exit(2)
    if not a.tep:
        tot = sum(s for _, s in res) / 60
        rp = [f"# Báo cáo audio: {a.ma_de}", "", f"- Số tệp: {len(res)}", f"- Tổng thời lượng: {tot:.1f} phút (đề thật: TOPIK I 41,8 phút, thời gian làm bài 40 phút; TOPIK I không có chuẩn thời lượng bắt buộc, TOPIK II chuẩn 50–62 phút)", "",
              "| Tệp | Thời lượng (giây) |", "|---|---|"] + [f"| {n} | {s:.1f} |" for n, s in res]
        open(os.path.join(out, "bao-cao-audio.md"), "w", encoding="utf-8").write("\n".join(rp) + "\n")
        print(f"Tổng {tot:.1f} phút; báo cáo: {os.path.join(out, 'bao-cao-audio.md')}")


if __name__ == "__main__":
    main()
