---
name: learn-by-project
description: 用户想从零学习一项新技术（如 gRPC、Redis、MQ/Kafka、etcd、Docker、K8s、Rust、WebGPU、Postgres 等），并希望通过一个可运行的本地项目快速掌握核心知识时使用。触发短语包括"从0学X""帮我学X""想入门X""X速通项目""给我搭个X学习项目""X从零开始"等。生成精炼无废话、项目驱动、渐进式分课的学习仓库（README课表+lesson脚本+逐行注释代码）。不适用于：已有基础后的进阶调优、具体bug排查、纯概念问答。
agent_created: true
---

# Learn by Project

## 何时使用

用户表达"从0学一项技术，要项目化、精炼、能运行"时触发。典型语句：

- "帮我从零学 Redis"
- "想入门 gRPC，搭个项目"
- "给我个 Kafka 速通仓库"
- "MQ 我完全不懂，怎么学"

不要触发：
- "Redis 内存爆了怎么办"（→ 调优/排错）
- "gRPC stream 报 EOF"（→ 调试）
- "什么是 etcd"（→ 概念问答，直接回答即可）

## 用户偏好（已固化，必须遵守）

1. **精炼至上** — 不写废话、不堆官方文档、不写客套引言。每段必有信息密度。
2. **代码逐行注释** — 注释解释"为什么"而非"是什么"。
3. **渐进可运行** — 每课独立可跑，`npm run lesson:NN` / `make lesson-NN` 之类的入口。
4. **从0开始** — 假设零基础，但不假设傻。术语首次出现一句话点破。
5. **执行命令前确认** — 安装依赖、起容器、改环境前先口头同意再做。
6. **风格锚点** — 参照已完结的 `ts-learn` 项目（README三段表格 + `lesson:NN` 脚本 + 每课一个 `.ts` 文件）。

## 工作流

### Step 1：3问澄清（最多3问，能省则省）

在动手前必须明确：

1. **技术与版本** — 例：`Redis 7.x`？`gRPC + Go` 还是 `gRPC + Node`？
2. **项目位置与名字** — 默认放在当前工作目录下的 `<tech>-learn/`，确认即可。
3. **运行环境** — 是否有 Docker？是否允许联网拉镜像？语言 runtime 版本？

✅ Checkpoint：用户三项都明确后再进入 Step 2。否则停下问。

### Step 2：列课表（必须先列后写）

按"基础篇 → 进阶篇 → 高级篇/实战"切分，**8-16 课**为宜。课表用表格输出给用户，等用户点头后再开写。

切分原则见 `references/curriculum-design.md`。

✅ Checkpoint：用户对课表说"OK / 开始 / 继续"才进入 Step 3。

### Step 3：初始化项目骨架

调用：

```bash
# 进入 skill 目录后调用脚本（python 3.8+ 即可）
python scripts/init_learning_project.py \
  --tech <tech-name> \
  --path <project-path> \
  --lessons <count> \
  --runtime <node|python|go|rust|make>
```

脚本生成：
- `README.md`（含三段课表骨架）
- 包管理文件（package.json / go.mod / Cargo.toml / Makefile）
- `src/`（或语言惯例目录）下的 `01-...` 占位文件
- `lesson:NN` / `make lesson-NN` 入口
- `.gitignore`

✅ Checkpoint：项目能跑通"hello world"级别的第01课空壳后再写正文。

### Step 4：逐课撰写（每课一次提交）

**每课一个文件**，结构必须严格遵守：

```
// === Lesson NN：<主题> ===
// 一句话本课目标。

// 1. 概念点（≤3行，必须精炼）
// 2. 代码示例（逐行注释，可直接运行）
// 3. 一个最小练习或对比实验
```

写完一课立即：
1. 跑该课入口验证通过
2. 跑全量类型检查 / lint
3. **对照 `references/lesson-completeness.md` 自检深度**：概念→用法→坑点→解法三段是否完整？该课角色（并发/接口/错误/IO）的强制覆盖维度是否全有？
4. 提交：`feat: lesson NN - <topic>`

详细写作准则见 `references/writing-style.md`，深度标准见 `references/lesson-completeness.md`，反例见 `references/anti-patterns.md`。

✅ Checkpoint：每课写完都要求用户确认"继续下一课"，不擅自连写。

### Step 5：收尾

全部课完成后：
1. 完善 README 三段课表（参照 `assets/README_template.md`）
2. 跑一次完整自检
3. 提交 + push 到 GitHub
4. 在 MEMORY.md 标记"项目已完结"

## 风格红线（违反即重写）

| 红线 | 反例 | 正例 |
|------|------|------|
| 不写客套话 | "本课我们将一起探索..." | 直接进入概念 |
| 不抄文档 | 复制粘贴 Redis 官方命令列表 | 只列本课用到的+一句用法 |
| 不写"是什么" | "Redis 是一个内存数据库..." | "Redis = 内存KV，单线程，命令原子" |
| 注释不水 | `// 设置key` | `// SETNX：仅当不存在时set，分布式锁的原子保证` |
| 不留TODO | `// TODO: 后面讲` | 当课没讲完就别引入这个概念 |
| 不一次塞太多 | 一课讲完 RDB+AOF+主从+集群 | 一课一主题，集群单独成课 |

## 资源索引

| 资源 | 用途 |
|------|------|
| `scripts/init_learning_project.py` | 一键生成项目骨架 |
| `assets/README_template.md` | README 三段课表模板（基础/进阶/高级） |
| `assets/lesson_template.md` | 单课文件结构模板 |
| `references/curriculum-design.md` | 不同技术的课表切分思路 |
| `references/writing-style.md` | 精炼写作的具体规则 |
| `references/anti-patterns.md` | 常见啰嗦/失焦反例 |
| `references/lesson-completeness.md` | 每课内容深度标准：三段式+四类课强制维度 |

## 风格锚点（已被验证的真实项目）

按本 skill 流程产出的开源样例：

- [lua-learn](https://github.com/jokerD888/lua-learn) — 14 课 LuaJIT，游戏服务端方向
- [skynet-learn](https://github.com/jokerD888/skynet-learn) — 10 课 Skynet 源码精读 + mini-Skynet 实战

新建项目时模仿它们的 README 三段表格 + 单课文件结构 + Docker `make lesson-NN` 入口。

用户对"啰嗦"零容忍，发现即立刻重写当前段落。
