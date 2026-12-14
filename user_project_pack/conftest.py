import pytest
from core.request import RequestUtil


# 作用域（scope）：控制夹具生命周期
# session：整个测试会话一次。 还有function(默认)、class、moudle
@pytest.fixture(scope="session")
def token():
    # 1. 创建一个 不带token 的请求工具（登录接口不需要token）
    req = RequestUtil()
    # 2. 发送登录请求，拿到 token
    res = req.post("/auth/login", {"username": "admin", "password": "admin123"})
    # 3. 从登录结果里取出 token 并返回
    return res.json()["data"]["token"]


# 把 token 放进工具里，每个测试函数运行一次
@pytest.fixture(scope="function")
def req(token):      # 👈 这里直接接收上面的 token！
    return RequestUtil(token)    # 👈 把 token 传给 RequestUtil！
