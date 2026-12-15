#!/usr/bin/env python3
"""Preflight, host payload and evidence for portable TOPIK agents (standard library)."""
import argparse
import sys
from agent_runtime import read, resolve, task, dispatch, validate_receipts, write


def overrides(values):
    result = {}
    for item in values:
        key, sep, value = item.partition("=")
        if not sep or not value or key in result:
            raise ValueError("Ghi mỗi ánh xạ một lần: vai=model")
        result[key] = value
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    pre = sub.add_parser("preflight")
    pre.add_argument("--profile", required=True)
    pre.add_argument("--profiles", help="Tệp profile tùy chỉnh của nền tảng khác")
    pre.add_argument("--runtime", required=True)
    pre.add_argument("--role-model", action="append", default=[])
    pre.add_argument("--out", required=True)
    task_parser = sub.add_parser("task")
    task_parser.add_argument("--plan", required=True)
    task_parser.add_argument("--role", required=True)
    task_parser.add_argument("--exam", required=True)
    task_parser.add_argument("--part")
    task_parser.add_argument("--out", required=True)
    check = sub.add_parser("dispatch")
    check.add_argument("--plan", required=True)
    check.add_argument("--task", required=True)
    check.add_argument("--out", required=True)
    evidence = sub.add_parser("receipts")
    evidence.add_argument("--tasks", nargs="+", required=True)
    evidence.add_argument("--receipts", nargs="+", required=True)
    evidence.add_argument("--out", required=True)
    args = parser.parse_args()
    if args.command == "preflight":
        write(args.out, {"status": "blocked", "note": "Preflight chưa hoàn tất"})
        result = resolve(args.profile, read(args.runtime), overrides(args.role_model),
                         read(args.profiles) if args.profiles else None)
    elif args.command == "task":
        result = task(read(args.plan), args.role, args.exam, args.part)
    elif args.command == "dispatch":
        result = dispatch(read(args.plan), read(args.task))
    else:
        result = validate_receipts([read(p) for p in args.tasks], [read(p) for p in args.receipts])
    write(args.out, result)
    print(result["status"] + ": " + args.out)


if __name__ == "__main__":
    try:
        main()
    except (ValueError, OSError, KeyError, TypeError) as error:
        print("Agent preflight: " + str(error), file=sys.stderr)
        sys.exit(1)
