import allure
import pytest
import requests

# pytest test_user_api.py -s -v --alluredir=./reports
# allure serve .\reports

# 基础地址（你的服务地址）
BASE_URL = "http://127.0.0.1:11011"


# ========================= 【 fixture 固定装置】 =========================
# 作用：登录一次，自动获取 token，所有用例都能用
@pytest.fixture(scope="session", name="token")
def login_and_get_token():
    """登录接口，返回有效的token"""
    url = f"{BASE_URL}/auth/login"
    data = {
        "username": "admin",
        "password": "admin123"
    }
    resp = requests.post(url, json=data)
    token = resp.json()["data"]["token"]

    # 打印日志
    print("登录成功，获取Token：", token)
    return token


# ========================= 【测试用例】 =========================

@allure.feature("用户模块")
@allure.story("获取当前登录用户信息")
def test_get_current_user(token):
    """测试：获取当前用户信息"""
    url = f"{BASE_URL}/api/v1/user"

    # 请求头带 token
    headers = {
        "Authorization": f"Bearer {token}"
    }

    resp = requests.get(url, headers=headers)
    result = resp.json()

    # 断言
    assert resp.status_code == 200
    assert result["code"] == 200
    assert result["data"]["username"] == "admin"


@allure.feature("用户模块")
@allure.story("获取用户列表")
def test_get_user_list(token):
    """测试：获取用户列表"""
    url = f"{BASE_URL}/api/v1/users"
    headers = {"Authorization": f"Bearer {token}"}

    resp = requests.get(url, headers=headers)
    result = resp.json()

    assert resp.status_code == 200
    assert result["code"] == 200
    assert "list" in result["data"]


@allure.feature("用户模块")
@allure.story("创建用户")
def test_create_user(token):
    """测试：创建新用户"""
    url = f"{BASE_URL}/api/v1/users"
    headers = {"Authorization": f"Bearer {token}"}

    data = {
        "username": "autotest",
        "password": "123456",
        "email": "auto@test.com"
    }

    resp = requests.post(url, json=data, headers=headers)
    result = resp.json()

    assert resp.status_code == 200
    assert result["code"] == 200
    assert result["data"]["username"] == "autotest"


@allure.feature("用户模块")
@allure.story("更新用户邮箱")
def test_update_user_email(token):
    """测试：更新用户邮箱"""
    url = f"{BASE_URL}/api/v1/users/1"
    headers = {"Authorization": f"Bearer {token}"}

    data = {
        "email": "updated@demo.com"
    }

    resp = requests.put(url, json=data, headers=headers)
    result = resp.json()

    assert resp.status_code == 200
    assert result["code"] == 200
    assert result["data"]["email"] == "updated@demo.com"


@allure.feature("用户模块")
@allure.story("删除用户")
def test_delete_user(token):
    """测试：删除用户"""
    url = f"{BASE_URL}/api/v1/users/2"
    headers = {"Authorization": f"Bearer {token}"}

    resp = requests.delete(url, headers=headers)
    result = resp.json()

    assert resp.status_code == 200
    assert result["code"] == 200