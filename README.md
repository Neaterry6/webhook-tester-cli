# 🪝 Webhook Tester CLI

[![CI](https://github.com/Neaterry6/webhook-tester-cli/actions/workflows/ci.yml/badge.svg)](https://github.com/Neaterry6/webhook-tester-cli/actions/workflows/ci.yml)
![Python](https://img.shields.io/badge/python-3.10%2B-blue)
![Dependencies](https://img.shields.io/badge/dependencies-none-brightgreen)
![License](https://img.shields.io/badge/license-MIT-green)

Receive, inspect, verify and replay webhooks locally — no tunnel account needed for local dev.

Part of the AI & web developer toolkit by [Neaterry6](https://github.com/Neaterry6): [prompt-tester-cli](https://github.com/Neaterry6/prompt-tester-cli) · [llm-cost-calculator](https://github.com/Neaterry6/llm-cost-calculator) · [dataset-cleaner-cli](https://github.com/Neaterry6/dataset-cleaner-cli) · [rag-chunker-toolkit](https://github.com/Neaterry6/rag-chunker-toolkit) · [webhook-tester-cli](https://github.com/Neaterry6/webhook-tester-cli) · [mock-api-server](https://github.com/Neaterry6/mock-api-server) · [env-manager-cli](https://github.com/Neaterry6/env-manager-cli)

## ✨ Features

- **Local receiver** that logs every request to JSONL
- **Inspect** captured webhooks (method, headers, body)
- **Replay** a captured webhook to another URL
- **Signature verify**: HMAC-SHA256 (`sha256=...` style) + send test payloads

## 📦 Install

Requires Python 3.10+. No third-party dependencies.

```bash
pip install git+https://github.com/Neaterry6/webhook-tester-cli
```

Or from source:

```bash
git clone https://github.com/Neaterry6/webhook-tester-cli
cd webhook-tester-cli
pip install -e .
```

## 🚀 Usage

```bash
webhook-tester serve --port 8787 --log webhooks.jsonl
webhook-tester inspect webhooks.jsonl
webhook-tester replay webhooks.jsonl --index 0 --to http://localhost:3000/hook
webhook-tester verify --secret "$SECRET" --signature sha256=abc... --body-file payload.json
webhook-tester send http://localhost:8787/hook --data '{"event":"ping"}' --secret "$SECRET"
```

Run `webhook-tester --help` for every option. See [`examples/`](examples/) for sample inputs.

## ⚖️ Responsible use

Only use this tool on systems, data and accounts you own or have explicit permission to work with. See [SECURITY.md](SECURITY.md).

## 🛠️ Development

```bash
python -m unittest discover -s tests -v
```

## 📄 License

MIT © Akewushola Abdulbakri Temitope ([Neaterry6](https://github.com/Neaterry6)) — see [LICENSE](LICENSE).
