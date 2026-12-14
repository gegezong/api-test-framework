import pytest
import allure


from common.excel_util import ExcelUtil
from core.assert_util import AssertUtil


# pytest test_user_api.py -s -v --alluredir=./reports
# allure serve .\reports


@allure.feature("用户模块")
class TestUser:

    # ==================== 1. 登录 ====================
    @allure.story("登录")
    @pytest.mark.parametrize("data", ExcelUtil.read("login"))
    def test_login(self, req, data):
        res = req.post("/auth/login", {
            "username": str(data["username"]),
            "password": str(data["password"])
        })
        AssertUtil.assert_code(res, data["exp_http"], data["exp_code"], data["case_name"])

    # ==================== 2. 创建用户 ====================
    @allure.story("创建用户")
    @pytest.mark.parametrize("data", ExcelUtil.read("create_user"))
    def test_create_user(self, req, data):
        res = req.post("/api/v1/users", {
            "username": str(data["username"]),
            "password": str(data["password"]),
            "email": str(data["email"])
        })
        AssertUtil.assert_code(res, data["exp_http"], data["exp_code"], data["case_name"])

    # ==================== 3. 获取指定用户 ====================
    @allure.story("获取指定用户")
    @pytest.mark.parametrize("data", ExcelUtil.read("get_user"))
    def test_get_user(self, req, data):
        res = req.get(f"/api/v1/users/{str(data['user_id'])}")
        AssertUtil.assert_code(res, data["exp_http"], data["exp_code"], data["case_name"])

    # ==================== 4. 获取当前登录用户 ====================
    @allure.story("获取当前登录用户")
    @pytest.mark.parametrize("data", ExcelUtil.read("get_current_user"))
    def test_get_current_user(self, req, data):
        res = req.get("/api/v1/user")
        AssertUtil.assert_code(res, data["exp_http"], data["exp_code"], data["case_name"])

    # ==================== 5. 获取用户列表 ====================
    @allure.story("获取用户列表")
    @pytest.mark.parametrize("data", ExcelUtil.read("list_users"))
    def test_list_users(self, req, data):
        res = req.get("/api/v1/users")
        # 额外断言：列表非空（正常场景）
        if data["exp_code"] == 200:
            assert len(res.json()["data"]["list"]) > 0, f"{data['case_name']}：用户列表为空"
        AssertUtil.assert_code(res, data["exp_http"], data["exp_code"], data["case_name"])

    # ==================== 6. 更新用户 ====================
    @allure.story("更新用户")
    @pytest.mark.parametrize("data", ExcelUtil.read("update_user"))
    def test_update_user(self, req, data):
        import json
        update_data = json.loads(data["update_data"])
        res = req.put(f"/api/v1/users/{str(data['user_id'])}", update_data)
        AssertUtil.assert_code(res, data["exp_http"], data["exp_code"], data["case_name"])

    # ==================== 删除用户 ====================
    @allure.story("删除用户")
    @pytest.mark.parametrize("data", ExcelUtil.read("delete_user"))
    def test_delete_user(self, req, data):
        res = req.delete(f"/api/v1/users/{str(data['user_id'])}")
        AssertUtil.assert_code(res, data["exp_http"], data["exp_code"], data["case_name"])
