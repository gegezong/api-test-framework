import subprocess
import os
import shutil
import sys
import io
# 🚀   📊  ✅

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')


def run():
    print("==================================")
    print(" 🚀 开始运行所有接口自动化用例...\n")
    print("==================================")

    reports_dir = "./reports"        # pytest 生成的原始数据
    allure_reports_dir = "./allure-report"     # 最终静态报告路径

    # 1. 先清空旧的reports，避免脏数据
    if os.path.exists(reports_dir):
        shutil.rmtree(reports_dir)
    os.makedirs(reports_dir)
    # 如果报告目录不存在，自动新建
    if not os.path.exists(allure_reports_dir):
        os.makedirs(allure_reports_dir)

    #  运行 pytest，生成 Allure 报告
    # subprocess.run([
    #     "pytest",
    #     "testcases/test_user.py",
    #     "-s", "-v",
    #     "--alluredir=./reports"
    # ], shell=True)

    # 自动打开 Allure 报告
    # print("\n 自动打开测试报告...")
    # subprocess.run(["allure", "serve", "./reports"], shell=True)

    # 2. 运行pytest，生成allure原始数据
    subprocess.run([
        "python", "-m", "pytest",
        "testcases/test_user.py",
        "-s", "-v",
        f"--alluredir={reports_dir}"
    ], shell=True, check=True)

    # 3. 生成静态HTML报告（关键！不启动常驻服务，一次性生成）
    print("\n 📊 生成 Allure 静态报告...")
    subprocess.run([
        "allure", "generate", reports_dir,
        "-o", allure_reports_dir,
        "--clean"
    ], shell=True, check=True)

    print("\n ✅ 测试结束! 报告生成至：", allure_reports_dir)


if __name__ == '__main__':
    run()
