"""Telegram pairing and credential handling, without network or Keychain writes."""
import importlib.util
from pathlib import Path
import unittest
from unittest.mock import patch, Mock
import urllib.error

SPEC = importlib.util.spec_from_file_location(
    "telegram_notify", Path(__file__).resolve().parents[1] / "skill/miwiz/telegram_notify.py")
notify = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(notify)


class TelegramTests(unittest.TestCase):
    def test_hop_thu_enqueue_roi_flush_gui_va_chuyen_sang_sent(self):
        import tempfile
        with tempfile.TemporaryDirectory() as d:
            ob = Path(d) / "outbox"
            notify.enqueue("1", "complete", "Đề A", outbox=ob)
            notify.enqueue("2", "failed", "Đề B", outbox=ob)
            texts = []
            def ok(text):
                texts.append(text); return {"message_id": len(texts)}
            self.assertEqual(notify.flush(outbox=ob, send_fn=ok), 2)
            self.assertEqual(len(list((ob / "sent").glob("*.json"))), 2)
            self.assertEqual(list(ob.glob("*.json")), [])
            self.assertTrue(any(t.startswith("TOPIK 1 — HOÀN TẤT") and "Đề A" in t for t in texts))
            self.assertTrue(any(t.startswith("TOPIK 2 — CẦN XỬ LÝ") and "Đề B" in t for t in texts))

    def test_flush_loi_thi_giu_tin_lai(self):
        import tempfile
        with tempfile.TemporaryDirectory() as d:
            ob = Path(d)
            notify.enqueue("1", "complete", "x", outbox=ob)
            def bad(text): raise RuntimeError("mạng")
            self.assertEqual(notify.flush(outbox=ob, send_fn=bad), 0)
            self.assertEqual(len(list(ob.glob("*.json"))), 1)

    def test_pair_only_exact_code_in_private_chat(self):
        updates = [
            {"message": {"text": "CODE", "chat": {"type": "group", "id": -5}}},
            {"message": {"text": "wrong", "chat": {"type": "private", "id": 1}}},
            {"message": {"text": "CODE", "chat": {"type": "private", "id": 2}}},
        ]
        self.assertEqual(notify.paired_chat(updates, "CODE"), 2)
        self.assertIsNone(notify.paired_chat(updates[:2], "CODE"))

    def test_network_failure_does_not_expose_token_in_url(self):
        token = "123456:example-secret"
        with patch.object(notify.urllib.request, "urlopen", side_effect=urllib.error.URLError(token)):
            with self.assertRaises(RuntimeError) as context:
                notify.api(token, "getMe")
        self.assertNotIn(token, str(context.exception))

    def test_keychain_token_uses_stdin_not_arguments(self):
        token = "123456:example-secret"
        with patch.object(notify.subprocess, "run", return_value=Mock(returncode=0)) as run:
            with patch.object(notify, "read_token", return_value=token):
                notify.store_token("example_bot", token)
        args, kwargs = run.call_args
        self.assertNotIn(token, " ".join(args[0]))
        self.assertIn(token, kwargs["input"])
        self.assertTrue(kwargs["capture_output"])

    def test_reject_keychain_command_injection(self):
        with patch.object(notify.subprocess, "run") as run:
            with self.assertRaises(RuntimeError):
                notify.store_token('bad"\nname', "123:token")
        run.assert_not_called()


if __name__ == "__main__":
    unittest.main()
