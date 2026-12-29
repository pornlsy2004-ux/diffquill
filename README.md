# diffquill

用 LLM 从暂存区 diff 写 Conventional Commit 信息，并扫描仓库草稿 README 的开源命令行工具。

**English:** `diffquill` is a small Python CLI that turns your staged Git diff into a Conventional Commit message, and can draft or refresh a `README.md` from the files in your repo. It talks to OpenAI-compatible APIs, Google Gemini, or local Ollama — keys stay in environment variables.

## Features

- `diffquill commit` — read `git diff --staged`, propose a message, accept / edit / regenerate, then commit
- `diffquill readme` — scan tracked files and draft `README.md` (asks before overwrite; `--force` to skip)
- `diffquill config` — set provider, model, language (`en` / `zh`), base URL
- Providers: OpenAI-compatible (`base_url` + API key), Gemini, Ollama, plus a `fake` provider for tests

## Install

```bash
# from source
pip install .

# or editable / tool install
pipx install .
```

Requires Python 3.9+.

## Quick start

```bash
export OPENAI_API_KEY=sk-...          # or GEMINI_API_KEY / use Ollama locally
diffquill config set provider openai
diffquill config set model gpt-4o-mini
diffquill config set language en

git add -p
diffquill commit                      # interactive
diffquill commit --dry-run            # preview only
diffquill readme --dry-run
```

Set `diffquill config set language zh` to see the interactive commit menu in
Chinese. The shortcuts stay `a`, `e`, `r`, and `q`. Use `diffquill commit --lang en`
for a single English session. Command-line help stays in English.

### Environment variables

| Variable | Purpose |
| --- | --- |
| `OPENAI_API_KEY` / `DIFFQUILL_API_KEY` | OpenAI-compatible API key |
| `GEMINI_API_KEY` / `GOOGLE_API_KEY` | Gemini API key |
| `DIFFQUILL_PROVIDER` | `openai` / `gemini` / `ollama` / `fake` |
| `DIFFQUILL_MODEL` | model id |
| `DIFFQUILL_BASE_URL` | OpenAI-compatible or Ollama base URL |
| `DIFFQUILL_LANGUAGE` | `en` or `zh` |
| `DIFFQUILL_CONFIG` | path to config.toml |

Config file default: `~/.config/diffquill/config.toml` (no secrets stored there).

## Development

```bash
python -m venv .venv && source .venv/bin/activate
pip install -e ".[dev]"
pytest
ruff check .
```

## 设计决策 / Design decisions

以下只记录吕正旗亲手做出的选择（之后会继续补充）：

1. **长期方向：做能吸引贡献者的开源工具**  
   吕正旗选择做一个可安装、可扩展、有 CI 和贡献指南的长期开源项目，而不是一次性的课程作业 demo，以便练习与社区协作、积累 GitHub 贡献记录。

<!-- 后续决策写在这里 / Add future decisions below -->
<!--
2. …
-->

## Roadmap — good first issues

See open issues labeled [`good first issue`](https://github.com/pornlsy2004-ux/diffquill/issues?q=is%3Aissue+label%3A%22good+first+issue%22). Ideas:

1. Add a `--short` flag for one-line commits without body
2. Support commit message templates from `.gitmessage`
3. Detect monorepo scopes from changed paths
4. Add Anthropic provider
5. Colored TUI confirmations (rich / textual)
6. Cache last proposal to avoid duplicate API calls
7. `diffquill explain` — summarize an unstaged diff without committing
8. Windows path / encoding polish in tests
9. Translate CLI help strings based on `language` setting
10. Pre-commit hook wrapper script

## Contributing

Please read [CONTRIBUTING.md](CONTRIBUTING.md) and our [Code of Conduct](CODE_OF_CONDUCT.md). Bug reports and feature ideas welcome via Issues / PRs.

## License

MIT © 2026 Lv zheng qi

## Credits

策划制作：吕正旗；实现：grok
