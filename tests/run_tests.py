#!/usr/bin/env python3
"""Chạy toàn bộ kiểm thử của skill:  python3 tests/run_tests.py   (KHÔNG dùng -I)."""
import os, sys, unittest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

if __name__ == "__main__":
    suite = unittest.defaultTestLoader.loadTestsFromNames(["test_scripts", "test_t2"])
    res = unittest.TextTestRunner(verbosity=2).run(suite)
    sys.exit(0 if res.wasSuccessful() else 1)
