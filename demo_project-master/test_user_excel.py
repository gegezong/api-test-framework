import allure
import pytest
import requests
import pandas as pd
import json

BASE_URL = "http://127.0.0.1:11011"


# ===================== 读取 Excel =====================
def read_excel(sheet_name):
    df = pd.read_excel("./data/api_data.xlsx", sheet_name=sheet_name)
    # 关键代码：把空值 nan 换成 ""
    df = df.fillna("")
    return df.to_dict("records")


# ===================== token 夹具 =====================
@pytest.fixture(scope="session", name="token")
def get_token():
    res = requests.post(f"{BASE_URL}/auth/login", json={
        "username": "admin",
        "password": "admin123"
    })
    return res.json()["data"]["token"]


# ===================== 登录 =====================
@allure.feature("登录模块")
@allure.story("Excel 数据驱动")
@pytest.mark.parametrize("data", read_excel("login"))
def test_login(data):
    res = requests.post(f"{BASE_URL}/auth/login", json={
        "username": str(data["username"]),
        "password": str(data["password"])
    })
    assert res.status_code == data["exp_http"], data["case_name"]
    assert res.json()["code"] == data["exp_code"], data["case_name"]


# ===================== 创建用户 =====================
@allure.feature("用户模块")
@allure.story("创建用户-Excel")
@pytest.mark.parametrize("data", read_excel("create_user"))
def test_create_user(token, data):
    headers = {"Authorization": f"Bearer {token}"}
    payload = {
        "username": str(data["username"]),
        "password": str(data["password"])
    }
    res = requests.post(f"{BASE_URL}/api/v1/users", json=payload, headers=headers)
    assert res.status_code == data["exp_http"], data["case_name"]
    assert res.json()["code"] == data["exp_code"], data["case_name"]


# ===================== 获取用户 =====================
@allure.feature("用户模块")
@allure.story("获取用户-Excel")
@pytest.mark.parametrize("data", read_excel("get_user"))
def test_get_user(token, data):
    headers = {"Authorization": f"Bearer {token}"}
    res = requests.get(f"{BASE_URL}/api/v1/users/{data['user_id']}", headers=headers)
    assert res.status_code == data["exp_http"], data["case_name"]
    assert res.json()["code"] == data["exp_code"], data["case_name"]


# ===================== 更新用户 =====================
@allure.feature("用户模块")
@allure.story("更新用户-Excel")
@pytest.mark.parametrize("data", read_excel("update_user"))
def test_update_user(token, data):
    headers = {"Authorization": f"Bearer {token}"}
    update_data = json.loads(data["update_data"])
    res = requests.put(f"{BASE_URL}/api/v1/users/{data['user_id']}", json=update_data, headers=headers)
    assert res.status_code == data["exp_http"], data["case_name"]
    assert res.json()["code"] == data["exp_code"], data["case_name"]


# ===================== 删除用户 =====================
@allure.feature("用户模块")
@allure.story("删除用户-Excel")
@pytest.mark.parametrize("data", read_excel("delete_user"))
def test_delete_user(token, data):
    headers = {"Authorization": f"Bearer {token}"}
    res = requests.delete(f"{BASE_URL}/api/v1/users/{data['user_id']}", headers=headers)
    assert res.status_code == data["exp_http"], data["case_name"]
    assert res.json()["code"] == data["exp_code"], data["case_name"]
