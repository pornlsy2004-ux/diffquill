# 吕正旗策划制作，grok负责实现

from __future__ import annotations

import argparse
import sys
from typing import Optional

from diffquill.config import load_config, resolve_api_key
from diffquill.gitutil import GitError, staged_diff
from diffquill.gitutil import commit as git_commit
from diffquill.prompts import commit_system, commit_user
from diffquill.providers import ProviderError, build_provider


def _prompt_choice(chinese: bool) -> str:
    print()
    if chinese:
        print("下一步？")
        print("  [a] 接受   [e] 编辑   [r] 重新生成   [q] 退出")
    else:
        print("What next?")
        print("  [a] accept   [e] edit   [r] regenerate   [q] quit")
    while True:
        choice = input("> ").strip().lower()
        if choice in ("a", "e", "r", "q"):
            return choice
        print("请选择 a / e / r / q" if chinese else "please choose a / e / r / q")


def run_commit(args: argparse.Namespace) -> int:
    cfg = load_config()
    language = str(args.lang or cfg.get("language", "en")).lower()
    chinese = language.startswith("zh") and not (args.yes or args.dry_run)
    if args.provider:
        cfg["provider"] = args.provider

    try:
        diff = staged_diff()
    except GitError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1

    try:
        provider = build_provider(cfg, api_key=resolve_api_key(cfg))
    except ProviderError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1

    message: Optional[str] = None
    while True:
        try:
            message = provider.complete(commit_system(language), commit_user(diff)).strip()
        except ProviderError as exc:
            print(f"error: {exc}", file=sys.stderr)
            return 1
        # strip accidental fences/quotes
        if message.startswith("```"):
            message = message.strip("`").strip()
        print()
        print("建议的提交信息：" if chinese else "Proposed commit message:")
        print("─" * 40)
        print(message)
        print("─" * 40)

        if args.yes or args.dry_run:
            break

        choice = _prompt_choice(chinese)
        if choice == "a":
            break
        if choice == "q":
            print("已取消" if chinese else "aborted")
            return 1
        if choice == "e":
            print("请输入新的提交信息（单行）：" if chinese else "Enter new message (single line):")
            edited = input("> ").strip()
            if edited:
                message = edited
            break
        # regenerate loops

    assert message is not None
    if args.dry_run:
        print("(dry-run) not committing")
        return 0

    try:
        out = git_commit(message)
    except GitError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    print(out.strip() or "committed")
    return 0
