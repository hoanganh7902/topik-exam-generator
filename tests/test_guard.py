"""Kiểm thử skill/miwiz/miwiz-guard.sh (chống trùng khi số hóa lên Miwiz). Cần bash."""
import json, os, subprocess, tempfile, unittest

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, ".."))
GUARD = os.path.join(ROOT, "skill", "miwiz", "miwiz-guard.sh")


def bash(script, mg_dir, env_extra=None):
    env = dict(os.environ, MG_DIR=mg_dir)
    env.pop("MIWIZ_USER", None); env.pop("MIWIZ_PASS", None); env.pop("DOTENV_CONFIG_PATH", None)
    env.update(env_extra or {})
    r = subprocess.run(["bash", "-c", f'set -euo pipefail; source "{GUARD}"; {script}'],
                       capture_output=True, text=True, env=env)
    return r.returncode, r.stdout.strip(), r.stderr.strip()


class TestGuard(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory(); self.d = self.tmp.name

    def tearDown(self):
        self.tmp.cleanup()

    def test_get_thieu_khong_loi_duoi_set_e(self):
        rc, out, _ = bash('MA=PBT-X; v="$(mg_get deck_nghe_done)"; echo "[$v]"', self.d)
        self.assertEqual((rc, out), (0, "[]"))

    def test_set_get_unset(self):
        rc, out, _ = bash('MA=PBT-X; mg_set a 1; mg_set b "x y"; mg_set a 2; mg_get a; mg_get b; mg_unset a; echo "[$(mg_get a)]"', self.d)
        self.assertEqual(rc, 0)
        self.assertEqual(out.splitlines(), ["2", "x y", "[]"])

    def test_khoa_lan_hai_bi_chan_khi_dang_chay(self):
        # tiến trình giữ khóa còn sống (sleep) -> lần hai bị chặn bằng mã 9
        # pid trong khóa là shell cha (còn sống); shell con gọi mg_lock phải bị chặn bằng mã 9
        script = ('mg_lock PBT-X; bash -c \'source "%s"; mg_lock PBT-X\' && echo 0 || echo $?' % GUARD)
        rc, out, err = bash(script, self.d)
        self.assertEqual(out.splitlines()[-1], "9")
        self.assertIn("đang được một tiến trình khác", err)

    def test_khoa_cu_duoc_go(self):
        os.makedirs(os.path.join(self.d, "PBT-X.lock"))
        with open(os.path.join(self.d, "PBT-X.lock", "pid"), "w") as f: f.write("999999")
        h = subprocess.run(["hostname"], capture_output=True, text=True).stdout.strip()
        with open(os.path.join(self.d, "PBT-X.lock", "host"), "w") as f: f.write(h)
        rc, out, err = bash('mg_lock PBT-X; echo ok', self.d)
        self.assertEqual((rc, out), (0, "ok"))
        self.assertIn("Khóa cũ", err)
        self.assertFalse(os.path.exists(os.path.join(self.d, "PBT-X.lock")))   # nhả khi thoát

    def test_nha_khoa_khi_thoat(self):
        bash('mg_lock PBT-X', self.d)
        self.assertFalse(os.path.exists(os.path.join(self.d, "PBT-X.lock")))

    def test_login_env_bo_gia(self):
        rc, out, _ = bash('mg_login_env; echo "[${MIWIZ_USER:-}][${MIWIZ_PASS:-}]"', self.d,
                          {"DOTENV_CONFIG_PATH": "/x/.env", "MIWIZ_USER": "...", "MIWIZ_PASS": "..."})
        self.assertEqual(out, "[][]")

    def test_login_env_giu_that(self):
        rc, out, _ = bash('mg_login_env; echo "[${MIWIZ_USER:-}][${MIWIZ_PASS:-}]"', self.d,
                          {"DOTENV_CONFIG_PATH": "/x/.env", "MIWIZ_USER": "a@b.c", "MIWIZ_PASS": "p"})
        self.assertEqual(out, "[a@b.c][p]")

    def test_cli_clear_all_chi_dung_ma_de(self):
        ma = "PBT-X"
        outd = os.path.join(self.d, "out"); os.makedirs(outd)
        mine = os.path.join(outd, f"{ma}-lesson.url"); other = os.path.join(outd, "PBT-Y-lesson.url")
        for p in (mine, other):
            with open(p, "w") as fh: fh.write("https://example.invalid/x")
        r = subprocess.run(["bash", GUARD, "clear", ma, "all"], capture_output=True, text=True,
                           env=dict(os.environ, MG_DIR=self.d, MG_OUT=outd))
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertFalse(os.path.exists(mine))
        self.assertTrue(os.path.exists(other))   # không đụng đề khác


class TestLoSongSong(unittest.TestCase):
    """day-lo-t1-len-miwiz.sh: bộ Nghe và bộ Đọc chạy cùng lúc, rồi bai, kiem; ghi giờ từng phase. Dùng script day-t1 giả."""

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory(); r = self.tmp.name
        mz = os.path.join(r, "skill", "miwiz"); auto = os.path.join(mz, "automation")
        os.makedirs(os.path.join(auto, "node_modules", "@playwright")); os.makedirs(os.path.join(r, "bin"))
        open(os.path.join(auto, ".env"), "w").write("")
        import shutil
        for f in ("day-lo-t1-len-miwiz.sh", "miwiz-guard.sh"):
            shutil.copy(os.path.join(ROOT, "skill", "miwiz", f), os.path.join(mz, f))
        self.fake = os.path.join(mz, "day-t1-len-miwiz.sh")
        open(os.path.join(r, "bin", "npx"), "w").write("#!/bin/sh\nexit 0\n"); os.chmod(os.path.join(r, "bin", "npx"), 0o755)
        self.r, self.auto = r, auto

    def tearDown(self):
        self.tmp.cleanup()

    def chay(self, fake_body, ma="PBT-T1-9999", env=None):
        open(self.fake, "w").write("#!/usr/bin/env bash\n" + fake_body); os.chmod(self.fake, 0o755)
        e = dict(os.environ, PATH=os.path.join(self.r, "bin") + os.pathsep + os.environ["PATH"], MG_DIR=os.path.join(self.auto, "outputs", "state"))
        e.update(env or {})
        p = subprocess.run(["bash", os.path.join(self.r, "skill", "miwiz", "day-lo-t1-len-miwiz.sh"), ma], capture_output=True, text=True, env=e, timeout=60)
        tg = open(os.path.join(self.auto, "outputs", f"{ma}-thoi-gian.log"), encoding="utf-8").read().splitlines()
        return p, tg

    def test_nghe_va_doc_chay_cung_luc(self):
        p, tg = self.chay('sleep 1; echo "phase $PHASE"; exit 0\n')
        self.assertIn("XONG", p.stdout, p.stdout + p.stderr)
        ev = [l.split()[2:4] for l in tg]          # [phase, trạng thái]
        pos = {(a, b): i for i, (a, b) in enumerate(ev)}
        # cả hai phase bắt đầu trước khi phase nào xong
        self.assertLess(max(pos[("nghe", "bat-dau")], pos[("doc", "bat-dau")]), min(i for i, (a, b) in enumerate(ev) if b == "xong" or b.startswith("xong")))
        self.assertTrue(any(l.split()[2] == "bai" for l in tg) and any(l.split()[2] == "kiem" for l in tg))
        # kiểm từng thẻ của hai bộ chạy sau bài, cùng lúc, trước kiểm U1
        thu = [l.split()[2] for l in tg if "bat-dau" in l]
        self.assertLess(thu.index("bai"), min(thu.index("the-nghe"), thu.index("the-doc")))
        self.assertLess(max(thu.index("the-nghe"), thu.index("the-doc")), thu.index("kiem"))
        i_n = max(i for i, l in enumerate(tg) if l.split()[2:4] == ["the-nghe", "bat-dau"]); i_d = max(i for i, l in enumerate(tg) if l.split()[2:4] == ["the-doc", "bat-dau"])
        x_first = min(i for i, l in enumerate(tg) if l.split()[2] in ("the-nghe", "the-doc") and l.split()[3].startswith("xong"))
        self.assertLess(max(i_n, i_d), x_first)   # cả hai bắt đầu trước khi cái nào xong

    def test_loi_kiem_the_la_loi_chung_va_khong_chay_kiem_u1(self):
        p, tg = self.chay('if [ "$PHASE" = the ] && [ "$KEY" = doc ]; then echo thẻ lỗi; exit 1; fi; exit 0\n')
        self.assertNotEqual(p.returncode, 0, p.stdout + p.stderr)
        self.assertIn("LỖI ở phase the-doc", p.stdout)
        self.assertFalse(any(l.split()[2] == "kiem" for l in tg))
        self.assertNotIn("XONG", p.stdout)

    def test_loi_o_mot_phase_dung_lai_va_khong_chay_bai(self):
        p, tg = self.chay('if [ "$PHASE" = doc ]; then echo hong; exit 5; fi; exit 0\n')
        self.assertNotEqual(p.returncode, 0, p.stdout + p.stderr)
        self.assertIn("LỖI ở phase doc", p.stdout)
        self.assertFalse(any(l.split()[2] == "bai" for l in tg))

    def test_loi_gui_telegram_va_khong_che_ma_loi_upload(self):
        notify = os.path.join(self.r, "skill", "miwiz", "telegram_notify.py")
        receipt = os.path.join(self.r, "notification.txt")
        with open(notify, "w") as fh:
            fh.write("import os, sys\nwith open(os.environ['NOTIFICATION_CALLS'], 'w') as f: f.write(' '.join(sys.argv[1:]) + '\\n' + sys.stdin.read())\nsys.exit(1)\n")
        p, _ = self.chay('exit 5\n', env={"NOTIFICATION_CALLS": receipt, "TOPIK_SCHEDULED_RUN": "1"})
        self.assertNotEqual(p.returncode, 0)
        with open(receipt) as fh:
            content = fh.read()
        self.assertIn("--level 1 --event failed", content)
        self.assertIn("PBT-T1-9999", content)
        self.assertIn("Không gửi được Telegram", p.stderr)
        os.unlink(receipt)
        p, _ = self.chay('exit 5\n', env={"NOTIFICATION_CALLS": receipt, "TOPIK_SCHEDULED_RUN": "0"})
        self.assertNotEqual(p.returncode, 0)
        self.assertFalse(os.path.exists(receipt), "Phiên thủ công không tự gửi Telegram")

    def test_lan_luot_khi_tat_song_song(self):
        p, tg = self.chay('exit 0\n', env={"SONG_SONG_BO_THE": "0"})
        self.assertEqual([l.split()[2] for l in tg if "bat-dau" in l], ["nghe", "doc", "bai", "the-nghe", "the-doc", "kiem"])

    def test_ghi_trang_thai_dong_thoi_khong_mat_khoa(self):
        # hai tiến trình cùng đề ghi hai khóa khác nhau cùng lúc: cả hai phải còn
        sc = ('MA=PBT-X; ( for i in $(seq 1 30); do mg_set a $i; done ) & ( for i in $(seq 1 30); do mg_set b $i; done ) & wait; '
              'echo "$(mg_get a) $(mg_get b)"')
        with tempfile.TemporaryDirectory() as d:
            rc, out, err = bash(sc, d)
            self.assertEqual((rc, out), (0, "30 30"), err)


class TestPhaseThe(unittest.TestCase):
    """day-t1-len-miwiz.sh PHASE=the: kiểm từng thẻ chia đoạn, ghi nhớ đoạn đã đạt, tiếp tục khi chạy lại. Playwright giả (npx giả)."""
    MA = "PBT-T1-9998"

    def setUp(self):
        import shutil
        self.tmp = tempfile.TemporaryDirectory(); r = self.tmp.name
        mz = os.path.join(r, "skill", "miwiz"); self.auto = os.path.join(mz, "automation")
        os.makedirs(os.path.join(self.auto, "node_modules")); os.makedirs(os.path.join(r, "bin")); os.makedirs(os.path.join(r, "skill", "scripts"))
        os.makedirs(os.path.join(r, "ouput", "Topik1", self.MA))
        for f in ("day-t1-len-miwiz.sh", "miwiz-guard.sh"):
            shutil.copy(os.path.join(ROOT, "skill", "miwiz", f), os.path.join(mz, f))
        with open(os.path.join(r, "skill", "scripts", "b10_lesson_title.py"), "w") as fh: fh.write("print('tiêu đề giả')\n")
        with open(os.path.join(r, "ouput", "Topik1", self.MA, "bo-the-nghe.json"), "w") as fh:
            json.dump({"deckName": "bộ giả", "cards": [{"cau": i} for i in range(1, 46)]}, fh)
        with open(os.path.join(r, "bin", "npx"), "w") as fh:
            fh.write('#!/bin/sh\necho "$FROM-$TO" >> "$CALLS"\nmkdir -p "$(dirname "$RESULT_FILE")"\n'
                     'if [ -n "$FAILON" ] && [ "$FROM" = "$FAILON" ]; then echo \'{"rows":[{"muc": "CHẶN"}]}\' > "$RESULT_FILE"; else echo \'{"rows":[]}\' > "$RESULT_FILE"; fi\n')
        os.chmod(os.path.join(r, "bin", "npx"), 0o755)
        self.r = r; self.calls = os.path.join(r, "calls.txt"); self.state = os.path.join(r, "state")

    def tearDown(self):
        self.tmp.cleanup()

    def chay(self, **env):
        e = dict(os.environ, PATH=os.path.join(self.r, "bin") + os.pathsep + os.environ["PATH"], MG_DIR=self.state, CALLS=self.calls,
                 PHASE="the", KEY="nghe")
        e.update(env)
        return subprocess.run(["bash", os.path.join(self.r, "skill", "miwiz", "day-t1-len-miwiz.sh"), self.MA], capture_output=True, text=True, env=e, timeout=60)

    def dat_url(self):
        subprocess.run(["bash", "-c", f'MG_DIR="{self.state}"; source "{os.path.join(self.r, "skill", "miwiz", "miwiz-guard.sh")}"; MA={self.MA}; mg_set deck_nghe_url https://miwiz.net/flashcard/deck/1'], check=True)

    def da_goi(self):
        return open(self.calls).read().split() if os.path.exists(self.calls) else []

    def test_chia_doan_20_va_ghi_da_kiem_xong(self):
        self.dat_url(); p = self.chay()
        self.assertEqual(p.returncode, 0, p.stdout + p.stderr)
        self.assertEqual(self.da_goi(), ["1-20", "21-40", "41-45"])
        self.assertEqual(open(os.path.join(self.state, self.MA + ".d", "verify_nghe_done")).read().strip(), "1")
        p2 = self.chay(); self.assertIn("ĐÃ KIỂM TỪNG THẺ, bỏ qua", p2.stdout)
        self.assertEqual(len(self.da_goi()), 3)           # chạy lại không kiểm lại

    def test_doan_loi_khong_ghi_xong_va_chay_lai_tiep_tuc_tu_doan_chua_dat(self):
        self.dat_url(); p = self.chay(FAILON="21")
        self.assertNotEqual(p.returncode, 0)
        self.assertEqual(self.da_goi(), ["1-20", "21-40", "41-45"])     # vẫn kiểm hết để báo đủ lỗi
        self.assertFalse(os.path.exists(os.path.join(self.state, self.MA + ".d", "verify_nghe_done")))
        self.assertEqual(open(os.path.join(self.state, self.MA + ".d", "verify_nghe_den")).read().strip(), "20")
        open(self.calls, "w").close()
        p2 = self.chay(); self.assertEqual(p2.returncode, 0, p2.stdout + p2.stderr)
        self.assertEqual(self.da_goi(), ["21-40", "41-45"])             # tiếp tục từ đoạn chưa đạt

    def test_chua_co_url_bo_the_thi_dung(self):
        p = self.chay(); self.assertEqual(p.returncode, 4)
        self.assertEqual(self.da_goi(), [])


class TestT2(unittest.TestCase):
    """day-lo-t2-len-miwiz.sh + day-t2-phase.sh với Playwright giả: thứ tự bước, chống trùng, nhận bài đã có, tệp đính kèm từng tệp một."""
    MA = "PBT-T2-9997"

    def setUp(self):
        import shutil
        self.tmp = tempfile.TemporaryDirectory(); r = self.tmp.name
        self.mz = os.path.join(r, "skill", "miwiz"); self.auto = os.path.join(self.mz, "automation")
        os.makedirs(os.path.join(self.auto, "node_modules", "@playwright")); os.makedirs(os.path.join(self.auto, "data", "decks"))
        os.makedirs(os.path.join(r, "bin")); os.makedirs(os.path.join(r, "skill", "scripts"))
        out = os.path.join(r, "ouput", "Topik2", self.MA); os.makedirs(out)
        for f in ("day-lo-t2-len-miwiz.sh", "day-t2-phase.sh", "miwiz-guard.sh"):
            shutil.copy(os.path.join(ROOT, "skill", "miwiz", f), os.path.join(self.mz, f))
        with open(os.path.join(self.auto, ".env"), "w") as fh: fh.write("")
        with open(os.path.join(r, "skill", "scripts", "b10_lesson_title.py"), "w") as fh:
            fh.write("import sys\nprint('TIEUDE-' + (sys.argv[3] if len(sys.argv) > 3 else ''))\n")
        for k, n in (("nghe", 3), ("doc", 3), ("viet", 2)):
            with open(os.path.join(out, f"bo-the-{k}.json"), "w") as fh:
                json.dump({"deckName": f"BO-{k}", "cards": [{"cau": i} for i in range(1, n + 1)]}, fh)
        with open(os.path.join(r, "bin", "npx"), "w") as fh:
            fh.write('''#!/bin/sh
for a; do SPEC="$a"; done
echo "$SPEC|URL=$LESSON_URL|TOPIC=$LESSON_TOPIC|PDF=$LESSON_PDF|ATT=$LESSON_ATTACH|REL=$RELATED_TITLE|DK=$LESSON_DECK_NAME|VIS=$VISIBILITY|FROM=$FROM|TOPICNAME=$TOPIC_NAME" >> "$CALLS"
case "$SPEC" in
  *deck-exam-create*) echo "https://miwiz.net/flashcard/deck/555" ;;
  *lesson-pdf-create*) [ -n "$LESSON_PDF" ] && echo "Link bài học: https://miwiz.net/bai-$(echo "$LESSON_TITLE" | cksum | cut -d' ' -f1)" ;;
  *deck-exam-verify*) mkdir -p "$(dirname "$RESULT_FILE")"; echo '{"rows":[]}' > "$RESULT_FILE" ;;
esac
exit 0
''')
        os.chmod(os.path.join(r, "bin", "npx"), 0o755)
        self.r = r; self.calls = os.path.join(r, "calls.txt"); self.state = os.path.join(r, "state")

    def tearDown(self):
        self.tmp.cleanup()

    def env(self, **kw):
        e = dict(os.environ, PATH=os.path.join(self.r, "bin") + os.pathsep + os.environ["PATH"], MG_DIR=self.state, CALLS=self.calls)
        e.pop("MIWIZ_USER", None); e.pop("MIWIZ_PASS", None)
        e.update(kw); return e

    def lo(self, **kw):
        return subprocess.run(["bash", os.path.join(self.mz, "day-lo-t2-len-miwiz.sh"), self.MA], capture_output=True, text=True, env=self.env(**kw), timeout=120)

    def phase(self, phase, key="", **kw):
        return subprocess.run(["bash", os.path.join(self.mz, "day-t2-phase.sh"), self.MA], capture_output=True, text=True,
                              env=self.env(PHASE=phase, KEY=key, **kw), timeout=60)

    def goi(self):
        return open(self.calls, encoding="utf-8").read().splitlines() if os.path.exists(self.calls) else []

    def spec(self, name):
        return [l for l in self.goi() if l.startswith(name + "|") or ("/" + name) in l.split("|")[0] or l.split("|")[0].endswith(name)]

    def test_ca_de_dung_thu_tu_va_tep_dinh_kem_tung_tep(self):
        p = self.lo()
        self.assertIn("XONG", p.stdout, p.stdout + p.stderr)
        g = self.goi(); sp = lambda n: [i for i, l in enumerate(g) if l.split("|")[0].endswith(n)]
        # bài: tạo mới đúng 2 lần, mỗi lần chỉ MỘT tệp đính kèm; tệp thứ hai của bài Nghe + Viết tải riêng bằng LESSON_URL
        tao = [g[i] for i in sp("lesson-pdf-create.spec.ts") if "PDF=" in g[i] and "PDF=|" not in g[i]]
        self.assertEqual(len(tao), 2, "\n".join(g))
        self.assertTrue(any("dap-an-nghe-viet.pdf" in l and "script-nghe.pdf" not in l for l in tao))
        them = [g[i] for i in sp("lesson-pdf-create.spec.ts") if "PDF=|" in g[i]]
        self.assertEqual(len(them), 1); self.assertIn("script-nghe.pdf", them[0]); self.assertIn("URL=https://miwiz.net/bai-", them[0])
        # liên kết: chuyển bài Đọc sang chủ đề Nghe + Viết -> liên kết hai chiều -> chuyển về chủ đề Đọc
        mv = [g[i] for i in sp("lesson-move.spec.ts")]
        self.assertEqual(len(mv), 2); self.assertIn("TOPIC=TOPIK 2 - NGHE - VIẾT", mv[0]); self.assertIn("TOPIC=TOPIK 2 - ĐỌC", mv[1])
        self.assertEqual(len(sp("lesson-related.spec.ts")), 2)
        self.assertLess(sp("lesson-move.spec.ts")[0], sp("lesson-related.spec.ts")[0]); self.assertLess(sp("lesson-related.spec.ts")[-1], sp("lesson-move.spec.ts")[1])
        # bộ thẻ trước bài; kiểm từng thẻ sau bài; U1 cuối
        self.assertLess(max(sp("deck-exam-create.spec.ts") + sp("flashcard-create.spec.ts")), min(sp("lesson-pdf-create.spec.ts")))
        self.assertLess(max(sp("lesson-move.spec.ts")), min(sp("deck-exam-verify.spec.ts")))
        self.assertLess(max(sp("deck-exam-verify.spec.ts")), min(sp("exam-u1-lesson.spec.ts")))
        # gắn đúng 3 bộ thẻ vào 2 bài
        self.assertEqual(len(sp("lesson-create.spec.ts")), 3)
        # giờ từng phase được ghi
        self.assertTrue(os.path.exists(os.path.join(self.auto, "outputs", self.MA + "-thoi-gian.log")))

    def test_chay_lai_khong_tao_trung(self):
        self.lo(); n0 = len(self.goi())
        p = self.lo(); moi = self.goi()[n0:]
        self.assertIn("XONG", p.stdout, p.stdout + p.stderr)
        tao = [l for l in moi if l.split("|")[0].endswith(("deck-exam-create.spec.ts", "flashcard-create.spec.ts", "lesson-pdf-create.spec.ts", "lesson-create.spec.ts", "lesson-move.spec.ts", "lesson-related.spec.ts"))]
        self.assertEqual(tao, [], "\n".join(moi))

    def test_lo_bao_ma_loi_khi_bo_nghe_dang_do(self):
        out = os.path.join(self.auto, "outputs")
        os.makedirs(out, exist_ok=True)
        with open(os.path.join(out, f"{self.MA}-deck-nghe.url"), "w") as fh:
            fh.write("https://miwiz.net/flashcard/deck/9")
        receipt = os.path.join(self.r, "notification.txt")
        with open(os.path.join(self.mz, "telegram_notify.py"), "w") as fh:
            fh.write("import os, sys\nwith open(os.environ['NOTIFICATION_CALLS'], 'w') as f: f.write(' '.join(sys.argv[1:]) + '\\n' + sys.stdin.read())\n")
        p = self.lo(SONG_SONG_BO_THE="0", NOTIFICATION_CALLS=receipt, TOPIK_SCHEDULED_RUN="1")
        self.assertNotEqual(p.returncode, 0, p.stdout + p.stderr)
        self.assertIn("LỖI/DỪNG", p.stdout + p.stderr)
        self.assertNotIn("XONG", p.stdout)
        self.assertEqual(self.spec("deck-exam-create.spec.ts"), [])
        self.assertEqual(self.spec("lesson-pdf-create.spec.ts"), [])
        with open(receipt) as fh:
            content = fh.read()
        self.assertIn("--level 2 --event failed", content)
        self.assertIn(self.MA, content)

    def test_bai_da_co_trong_tsv_duoc_nhan_lai_khong_tao_moi(self):
        with open(os.path.join(self.mz, "dot2-bai-hoc.tsv"), "w") as fh:
            fh.write(f"{self.MA}\thttps://miwiz.net/co-san-nv\thttps://miwiz.net/co-san-doc\n")
        p = self.lo(); self.assertIn("XONG", p.stdout, p.stdout + p.stderr)
        g = self.goi()
        self.assertFalse([l for l in g if l.split("|")[0].endswith("lesson-pdf-create.spec.ts")], "\n".join(g))
        gan = [l for l in g if l.split("|")[0].endswith("lesson-create.spec.ts")]
        self.assertEqual(sorted(l.split("|")[1] for l in gan), ["URL=https://miwiz.net/co-san-doc", "URL=https://miwiz.net/co-san-nv", "URL=https://miwiz.net/co-san-nv"])

    def test_bo_viet_dang_do_thi_dung(self):
        os.makedirs(os.path.join(self.auto, "outputs"), exist_ok=True)
        with open(os.path.join(self.auto, "outputs", f"{self.MA}-deck-viet.start"), "w") as fh: fh.write("x")
        p = self.phase("bo", "viet"); self.assertEqual(p.returncode, 3, p.stdout + p.stderr)
        self.assertEqual(self.goi(), [])

    def test_bo_nghe_co_url_cu_chua_xac_nhan_thi_dung(self):
        os.makedirs(os.path.join(self.auto, "outputs"), exist_ok=True)
        with open(os.path.join(self.auto, "outputs", f"{self.MA}-deck-nghe.url"), "w") as fh: fh.write("https://miwiz.net/flashcard/deck/9")
        p = self.phase("bo", "nghe"); self.assertEqual(p.returncode, 3, p.stdout + p.stderr)
        self.assertEqual(self.goi(), [])


    def test_adopt_t2_nhan_lai_de_da_so_hoa_bang_script_cu(self):
        out = os.path.join(self.auto, "outputs"); os.makedirs(out, exist_ok=True)
        for k in ("nghe", "doc"):
            with open(os.path.join(out, f"dot2-{self.MA}-{k}.url"), "w") as fh: fh.write(f"https://miwiz.net/flashcard/deck/{k}")
        with open(os.path.join(out, f"dot2-{self.MA}-viet.log"), "w") as fh: fh.write("ok")
        with open(os.path.join(self.mz, "dot2-bai-hoc.tsv"), "w") as fh: fh.write(f"{self.MA}\thttps://miwiz.net/nv\thttps://miwiz.net/doc\n")
        r = subprocess.run(["bash", os.path.join(self.mz, "miwiz-guard.sh"), "adopt-t2", self.MA], capture_output=True, text=True, env=self.env())
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        p = self.lo(); self.assertIn("XONG", p.stdout, p.stdout + p.stderr)
        # chỉ còn kiểm từng thẻ và U1: không tạo/gắn/liên kết lại
        g = self.goi()
        self.assertFalse([l for l in g if l.split("|")[0].endswith(("deck-exam-create.spec.ts", "flashcard-create.spec.ts", "lesson-pdf-create.spec.ts", "lesson-create.spec.ts", "lesson-move.spec.ts", "lesson-related.spec.ts"))], "\n".join(g))
        self.assertTrue([l for l in g if l.split("|")[0].endswith("deck-exam-verify.spec.ts")])

    def test_bai_chua_xong_bo_the_thi_dung(self):
        p = self.phase("bai", "nv"); self.assertEqual(p.returncode, 4, p.stdout + p.stderr)
        self.assertEqual(self.goi(), [])


class TestKiemHienTrang(unittest.TestCase):
    """kiem-hien-trang.sh: chỉ đọc; đếm thẻ so với kỳ vọng. Playwright giả: số thẻ đếm = số cuối của URL bộ thẻ."""
    def setUp(self):
        import shutil
        self.tmp = tempfile.TemporaryDirectory(); r = self.tmp.name
        mz = os.path.join(r, "skill", "miwiz"); self.auto = os.path.join(mz, "automation")
        os.makedirs(os.path.join(self.auto, "node_modules", "@playwright")); os.makedirs(os.path.join(self.auto, "outputs")); os.makedirs(os.path.join(r, "bin"))
        for f in ("kiem-hien-trang.sh", "miwiz-guard.sh"):
            shutil.copy(os.path.join(ROOT, "skill", "miwiz", f), os.path.join(mz, f))
        os.makedirs(os.path.join(r, "skill", "scripts"))
        with open(os.path.join(r, "skill", "scripts", "b10_lesson_title.py"), "w") as fh: fh.write("import sys\nprint('TIEUDE ' + ' '.join(sys.argv[1:]))\n")
        with open(os.path.join(self.auto, ".env"), "w") as fh: fh.write("")
        for ma, loai, kv in (("PBT-T1-9990", "Topik1", {"nghe": 30, "doc": 40}), ("PBT-T2-9991", "Topik2", {"nghe": 50, "doc": 50, "viet": 4})):
            d = os.path.join(r, "ouput", loai, ma); os.makedirs(d)
            for k, n in kv.items():
                with open(os.path.join(d, f"bo-the-{k}.json"), "w") as fh: json.dump({"cards": [{"cau": i} for i in range(n)]}, fh)
        def url(name, n):
            with open(os.path.join(self.auto, "outputs", name), "w") as fh: fh.write(f"https://miwiz.net/flashcard/deck/{n}")
        url("PBT-T1-9990-deck-nghe.url", 45)     # thừa 15 thẻ
        url("PBT-T1-9990-deck-doc.url", 40)      # đủ
        url("dot2-PBT-T2-9991-nghe.url", 47)     # thiếu 3
        # PBT-T2-9991 doc, viet: chưa có URL
        with open(os.path.join(r, "bin", "npx"), "w") as fh:
            fh.write('''#!/bin/sh
for a; do SPEC="$a"; done
echo "$SPEC|$DECK_URL" >> "$CALLS"
case "$SPEC" in
  *deck-count*) n="${DECK_URL##*/}"; echo "SO_THE=$n"; echo "$n" > "$RESULT_FILE" ;;
  *liet-ke-bai*) printf 'BAI PBT-T1-9990 | https://miwiz.net/pbt-t1-9990-x-111 | t\\nBAI PBT-T1-9990 | https://miwiz.net/pbt-t1-9990-x-222 | t\\nBAI PBT-T2-9991 | https://miwiz.net/pbt-t2-9991-de-deudgi-sseugi-nghe-viet-333 | t\\n' > "$RESULT_FILE" ;;
  *exam-u1-lesson*) mkdir -p "$(dirname "$RESULT_FILE")"
     case "$LESSON_URL" in *-111) echo '{"url":"'"$LESSON_URL"'","rows":[{"ma":"U1","muc":"CHẶN","mo_ta":"script-nghe.pdf tải về sai dung lượng"}]}' > "$RESULT_FILE" ;;
       *) echo '{"url":"'"$LESSON_URL"'","rows":[{"ma":"U1","muc":"GHI CHÚ","mo_ta":"ok"}]}' > "$RESULT_FILE" ;; esac ;;
esac
''')
        os.chmod(os.path.join(r, "bin", "npx"), 0o755)
        self.r, self.mz = r, mz; self.calls = os.path.join(r, "calls.txt")

    def tearDown(self):
        self.tmp.cleanup()

    def test_bao_the_trung_thieu_va_chua_biet_url_chi_doc(self):
        e = dict(os.environ, PATH=os.path.join(self.r, "bin") + os.pathsep + os.environ["PATH"], MG_DIR=os.path.join(self.auto, "outputs", "state"), CALLS=self.calls)
        e.pop("MIWIZ_USER", None); e.pop("MIWIZ_PASS", None)
        e["DEM_THE"] = "1"
        p = subprocess.run(["bash", os.path.join(self.mz, "kiem-hien-trang.sh")], capture_output=True, text=True, env=e, timeout=120)
        out = p.stdout
        self.assertEqual(p.returncode, 0, out + p.stderr)
        self.assertIn("PBT-T1-9990 | nghe | 45 | 30 | THẺ TRÙNG (+15)", out)
        self.assertIn("PBT-T1-9990 | doc | 40 | 40 | ĐỦ", out)
        self.assertIn("PBT-T2-9991 | nghe | 47 | 50 | THIẾU 3 THẺ", out)
        self.assertIn("PBT-T2-9991 | doc | - | 50 | chưa biết URL", out)
        self.assertIn("PBT-T2-9991 | viet | - | 4 | chưa biết URL", out)
        # bài học: T1 có 2 bài (trùng), T2 có bài Nghe + Viết nhưng thiếu bài Đọc
        self.assertIn("PBT-T1-9990 t1: 2 bài -> TRÙNG BÀI (2 bài)", out)
        self.assertIn("PBT-T2-9991 nv: 1 bài -> ĐỦ", out)
        self.assertIn("PBT-T2-9991 doc: 0 bài -> THIẾU BÀI", out)
        # U1 từng bài: bài -111 có CHẶN, bài còn lại đạt
        self.assertIn("PBT-T1-9990-t1-1: 1 CHẶN", out)
        self.assertIn("script-nghe.pdf tải về sai dung lượng", out)
        self.assertNotIn("PBT-T1-9990-t1-2:", out)
        self.assertIn("Tổng 3 bài đã kiểm, 2 bài đạt hoàn toàn, 1 bài có CHẶN", out)
        calls = open(self.calls, encoding="utf-8").read().split()
        names = sorted(c.split("|")[0].rsplit("/", 1)[-1] for c in calls)
        self.assertEqual(names, ["deck-count.spec.ts"] * 3 + ["exam-u1-lesson.spec.ts"] * 3 + ["liet-ke-bai.spec.ts"])   # chỉ chạy các spec chỉ-đọc


if __name__ == "__main__":
    unittest.main()
