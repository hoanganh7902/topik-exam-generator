"""Permission entry point: reject arbitrary commands, IDs, messages and false completion."""
import importlib.util
import json
from pathlib import Path
import tempfile
from types import SimpleNamespace
import unittest
from unittest.mock import patch

SOURCE = Path(__file__).resolve().parents[1] / "skill/miwiz/scheduled_runner.py"
SPEC = importlib.util.spec_from_file_location("scheduled_runner", SOURCE)
runner = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(runner)


class ScheduledRunnerTests(unittest.TestCase):
    def test_existing_run_thumbnails_validate_all_targets_before_any_mutation(self):
        import sys
        sys.path.insert(0, str(SOURCE.parent / 'api'))
        from complete_run_deck_thumbnails import complete
        rec = {'ma': 'PBT-T1-0099', 'so_the': {'nghe': 30, 'doc': 40},
               'bo_the': {'nghe': 10, 'doc': 11}, 'bai': {'bai': 20}}
        rows = {10: {'id': 10, 'title': '[PBT-T1-0099] Exam - Nghe - TOPIK I', 'lesson_id': 20, 'flashcard_count': 30},
                11: {'id': 11, 'title': '[PBT-T1-0001] Other - Đọc - TOPIK I', 'lesson_id': 20, 'flashcard_count': 40}}
        from unittest.mock import Mock
        client = Mock()
        client.ok.side_effect = lambda method, url: {'data': {'deck': rows[int(url.rsplit('/', 1)[1])]}}
        with self.assertRaisesRegex(RuntimeError, 'identity'):
            complete('PBT-T1-0099', rec, Path('.'), client)
        client.upload.assert_not_called()
        self.assertEqual([call.args[0] for call in client.ok.call_args_list], ['GET', 'GET'])

    def test_existing_run_thumbnails_only_patch_thumbnail_and_retry_reuses_urls(self):
        import sys
        sys.path.insert(0, str(SOURCE.parent / 'api'))
        import complete_run_deck_thumbnails as helper
        rec = {'ma': 'PBT-T1-0099', 'so_the': {'nghe': 30, 'doc': 40},
               'bo_the': {'nghe': 10, 'doc': 11}, 'bai': {'bai': 20}}
        rows = {10: {'id': 10, 'title': '[PBT-T1-0099] Exam - Nghe - TOPIK I', 'lesson_id': 20, 'flashcard_count': 30},
                11: {'id': 11, 'title': '[PBT-T1-0099] Exam - Đọc - TOPIK I', 'lesson_id': 20, 'flashcard_count': 40}}
        writes, uploads = [], []
        def request(method, url, body=None):
            deck = rows[int(url.rsplit('/', 1)[1])]
            if method == 'PATCH':
                self.assertEqual(set(body), {'thumbnail'})
                writes.append((url, body)); deck.update(body)
            elif method != 'GET':
                raise AssertionError('No deck/card creation is allowed')
            return {'data': {'deck': dict(deck)}}
        def upload(path):
            uploads.append(path); return 'https://example.test/' + str(len(uploads))
        client = SimpleNamespace(ok=request, upload=upload, head_size=lambda _: 3)
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp) / 'thumb.png'; path.write_bytes(b'png')
            with patch.object(helper, 'render_deck', return_value=path):
                helper.complete('PBT-T1-0099', rec, Path(temp), client)
                helper.complete('PBT-T1-0099', rec, Path(temp), client)
        self.assertEqual(len(uploads), 2)
        self.assertEqual(len(writes), 2)
        self.assertTrue(rec['deck_thumbnails_verified'])

    def test_part_checks_keep_authors_separate_and_enforce_question_scope(self):
        with tempfile.TemporaryDirectory() as temp, patch.object(runner, "ROOT", Path(temp)), patch.object(runner, "call") as invoke:
            source = Path(temp) / "exams/pbt/PBT-T2-0054"
            (source / "parts").mkdir(parents=True)
            (source / "khung.tsv").write_text("frame")
            (source / "parts/nghe-a.md").write_text("## Nhóm 1–2\n**Câu lệnh:** instruction\nmy draft")
            runner.part_check("PBT-T2-0054", "nghe-a", {}, "1-2")
            self.assertFalse((source / "de-nhap.md").exists())
            scratch = Path(temp) / ".runtime/part-checks/PBT-T2-0054/nghe-a/PBT-T2-0054/de-nhap.md"
            self.assertTrue(scratch.read_text().startswith("# PHẦN NGHE"))
            invoke.assert_called_once()
            (source / "parts/nghe-a.md").write_text("## Nhóm 1–2\n**Câu lệnh:** instruction\n[VOICE | câu 1]\n남자 : 안녕하세요.\n")
            with self.assertRaisesRegex(ValueError, "code fence"):
                runner.part_check("PBT-T2-0054", "nghe-a", {}, "1-2")
            invoke.assert_called_once()
            for scope in ("31", "1;id", "../../x", "2-1"):
                with self.assertRaises(ValueError):
                    runner.part_check("PBT-T2-0054", "nghe-a", {}, scope)

    def test_agent_plan_and_task_use_fixed_local_paths_without_media_or_network(self):
        import sys
        sys.path.insert(0, str(SOURCE.parents[2] / "skill/scripts"))
        import agent_runtime as agents
        from test_agent_runtime import inventory
        agents_task = agents.task
        with tempfile.TemporaryDirectory() as temp, patch.object(runner, "ROOT", Path(temp)), \
             patch.object(runner, "environment", side_effect=AssertionError("no media runtime")), \
             patch.object(runner, "notify", side_effect=AssertionError("no telegram")):
            directory = Path(temp) / "skill/miwiz/automation/outputs/agent-runs/probe"
            agents.write(directory / "runtime.json", inventory())
            with patch.object(runner.sys, "argv", ["runner", "agents", "codex", "probe"]):
                runner.main()
            plan = agents.read(directory / "plan.json")
            self.assertEqual(plan["status"], "inventory_checked")
            instruction = Path(temp) / "exams/pbt/PBT-T2-0054/vong1/luot/giai-mu.md"
            instruction.parent.mkdir(parents=True)
            instruction.write_text("Blind test only")
            with patch.object(runner.sys, "argv", ["runner", "agent-task", "probe", "PBT-T2-0054", "giai-mu"]), \
                 patch.object(agents, "task", side_effect=lambda p, r, e, part: agents_task(p, r, e, part, root=Path(temp))):
                runner.main()
            got = agents.read(directory / "tasks/PBT-T2-0054-giai-mu.json")
            self.assertEqual(got["arguments"]["fork_turns"], "none")
            self.assertEqual(got["model"], "gpt-5.6-sol")
            agents.write(directory / "runtime.json", {})
            with patch.object(runner.sys, "argv", ["runner", "agents", "codex", "probe"]), self.assertRaises(ValueError):
                runner.main()
            self.assertEqual(agents.read(directory / "plan.json")["status"], "blocked")

    def test_telegram_status_only_reads_configured_recipient(self):
        calls = []
        def api(token, method, **payload):
            calls.append((method, payload))
            return {"username": "miwiz_topik_notify_bot"} if method == "getMe" else {"id": 123, "type": "private", "username": "recipient"}
        module = SimpleNamespace(config=lambda: {"bot_username": "miwiz_topik_notify_bot", "chat_id": 123},
                                 read_token=lambda _: "test-only", api=api)
        spec = SimpleNamespace(loader=SimpleNamespace(exec_module=lambda _: None))
        with patch.object(runner.importlib.util, "spec_from_file_location", return_value=spec), \
             patch.object(runner.importlib.util, "module_from_spec", return_value=module):
            result = runner.telegram_status()
        self.assertTrue(result["configured_chat_matches"])
        self.assertEqual(calls, [("getMe", {}), ("getChat", {"chat_id": 123})])

    def test_rejected_scene_rebuilds_pdf_and_checks_without_upload(self):
        native = {"PYTHONPATH": "native"}
        with tempfile.TemporaryDirectory() as temp, patch.object(runner, "STATE", Path(temp) / "state"), \
             patch.object(runner, "ROOT", Path(temp)), \
             patch.object(runner, "prerequisites") as gate, patch.object(runner, "call") as invoke:
            source = Path(temp) / "exams/pbt/PBT-T1-0069/de-nhap.md"
            source.parent.mkdir(parents=True)
            source.write_text("[HÌNH | câu 15 | loại A | tệp 15_1.png | 715x475 px]\n")
            runner.media_command("PBT-T1-0069", native, ["15_1.png"])
            gate.assert_called_once_with("PBT-T1-0069")
            self.assertEqual(len(invoke.call_args_list), 2)
            scene, rebuild = invoke.call_args_list
            self.assertEqual(scene.args, (runner.ROOT / "skill/scripts/b7_make_scene_images.py",
                                         ["PBT-T1-0069", "--tep", "15_1.png"], native))
            self.assertEqual(rebuild.args, (runner.ROOT / "skill/scripts/pipeline.py",
                                           ["PBT-T1-0069", "--khong-len-miwiz", "--lam-lai", "--chi",
                                            "b8_pdf,b9_check,b10_export"], native))

    def test_scene_repair_supports_declared_ad_names_only(self):
        with tempfile.TemporaryDirectory() as temp, patch.object(runner, "STATE", Path(temp) / "state"), \
             patch.object(runner, "ROOT", Path(temp)), \
             patch.object(runner, "prerequisites"), patch.object(runner, "call") as invoke:
            source = Path(temp) / "exams/pbt/PBT-T2-0056/de-nhap.md"
            source.parent.mkdir(parents=True)
            source.write_text("[HÌNH | câu 59 | loại B | tệp 59_ad.png | 1654x886 px]\n"
                              "[HÌNH | câu 53 | loại E | tệp 53_chart.png | 1654x945 px]\n")
            for name in ("59_other.png", "53_chart.png", "1_1.png"):
                with self.assertRaises(ValueError):
                    runner.media_command("PBT-T2-0056", {}, [name])
            invoke.assert_not_called()
            runner.media_command("PBT-T2-0056", {}, ["59_ad.png"])
            self.assertEqual(invoke.call_args_list[0].args[1], ["PBT-T2-0056", "--tep", "59_ad.png"])

    def test_pdf_rebuild_keeps_media_and_refuses_published_exam(self):
        with tempfile.TemporaryDirectory() as temp, patch.object(runner, "STATE", Path(temp)), \
             patch.object(runner, "prerequisites") as gate, patch.object(runner, "call") as invoke:
            runner.media_command("PBT-T1-0071", {}, rebuild_pdf=True)
            gate.assert_called_once_with("PBT-T1-0071")
            invoke.assert_called_once_with(runner.ROOT / "skill/scripts/pipeline.py",
                ["PBT-T1-0071", "--khong-len-miwiz", "--lam-lai", "--chi", "b8_pdf,b9_check,b10_export"], {})
            invoke.reset_mock()
            (Path(temp) / "PBT-T1-0071.json").write_text("{}")
            with self.assertRaises(RuntimeError):
                runner.media_command("PBT-T1-0071", {}, rebuild_pdf=True)
            invoke.assert_not_called()

    def test_scene_repair_rejects_paths_shell_and_duplicates(self):
        with patch.object(runner, "prerequisites"), patch.object(runner, "call") as invoke:
            for files in (["../15_1.png"], ["/tmp/15_1.png"], ["15_1.png;id"], ["15_1.png"] * 2):
                with self.assertRaises(ValueError):
                    runner.media_command("PBT-T1-0069", {}, files)
            invoke.assert_not_called()

    def test_text_repair_only_accepts_existing_text_images_and_rebuilds_without_upload(self):
        with tempfile.TemporaryDirectory() as temp, patch.object(runner, "ROOT", Path(temp)), \
             patch.object(runner, "STATE", Path(temp) / "state"), \
             patch.object(runner, "prerequisites"), patch.object(runner, "call") as invoke:
            source = Path(temp) / "exams/pbt/PBT-T2-0054/de-nhap.md"
            source.parent.mkdir(parents=True)
            source.write_text("[HÌNH | câu 51 | loại D | tệp 51_email.png | 1654x945 px]\n"
                              "[HÌNH | câu 3 | loại E | tệp 3_1.png | 715x477 px]\n")
            for scope in ([3], [1], [51, 51], ["51;id"]):
                with self.assertRaises(ValueError):
                    runner.media_command("PBT-T2-0054", {}, text_questions=scope)
            invoke.assert_not_called()
            runner.media_command("PBT-T2-0054", {}, text_questions=[51])
            self.assertEqual(invoke.call_args_list[0].args[1], ["PBT-T2-0054", "--cau", "51"])
            self.assertEqual(invoke.call_args_list[1].args[1], ["PBT-T2-0054", "--khong-len-miwiz", "--lam-lai", "--chi", "b8_pdf,b9_check,b10_export"])
            (Path(temp) / "state").mkdir()
            (Path(temp) / "state/PBT-T2-0054.json").write_text("{}")
            with self.assertRaisesRegex(RuntimeError, "đã đăng"):
                runner.media_command("PBT-T2-0054", {}, text_questions=[51])
            self.assertEqual(invoke.call_count, 2)

    def test_chart_repair_is_scoped_and_cannot_upload_or_mutate_published_exam(self):
        with tempfile.TemporaryDirectory() as temp, patch.object(runner, "ROOT", Path(temp)), \
             patch.object(runner, "STATE", Path(temp) / "state"), \
             patch.object(runner, "prerequisites"), patch.object(runner, "call") as invoke:
            source = Path(temp) / "exams/pbt/PBT-T2-0099/de-nhap.md"
            source.parent.mkdir(parents=True)
            source.write_text("[HÌNH | câu 53 | loại E | tệp 53_chart.png | 1000x620 px]\n"
                              "[HÌNH | câu 51 | loại D | tệp 51_email.png | 1000x760 px]\n")
            for scope in ([51], [1], [53, 53], ["53;id"], [True]):
                with self.assertRaises(ValueError):
                    runner.media_command("PBT-T2-0099", {}, chart_questions=scope)
            with self.assertRaises(ValueError):
                runner.media_command("PBT-T2-0099", {}, text_questions=[51], chart_questions=[53])
            invoke.assert_not_called()
            runner.media_command("PBT-T2-0099", {}, chart_questions=[53])
            self.assertEqual(invoke.call_args_list[0].args[0].name, "b7_make_chart_images.py")
            self.assertEqual(invoke.call_args_list[0].args[1], ["PBT-T2-0099", "--cau", "53"])
            self.assertEqual(invoke.call_args_list[1].args[1], ["PBT-T2-0099", "--khong-len-miwiz", "--lam-lai", "--chi", "b8_pdf,b9_check,b10_export"])
            (Path(temp) / "state").mkdir()
            (Path(temp) / "state/PBT-T2-0099.json").write_text("{}")
            with self.assertRaisesRegex(RuntimeError, "đã đăng"):
                runner.media_command("PBT-T2-0099", {}, chart_questions=[53])
            self.assertEqual(invoke.call_count, 2)

    def test_scene_repair_cannot_mutate_published_exam(self):
        with tempfile.TemporaryDirectory() as temp, patch.object(runner, "STATE", Path(temp)), \
             patch.object(runner, "prerequisites"), patch.object(runner, "call") as invoke:
            (Path(temp) / "PBT-T1-0069.json").write_text("{}")
            with self.assertRaisesRegex(RuntimeError, "đã đăng"):
                runner.media_command("PBT-T1-0069", {}, ["15_1.png"])
            invoke.assert_not_called()

    def test_scene_repair_requires_content_pass(self):
        with patch.object(runner, "prerequisites", side_effect=RuntimeError("not passed")), \
             patch.object(runner, "call") as invoke:
            with self.assertRaises(RuntimeError):
                runner.media_command("PBT-T1-0069", {}, ["15_1.png"])
            invoke.assert_not_called()

    def test_draft_checks_use_native_environment_without_publish_gate(self):
        native = {"PYTHONPATH": str(runner.RUNTIME / "lib")}
        cases = [
            ("check", "1-4", None, "b5_check_structure.py", ["PBT-T1-0066", "--cau", "1-4"]),
            ("scripts", "all", None, "b4_gen_scripts.py", ["PBT-T1-0066"]),
            ("grammar", "all", None, "b5_check_grammar.py", ["PBT-T1-0066"]),
            ("extra", "all", None, "b5_check_extra.py", ["PBT-T1-0066"]),
            ("similar", "all", None, "b5_check_similar.py", ["PBT-T1-0066"]),
            ("topics", "all", None, "b5_check_chu_de.py", ["PBT-T1-0066"]),
            ("audit", "all", None, "b5_run_evals.py", ["PBT-T1-0066", "--lai-tang1"]),
            ("evals", "all", "chuan-bi", "b5_round.py", ["chuan-bi", "PBT-T1-0066"]),
            ("evals", "all", "gom", "b5_round.py", ["gom", "PBT-T1-0066"]),
            ("evals", "all", "gom-lai", "b5_round.py", ["gom", "PBT-T1-0066", "--lai-gom"]),
            ("evals", "all", "giai-lai", "b5_round.py", ["chuan-bi", "PBT-T1-0066", "--giai-lai-tat-ca"]),
            ("evals", "all", "chuan-bi-lai", "b5_round.py", ["chuan-bi", "PBT-T1-0066", "--bo-qua-chua-gom"]),
        ]
        for action, scope, phase, script, arguments in cases:
            with self.subTest(action=action, phase=phase), patch.object(runner, "call") as invoke:
                runner.draft_command(action, "PBT-T1-0066", native, scope, phase)
                invoke.assert_called_once_with(runner.ROOT / "skill/scripts" / script, arguments, native)

    def test_draft_checks_reject_arbitrary_execution(self):
        with patch.object(runner, "call") as invoke:
            for action, scope, phase in (("check", "../all", None), ("check", "1;id", None),
                                         ("evals", "all", "../script"), ("publish", "all", None)):
                with self.assertRaises(ValueError):
                    runner.draft_command(action, "PBT-T1-0066", {}, scope, phase)
            invoke.assert_not_called()

    def test_cli_evals_runs_before_media_prerequisites_with_native_runtime(self):
        native = {"PYTHONPATH": str(runner.RUNTIME / "lib")}
        with patch.object(runner.sys, "argv", ["runner", "evals", "chuan-bi", "PBT-T1-0066"]), \
             patch.object(runner, "environment", return_value=native), \
             patch.object(runner, "call") as invoke, \
             patch.object(runner, "prerequisites", side_effect=AssertionError("draft must not require prior pass")):
            runner.main()
            invoke.assert_called_once_with(runner.ROOT / "skill/scripts/b5_round.py", ["chuan-bi", "PBT-T1-0066"], native)

    def test_pdf_tests_use_fixed_native_command(self):
        native = {"PYTHONPATH": str(runner.RUNTIME / "lib")}
        with patch.object(runner.sys, "argv", ["runner", "test", "pdf"]), \
             patch.object(runner, "environment", return_value=native), \
             patch.object(runner.subprocess, "run") as invoke:
            runner.main()
            command = invoke.call_args.args[0]
            self.assertEqual(command[0], runner.PYTHON)
            self.assertEqual(command[-2:], ["-k", "TestBuildPdf"])
            self.assertEqual(invoke.call_args.kwargs["env"], native)

    def test_reject_paths_and_shell_in_exam_and_run_ids(self):
        for value in ("../PBT-T1-0055", "PBT-T3-0055", "PBT-T1-0055;id", "PBT-T1-0055/other"):
            with self.assertRaises(Exception):
                runner.exam(value)
        for value in ("../x", "a/b", "x;id", "", "x" * 91):
            with self.assertRaises(Exception):
                runner.run_id(value)
        self.assertEqual(runner.exam("PBT-T2-0044"), "PBT-T2-0044")

    def test_no_false_completion_or_external_urls(self):
        with tempfile.TemporaryDirectory() as temp, patch.object(runner, "STATE", Path(temp)):
            target = Path(temp) / "PBT-T1-0055.json"
            rec = {"so_the": {"nghe": 30, "doc": 39}, "url": {"bai": "https://miwiz.net/lesson/1"}}
            target.write_text(json.dumps(rec))
            with self.assertRaisesRegex(RuntimeError, "số thẻ"):
                runner.local_result("PBT-T1-0055")
            rec["so_the"]["doc"] = 40
            rec["url"]["bai"] = "https://example.com/private"
            target.write_text(json.dumps(rec))
            with self.assertRaisesRegex(RuntimeError, "URL"):
                runner.local_result("PBT-T1-0055")
            rec["url"]["bai"] = "https://miwiz.net/lesson/1"
            target.write_text(json.dumps(rec))
            self.assertEqual(runner.local_result("PBT-T1-0055"), rec)
            rec.pop("so_the")
            target.write_text(json.dumps(rec))
            with self.assertRaises(RuntimeError):
                runner.local_result("PBT-T1-0055")
            self.assertEqual(runner.local_result("PBT-T1-0055", allow_legacy=True), rec)

    def test_blocks_unreviewed_content(self):
        with tempfile.TemporaryDirectory() as temp, patch.object(runner, "ROOT", Path(temp)):
            folder = Path(temp) / "exams/pbt/PBT-T1-0055"
            folder.mkdir(parents=True)
            report = folder / "bao-cao-vong1.md"
            report.write_text("## Kết luận: CHƯA ĐẠT EVALS VÒNG 1")
            with self.assertRaises(RuntimeError):
                runner.prerequisites("PBT-T1-0055")
            report.write_text("## Kết luận: ĐẠT EVALS VÒNG 1")
            runner.prerequisites("PBT-T1-0055")

    def test_notification_scope_checked_before_token_access(self):
        for level, codes in (("1", []), ("1", ["PBT-T2-0044"]), ("1", ["PBT-T1-0055"] * 2)):
            with self.assertRaises(RuntimeError):
                runner.notify(level, "start", "run-1", codes)

    def test_complete_requires_full_verification_before_token_access(self):
        with tempfile.TemporaryDirectory() as temp, patch.object(runner, "STATE", Path(temp)), \
             patch.object(runner, "RECEIPTS", Path(temp) / "notices"), \
             patch.object(runner, "local_result", return_value={"so_the": {"nghe": 30, "doc": 40}, "bai": {"bai": 1}}):
            with self.assertRaises(FileNotFoundError):
                runner.notify("1", "complete", "new-run", ["PBT-T1-0055"])

    def test_full_verification_checks_topic_and_pdf_metadata(self):
        with tempfile.TemporaryDirectory() as temp:
            directory = Path(temp)
            for name in ("de.pdf", "da.pdf"):
                (directory / name).write_bytes(b"x")
            (directory / 'PBT-T1-0055-t1.png').write_bytes(b'x')
            (directory / 'PBT-T1-0055-deck-nghe.png').write_bytes(b'x')
            rec = {"bai": {"bai": 1}, "bo_the": {"nghe": 2}, 'thumbnails': {'bai': 'thumb'}, 'deck_thumbnails': {'nghe': 'deckthumb'}}
            remote = {"price": 5, "audience": "public", "topic_id": 5, "type": "file", "file_name": "de.pdf", "content": "file",
                      "attachments": [{"file_name": "da.pdf", "file_path": "file"}], 'thumbnail2': ['thumb']}
            client = SimpleNamespace(login=lambda: None, topics=lambda: {"TOPIK 1": 5}, lesson=lambda _: remote,
                                     head_size=lambda _: 1, ok=lambda *a, **kw: {'data': {'deck': {'thumbnail': 'deckthumb'}}} if a[1] == '/api/deck/2' else {"data": {"decks": [{"id": 2}]}},
                                     deck_cards=lambda _: [{"id": 1, "order_index": 1}])
            upload = SimpleNamespace(Client=lambda: client, exam_dir=lambda _: str(directory),
                                     plan=lambda *_: [{"id": "bai", "topic": "TOPIK 1", "pdf": "de.pdf", "attach": ["da.pdf"], "decks": [("nghe", 1)]}],
                                     load_deck=lambda *_: {"cards": [{}]}, payload=lambda *_: {}, verify_deck=lambda *_: [])
            spec = SimpleNamespace(loader=SimpleNamespace(exec_module=lambda _: None))
            with patch.object(runner, "local_result", return_value=rec), patch.object(runner, "STATE", directory), \
                 patch.object(runner.importlib.util, "spec_from_file_location", return_value=spec), \
                 patch.object(runner.importlib.util, "module_from_spec", return_value=upload):
                proof = runner.verify_full("PBT-T1-0055")
                self.assertEqual(proof["result"], "PASS")
                remote['thumbnail2'] = ['']
                with self.assertRaisesRegex(RuntimeError, 'Thumbnail'):
                    runner.verify_full('PBT-T1-0055')
                remote['thumbnail2'] = ['thumb']
                remote["topic_id"] = 6
                with self.assertRaisesRegex(RuntimeError, "chủ đề"):
                    runner.verify_full("PBT-T1-0055")
                remote["topic_id"] = 5
                remote["file_name"] = "other.pdf"
                with self.assertRaisesRegex(RuntimeError, "PDF"):
                    runner.verify_full("PBT-T1-0055")


class PartCheckT1Tests(unittest.TestCase):
    """part-check cho TOPIK I: J1 sớm mỗi lượt; --final chặn cảnh báo ngữ pháp B5 và đáp án đã dùng (có ngoại lệ kèm lý do)."""
    DRAFT = ("## Nhóm 1–2\n\n**Câu lệnh:** x\n\n### câu 1 (4점; dễ; đáp án ①)\n\n```\n[VOICE | câu 1]\n가 : 안녕\n```\n\n① a   ② b   ③ c   ④ d\n\n"
             "Nhiễu: A2\nGiải thích: A2\n")
    B5 = "## CẢNH BÁO (mẫu chưa được dạy ở cấp 1–2)\n\n- câu 25: mẫu 'ᆫ+분' xuất hiện đầu ở quyển 3 (> 2): …신청한 분…\n"
    SACH = "## CẢNH BÁO (mẫu chưa được dạy ở cấp 1–2)\n\n(không có)\n"
    DA_DUNG_CB = 'PBT-T1-9990 nghe: 30 câu\nCẢNH BÁO câu 8 (nhóm 7-10): đáp án đúng "세탁소" đã dùng ở 3 đề: PBT-T1-0001\n'

    def chay(self, code, part, scope="all", final=False, bao_cao=None, report=None, da_dung=(0, "Không có đáp án nào trùng nhiều đề."),
             bo_bao_cao=False, dinh_dang=None):
        calls, infos, lay = [], [], []
        with tempfile.TemporaryDirectory() as tmp:
            d = Path(tmp) / "exams/pbt" / code
            (d / "parts").mkdir(parents=True)
            (d / "khung.tsv").write_text("so_cau\tky_nang\n1\tNghe\n", encoding="utf-8")
            (d / "parts" / (part + ".md")).write_text(self.DRAFT, encoding="utf-8")
            if report is not None:
                (d / "parts" / (part + "-report.json")).write_text(json.dumps(report, ensure_ascii=False), encoding="utf-8")
            if not bo_bao_cao:
                bc = Path(tmp) / ".runtime/part-checks" / code / part / code
                bc.mkdir(parents=True)
                (bc / "bao-cao-ngu-phap.md").write_text(bao_cao if bao_cao is not None else self.SACH, encoding="utf-8")

            def gia_lay(script, args, env):
                lay.append((Path(script).name, list(args)))
                return da_dung
            im_lang = patch.object(runner, "chay_im_lang", lambda script, args, env: (1, dinh_dang)) if dinh_dang is not None \
                else patch.object(runner, "chay_im_lang", lambda script, args, env: (0, "Kiểm riêng: 0 lỗi"))
            with im_lang, patch.object(runner, "ROOT", Path(tmp)), \
                    patch.object(runner, "call", lambda script, args, env: calls.append((Path(script).name, list(args)))), \
                    patch.object(runner, "call_info", lambda script, args, env: infos.append((Path(script).name, list(args)))), \
                    patch.object(runner, "lay_dau_ra", gia_lay):
                runner.part_check(code, part, {}, scope, final)
        return calls, infos, lay

    def test_phan_t1_hop_le_va_pham_vi_mac_dinh(self):
        calls, infos, lay = self.chay("PBT-T1-9990", "nghe")
        self.assertEqual(calls[0][0], "b5_check_structure.py")
        self.assertEqual(calls[0][1][calls[0][1].index("--cau") + 1], "1-30")
        self.assertEqual((infos, lay), ([], []))
        calls, _, _ = self.chay("PBT-T1-9990", "doc", "31-33")
        self.assertEqual(calls[0][1][calls[0][1].index("--cau") + 1], "31-33")

    def test_moi_luot_t1_chay_j1_som_con_t2_thi_khong(self):
        calls, _, _ = self.chay("PBT-T1-9990", "nghe")
        # phần nghe T1 còn chạy khuôn đề thật D10 (2026-12-18) trên đúng khoảng câu vừa ghi
        self.assertEqual([n for n, _ in calls], ["b5_check_structure.py", "b5_check_nghe_t1.py", "b5_check_part.py"])
        self.assertEqual(calls[1][1][-2:], ["--cau", "1-30"])
        self.assertEqual(calls[2][1], ["PBT-T1-9990", "nghe"])
        calls, _, _ = self.chay("PBT-T1-9990", "doc", "31-33")
        self.assertNotIn("b5_check_nghe_t1.py", [n for n, _ in calls])
        self.assertIn("b5_check_doc_t1.py", [n for n, _ in calls])        # D11 (2026-12-18)
        self.assertEqual([c for n, c in calls if n == "b5_check_doc_t1.py"][0][-2:], ["--cau", "31-33"])
        calls, _, _ = self.chay("PBT-T2-9990", "doc-a")
        self.assertNotIn("b5_check_doc_t1.py", [n for n, _ in calls])
        calls, _, _ = self.chay("PBT-T2-9990", "doc-a")
        self.assertEqual([n for n, _ in calls], ["b5_check_structure.py"])

    def test_pham_vi_ngoai_phan_bi_tu_choi(self):
        with self.assertRaisesRegex(ValueError, "ngoài phần"):
            self.chay("PBT-T1-9990", "nghe", "29-31")

    def test_ten_phan_t2_khong_dung_cho_t1_va_nguoc_lai(self):
        with self.assertRaises(ValueError):
            self.chay("PBT-T1-9990", "nghe-a")
        with self.assertRaises(ValueError):
            self.chay("PBT-T2-9990", "nghe")

    def test_final_t1_dat_khi_sach(self):
        calls, infos, lay = self.chay("PBT-T1-9990", "nghe", final=True)
        names = [n for n, _ in calls]
        self.assertIn("b5_check_grammar.py", names)
        self.assertEqual(names.count("b5_check_part.py"), 1)         # J1 một lần ở --final
        self.assertNotIn("b5_check_mo_ho.py", names)
        self.assertEqual(lay, [("b1_da_dung.py", ["kiem", "PBT-T1-9990", "nghe"])])
        self.assertEqual([n for n, _ in infos], ["b5_check_chu_de.py"])
        self.assertIn("--so-de", infos[0][1])

    def test_final_t1_chan_canh_bao_ngu_phap_chua_xu_ly(self):
        with self.assertRaisesRegex(RuntimeError, "câu 25 mẫu 'ᆫ\\+분' \\(quyển 3\\)|câu 25"):
            self.chay("PBT-T1-9990", "nghe", final=True, bao_cao=self.B5)

    def test_final_t1_ngoai_le_ngu_phap_co_ly_do_thi_qua(self):
        report = {"ngoai_le_ngu_phap": [{"cau": 25, "mau": "ᆫ+분", "ly_do": "mẫu thuộc cấp 1–2, máy ghép nhầm"}]}
        self.chay("PBT-T1-9990", "nghe", final=True, bao_cao=self.B5, report=report)

    def test_ngoai_le_thieu_ly_do_hoac_sai_mau_van_chan(self):
        for report in ({"ngoai_le_ngu_phap": [{"cau": 25, "mau": "ᆫ+분", "ly_do": "ngắn"}]},
                       {"ngoai_le_ngu_phap": [{"cau": 25, "mau": "mẫu khác", "ly_do": "lý do đủ dài để qua"}]},
                       {"ngoai_le_ngu_phap": [{"cau": "25", "mau": "ᆫ+분", "ly_do": "lý do đủ dài để qua"}]}):
            with self.subTest(report=report), self.assertRaisesRegex(RuntimeError, "ngoại lệ"):
                self.chay("PBT-T1-9990", "nghe", final=True, bao_cao=self.B5, report=report)

    def test_ngoai_le_toi_da_sau_cai(self):
        bao_cao = "".join(f"- câu {n}: mẫu 'p{n}' xuất hiện đầu ở quyển 3 (> 2): x\n" for n in range(1, 9))
        report = {"ngoai_le_ngu_phap": [{"cau": n, "mau": f"p{n}", "ly_do": "lý do đủ dài để qua"} for n in range(1, 9)]}
        with self.assertRaisesRegex(RuntimeError, "câu 7 mẫu 'p7'.*câu 8 mẫu 'p8'"):
            self.chay("PBT-T1-9990", "nghe", final=True, bao_cao=bao_cao, report=report)

    def test_final_t1_khong_co_bao_cao_ngu_phap_thi_bao_loi(self):
        with self.assertRaisesRegex(RuntimeError, "Không thấy báo cáo ngữ pháp"):
            self.chay("PBT-T1-9990", "nghe", final=True, bo_bao_cao=True)

    def test_final_t1_chan_dap_an_da_dung_va_ngoai_le(self):
        with self.assertRaisesRegex(RuntimeError, "câu 8"):
            self.chay("PBT-T1-9990", "nghe", final=True, da_dung=(1, self.DA_DUNG_CB))
        self.chay("PBT-T1-9990", "nghe", final=True, da_dung=(1, self.DA_DUNG_CB),
                  report={"ngoai_le_da_dung": [{"cau": 8, "ly_do": "nhóm 7–10 đã cạn địa điểm chưa dùng"}]})

    def test_loi_that_cua_da_dung_khong_duoc_coi_la_dat(self):
        with self.assertRaisesRegex(RuntimeError, "báo lỗi"):
            self.chay("PBT-T1-9990", "nghe", final=True, da_dung=(1, "Không thấy phần soạn: x"))

    LOI_GEN = ("LỖI:\n - bản nháp chưa có câu: 31, 32\n - nhóm 1–4: <보기> không có đáp án mẫu (cần dòng '정답: ❶' hoặc dấu ❶ ở phương án)\n"
               " - 42_info.png: loại D thiếu 'Phần AI vẽ'\n - câu Nghe chưa có khối [VOICE]: 31, 32, 33\n")

    def test_loi_dinh_dang_that_chan_ngay_luc_soan_con_loi_do_chi_co_mot_phan_thi_bo_qua(self):
        with self.assertRaisesRegex(RuntimeError, "Lỗi định dạng.*<보기> không có đáp án mẫu.*Phần AI vẽ"):
            self.chay("PBT-T1-9990", "nghe", dinh_dang=self.LOI_GEN)

    def test_chi_co_dong_chua_co_cau_hoac_voice_ngoai_phan_thi_khong_loi(self):
        chi_do_thieu_phan = "LỖI:\n - bản nháp chưa có câu: 31, 32\n - câu Nghe chưa có khối [VOICE]: 31, 32, 33\n"
        self.chay("PBT-T1-9990", "nghe", dinh_dang=chi_do_thieu_phan)

    def test_thieu_voice_cua_cau_trong_phan_nghe_la_loi_that(self):
        with self.assertRaisesRegex(RuntimeError, "khối \\[VOICE\\]: 4, 5"):
            self.chay("PBT-T1-9990", "nghe", dinh_dang="LỖI:\n - câu Nghe chưa có khối [VOICE]: 4, 5, 31\n")

    def test_loi_dinh_dang_cung_chan_o_phan_t2_va_phan_doc(self):
        with self.assertRaisesRegex(RuntimeError, "Lỗi định dạng"):
            self.chay("PBT-T2-9990", "doc-a", dinh_dang=" - [HÌNH] sai khuôn\n".replace(" - ", "LỖI:\n - "))
        with self.assertRaisesRegex(RuntimeError, "Lỗi định dạng"):
            self.chay("PBT-T1-9990", "doc", "31-33", dinh_dang="LỖI:\n - 63_info.png: loại D thiếu 'Phần AI vẽ'\n")

    def test_loc_loi_dinh_dang_theo_khoang_cau(self):
        out = "LỖI:\n - bản nháp chưa có câu: 1\n - câu Nghe chưa có khối [VOICE]: 1, 2, 31\n - x\n"
        self.assertEqual(runner.loi_dinh_dang_cua_phan(out, 1, 30), ["câu Nghe chưa có khối [VOICE]: 1, 2, 31", "x"])
        self.assertEqual(runner.loi_dinh_dang_cua_phan(out, 31, 70), ["x"] if False else ["câu Nghe chưa có khối [VOICE]: 1, 2, 31", "x"])
        self.assertEqual(runner.loi_dinh_dang_cua_phan(out, 40, 70), ["x"])
        self.assertEqual(runner.loi_dinh_dang_cua_phan("không có lỗi", 1, 30), [])

    def test_final_t2_giu_nguyen_khong_them_kiem_t1(self):
        calls, infos, lay = self.chay("PBT-T2-9990", "doc-a", final=True, bo_bao_cao=True)
        self.assertIn("b5_check_mo_ho.py", [n for n, _ in calls])
        self.assertEqual((infos, lay), ([], []))

    def test_call_info_khong_nem_loi_khi_script_tra_ma_khac_0(self):
        with patch.object(runner.subprocess, "run") as run:
            runner.call_info("x.py", ["a"], {})
        self.assertEqual(run.call_args.kwargs["check"], False)


class AgentTheoLoTests(unittest.TestCase):
    """agent-task / agent-dispatch nhận nhiều phần trong MỘT lệnh để phiên điều phối đỡ tốn lượt gọi."""
    RUN = "t2_test"

    def dung(self, tmp, ma="PBT-T2-0099", phan=("nghe-a", "nghe-b", "viet", "doc-a", "doc-b"), co_phan=None):
        import sys
        sys.path.insert(0, str(SOURCE.parent.parent / "scripts"))
        import agent_runtime as ar
        runtime = {"schema_version": 1, "adapter": "codex", "observed_at": "2026-12-18T07:00:00+07:00",
                   "capabilities": {k: True for k in ("isolated_contexts", "read_files", "write_files", "run_checks", "json_results")},
                   "models": {m: {"available": True, "identity": i, "reasoning_efforts": ["high"]} for m, i in
                              (("gpt-6.1-sol", "openai:gpt-6.1"), ("gpt-5.6-sol", "openai:gpt-5.6"), ("gpt-6-sol", "openai:gpt-6"))}}
        d = Path(tmp) / "skill/miwiz/automation/outputs/agent-runs" / self.RUN
        ar.write(d / "plan.json", ar.resolve("codex", runtime))
        for p in (co_phan if co_phan is not None else phan):
            f = Path(tmp) / "exams/pbt" / ma / "giao-viec" / (p + ".md")
            f.parent.mkdir(parents=True, exist_ok=True)
            f.write_text("Lời giao việc phần " + p + " theo nhịp mới", encoding="utf-8")
        return d

    def chay(self, tmp, action, ma, role, parts=None, tat_ca=False):
        import agent_runtime as ar
        goc = ar.task
        with patch.object(runner, "ROOT", Path(tmp)), \
                patch.object(ar, "task", side_effect=lambda p, r, e, part: goc(p, r, e, part, root=Path(tmp))):
            return runner.agent_theo_lo(action, self.RUN, ma, role, parts, tat_ca)

    def test_giao_ca_lo_nam_phan_t2_trong_mot_lenh(self):
        with tempfile.TemporaryDirectory() as tmp:
            d = self.dung(tmp)
            ra = self.chay(tmp, "agent-task", "PBT-T2-0099", "soan", tat_ca=True)
            self.assertEqual(len(ra), 5)
            self.assertTrue(all(x.startswith("ready_to_dispatch: ") for x in ra))
            for p in ("nghe-a", "nghe-b", "viet", "doc-a", "doc-b"):
                self.assertTrue((d / "tasks" / f"PBT-T2-0099-soan-{p}.json").is_file())

    def test_tat_ca_phan_t1_chi_nghe_va_doc(self):
        with tempfile.TemporaryDirectory() as tmp:
            d = self.dung(tmp, "PBT-T1-0099", phan=("nghe", "doc"))
            ra = self.chay(tmp, "agent-task", "PBT-T1-0099", "soan", tat_ca=True)
            self.assertEqual(len(ra), 2)
            self.assertEqual(sorted(p.name for p in (d / "tasks").iterdir()), ["PBT-T1-0099-soan-doc.json", "PBT-T1-0099-soan-nghe.json"])

    def test_nhieu_phan_chon_tay_va_mot_phan_van_chay_nhu_cu(self):
        with tempfile.TemporaryDirectory() as tmp:
            d = self.dung(tmp)
            self.assertEqual(len(self.chay(tmp, "agent-task", "PBT-T2-0099", "soan", ["nghe-a", "doc-b"])), 2)
            self.assertEqual(len(self.chay(tmp, "agent-task", "PBT-T2-0099", "soan", ["viet"])), 1)
            self.assertEqual(len(list((d / "tasks").iterdir())), 3)

    def test_dispatch_ca_lo_kiem_lai_tung_phan(self):
        with tempfile.TemporaryDirectory() as tmp:
            self.dung(tmp)
            self.chay(tmp, "agent-task", "PBT-T2-0099", "soan", tat_ca=True)
            ra = self.chay(tmp, "agent-dispatch", "PBT-T2-0099", "soan", tat_ca=True)
            self.assertEqual(len(ra), 5)
            self.assertTrue(all("validated_for_dispatch" in x for x in ra))

    def test_dispatch_phat_hien_loi_giao_viec_doi_sau_khi_giao(self):
        with tempfile.TemporaryDirectory() as tmp:
            self.dung(tmp)
            self.chay(tmp, "agent-task", "PBT-T2-0099", "soan", tat_ca=True)
            (Path(tmp) / "exams/pbt/PBT-T2-0099/giao-viec/viet.md").write_text("Đã bị sửa sau khi giao", encoding="utf-8")
            with self.assertRaises(ValueError):
                self.chay(tmp, "agent-dispatch", "PBT-T2-0099", "soan", tat_ca=True)

    def test_mot_phan_loi_thi_khong_ghi_tep_nao_cua_lo(self):
        with tempfile.TemporaryDirectory() as tmp:
            d = self.dung(tmp, co_phan=["nghe-a", "nghe-b", "doc-a", "doc-b"])      # thiếu lời giao việc phần viet
            with self.assertRaisesRegex(ValueError, "Thiếu lời giao việc"):
                self.chay(tmp, "agent-task", "PBT-T2-0099", "soan", tat_ca=True)
            self.assertFalse((d / "tasks").exists() and any((d / "tasks").iterdir()))

    def test_tu_choi_dung_lan_hai_cach_chon_phan_phan_lap_va_vai_khac(self):
        with tempfile.TemporaryDirectory() as tmp:
            self.dung(tmp)
            with self.assertRaises(ValueError):
                self.chay(tmp, "agent-task", "PBT-T2-0099", "soan", ["viet"], tat_ca=True)
            with self.assertRaises(ValueError):
                self.chay(tmp, "agent-task", "PBT-T2-0099", "soan", ["viet", "viet"])
            with self.assertRaises(ValueError):
                self.chay(tmp, "agent-task", "PBT-T2-0099", "giai-mu", tat_ca=True)
            with self.assertRaises(ValueError):
                self.chay(tmp, "agent-task", "PBT-T2-0099", "soan", ["nghe"])         # phần của T1 không dùng cho T2

    def test_cac_vai_khac_khong_co_phan_van_chay(self):
        with tempfile.TemporaryDirectory() as tmp:
            self.dung(tmp)
            f = Path(tmp) / "exams/pbt/PBT-T2-0099/vong1/luot/giai-mu.md"
            f.parent.mkdir(parents=True)
            f.write_text("Đọc bản mù", encoding="utf-8")
            ra = self.chay(tmp, "agent-task", "PBT-T2-0099", "giai-mu")
            self.assertEqual(len(ra), 1)
            self.assertTrue((Path(tmp) / "skill/miwiz/automation/outputs/agent-runs" / self.RUN / "tasks/PBT-T2-0099-giai-mu.json").is_file())


class LenhGopTests(unittest.TestCase):
    """Lệnh con vong và ap-dung-sua: đối số cố định, không nhận đường dẫn hay lệnh tùy ý (Scheduled chỉ cho lệnh con của runner)."""
    def chay(self, *argv):
        goi = []
        with patch.object(runner.sys, "argv", ["runner", *argv]), patch.object(runner, "environment", return_value={}), \
                patch.object(runner, "call", lambda script, args, env: goi.append((Path(script).name, list(args)))):
            runner.main()
        return goi

    def test_vong_truoc_dung_thu_muc_cua_runner_va_co_gop(self):
        goi = self.chay("vong", "truoc", "PBT-T1-0081", "--gop")
        self.assertEqual(goi, [("b5_vong.py", ["truoc", "PBT-T1-0081", "--thu-muc", str(runner.ROOT), "--gop"])])

    def test_vong_sau_che_do_va(self):
        self.assertEqual(self.chay("vong", "sau", "PBT-T2-0089", "--che-do-va"),
                         [("b5_vong.py", ["sau", "PBT-T2-0089", "--che-do-va"])])
        self.assertEqual(self.chay("vong", "sau", "PBT-T2-0089"), [("b5_vong.py", ["sau", "PBT-T2-0089"])])

    def test_vong_cac_co_chi_dung_dung_pha(self):
        with self.assertRaises(ValueError):
            self.chay("vong", "sau", "PBT-T2-0089", "--gop")

    def test_ap_dung_sua_tep_va_co_dinh(self):
        goi = self.chay("ap-dung-sua", "PBT-T1-0081", "--cho-phep", "7,8", "--thu")
        self.assertEqual(goi, [("b4_ap_dung_sua.py", ["PBT-T1-0081", "--va", "exams/pbt/PBT-T1-0081/vong1/luot/va.json",
                                                      "--cho-phep", "7,8", "--thu"])])

    def test_ap_dung_sua_tu_choi_cho_phep_khong_hop_le_va_khong_co_tuy_chon_duong_dan(self):
        for xau in ("7;rm", "7, 8", "abc"):
            with self.subTest(cho_phep=xau), self.assertRaises(ValueError):
                self.chay("ap-dung-sua", "PBT-T1-0081", "--cho-phep", xau)
        with self.assertRaises(SystemExit):                 # không có tùy chọn --va: đường dẫn không đổi được
            self.chay("ap-dung-sua", "PBT-T1-0081", "--va", "/etc/passwd")
        with self.assertRaises(SystemExit):
            self.chay("ap-dung-sua", "khong-phai-ma")

    def test_rules_nguon_cho_phep_hai_lenh_moi_va_co_vi_du_khop(self):
        rules = (runner.ROOT / "skill/miwiz/topik-scheduled.rules").read_text(encoding="utf-8")
        for lenh in ('"vong"', '"ap-dung-sua"', '"quota"'):
            self.assertIn(lenh, rules)
        self.assertIn("scheduled_runner.py vong truoc", rules)
        self.assertIn("scheduled_runner.py ap-dung-sua", rules)


class QuotaTests(unittest.TestCase):
    """KPI 5 đề mỗi loại mỗi ngày, tối đa 2 đề mỗi phiên, không chồng phiên."""
    DAY = "2026-12-17"
    NOW = __import__("datetime").datetime.strptime("2026-12-17T12:00:00+0700", "%Y-%m-%dT%H:%M:%S%z").timestamp()

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        base = Path(self.temp.name)
        self.state, self.receipts = base / "state", base / "receipts"
        self.state.mkdir()
        self.receipts.mkdir()
        for name, path in (("STATE", self.state), ("RECEIPTS", self.receipts)):
            patcher = patch.object(runner, name, path)
            patcher.start()
            self.addCleanup(patcher.stop)

    def done(self, code, when="2026-12-17 09:00:00", verified=True, result="PASS"):
        (self.state / (code + ".json")).write_text(json.dumps({"ma": code, "xong": when}))
        if verified:
            (self.state / (code + "-verified.json")).write_text(json.dumps({"result": result, "exam": code}))

    def run_started(self, name, sent_at, finished=None):
        folder = self.receipts / name
        folder.mkdir()
        (folder / "start.json").write_text(json.dumps({"status": "sent", "event": "start", "sent_at": sent_at}))
        if finished:
            (folder / (finished + ".json")).write_text(json.dumps({"status": "sent"}))

    def q(self, level="2", **kw):
        return runner.quota(level, self.DAY, now=self.NOW, **kw)

    def test_empty_day_runs_two_exams(self):
        r = self.q()
        self.assertEqual((r["decision"], r["exams_this_session"], r["done"], r["missing"]), ("chay", 2, 0, 5))

    def test_two_two_one_then_stop(self):
        expected = {0: 2, 1: 2, 2: 2, 3: 2, 4: 1}
        for n in range(5):
            self.assertEqual(self.q()["exams_this_session"], expected[n], n)
            self.done(f"PBT-T2-00{70 + n}")
        r = self.q()
        self.assertEqual((r["decision"], r["exams_this_session"], r["done"]), ("dung-da-du", 0, 5))

    def test_failed_session_is_made_up_by_the_next_one(self):
        self.done("PBT-T2-0070")      # phiên trước chỉ xong 1 đề
        self.assertEqual(self.q()["exams_this_session"], 2)
        for code in ("PBT-T2-0071", "PBT-T2-0072", "PBT-T2-0073"):
            self.done(code)
        self.assertEqual(self.q()["exams_this_session"], 1)

    def test_only_verified_exams_of_the_day_and_level_count(self):
        self.done("PBT-T2-0070", when="2026-12-16 23:59:59")
        self.done("PBT-T2-0071", verified=False)
        self.done("PBT-T2-0072", result="FAIL")
        self.done("PBT-T1-0070")
        (self.state / "PBT-T2-0073.json").write_text("not json")
        self.assertEqual(self.q("2")["done"], 0)
        self.assertEqual(self.q("1")["done"], 1)
        self.done("PBT-T2-0074")
        self.assertEqual(self.q("2")["done_codes"], ["PBT-T2-0074"])

    def test_running_session_blocks_both_levels(self):
        self.run_started("t1_run", "2026-12-17T11:00:00+0700")
        for level in ("1", "2"):
            r = self.q(level)
            self.assertEqual((r["decision"], r["exams_this_session"], r["active_runs"]), ("dung-dang-chay", 0, ["t1_run"]))

    def test_finished_failed_or_dead_sessions_do_not_block(self):
        self.run_started("a_complete", "2026-12-17T11:00:00+0700", "complete")
        self.run_started("b_failed", "2026-12-17T11:00:00+0700", "failed")
        self.run_started("c_dead", "2026-12-17T05:59:00+0700")     # 6 giờ 1 phút trước, không complete/failed
        self.assertEqual(self.q()["decision"], "chay")

    def test_own_run_is_skipped(self):
        self.run_started("own", "2026-12-17T11:30:00+0700")
        self.assertEqual(self.q(skip_run="own")["decision"], "chay")
        self.assertEqual(self.q()["decision"], "dung-dang-chay")

    def test_run_without_start_receipt_is_ignored(self):
        (self.receipts / "empty").mkdir()
        self.assertEqual(self.q()["decision"], "chay")

    def test_invalid_level_or_day_is_rejected(self):
        with self.assertRaises(ValueError):
            runner.quota("3", self.DAY, now=self.NOW)
        with self.assertRaises(ValueError):
            runner.quota("2", "17/12/2026", now=self.NOW)


if __name__ == "__main__":
    unittest.main()
