# 吕正旗策划制作，grok负责实现

from __future__ import annotations

import subprocess
from pathlib import Path
from typing import List, Optional


class GitError(RuntimeError):
    pass


def _run(args: List[str], cwd: Optional[Path] = None) -> str:
    try:
        proc = subprocess.run(
            args,
            cwd=str(cwd) if cwd else None,
            capture_output=True,
            encoding="utf-8",
            errors="replace",
            check=False,
        )
    except FileNotFoundError as exc:
        raise GitError("git is not installed or not on PATH") from exc
    if proc.returncode != 0:
        err = (proc.stderr or proc.stdout or "").strip()
        raise GitError(err or f"git command failed: {' '.join(args)}")
    return proc.stdout


def repo_root(cwd: Optional[Path] = None) -> Path:
    out = _run(["git", "rev-parse", "--show-toplevel"], cwd=cwd).strip()
    return Path(out)


def staged_diff(cwd: Optional[Path] = None, max_chars: int = 40000) -> str:
    diff = _run(["git", "diff", "--staged"], cwd=cwd)
    if not diff.strip():
        raise GitError("no staged changes — run git add first")
    if len(diff) > max_chars:
        return diff[:max_chars] + "\n\n… [diff truncated]"
    return diff


def commit(message: str, cwd: Optional[Path] = None) -> str:
    return _run(["git", "commit", "-m", message], cwd=cwd)


def list_repo_files(cwd: Optional[Path] = None, max_files: int = 200) -> List[str]:
    root = repo_root(cwd)
    out = _run(["git", "ls-files"], cwd=root)
    files = [line for line in out.splitlines() if line.strip()]
    return files[:max_files]


def sample_file_contents(
    files: List[str],
    root: Path,
    max_files: int = 12,
    max_chars_each: int = 2500,
) -> str:
    chunks: List[str] = []
    preferred = []
    others = []
    for f in files:
        low = f.lower()
        if any(
            low.endswith(ext)
            for ext in (
                ".py",
                ".toml",
                ".md",
                ".yml",
                ".yaml",
                ".json",
                ".rs",
                ".go",
                ".ts",
                ".js",
            )
        ) or low in ("makefile", "dockerfile"):
            preferred.append(f)
        else:
            others.append(f)
    ordered = preferred + others
    for rel in ordered[:max_files]:
        path = root / rel
        if not path.is_file():
            continue
        try:
            text = path.read_text(encoding="utf-8", errors="replace")
        except OSError:
            continue
        if len(text) > max_chars_each:
            text = text[:max_chars_each] + "\n… [truncated]"
        chunks.append(f"### {rel}\n{text}")
    return "\n\n".join(chunks)
