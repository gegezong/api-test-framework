import sys
import os
from common.logger import log

# 项目根目录（由当前文件位置推导，避免硬编码本机路径）
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.append(BASE_DIR)


class AssertUtil:
    @staticmethod
    def assert_code(res, exp_http, exp_code, case_name):
        log.info(f"🎯 开始断言：{case_name}")
        log.info(f"预期HTTP：{exp_http}，实际HTTP：{res.status_code}")
        log.info(f"预期code：{exp_code}，实际code：{res.json().get('code')}")

        assert res.status_code == exp_http, f"{case_name} HTTP状态码错误"
        assert res.json()["code"] == exp_code, f"{case_name} 业务码错误"

        log.info(f"✅ 断言成功：{case_name}\n")
