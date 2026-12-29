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


def _prompt_choice(message: str) -> str:
    print()
    print(message)
    print("  [a] accept   [e] edit   [r] regenerate   [q] quit")
    while True:
        choice = input("> ").strip().lower()
        if choice in ("a", "e", "r", "q"):
            return choice
        print("please choose a / e / r / q")


def run_commit(args: argparse.Namespace) -> int:
    cfg = load_config()
    language = args.lang or cfg.get("language", "en")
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

    system = commit_system(str(language), short=args.short)
    message: Optional[str] = None
    while True:
        try:
            message = provider.complete(system, commit_user(diff)).strip()
        except ProviderError as exc:
            print(f"error: {exc}", file=sys.stderr)
            return 1
        # strip accidental fences/quotes
        if message.startswith("```"):
            message = message.strip("`").strip()
        print()
        print("Proposed commit message:")
        print("─" * 40)
        print(message)
        print("─" * 40)

        if args.yes or args.dry_run:
            break

        choice = _prompt_choice("What next?")
        if choice == "a":
            break
        if choice == "q":
            print("aborted")
            return 1
        if choice == "e":
            print("Enter new message (single line):")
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
