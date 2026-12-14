import allure
import pytest
import requests

# 🟢 r.status_code 来自：HTTP 响应头（协议层）  --http状态码
# 🟢 r.json()["code"] 来自：响应体的 JSON 数据（业务层）  --业务码


BASE_URL = "http://127.0.0.1:11011"


# ===================== fixture：登录一次，拿到 token =====================
@pytest.fixture(scope="session", name="token")
def login():
    url = f"{BASE_URL}/auth/login"
    data = {"username": "admin", "password": "admin123"}
    r = requests.post(url, json=data)
    #  fixture里加断言，保证登录成功才给token
    assert r.status_code == 200
    assert r.json()["code"] == 200
    return r.json()["data"]["token"]


# ===================== 登录接口测试（补全双断言：HTTP状态码 + 业务code） =====================
@allure.feature("登录模块")
@allure.story("正确账号密码登录")
def test_login_success():
    """正常登录：验证返回200"""
    r = requests.post(f"{BASE_URL}/auth/login", json={
        "username": "admin",
        "password": "admin123"
    })
    # 双断言：HTTP状态码 + 业务code
    assert r.status_code == 200
    assert r.json()["code"] == 200


@allure.feature("登录模块")
@allure.story("密码错误")
def test_login_wrong_pwd():
    """密码错误：验证返回401"""
    r = requests.post(f"{BASE_URL}/auth/login", json={
        "username": "admin",
        "password": "wrong"
    })
    assert r.status_code == 401
    assert r.json()["code"] == 401


@allure.feature("登录模块")
@allure.story("用户不存在")
def test_login_user_not_exist():
    """用户不存在：验证返回401"""
    r = requests.post(f"{BASE_URL}/auth/login", json={
        "username": "nonexist_user",
        "password": "123"
    })
    assert r.status_code == 401
    assert r.json()["code"] == 401


@allure.feature("登录模块")
@allure.story("用户名为空")
def test_login_empty_username():
    """用户名为空：验证返回400"""
    r = requests.post(f"{BASE_URL}/auth/login", json={
        "username": "",
        "password": "admin123"
    })
    assert r.status_code == 400
    assert r.json()["code"] == 400


@allure.feature("登录模块")
@allure.story("密码为空")
def test_login_empty_pwd():
    """密码为空：验证返回400"""
    r = requests.post(f"{BASE_URL}/auth/login", json={
        "username": "admin",
        "password": ""
    })
    assert r.status_code == 400
    assert r.json()["code"] == 400


# ===================== 鉴权接口测试 =====================
@allure.feature("鉴权模块")
@allure.story("不带token访问")
def test_no_token():
    """不带token：验证返回401"""
    r = requests.get(f"{BASE_URL}/api/v1/user")
    assert r.status_code == 401
    assert r.json()["code"] == 401


@allure.feature("鉴权模块")
@allure.story("token无效")
def test_invalid_token():
    """token无效：验证返回401"""
    headers = {"Authorization": "Bearer wrong_token_123"}
    r = requests.get(f"{BASE_URL}/api/v1/user", headers=headers)
    assert r.status_code == 401
    assert r.json()["code"] == 401


# ===================== 用户列表接口 =====================
@allure.feature("用户模块")
@allure.story("获取用户列表")
def test_get_user_list(token):
    """正常获取列表：验证返回200"""
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.get(f"{BASE_URL}/api/v1/users", headers=headers)
    assert r.status_code == 200
    assert r.json()["code"] == 200
    assert "list" in r.json()["data"]


# ===================== 创建用户接口 =====================
@allure.feature("用户模块")
@allure.story("创建用户成功")
def test_create_user_success(token):
    """正常创建用户：验证返回200"""
    headers = {"Authorization": f"Bearer {token}"}
    data = {
        "username": "new_user_001",
        "password": "123456",
        "email": "new@test.com"
    }
    r = requests.post(f"{BASE_URL}/api/v1/users", json=data, headers=headers)
    assert r.status_code == 200
    assert r.json()["code"] == 200
    assert r.json()["data"]["username"] == "new_user_001"


@allure.feature("用户模块")
@allure.story("创建重复用户名")
def test_create_duplicate_user(token):
    """重复用户名：验证返回400"""
    headers = {"Authorization": f"Bearer {token}"}
    data = {"username": "admin", "password": "123"}
    r = requests.post(f"{BASE_URL}/api/v1/users", json=data, headers=headers)
    assert r.status_code == 400
    assert r.json()["code"] == 400


@allure.feature("用户模块")
@allure.story("创建用户时用户名为空")
def test_create_user_empty_name(token):
    """用户名为空：验证返回400"""
    headers = {"Authorization": f"Bearer {token}"}
    data = {"username": "", "password": "123"}
    r = requests.post(f"{BASE_URL}/api/v1/users", json=data, headers=headers)
    assert r.status_code == 400
    assert r.json()["code"] == 400


# ===================== 更新用户接口 =====================
@allure.feature("用户模块")
@allure.story("更新不存在的用户")
def test_update_not_exist_user(token):
    """更新不存在的用户：验证返回404"""
    headers = {"Authorization": f"Bearer {token}"}
    data = {"email": "test@test.com"}
    r = requests.put(f"{BASE_URL}/api/v1/users/999999", json=data, headers=headers)
    assert r.status_code == 404
    assert r.json()["code"] == 404


# ===================== 删除用户接口 =====================
@allure.feature("用户模块")
@allure.story("删除不存在的用户")
def test_delete_not_exist_user(token):
    """删除不存在的用户：验证返回404"""
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.delete(f"{BASE_URL}/api/v1/users/999999", headers=headers)
    assert r.status_code == 404
    assert r.json()["code"] == 404


# ===================== 【演示用例：故意写错预期，让用例Fail】 =====================
@allure.feature("演示模块")
@allure.story("故意写错预期，让用例失败")
def test_demo_fail():
    """演示：正常登录却预期401，用例会Fail"""
    r = requests.post(f"{BASE_URL}/auth/login", json={
        "username": "admin",
        "password": "admin123"
    })
    # 故意写错误的预期code，让用例失败

