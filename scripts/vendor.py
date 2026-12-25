#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""把上游 wecom/ 同步到目标集成目录（内嵌 vendored 分发）。

用法：
    python scripts/vendor.py <目标集成目录> [目标 wecom 子目录名]

示例：
    python scripts/vendor.py ../ha-wecom/custom_components/wecom_bridge

行为：
    - 复制 wecom/__init__.py、client.py、crypto.py 到 <目标>/wecom/
    - 不覆盖目标目录里其它文件
    - 打印源版本与 commit，便于在集成 README 标注
"""
from __future__ import annotations

import shutil
import subprocess
import sys
from pathlib import Path

SRC = Path(__file__).resolve().parent.parent / "wecom"
FILES = ("__init__.py", "client.py", "crypto.py")


def _version() -> str:
    import re
    text = (SRC / "__init__.py").read_text(encoding="utf-8")
    m = re.search(r"__version__\s*=\s*['\"]([^'\"]+)['\"]", text)
    return m.group(1) if m else "unknown"


def _commit() -> str:
    try:
        return subprocess.check_output(
            ["git", "rev-parse", "--short", "HEAD"],
            cwd=str(SRC.parent), stderr=subprocess.DEVNULL, text=True,
        ).strip()
    except Exception:  # noqa: BLE001
        return "unknown"


def main() -> int:
    if len(sys.argv) < 2:
        print("用法: python scripts/vendor.py <目标集成目录> [wecom]", file=sys.stderr)
        return 2
    target = Path(sys.argv[1]).resolve()
    subdir = sys.argv[2] if len(sys.argv) > 2 else "wecom"
    dst = target / subdir
    dst.mkdir(parents=True, exist_ok=True)
    for name in FILES:
        shutil.copy2(SRC / name, dst / name)
    print(f"已同步 lib-wecom v{_version()} ({_commit()}) -> {dst}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
