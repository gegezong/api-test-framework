import allure
import pytest
import requests

BASE_URL = "http://127.0.0.1:11011"


# ===================== fixture：登录一次，拿到 token =====================
@pytest.fixture(scope="session", name="token")
def login_and_get_token():
    url = f"{BASE_URL}/auth/login"
    data = {"username": "admin", "password": "admin123"}
    res = requests.post(url, json=data)
    return res.json()["data"]["token"]


# ==================== 登录参数化用例（1个函数 = 5条用例） ====================
@allure.feature("登录模块")
@allure.story("登录参数化测试")
@pytest.mark.parametrize("username,password,exp_http,except_code,case_name", [
    ("admin", "admin123", 200, 200, "正确登录"),  # 正确登录
    ("admin", "wrong", 401, 401, "密码错误"),  # 密码错误
    ("nonexist", "123", 401, 401, "用户不存在"),  # 用户不存在
    ("", "admin123", 400, 400, "用户名为空"),  # 用户名为空
    ("admin", "", 400, 400, "密码为空"),  # 密码为空
])
def test_login_parametrize(username, password, exp_http, except_code, case_name):
    url = f"{BASE_URL}/auth/login"
    data = {"username": username, "password": password}

    res = requests.post(url, json=data)

    # 断言：http状态码和业务码 --- assert 条件, 失败提示语
    assert res.status_code == exp_http, f"用例失败：{case_name}"
    assert res.json()["code"] == except_code


# ======================  创建用户参数化用例（1个函数 = 4条用例） =========================
@allure.feature("用户模块")
@allure.story("创建用户参数化")
@pytest.mark.parametrize("username,password,exp_http,except_code", [
    ("user1", "123456", 200, 200),  # 正常创建
    ("admin", "123", 400, 400),  # 用户名重复
    ("", "123", 400, 400),  # 用户名为空
    ("user2", "", 400, 400),  # 密码为空
])
def test_create_user_parametrize(token, username, password, exp_http, except_code):
    headers = {"Authorization": f"Bearer {token}"}
    data = {"username": username, "password": password}

    res = requests.post(f"{BASE_URL}/api/v1/users", json=data, headers=headers)
    assert res.status_code == exp_http
    assert res.json()["code"] == except_code


# ======================  获取用户参数化用例（1个函数 = 4条用例） =========================
@allure.feature("用户模块")
@allure.story("获取用户参数化")
@pytest.mark.parametrize("userid,exp_http,except_code", [
    ("1", 200, 200),       # 存在用户
    ("999", 404, 404),     # 不存在用户
    ("abc", 404, 404),     # 非法ID
])
def test_get_user_parametrize(token, userid, exp_http, except_code):
    headers = {"Authorization": f"Bearer {token}"}
    res = requests.get(f"{BASE_URL}/api/v1/users/{userid}", headers=headers)
    assert res.status_code == exp_http
    assert res.json()["code"] == except_code


# ========================= 更新用户接口 - 参数化用例（http状态码 + 业务码）=========================
@allure.feature("用户模块")
@allure.story("更新用户 - 参数化测试")
@pytest.mark.parametrize("user_id, update_data, exp_http, exp_code, case_name", [
    ("1", {"email": "update@163.com"}, 200, 200, "正常更新用户邮箱"),
    ("1", {"password": "newpwd123"}, 200, 200, "正常更新用户密码"),
    ("9999", {"email": "test@test.com"}, 404, 404, "更新不存在的用户"),
    ("abc", {"email": "abc@test.com"}, 404, 404, "更新非法ID用户"),
])
def test_update_user_parametrize(token, user_id, update_data, exp_http, exp_code, case_name):
    url = f"{BASE_URL}/api/v1/users/{user_id}"
    headers = {"Authorization": f"Bearer {token}"}

    res = requests.put(url, json=update_data, headers=headers)

    # 双层断言
    assert res.status_code == exp_http, f"用例失败：{case_name}"
    assert res.json()["code"] == exp_code, f"用例失败：{case_name}"


# ========================= 删除用户接口 - 参数化用例 =========================
@allure.feature("用户模块")
@allure.story("删除用户 - 参数化测试")
@pytest.mark.parametrize("user_id, exp_http, exp_code, case_name", [
    ("9999", 404, 404, "删除不存在的用户"),
    ("abc", 404, 404, "删除非法ID用户"),
    ("1", 200, 200, "正常删除存在的用户（演示用）"),
])
def test_delete_user_parametrize(token, user_id, exp_http, exp_code, case_name):
    url = f"{BASE_URL}/api/v1/users/{user_id}"
    headers = {"Authorization": f"Bearer {token}"}

    res = requests.delete(url, headers=headers)

    # 双层断言
    assert res.status_code == exp_http, f"用例失败：{case_name}"
    assert res.json()["code"] == exp_code, f"用例失败：{case_name}"

