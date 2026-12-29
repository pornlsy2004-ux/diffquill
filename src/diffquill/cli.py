# 吕正旗策划制作，grok负责实现

from __future__ import annotations

import argparse
import sys

from diffquill import __version__
from diffquill.commands.commit import run_commit
from diffquill.commands.config_cmd import run_config
from diffquill.commands.readme_cmd import run_readme


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="diffquill",
        description="LLM helpers for Conventional Commits and README drafts",
    )
    parser.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    sub = parser.add_subparsers(dest="command", required=True)

    p_commit = sub.add_parser("commit", help="propose a commit message from the staged diff")
    p_commit.add_argument("--dry-run", action="store_true", help="print message only; skip commit")
    p_commit.add_argument("--yes", "-y", action="store_true", help="accept proposal; skip prompt")
    p_commit.add_argument("--short", action="store_true", help="request a subject line only")
    p_commit.add_argument("--lang", choices=("en", "zh"), help="output language")
    p_commit.add_argument("--provider", help="override provider (openai|gemini|ollama|fake)")
    p_commit.set_defaults(func=run_commit)

    p_readme = sub.add_parser("readme", help="draft README.md from repo files")
    p_readme.add_argument("--force", action="store_true", help="overwrite without confirmation")
    p_readme.add_argument("--dry-run", action="store_true", help="print draft only")
    p_readme.add_argument("--lang", choices=("en", "zh"), help="output language")
    p_readme.add_argument("--provider", help="override provider")
    p_readme.add_argument("--output", "-o", help="output path (default: README.md)")
    p_readme.set_defaults(func=run_readme)

    p_cfg = sub.add_parser("config", help="show or update local settings")
    cfg_sub = p_cfg.add_subparsers(dest="config_action", required=True)
    cfg_sub.add_parser("show", help="print effective config").set_defaults(func=run_config)
    p_set = cfg_sub.add_parser("set", help="set a config value")
    p_set.add_argument("key", help="provider|model|language|base_url|api_key_env")
    p_set.add_argument("value")
    p_set.set_defaults(func=run_config)

    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    return int(args.func(args))


if __name__ == "__main__":
    sys.exit(main())
