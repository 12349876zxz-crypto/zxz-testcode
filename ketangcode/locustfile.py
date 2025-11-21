# file: locustfile.py
from locust import HttpUser, task, between

class WebsiteUser(HttpUser):
    # 每个模拟用户在发送请求之间等待 1 到 3 秒
    wait_time = between(1, 3)
    
    @task
    def order_book(self):
        # 模拟发送 POST 请求到 /order 接口
        self.client.post("/order", json={"item": "book", "qty": 1})