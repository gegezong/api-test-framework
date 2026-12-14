import allure
import pytest
import requests
import yaml

BASE_URL = "http://127.0.0.1:11011"

# 读取 YAML 指定模块
def read_yaml(file_path, case_key):
    with open(file_path, "r", encoding="utf-8") as f:
        data = yaml.load(f, Loader=yaml.FullLoader)
    return data[case_key]

# 登录获取 token
@pytest.fixture(scope="session", name="token")
def login_and_get_token():
    url = f"{BASE_URL}/auth/login"
    data = {"username": "admin", "password": "admin123"}
    res = requests.post(url, json=data)
    return res.json()["data"]["token"]

# ==================== 登录 ====================
@allure.feature("登录模块")
@allure.story("YAML数据驱动")
@pytest.mark.parametrize("data", read_yaml("./data/api_data.yaml", "login_cases"))
def test_login(data):
    res = requests.post(f"{BASE_URL}/auth/login", json={
        "username": data["username"],
        "password": data["password"]
    })
    assert res.status_code == data["exp_http"], data["case_name"]
    assert res.json()["code"] == data["exp_code"], data["case_name"]

# ==================== 创建用户 ====================
@allure.feature("用户模块")
@allure.story("创建用户-YAML")
@pytest.mark.parametrize("data", read_yaml("./data/api_data.yaml", "create_user_cases"))
def test_create_user(token, data):
    headers = {"Authorization": f"Bearer {token}"}
    payload = {
        "username": data["username"],
        "password": data["password"],
        "email": data["email"]
    }
    res = requests.post(f"{BASE_URL}/api/v1/users", json=payload, headers=headers)
    assert res.status_code == data["exp_http"], data["case_name"]
    assert res.json()["code"] == data["exp_code"], data["case_name"]

# ==================== 获取用户 ====================
@allure.feature("用户模块")
@allure.story("获取用户-YAML")
@pytest.mark.parametrize("data", read_yaml("./data/api_data.yaml", "get_user_cases"))
def test_get_user(token, data):
    headers = {"Authorization": f"Bearer {token}"}
    res = requests.get(f"{BASE_URL}/api/v1/users/{data['user_id']}", headers=headers)
    assert res.status_code == data["exp_http"], data["case_name"]
    assert res.json()["code"] == data["exp_code"], data["case_name"]

# ==================== 更新用户 ====================
@allure.feature("用户模块")
@allure.story("更新用户-YAML")
@pytest.mark.parametrize("data", read_yaml("./data/api_data.yaml", "update_cases"))
def test_update_user(token, data):
    headers = {"Authorization": f"Bearer {token}"}
    res = requests.put(f"{BASE_URL}/api/v1/users/{data['user_id']}", json=data["update_data"], headers=headers)
    assert res.status_code == data["exp_http"], data["case_name"]
    assert res.json()["code"] == data["exp_code"], data["case_name"]

# ==================== 删除用户 ====================
@allure.feature("用户模块")
@allure.story("删除用户-YAML")
@pytest.mark.parametrize("data", read_yaml("./data/api_data.yaml", "delete_cases"))
def test_delete_user(token, data):
    headers = {"Authorization": f"Bearer {token}"}
    res = requests.delete(f"{BASE_URL}/api/v1/users/{data['user_id']}", headers=headers)
    assert res.status_code == data["exp_http"], data["case_name"]
    assert res.json()["code"] == data["exp_code"], data["case_name"]