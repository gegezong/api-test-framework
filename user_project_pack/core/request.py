import requests


class RequestUtil:
    def __init__(self, token=None):
        self.base_url = "http://127.0.0.1:11011"
        self.session = requests.Session()
        if token:
            self.session.headers.update({
                "Authorization": f"Bearer {token}"
            })

    def post(self, url, data):
        return self.session.post(self.base_url + url, json=data)

    def get(self, url):
        return self.session.get(self.base_url + url)

    def put(self, url, data):
        return self.session.put(self.base_url + url, json=data)

    def delete(self, url):
        return self.session.delete(self.base_url + url)
