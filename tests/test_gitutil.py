# 吕正旗策划制作，grok负责实现

import subprocess
from pathlib import Path

import pytest

from diffquill.gitutil import GitError, commit, list_repo_files, repo_root, staged_diff


def _git(cwd: Path, *args: str) -> None:
    subprocess.run(["git", *args], cwd=cwd, check=True, capture_output=True, encoding="utf-8")


@pytest.fixture
def repo(tmp_path: Path) -> Path:
    _git(tmp_path, "init")
    _git(tmp_path, "config", "user.name", "Lv zheng qi")
    _git(tmp_path, "config", "user.email", "test@example.com")
    (tmp_path / "app.py").write_text("print('hi')\n", encoding="utf-8")
    _git(tmp_path, "add", "app.py")
    _git(tmp_path, "commit", "-m", "chore: init")
    return tmp_path


def test_staged_diff_and_commit(repo: Path, monkeypatch):
    monkeypatch.chdir(repo)
    app = repo / "examples" / "app.py"
    app.parent.mkdir()
    app.write_text("print('café')\n", encoding="utf-8")
    _git(repo, "add", str(app))
    diff = staged_diff(repo)
    assert "+print('café')" in diff
    out = commit("fix: greeting", repo)
    assert "fix: greeting" in out or out.strip() != ""
    files = list_repo_files(repo)
    assert app.relative_to(repo) in {Path(name) for name in files}
    assert repo_root(repo) == repo.resolve()


def test_no_staged_changes(repo: Path):
    with pytest.raises(GitError, match="no staged"):
        staged_diff(repo)
