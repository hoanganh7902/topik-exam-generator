"""Kiểm thử skill/miwiz/api/day-de-len-miwiz.py và miwiz_api.py (số hóa Miwiz bằng API). Không dùng mạng."""
import importlib.util
import json
import os
import sys
import tempfile
import unittest
from unittest import mock

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, ".."))
API = os.path.join(ROOT, "skill", "miwiz", "api")
sys.path.insert(0, API)

spec = importlib.util.spec_from_file_location("day_de", os.path.join(API, "day-de-len-miwiz.py"))
day = importlib.util.module_from_spec(spec)
spec.loader.exec_module(day)
import miwiz_api  # noqa: E402


def mkfile(d, rel, data=b"x"):
    p = os.path.join(d, rel)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, "wb").write(data)
    return p


class FakeClient:
    """Trả về thẻ như Miwiz sẽ trả, tùy chỉnh được để tạo lỗi."""

    def __init__(self, cards, sizes=None):
        self.cards = cards
        self.sizes = sizes or {}

    def deck_cards(self, _):
        return self.cards

    def head_size(self, url):
        return self.sizes.get(url)


def remote_from(payloads):
    out = []
    for i, p in enumerate(payloads, 1):
        out.append({
            "id": 1000 + i, "order_index": i, "type": p["type"], "question": p["question"],
            "explanation": p.get("explanation"),
            "question_files": p["question_files"],
            "answers": [dict(a, id=5000 + i * 10 + j) for j, a in enumerate(p["answers"])],
        })
    return out


class TestPayload(unittest.TestCase):
    def test_media_of_gom_audio_anh_va_anh_dap_an(self):
        card = {"audio": "voice/1.mp3", "image": "anh/q.png", "answers": [{"image": "anh/a1.png"}, {"text": "x"}]}
        self.assertEqual(day.media_of(card), ["voice/1.mp3", "anh/q.png", "anh/a1.png"])

    def test_loai_2_trac_nghiem_co_audio(self):
        card = {"type": 2, "question": "Q", "audio": "voice/1.mp3", "giai_thich": "G",
                "answers": [{"text": "a", "correct": False}, {"text": "b", "correct": True}]}
        p = day.payload(card, "/x", {"voice/1.mp3": "https://u/1.mp3"})
        self.assertEqual(p["type"], 2)
        self.assertEqual([a["is_correct"] for a in p["answers"]], [False, True])
        self.assertEqual([a["order_index"] for a in p["answers"]], [0, 1])
        self.assertEqual(p["question_files"]["files"][0], {"url": "https://u/1.mp3", "type": "audio", "file_name": "1.mp3"})
        self.assertEqual(p["explanation"]["text"], "G")

    def test_loai_8_hinh_anh_dap_an_la_anh(self):
        card = {"type": 8, "question": "Q", "answers": [{"image": "anh/1.png", "correct": True}, {"image": "anh/2.png", "correct": False}]}
        p = day.payload(card, "/x", {"anh/1.png": "https://u/1.png", "anh/2.png": "https://u/2.png"})
        self.assertEqual(p["answers"][0]["answer_text"], "")
        self.assertEqual(p["answers"][1]["answer_files"]["files"][0]["file_name"], "2.png")

    def test_viet_loai_1_mat_truoc_mat_sau(self):
        p = day.payload({"type": 1, "front": "F", "back": "B"}, "/x", {})
        self.assertEqual(p["question"], "F")
        self.assertEqual(p["answers"], [{"answer_text": "B", "is_correct": True, "order_index": 0, "answer_files": {"files": []}}])
        self.assertNotIn("explanation", p)


class TestVerifyDeck(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.d = self.tmp.name
        mkfile(self.d, "voice/1.mp3", b"1234")
        self.cards = [
            {"cau": 1, "type": 2, "question": "Q1", "audio": "voice/1.mp3", "giai_thich": "G1",
             "answers": [{"text": "a", "correct": False}, {"text": "b", "correct": True}]},
            {"cau": 2, "type": 2, "question": "Q2", "giai_thich": "G2",
             "answers": [{"text": "c", "correct": True}, {"text": "d", "correct": False}]},
        ]
        self.urls = {"voice/1.mp3": "https://u/1.mp3"}
        self.pays = [day.payload(c, self.d, self.urls) for c in self.cards]

    def tearDown(self):
        self.tmp.cleanup()

    def remote(self):
        r = remote_from(self.pays)
        r[0]["question_files"] = {"files": [{"file_name": "1.mp3", "url": "https://u/1.mp3"}]}
        return r

    def run_v(self, remote, sizes=None):
        return day.verify_deck(FakeClient(remote, sizes), 1, self.cards, self.pays, self.d)

    def test_dung_thi_khong_loi(self):
        self.assertEqual(self.run_v(self.remote(), {"https://u/1.mp3": 4}), [])

    def test_thieu_the(self):
        self.assertTrue(any("số thẻ" in e for e in self.run_v(self.remote()[:1])))

    def test_dap_an_dung_sai_lech(self):
        r = self.remote()
        r[1]["answers"][0]["is_correct"] = False
        self.assertTrue(any("đúng/sai" in e for e in self.run_v(r)))

    def test_cau_hoi_lech(self):
        r = self.remote()
        r[0]["question"] = "khác"
        self.assertTrue(any("câu hỏi lệch" in e for e in self.run_v(r)))

    def test_giai_thich_lech(self):
        r = self.remote()
        r[1]["explanation"] = {"text": "sai"}
        self.assertTrue(any("giải thích" in e for e in self.run_v(r)))

    def test_thieu_audio(self):
        r = self.remote()
        r[0]["question_files"] = {"files": []}
        self.assertTrue(any("tệp" in e for e in self.run_v(r)))

    def test_audio_sai_dung_luong(self):
        self.assertTrue(any("dung lượng" in e for e in self.run_v(self.remote(), {"https://u/1.mp3": 9})))

    def test_khong_doc_duoc_dung_luong_khong_duoc_coi_la_dat(self):
        self.assertTrue(any("không xác minh" in e for e in self.run_v(self.remote())))

    def test_id_trung(self):
        r = self.remote()
        r[1]["id"] = r[0]["id"]
        self.assertTrue(any("ID thẻ trùng" in e for e in self.run_v(r)))

    def test_sai_thu_tu_theo_order_index(self):
        r = self.remote()
        r[0]["order_index"], r[1]["order_index"] = 2, 1  # đảo thứ tự: thẻ 1 thành Q2
        self.assertTrue(self.run_v(r))


class TestPlan(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.d = self.tmp.name

    def tearDown(self):
        self.tmp.cleanup()

    def deck(self, key, name):
        json.dump({"deckName": name, "cards": []}, open(os.path.join(self.d, f"bo-the-{key}.json"), "w", encoding="utf-8"), ensure_ascii=False)

    def test_t1_mot_bai_khong_hau_to(self):
        self.deck("nghe", "[PBT-T1-0028] Đề tham khảo số 28 - Nghe - 한국어능력시험 TOPIK I")
        pl = day.plan("PBT-T1-0028", self.d)
        self.assertEqual(len(pl), 1)
        self.assertEqual(pl[0]["title"], "Đề luyện thi TOPIK I số 28 - 한국어능력시험 TOPIK I")
        self.assertEqual(pl[0]["attach"], ["dap-an.pdf", "script-nghe.pdf"])
        self.assertEqual(pl[0]["topic"], "TOPIK 1")

    def test_t2_hai_bai_hau_to_o_cuoi(self):
        self.deck("nghe", "[PBT-T2-0027] Đề tham khảo số 27 - Nghe - 한국어능력시험 TOPIK II 듣기 · 쓰기")
        self.deck("doc", "[PBT-T2-0027] Đề tham khảo số 27 - Đọc - 한국어능력시험 TOPIK II 읽기")
        pl = day.plan("PBT-T2-0027", self.d)
        self.assertEqual([p["title"] for p in pl], [
            "Đề luyện thi TOPIK II số 27 - 한국어능력시험 TOPIK II 듣기 · 쓰기 - Nghe + Viết",
            "Đề luyện thi TOPIK II số 27 - 한국어능력시험 TOPIK II 읽기 - Đọc"])
        self.assertEqual([p["topic"] for p in pl], ["TOPIK 2 - NGHE - VIẾT", "TOPIK 2 - ĐỌC"])
        self.assertEqual(pl[1]["attach"], ["dap-an-doc.pdf"])

    def test_tieu_de_khop_b10_lesson_title_khi_co_ouput_that(self):
        ouput = os.path.join(ROOT, "ouput", "Topik1", "PBT-T1-0028")
        if not os.path.isfile(os.path.join(ouput, "bo-the-nghe.json")):
            self.skipTest("không có ouput PBT-T1-0028")
        import subprocess
        try:
            exp = subprocess.run([sys.executable, os.path.join(ROOT, "skill", "scripts", "b10_lesson_title.py"), "PBT-T1-0028"],
                                 capture_output=True, text=True, timeout=60).stdout.strip()
        except Exception:
            self.skipTest("không chạy được b10_lesson_title.py")
        if not exp:
            self.skipTest("b10_lesson_title.py không in tiêu đề (thiếu pdftotext?)")
        self.assertEqual(day.plan("PBT-T1-0028", ouput)[0]["title"], exp)


class TestChongTrung(unittest.TestCase):
    def test_new_names_still_block_duplicate_upload(self):
        from exam_naming import deck_title
        with tempfile.TemporaryDirectory() as tmp:
            for key in ('nghe', 'doc'):
                with open(os.path.join(tmp, f'bo-the-{key}.json'), 'w') as f:
                    json.dump({'cards': []}, f)
            class C:
                def my_decks(self):
                    return [{'title': deck_title('PBT-T1-0030', 'nghe'), 'id': 1}]
            with mock.patch.object(day, 'exam_dir', return_value=tmp), mock.patch.object(day, 'plan', return_value=[]):
                with self.assertRaisesRegex(miwiz_api.ApiError, 'ĐÃ có'):
                    day.cmd_nap_mot(C(), 'PBT-T1-0030', False)

    def test_dung_khi_da_co_bo_the_tren_miwiz(self):
        class C:
            def my_decks(self):
                return [{"title": "[PBT-T1-0028] Đề tham khảo số 28 - Nghe - x", "id": 1}]

            def topics(self):
                return {}

        ouput = os.path.join(ROOT, "ouput", "Topik1", "PBT-T1-0028")
        if not os.path.isfile(os.path.join(ouput, "bo-the-nghe.json")):
            self.skipTest("không có ouput PBT-T1-0028")
        with self.assertRaises(miwiz_api.ApiError) as cm:
            day.cmd_nap_mot(C(), "PBT-T1-0028", False)
        self.assertIn("ĐÃ có", str(cm.exception))

    def test_thieu_bo_the_json_bao_cach_sinh(self):
        with tempfile.TemporaryDirectory() as tmp:
            os.makedirs(os.path.join(tmp, "Topik1", "PBT-T1-9999"))
            with mock.patch.object(day, "OUT", tmp):
                with self.assertRaises(miwiz_api.ApiError) as cm:
                    day.cmd_nap_mot(object(), "PBT-T1-9999", False)
            self.assertIn("b10_build_deck.py", str(cm.exception))


class TestTrialCleanup(unittest.TestCase):
    def test_chi_bao_dien_tap_dat_khi_xoa_ban_thu_thanh_cong(self):
        card = {"cau": 1, "type": 2, "question": "Q", "answers": [{"text": "A", "correct": True}]}

        class C:
            def __init__(self, fail, missing_thumbnail=False):
                self.fail = fail
                self.missing_thumbnail = missing_thumbnail
                self._up_cache = {}

            def my_decks(self):
                return []

            def upload(self, path):
                self.sizes = getattr(self, 'sizes', {})
                self.sizes['https://files/' + os.path.basename(path)] = os.path.getsize(path)
                return "https://files/" + os.path.basename(path)

            def head_size(self, url):
                return self.sizes[url]

            def ok(self, method, path, body=None, what=""):
                if path == "/api/v2/lessons":
                    self.l = dict(body)
                    return {"data": {"lesson_id": 1}}
                if path == "/api/v2/decks":
                    self.deck_body = dict(body)
                    return {"data": {"deck": {"id": 2}}}
                if path == '/api/deck/2':
                    return {'data': {'deck': self.deck_body}}
                if path.endswith("/cards"):
                    self.p = body
                    return {"data": {"flashcard": {"id": 3}}}
                if path.endswith("/decks"):
                    return {"data": {"decks": [{"id": 2}]}}
                raise AssertionError(path)

            def deck_cards(self, deck):
                return remote_from([self.p])

            def lesson(self, lid):
                result = dict(self.l)
                if self.missing_thumbnail:
                    result.pop('thumbnail2', None)
                return result

            def call(self, method, path, retries=0):
                return 200, {"success": True, "data": {"deleted": not self.fail}}

        pl = [{"id": "bai", "title": "test", "pdf": "de-thi.pdf", "attach": ["dap-an.pdf", "script-nghe.pdf"],
               "decks": [("nghe", 1)], "topic": "TOPIK 1", "desc": "test"}]
        with tempfile.TemporaryDirectory() as tmp:
            for name in ("de-thi.pdf", "dap-an.pdf", "script-nghe.pdf"):
                mkfile(tmp, name)
            for kind in ("nghe", "doc"):
                with open(os.path.join(tmp, f"bo-the-{kind}.json"), "w") as stream:
                    json.dump({"deckName": kind, "cards": [card]}, stream)
            state = os.path.join(tmp, "state")
            with mock.patch.object(day, "exam_dir", return_value=tmp), mock.patch.object(day, "plan", return_value=pl), \
                 mock.patch.object(day, "STATE", state):
                with self.assertRaisesRegex(miwiz_api.ApiError, "CHƯA xóa"):
                    day.cmd_nap_mot(C(True), "PBT-T1-9999", True)
                self.assertFalse(os.path.exists(os.path.join(state, "PBT-T1-9999-thu.json")))
                rec = day.cmd_nap_mot(C(False), "PBT-T1-9999", True)
                self.assertTrue(rec["cleanup_verified"])
                self.assertEqual(rec["so_the"], {"nghe": 1})
                self.assertTrue(os.path.isfile(os.path.join(state, "PBT-T1-9999-thu.json")))
                with self.assertRaisesRegex(miwiz_api.ApiError, 'thumbnail'):
                    day.cmd_nap_mot(C(False, missing_thumbnail=True), 'PBT-T1-9999', True)


class TestClient(unittest.TestCase):
    def test_post_tao_noi_dung_khong_tu_gui_lai_khi_timeout(self):
        c = miwiz_api.Client()
        c.token = "test"
        with mock.patch.object(miwiz_api.urllib.request, "urlopen", side_effect=TimeoutError) as op:
            with self.assertRaises(miwiz_api.ApiError):
                c.ok("POST", "/api/v2/lessons", {"name": "test"})
        self.assertEqual(op.call_count, 1)

    def test_creds_chi_lay_hai_khoa_tu_tep(self):
        with tempfile.TemporaryDirectory() as tmp:
            p = os.path.join(tmp, ".env")
            open(p, "w").write("MIWIZ_USER=a@b.c\nMIWIZ_PASS='mat khau'\nKHAC=khong\nBASE_URL_LOGIN=x\n")
            with mock.patch.dict(os.environ, {"DOTENV_CONFIG_PATH": p}, clear=False):
                os.environ.pop("MIWIZ_USER", None)
                os.environ.pop("MIWIZ_PASS", None)
                c = miwiz_api.Client._creds()
        self.assertEqual(c, {"MIWIZ_USER": "a@b.c", "MIWIZ_PASS": "mat khau"})

    def test_chi_cho_phep_host_prod_va_dev(self):
        self.assertEqual(set(miwiz_api.BASES), {"prod", "dev"})
        self.assertTrue(all(v.startswith("https://") for v in miwiz_api.BASES.values()))

    def test_call_khong_dat_content_type_khi_khong_co_body(self):
        seen = {}

        class Resp:
            status = 200

            def read(self):
                return b'{"success":true}'

            def __enter__(self):
                return self

            def __exit__(self, *a):
                return False

        def fake_open(req, timeout=0):
            seen["h"] = {k.lower(): v for k, v in req.header_items()}
            return Resp()

        c = miwiz_api.Client("dev")
        c.token = "t"
        with mock.patch("urllib.request.urlopen", fake_open):
            c.call("DELETE", "/api/v2/decks/1")
            self.assertNotIn("content-type", seen["h"])
            self.assertEqual(seen["h"]["user-agent"], miwiz_api.UA)
            c.call("POST", "/api/v2/decks", {"a": 1})
            self.assertEqual(seen["h"]["content-type"], "application/json")


class TestUniqueUploadTargets(unittest.TestCase):
    def test_duplicate_signed_url_is_never_uploaded_twice(self):
        client = miwiz_api.Client()
        def policy(name):
            return {"get_url": "https://storage.invalid/" + name,
                    "url": "https://upload.invalid/", "fields": {"key": name}}
        response = mock.MagicMock()
        response.__enter__.return_value.status = 204
        with tempfile.TemporaryDirectory() as directory:
            first = mkfile(directory, "a.png", b"first")
            second = mkfile(directory, "b.png", b"second")
            with mock.patch.object(client, "ok", side_effect=[policy("one"), policy("one"), policy("two")]) as signed, mock.patch("urllib.request.urlopen", return_value=response) as upload, mock.patch("time.sleep"):
                self.assertEqual(client.upload(first), "https://storage.invalid/one")
                self.assertEqual(client.upload(second), "https://storage.invalid/two")
                self.assertEqual(signed.call_count, 3)
                self.assertEqual(upload.call_count, 2)
                self.assertIn(b'name="key"\r\n\r\ntwo', upload.call_args.args[0].data)


if __name__ == "__main__":
    unittest.main()
