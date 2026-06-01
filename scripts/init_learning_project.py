#!/usr/bin/env python3
"""
init_learning_project.py — 一键生成"从0学X"项目骨架。

风格锚点：ts-learn（README 三段表格 + lesson:NN 脚本 + 每课一文件）。
"""

import argparse
import json
import os
import sys
from pathlib import Path

RUNTIME_CFG = {
    "node": {
        "ext": "ts",
        "src_dir": "src",
        "deps_file": "package.json",
        "install": "npm install",
        "check": "npx tsc --noEmit",
        "lesson_prefix": "npm run lesson:",
    },
    "python": {
        "ext": "py",
        "src_dir": "src",
        "deps_file": "requirements.txt",
        "install": "pip install -r requirements.txt",
        "check": "python -m py_compile src/*.py",
        "lesson_prefix": "python src/",
    },
    "go": {
        "ext": "go",
        "src_dir": "lessons",
        "deps_file": "go.mod",
        "install": "go mod tidy",
        "check": "go build ./...",
        "lesson_prefix": "go run ./lessons/",
    },
    "rust": {
        "ext": "rs",
        "src_dir": "src/bin",
        "deps_file": "Cargo.toml",
        "install": "cargo build",
        "check": "cargo check",
        "lesson_prefix": "cargo run --bin lesson",
    },
    "make": {
        "ext": "sh",
        "src_dir": "lessons",
        "deps_file": "Makefile",
        "install": "make install",
        "check": "make check",
        "lesson_prefix": "make lesson-",
    },
}


def write_node(root: Path, tech: str, lessons: int) -> None:
    pkg = {
        "name": f"{tech.lower()}-learn",
        "version": "0.1.0",
        "private": True,
        "type": "module",
        "scripts": {
            "check": "tsc --noEmit",
            **{f"lesson:{i:02d}": f"tsx src/{i:02d}-todo.ts" for i in range(1, lessons + 1)},
        },
        "devDependencies": {
            "typescript": "^5.4.0",
            "tsx": "^4.7.0",
            "@types/node": "^20.0.0",
        },
    }
    (root / "package.json").write_text(json.dumps(pkg, indent=2), encoding="utf-8")

    tsconfig = {
        "compilerOptions": {
            "target": "ES2022",
            "module": "ESNext",
            "moduleResolution": "Bundler",
            "strict": True,
            "noEmit": True,
            "skipLibCheck": True,
            "esModuleInterop": True,
        },
        "include": ["src/**/*"],
    }
    (root / "tsconfig.json").write_text(json.dumps(tsconfig, indent=2), encoding="utf-8")


def write_python(root: Path, tech: str, lessons: int) -> None:
    (root / "requirements.txt").write_text("# add deps here\n", encoding="utf-8")


def write_go(root: Path, tech: str, lessons: int) -> None:
    mod = f"{tech.lower()}-learn"
    (root / "go.mod").write_text(f"module {mod}\n\ngo 1.22\n", encoding="utf-8")


def write_rust(root: Path, tech: str, lessons: int) -> None:
    cargo = f'''[package]
name = "{tech.lower()}-learn"
version = "0.1.0"
edition = "2021"

[[bin]]
name = "lesson01"
path = "src/bin/01-todo.rs"
'''
    (root / "Cargo.toml").write_text(cargo, encoding="utf-8")


def write_make(root: Path, tech: str, lessons: int) -> None:
    targets = "\n".join(
        f"lesson-{i:02d}:\n\t@bash lessons/{i:02d}-todo.sh" for i in range(1, lessons + 1)
    )
    mk = f"install:\n\t@echo TODO: install deps\n\ncheck:\n\t@echo TODO: check\n\n{targets}\n"
    (root / "Makefile").write_text(mk, encoding="utf-8")


WRITERS = {
    "node": write_node,
    "python": write_python,
    "go": write_go,
    "rust": write_rust,
    "make": write_make,
}


def lesson_skeleton(ext: str, n: int, tech: str) -> str:
    cmt = "//" if ext in ("ts", "go", "rs") else "#"
    return (
        f"{cmt} === Lesson {n:02d}：TODO（替换为本课主题） ===\n"
        f"{cmt} 一句话本课目标。\n\n"
        f"{cmt} ── 概念点 ──\n"
        f"{cmt} 1. TODO\n"
        f"{cmt} 2. TODO\n\n"
        f"{cmt} ── 代码示例 ──\n"
        f"{cmt} TODO：可运行的最小例子\n\n"
        f"{cmt} ── 练习/对比 ──\n"
        f"{cmt} TODO\n"
    )


def render_readme(tech: str, cfg: dict, lessons: int) -> str:
    ext = cfg["ext"]
    rows = "\n".join(
        f"| {i:02d} | TODO | `{i:02d}-todo.{ext}` |" for i in range(1, lessons + 1)
    )
    return f"""# {tech} 从 0 学习

按阶段学习 {tech}，每课三件事：理解概念 → 写练习 → 跑通验证。

## 常用命令

```bash
{cfg['install']}
{cfg['check']}
{cfg['lesson_prefix']}01
```

## 学习路线

| 课 | 主题 | 文件 |
|----|------|------|
{rows}

> 课表细分（基础/进阶/高级）将在课程编写时填充。
"""


def main() -> int:
    p = argparse.ArgumentParser()
    p.add_argument("--tech", required=True, help="技术名 (Redis/gRPC/Kafka/...)")
    p.add_argument("--path", required=True, help="项目路径")
    p.add_argument("--lessons", type=int, default=10, help="课程数 (8-16)")
    p.add_argument(
        "--runtime",
        required=True,
        choices=list(RUNTIME_CFG.keys()),
        help="运行时类型",
    )
    args = p.parse_args()

    if not (8 <= args.lessons <= 16):
        print(f"⚠ 建议课数 8-16，当前 {args.lessons}", file=sys.stderr)

    cfg = RUNTIME_CFG[args.runtime]
    root = Path(args.path).resolve()
    src = root / cfg["src_dir"]
    src.mkdir(parents=True, exist_ok=True)

    # 写运行时特定文件
    WRITERS[args.runtime](root, args.tech, args.lessons)

    # 写每课占位
    for i in range(1, args.lessons + 1):
        fname = f"{i:02d}-todo.{cfg['ext']}"
        (src / fname).write_text(lesson_skeleton(cfg["ext"], i, args.tech), encoding="utf-8")

    # README
    (root / "README.md").write_text(render_readme(args.tech, cfg, args.lessons), encoding="utf-8")

    # .gitignore（保守通用）
    gitignore = "node_modules/\ndist/\ntarget/\n__pycache__/\n*.pyc\n.env\n.DS_Store\n"
    (root / ".gitignore").write_text(gitignore, encoding="utf-8")

    print(f"✓ 已初始化 {args.tech} 学习项目：{root}")
    print(f"  运行时：{args.runtime}  课数：{args.lessons}")
    print(f"  下一步：cd {root} && {cfg['install']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
