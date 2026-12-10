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
