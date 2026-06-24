# learn-by-project

> A WorkBuddy / Claude Code skill that turns "I want to learn X" into a runnable, project-driven repo with progressive lessons.

## What it does

When you say things like:

- 「帮我从零学 Redis」 / "Teach me Redis from scratch"
- 「想入门 gRPC，搭个项目」
- 「Kafka 速通仓库」

This skill **does not just give you a tutorial**. It produces an actual, runnable, opinionated repo:

- `README.md` with a 3-section curriculum table (basics / intermediate / advanced+实战)
- A `Makefile` (or `package.json` / `Cargo.toml` etc.) with `lesson-NN` entry points
- One file per lesson, line-by-line annotated, runnable in isolation
- Docker-first runtime when relevant — your local machine stays clean

## Real outputs

Two example projects produced by this skill:

| Repo | Lessons | Topic |
|------|---------|-------|
| [lua-learn](https://github.com/jokerD888/lua-learn) | 14 | LuaJIT for game server backend (协程 / metatable / FFI / mini-Skynet) |
| [skynet-learn](https://github.com/jokerD888/skynet-learn) | 10 | Skynet source code deep-dive + ~400-line mini-Skynet C reimplementation |

## Install

Place the folder under your skills directory:

| Tool | Path |
|------|------|
| WorkBuddy / Claude Code (user-level) | `~/.workbuddy/skills/learn-by-project/` |
| Project-level | `<workspace>/.workbuddy/skills/learn-by-project/` |

Then trigger by saying any "learn X by project" intent.

## Layout

```
learn-by-project/
├── SKILL.md                       skill entry — instructions for the LLM
├── scripts/
│   └── init_learning_project.py   one-shot scaffold (node/python/go/rust/make)
├── assets/
│   ├── README_template.md         3-section curriculum template
│   └── lesson_template.md         single-lesson file template
└── references/
    ├── curriculum-design.md       how to slice a topic into 8–16 lessons
    ├── writing-style.md           concise-by-default writing rules
    ├── anti-patterns.md           verbose / unfocused examples to avoid
    └── lesson-completeness.md     depth standard: every lesson must have concept→usage→pitfall→fix
```

## Design philosophy (brutal version)

- **No filler prose.** "Today we'll explore..." → deleted.
- **Comments explain why, not what.** `// SETNX: atomic only-if-absent for distributed locks` ✅. `// set the key` ❌.
- **One lesson, one file, one runnable entry.** No "we'll do this later".
- **Confirm before scaffolding.** Tech version, project name, runtime — three questions, then commit.
- **Lock the user before starting.** Show the curriculum table; only proceed after user says "OK".
- **One lesson, one commit.** History is the learning log.

Full rules in `references/writing-style.md`. Counter-examples in `references/anti-patterns.md`.

## Manual usage of the scaffold script

If you want to skip the LLM and just bootstrap a repo:

```bash
python scripts/init_learning_project.py \
    --tech Redis \
    --path ./redis-learn \
    --lessons 12 \
    --runtime python
```

Generates the skeleton; you (or an LLM) fill in lesson content.

## License

MIT. Use freely; PRs welcome.
