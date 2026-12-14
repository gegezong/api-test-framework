import requests
from common.logger import log


class RequestUtil:
    def __init__(self, token=None):
        self.base_url = "http://127.0.0.1:11011"
        self.session = requests.Session()
        if token:
            self.session.headers.update({
                "Authorization": f"Bearer {token}"
            })

    # 统一发送请求 + 自动打印日志
    def _send(self, method, url, **kwargs):
        full_url = self.base_url + url
        log.info(f"🚀 请求地址：{method} {full_url}")
        log.info(f"📦 请求参数：{kwargs.get('json', {})}")

        res = self.session.request(method, full_url, **kwargs)

        log.info(f"✅ 响应状态：{res.status_code}")
        try:
            log.info(f"📄 响应内容：{res.json()}")
        except:
            log.info(f"📄 响应内容：{res.text}")
        log.info("-" * 80)
        return res

    def post(self, url, json):
        return self._send("POST", url, json=json)

    def get(self, url):
        return self._send("GET", url)

    def put(self, url, json):
        return self._send("PUT", url, json=json)

    def delete(self, url):
        return self._send("DELETE", url)
