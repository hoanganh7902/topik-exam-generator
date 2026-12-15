"""Behavioral checks for host selection, independent reviewers and dispatch evidence."""
import copy
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "skill/scripts"))
import agent_runtime as ar
import b5_export_agents as exporter


def inventory():
    return {"schema_version": 1, "adapter": "codex", "observed_at": "2026-12-11T07:00:00+07:00",
            "capabilities": {k: True for k in ("isolated_contexts", "read_files", "write_files", "run_checks", "json_results")},
            "models": {m: {"available": True, "identity": identity, "reasoning_efforts": ["high"]}
                       for m, identity in (("gpt-6.1-sol", "openai:gpt-6.1"),
                                           ("gpt-5.6-sol", "openai:gpt-5.6"), ("gpt-6-sol", "openai:gpt-6"))}}


class AgentRuntimeTests(unittest.TestCase):
    def test_no_inventory_is_only_configuration_and_cannot_dispatch(self):
        plan = ar.resolve("codex")
        self.assertEqual(plan["status"], "configured")
        with self.assertRaisesRegex(ValueError, "preflight"):
            ar.task(plan, "giai-mu", "PBT-T2-0054")

    def test_missing_model_or_capability_is_detected_before_dispatch(self):
        for field in ("model", "capability", "reasoning"):
            runtime = inventory()
            if field == "model":
                del runtime["models"]["gpt-5.6-sol"]
            elif field == "capability":
                runtime["capabilities"]["isolated_contexts"] = False
            else:
                runtime["models"]["gpt-5.6-sol"]["reasoning_efforts"] = []
            with self.subTest(field=field), self.assertRaises(ValueError):
                ar.resolve("codex", runtime)

    def test_aliases_do_not_create_independent_models(self):
        runtime = inventory()
        runtime["models"]["gpt-5.6-sol"]["identity"] = "openai:gpt-6.1"
        with self.assertRaisesRegex(ValueError, "hai model"):
            ar.resolve("codex", runtime)
        with self.assertRaises(ValueError):
            ar.resolve("codex", inventory(), {"duyet-A": "gpt-5.6-sol"})

    def test_claude_blind_solver_and_reviewer_must_be_different_models(self):
        runtime = inventory()
        runtime["adapter"] = "claude-code"
        runtime["models"].update({k: {"available": True, "identity": k} for k in ("sonnet", "opus")})
        plan = ar.resolve("claude-code", runtime)
        self.assertEqual(plan["status"], "inventory_checked")
        self.assertNotIn("phan-xu", {r["id"] for r in plan["vai"]})
        self.assertNotIn("duyet-B", {r["id"] for r in plan["vai"]})
        with self.assertRaisesRegex(ValueError, "hai model"):
            ar.resolve("claude-code", runtime, {"duyet-A": "sonnet"})

    def test_invalid_profile_roles_and_bindings(self):
        with self.assertRaises(ValueError):
            ar.resolve("not-a-host")
        with self.assertRaises(ValueError):
            ar.resolve("codex", overrides={"not-a-role": "x"})
        with self.assertRaises(ValueError):
            ar.resolve("codex", roles=ar.read(ar.ROLES)["vai"][:-1])
        with self.assertRaises(ValueError):
            ar.resolve("codex", overrides={"giai-mu": "x\nmodel: wrong"})

    def test_task_has_fresh_context_and_only_its_instruction_path(self):
        with tempfile.TemporaryDirectory() as temp:
            instruction = Path(temp) / "exams/pbt/PBT-T2-0054/vong1/luot/giai-mu.md"
            instruction.parent.mkdir(parents=True)
            instruction.write_text("Read blind.md only. Secret answer must never be in the parent payload.")
            task = ar.task(ar.resolve("codex", inventory()), "giai-mu", "PBT-T2-0054", root=temp)
            self.assertEqual(task["tool"], "collaboration.spawn_agent")
            args = task["arguments"]
            self.assertEqual(args["fork_turns"], "none")
            self.assertEqual(args["model"], "gpt-5.6-sol")
            self.assertNotIn("Secret answer", args["message"])
            self.assertIn(str(instruction), args["message"])
            self.assertRegex(args["task_name"], r"^[a-z0-9_]+$")
            again = ar.task(ar.resolve("codex", inventory()), "giai-mu", "PBT-T2-0054", root=temp)
            self.assertNotEqual(args["task_name"], again["arguments"]["task_name"])
            with self.assertRaises(ValueError):
                ar.task(ar.resolve("codex", inventory()), "giai-mu", "PBT-T2-0054", "nghe-a", root=temp)

    def test_dispatch_rejects_stale_plan_changed_prompt_and_altered_context(self):
        with tempfile.TemporaryDirectory() as temp:
            instruction = Path(temp) / "exams/pbt/PBT-T2-0054/vong1/luot/giai-mu.md"
            instruction.parent.mkdir(parents=True)
            instruction.write_text("Read the blind test")
            plan = ar.resolve("codex", inventory())
            payload = ar.task(plan, "giai-mu", "PBT-T2-0054", root=temp)
            self.assertEqual(ar.dispatch(plan, payload)["status"], "validated_for_dispatch")
            for current in ({"status": "blocked"}, ar.resolve("codex", inventory())):
                with self.assertRaises(ValueError):
                    ar.dispatch(current, payload)
            altered = copy.deepcopy(payload)
            altered["arguments"]["fork_turns"] = "all"
            with self.assertRaises(ValueError):
                ar.dispatch(plan, altered)
            instruction.write_text("Now changed")
            with self.assertRaises(ValueError):
                ar.dispatch(plan, payload)

    def test_receipts_reject_shared_session_or_different_model(self):
        tasks = [{"exam": "PBT-T2-0054", "role": role, "instruction_sha256": role,
                  "model": model, "model_identity": model}
                 for role, model in (("duyet-A", "model-a"), ("duyet-B", "model-b"))]
        receipts = [dict(t, session_id="session-" + t["role"], fresh_context=True,
                         status="completed", output="result.json") for t in tasks]
        self.assertEqual(ar.validate_receipts(tasks, receipts)["count"], 2)
        for field, value in (("session_id", receipts[0]["session_id"]), ("model", "wrong"), ("fresh_context", False)):
            changed = copy.deepcopy(receipts)
            changed[1][field] = value
            with self.subTest(field=field), self.assertRaises(ValueError):
                ar.validate_receipts(tasks, changed)

    def test_export_all_formats_preserves_models_and_unresolved_claude_is_not_discovered(self):
        with tempfile.TemporaryDirectory() as temp:
            for fmt in ("json", "markdown", "claude-code"):
                output = Path(temp) / fmt
                exporter.export(ar.resolve("codex"), fmt, output)
                if fmt == "json":
                    got = ar.read(output)
                    self.assertEqual(next(r for r in got["vai"] if r["id"] == "giai-mu")["model"], "gpt-5.6-sol")
                    self.assertEqual(len(got["vai"]), 5)
                else:
                    self.assertIn("gpt-5.6-sol", (output / "evals-giai-mu.md").read_text())
                    self.assertFalse((output / "evals-duyet-b.md").exists())
                    self.assertFalse((output / "evals-phan-xu.md").exists())
            output = Path(temp) / "unresolved"
            exporter.export(ar.resolve("claude-code", overrides={"duyet-A": None}), "claude-code", output)
            self.assertFalse((output / "evals-duyet-a.md").exists())
            self.assertTrue((output / "evals-duyet-a.unconfigured").exists())
            exporter.export(ar.resolve("claude-code", overrides={"duyet-A": "third"}), "claude-code", output)
            self.assertTrue((output / "evals-duyet-a.md").exists())
            self.assertFalse((output / "evals-duyet-a.unconfigured").exists())
            exporter.export(ar.resolve("claude-code", overrides={"duyet-A": None}), "claude-code", output)
            self.assertFalse((output / "evals-duyet-a.md").exists())

    def test_failed_preflight_invalidates_previous_successful_plan(self):
        with tempfile.TemporaryDirectory() as temp:
            output = Path(temp) / "plan.json"
            runtime = Path(temp) / "runtime.json"
            ar.write(output, ar.resolve("codex", inventory()))
            ar.write(runtime, {})
            result = subprocess.run([sys.executable, str(ROOT / "skill/scripts/b0_agents.py"), "preflight",
                                     "--profile", "codex", "--runtime", str(runtime), "--out", str(output)],
                                    capture_output=True, text=True)
            self.assertNotEqual(result.returncode, 0)
            self.assertEqual(ar.read(output)["status"], "blocked")

    def test_legacy_model_map_reaches_json_and_per_role_override_wins(self):
        with tempfile.TemporaryDirectory() as temp:
            out = Path(temp) / "roles.json"
            result = subprocess.run([sys.executable, str(ROOT / "skill/scripts/b5_export_agents.py"),
                                     "json", "--profile", "codex", "--out", str(out),
                                     "--model-map", "manh=common", "--role-model", "giai-mu=independent"], capture_output=True, text=True)
            self.assertEqual(result.returncode, 0, result.stderr)
            roles = {r["id"]: r for r in ar.read(out)["vai"]}
            self.assertEqual(roles["duyet-A"]["model"], "common")
            self.assertEqual(roles["giai-mu"]["model"], "independent")

    def test_generic_inventory_never_claims_a_host_tool_was_called(self):
        runtime = inventory()
        runtime["adapter"] = "generic"
        bindings = ar.read(ar.PROFILES)["profiles"]["codex"]["roles"]
        plan = ar.resolve("generic", runtime, bindings)
        self.assertEqual(plan["status"], "handoff_only")


if __name__ == "__main__":
    unittest.main()
