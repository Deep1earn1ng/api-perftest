# -*- coding: utf-8 -*-
"""知识问答接口压测脚本

用法:
    locust -f locustfile.py --headless -u 50 -r 5 -t 3m --host http://127.0.0.1:8000
"""
import json
import os
import random

from locust import HttpUser, task, between

HERE = os.path.dirname(os.path.abspath(__file__))
with open(os.path.join(HERE, "data", "queries.json"), encoding="utf-8") as f:
    QUERIES = json.load(f)


class AssistantUser(HttpUser):
    """模拟一个提问用户：先登录拿 token，再连续提问"""

    wait_time = between(1, 3)

    def on_start(self):
        resp = self.client.post("/api/login", json={"username": "perf", "password": "123456"}, name="/api/login")
        self.token = ""
        if resp.status_code == 200:
            self.token = resp.json().get("token", "")
        self.headers = {"Authorization": "Bearer " + self.token, "Content-Type": "application/json"}

    @task(3)
    def ask_question(self):
        payload = {"query": random.choice(QUERIES)}
        with self.client.post("/api/qa", json=payload, headers=self.headers,
                              name="/api/qa", catch_response=True) as resp:
            if resp.status_code != 200:
                resp.failure("status=%s" % resp.status_code)
            else:
                body = resp.json()
                if not body.get("answer"):
                    resp.failure("empty answer")

    @task(1)
    def list_documents(self):
        self.client.get("/api/documents", headers=self.headers, name="/api/documents")
