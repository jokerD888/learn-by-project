# 常见反例（看到立即重写）

## 反例 1：客套开场

```
❌ // === Lesson 03 ===
   // 大家好！本课我们将一起探索 Redis 的列表操作，
   // 在开始之前，让我们先回顾一下前两课的内容...
```

```
✅ // === Lesson 03：List ===
   // 双端队列，常用于消息队列、最近N条记录。
```

## 反例 2：百科定义

```
❌ // Redis 列表是一种简单的字符串列表，按照插入顺序排序。
   // 你可以添加一个元素到列表的头部（左边）或者尾部（右边）。
```

```
✅ // LPUSH 头插，RPUSH 尾插。读用 LRANGE，弹出 LPOP/RPOP。
   // 阻塞版 BLPOP/BRPOP 是消息队列的关键。
```

## 反例 3：文档堆砌

```
❌ // String 命令大全：
   // SET, GET, GETSET, MSET, MGET, INCR, INCRBY, DECR, DECRBY,
   // APPEND, STRLEN, SETRANGE, GETRANGE, SETEX, PSETEX, SETNX, MSETNX...
   // (堆了30个)
```

```
✅ // 本课只用 4 个命令：
   //   SET / GET：基本读写
   //   INCR：原子自增（计数器/限流的基石）
   //   SETNX：仅不存在时写（分布式锁雏形）
```

## 反例 4：注释水

```
❌ const r = await client.get("key")  // 获取key
   if (!r) return null                 // 如果没有就返回null
```

```
✅ // GET 不存在的key返回 null，不抛错；和 HGET 行为一致
   const r = await client.get("key")
   if (!r) return null
```

## 反例 5：一课塞太多

```
❌ Lesson 08：持久化 + 主从 + 哨兵 + 集群
```

```
✅ Lesson 08：持久化 RDB / AOF
   Lesson 11：主从复制与哨兵
   Lesson 12：Cluster 分片
```

## 反例 6：未引入就使用

```
❌ // Lesson 02
   // 用 Pipeline 批量插入100个key...   ← Pipeline 还没讲！
```

```
✅ // Lesson 02
   // 逐个 SET，演示基本读写。
   // (Pipeline 留到 Lesson 07)
```

## 反例 7：没有"为什么"

```
❌ Lesson 09：Lua 脚本
   // EVAL 'return redis.call("SET", KEYS[1], ARGV[1])' 1 mykey myval
   // 用 EVAL 执行 Lua 脚本。
```

```
✅ Lesson 09：Lua 脚本
   // 多命令组合需要原子性时用 Lua（如"先查后改"）。
   // Redis 单线程执行整段脚本，期间不会插入其他命令 → 天然原子。
   // 替代 MULTI/EXEC 的复杂场景。
   // EVAL 'if redis.call("GET",KEYS[1])==ARGV[1] then return redis.call("DEL",KEYS[1]) else return 0 end' 1 lock owner-id
```

## 反例 8：实战课不综合

```
❌ Lesson 12 实战：再写一遍 SET/GET 的封装
```

```
✅ Lesson 12 实战：限流器（INCR+EXPIRE）+ 排行榜（ZSET）
   + 分布式锁（Lua），融合 02/04/09 三课。
```
