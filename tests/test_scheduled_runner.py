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


if __name__ == "__main__":
    unittest.main()
