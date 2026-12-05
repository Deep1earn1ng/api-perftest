# api-perftest

知识问答类接口的性能测试练习，用 locust 写压测脚本。

> 个人学习项目，用于练习并发梯度设计、指标采集和瓶颈定位。

## 测什么

| 场景 | 并发 | 关注指标 |
|---|---|---|
| 单用户基线 | 1 | 平均响应时间、各阶段耗时 |
| 常规并发 | 50 | TPS、P95 响应时间、错误率 |
| 峰值并发 | 100 | 系统是否降级、有无超时 |
| 压力上限 | 200 | 崩溃点、错误类型分布 |

## 为什么问答接口的性能不能只看平均值

一次问答包含检索 + 生成两段，平均 2s 可能掩盖了 10% 的请求超过 10s。所以必须看 **P95 / P99**，而不是平均值。

## 目录

```
locustfile.py                      压测脚本
data/queries.json                  测试问题集
docs/performance-report-template.md 压测报告模板
requirements.txt
```

## 运行

```bash
pip install -r requirements.txt
locust -f locustfile.py --host http://127.0.0.1:8000
# 浏览器打开 http://localhost:8089 设置并发数
# 或直接命令行模式：
locust -f locustfile.py --headless -u 50 -r 5 -t 3m --host http://127.0.0.1:8000
```

## 待完成

- [ ] 接入真实服务地址
- [ ] 补充不同并发梯度的实测数据
- [ ] 记录瓶颈（检索耗时 vs 生成耗时占比）
- [ ] 补一版优化前后对比
