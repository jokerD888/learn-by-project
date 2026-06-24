# 课表设计思路

## 通用三段式

| 段 | 课数 | 内容定位 |
|----|------|----------|
| 基础篇 | 4-6 课 | 安装、第一个程序、核心概念（CRUD/连接/协议）、数据/类型模型 |
| 进阶篇 | 3-5 课 | 持久化、并发、错误处理、扩展机制、生产配置 |
| 高级/实战 | 2-4 课 | 分布式特性、性能调优、综合项目（融合前面所有点） |

总课数控制在 8-16，超过则砍并支线，少于则合并。

## 深度要求（每课自检）

写完一课必须对照 `lesson-completeness.md` 检查。核心公式：

```
概念 → 用法 → 坑点 → 解法
```

四类课各有强制覆盖维度（并发课必须讲 race 解法、接口课必须讲指针接收者陷阱等），
详见 `references/lesson-completeness.md`。

## 切分铁律

1. **一课一主题**。如果第N课目录写出 `+`/`和`/`以及`，立刻拆。
2. **后课不依赖前课的高级特性**。可以依赖前课的基础API。
3. **最后一课必须综合**。模仿 ts-learn 第16课，把前面知识点熔铸成一个能跑的小系统。
4. **每课能独立运行**。即使删了前N-1课的文件，第N课也能跑。

## 各技术参考课表

### Redis（12课）
1. 安装与连接（CLI + 客户端库）
2. String / 数值原子操作
3. List / Hash / Set
4. Sorted Set 与排行榜
5. 过期与淘汰策略
6. 事务 MULTI / WATCH 乐观锁
7. Pub/Sub 与 Stream
8. 持久化 RDB / AOF
9. Lua 脚本与原子组合
10. 分布式锁（SETNX → Redlock）
11. 主从复制与哨兵
12. 实战：限流器 + 排行榜 + 分布式锁三合一

### gRPC（10课）
1. Protobuf 基础与编译
2. Unary RPC（Hello World）
3. Server Streaming
4. Client Streaming
5. Bidirectional Streaming
6. Metadata / Deadline / Cancellation
7. Interceptor（拦截器/中间件）
8. 错误处理与 Status Code
9. TLS 与认证
10. 实战：聊天室或文件传输

### MQ（以 RabbitMQ 为例，10课）
1. 安装与基本概念（Producer/Consumer/Queue）
2. Hello World 队列
3. Work Queue 与公平分发
4. Exchange：Fanout
5. Exchange：Direct + Topic
6. Headers Exchange + RPC 模式
7. 持久化与确认机制（durable/ack）
8. 死信队列与延迟队列
9. 集群与镜像队列
10. 实战：订单异步处理流水线

### Kafka（10课）
1. 安装、Topic、Producer、Consumer
2. 分区与并行
3. 消费者组与 rebalance
4. Offset 管理（自动 vs 手动提交）
5. 顺序保证与幂等
6. 事务消息
7. Kafka Streams 入门
8. Connect 与 Schema Registry
9. 监控与调优要点
10. 实战：日志收集 + 实时统计

### etcd（8课）
1. 安装、Put/Get/Delete
2. Watch 机制
3. Lease 与 KeepAlive
4. 事务（compare-then-do）
5. 分布式锁与 Leader 选举
6. 多版本与历史回溯
7. 集群部署与 Raft 直觉
8. 实战：服务注册与发现

### 其他技术

未列出的技术按"通用三段式"自由切分，但必须保留"最后一课是综合实战"。

## 常见错误

- ❌ 把"安装"独立成一整课 → 合并进第1课开头10行
- ❌ 单独一课讲"理论"不写代码 → 必须有可跑代码
- ❌ 综合实战课用了前面没讲过的高级特性 → 重新规划
