# 吕正旗策划制作，grok负责实现

from __future__ import annotations


def commit_system(language: str, *, short: bool = False) -> str:
    lang = "Chinese" if language.startswith("zh") else "English"
    prompt = (
        "You write concise Git commit messages using Conventional Commits "
        "(type(optional-scope): subject). "
        f"Write the message in {lang}. "
        "Reply with ONLY the commit message, no quotes or explanation. "
        "Subject line under 72 characters. Use types like feat, fix, docs, refactor, test, chore."
    )
    if short:
        prompt += " Return a single subject line only, with no body or footer."
    return prompt


def commit_user(diff: str) -> str:
    return f"Staged diff:\n\n```\n{diff}\n```\n\nWrite the commit message."


def readme_system(language: str) -> str:
    lang = "Chinese with an English summary section" if language.startswith("zh") else "English"
    return (
        "You draft a clear project README in Markdown. "
        f"Write primarily in {lang}. "
        "Include: title, description, install, usage, config, contributing, license. "
        "Do not invent features that are not supported by the files. "
        "Reply with ONLY the markdown body."
    )


def readme_user(file_list: str, samples: str, project_name: str) -> str:
    return (
        f"Project name: {project_name}\n\n"
        f"Tracked files:\n{file_list}\n\n"
        f"File samples:\n{samples}\n\n"
        "Draft README.md."
    )
