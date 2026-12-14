import allure
import pytest
import requests
import yaml

BASE_URL = "http://127.0.0.1:11011"


# 读取 YAML 工具函数
def read_yaml(file_path):
    with open(file_path, "r", encoding="utf-8") as f:
        return yaml.load(f, Loader=yaml.FullLoader)


# ===================== fixture 登录获取token =====================
@pytest.fixture(scope="session", name="token")
def login_and_get_token():
    url = f"{BASE_URL}/auth/login"
    data = {"username": "admin", "password": "admin123"}
    res = requests.post(url, json=data)
    return res.json()["data"]["token"]


# ===================== 登录：YAML数据驱动 =====================
@allure.feature("登录模块")
@allure.story("YAML数据驱动")
@pytest.mark.parametrize("data", read_yaml("./data/login_data.yaml"))
def test_login_yaml(data):
    url = f"{BASE_URL}/auth/login"
    payload = {
        "username": data["username"],
        "password": data["password"]
    }
    res = requests.post(url, json=payload)

    assert res.status_code == data["exp_http"], data["case_name"]
    assert res.json()["code"] == data["exp_code"], data["case_name"]


# ===================== 更新用户：YAML数据驱动 =====================
@allure.feature("用户模块")
@allure.story("更新用户-YAML")
@pytest.mark.parametrize("data", read_yaml("./data/update_data.yaml"))
def test_update_yaml(token, data):
    url = f"{BASE_URL}/api/v1/users/{data['user_id']}"
    headers = {"Authorization": f"Bearer {token}"}
    res = requests.put(url, json=data["update_data"], headers=headers)

    assert res.status_code == data["exp_http"], data["case_name"]
    assert res.json()["code"] == data["exp_code"], data["case_name"]


# ===================== 删除用户：YAML数据驱动 =====================
@allure.feature("用户模块")
@allure.story("删除用户-YAML")
@pytest.mark.parametrize("data", read_yaml("./data/delete_data.yaml"))
def test_delete_yaml(token, data):
    url = f"{BASE_URL}/api/v1/users/{data['user_id']}"
    headers = {"Authorization": f"Bearer {token}"}
    res = requests.delete(url, headers=headers)

    assert res.status_code == data["exp_http"], data["case_name"]
    assert res.json()["code"] == data["exp_code"], data["case_name"]