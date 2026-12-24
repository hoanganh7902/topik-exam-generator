#!/usr/bin/env python3
"""Chạy toàn bộ kiểm thử của skill:  python3 tests/run_tests.py   (KHÔNG dùng -I)."""
import os, sys, unittest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

if __name__ == "__main__":
    suite = unittest.defaultTestLoader.loadTestsFromNames(["test_scripts", "test_t2", "test_dot2", "test_miwiz_api", "test_core_1210", "test_scheduled_runner", "test_agent_runtime", "test_exam_naming", "test_b5_gon", "test_exam_lesson_prices", "test_deck_thumbnails", "test_exam_thumbnails", "test_b4_giao_viec", "test_b4_ap_dung_sua", "test_b4_goi_doc", "test_b5_vong", "test_b5_duyet_gon", "test_b5_check_nghe_t1", "test_b5_check_doc_t1", "test_b5_kiem_chung_de_that", "test_b5_nap_ngoai_mau", "test_b5_loi_thoai_nghe_t1"])
    res = unittest.TextTestRunner(verbosity=2).run(suite)
    sys.exit(0 if res.wasSuccessful() else 1)
