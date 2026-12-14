# API 接口自动化测试框架

一个可直接本地跑通的 Python 接口自动化测试演示项目：**自带被测 Demo 服务 + 分层封装的测试框架 + Excel 数据驱动 + Allure 报告**。

## 项目结构

```
api-test-framework/
├── requirements.txt              # 全部依赖（一条命令装完）
├── .gitignore
├── demo_project-master/           # ① 教学演进版：各阶段脚本 + 简化版服务
│   ├── app.py                     # 简化版 Demo API（缺少完整业务校验）
│   ├── README.md                  # 接口说明
│   ├── requirements.txt
│   ├── data/                      # YAML / Excel 用例数据
│   └── test_user_*.py             # 硬编码 → 参数化 → fixture → YAML → Excel 的演进过程
└── user_project_pack/             # ② 最终版（推荐）：分层框架 + 完整版服务
    ├── app.py                     # 被测 Demo API，与 Excel 用例契约完全对应
    ├── conftest.py                # session 级 token 夹具 / function 级 req 夹具
    ├── run.py / run.bat           # 一键运行：pytest + 生成 Allure 静态报告
    ├── common/                    # config、logger（按天写日志）、excel_util
    ├── core/                      # request、request2（带请求/响应日志）、assert_util
    ├── data/api_data.xlsx         # 7 个 sheet 的用例数据
    ├── testcases/test_user.py     # 7 组共 24 条参数化用例
    └── logs/ reports/ allure-report*/   # 运行生成物（已忽略）
```

## 技术栈

Python 3.13 · Flask · pytest · requests · allure-pytest · pandas + openpyxl · PyYAML · Allure CLI

## 快速开始

```bash
# 1. 安装依赖（仓库根目录）
pip install -r requirements.txt

# 2. 启动被测服务（保持该终端不关闭，默认端口 11011）
cd user_project_pack
python app.py

# 3. 另开终端，执行全套用例
cd user_project_pack
python -m pytest testcases/test_user.py -v --alluredir=./reports

# 4. 生成并查看 Allure 静态报告（需已安装 Allure CLI）
allure generate ./reports -o ./allure-report --clean
allure open ./allure-report
```

也可以直接双击 `user_project_pack/run.bat`，或用 `python run.py` 一键完成第 3、4 步（注意：`run.py` 会先清空 `reports` 目录）。

服务端口可用环境变量 `DEMO_PORT` 修改；测试端地址目前写在 `user_project_pack/core/request.py` 的 `base_url` 中，改端口时需同步修改。

## 认证与接口

- 登录：`POST /auth/login`，`{"username":"admin","password":"admin123"}` → `data.token`
- 需认证接口携带请求头 `Authorization: Bearer <token>`
- 统一响应：`{"code":200,"msg":"success","data":...}`

| 方法 | 路径 | 说明 |
|------|------|------|
| POST | /auth/login | 登录取 token |
| GET | /api/v1/user | 当前登录用户 |
| GET/POST | /api/v1/users | 用户列表 / 创建用户 |
| GET/PUT/DELETE | /api/v1/users/{id} | 查询 / 更新 / 删除指定用户 |

演示账号：`admin / admin123`、`test / test123`。

## 数据驱动用例

`data/api_data.xlsx` 按模块分 7 个 sheet，`ExcelUtil.read(sheet)` 读成 dict 列表后交给 `@pytest.mark.parametrize`，共 **24 条用例**：

| sheet | 条数 | 覆盖点 |
|-------|------|--------|
| login | 5 | 正确登录、密码错、用户不存在、用户名/密码为空 |
| create_user | 6 | 正常创建、重名、必填缺失、邮箱为空、密码超长 |
| get_user | 3 | 存在、不存在、非法 ID |
| update_user | 5 | 改邮箱、改用户名、重名、改密码、用户不存在 |
| delete_user | 3 | 正常删除、不存在、非法 ID |
| get_current_user / list_users | 各 1 | 正常场景，列表非空额外断言 |

框架设计要点：`conftest.py` 会话级登录只取一次 token；`RequestUtil` 基于 `requests.Session` 统一注入 Bearer 头；`AssertUtil` 统一断言 HTTP 状态码 + 业务码并输出日志；`allure.feature/story` 组织报告层级。

## 实测结果

2026-12-14 于 Windows / Python 3.13.14 / Flask 3.1.3 / pytest 9.2.0 验证：

```
24 passed in 3.47s
Report successfully generated to .\allure-report
```

## 注意事项

- **两份 `app.py` 不一样**：`user_project_pack/app.py` 是完整版（密码 6–20 位校验、创建/更新时用户名唯一性校验），与 Excel 用例预期一致；`demo_project-master/app.py` 是早期简化版，缺少这些校验，用它启动会有 1 条「更新用户名重复」用例失败。跑测试请用前者。
- 服务数据存于**内存**，重启即恢复初始状态；用例会创建/删除用户，重复跑全套前建议先重启服务。
- 生成物（`__pycache__`、`.pytest_cache`、`reports*`、`allure-report*`、`logs`、`.idea`）均已在 `.gitignore` 中排除。
