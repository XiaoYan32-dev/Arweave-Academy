# MiMo Smart Commit

> AI-Powered Git Commit Message Generator using Xiaomi MiMo API

## Overview

**MiMo Smart Commit** is a CLI tool that automatically generates meaningful git commit messages by analyzing your code changes (diffs) using the Xiaomi MiMo large language model.

No more struggling to write commit messages — just stage your changes and let MiMo handle the rest.

## Features

- Analyzes staged git diffs automatically
- Generates commit messages following [Conventional Commits](https://www.conventionalcommits.org/) format
- Interactive confirmation before committing
- Supports MiMo-V2.5 model via OpenAI-compatible API
- Clean terminal UI with rich formatting

## Tech Stack

- **Language:** Python 3.10+
- **AI Model:** Xiaomi MiMo-V2.5 (via OpenAI-compatible API)
- **Libraries:** openai, python-dotenv, rich

## Quick Start

### 1. Clone & Install

```bash
git clone https://github.com/XiaoYan32-dev/Arweave-Academy.git
cd submissions/XiaoYan32-dev/mimo-orbit-project

pip install -r requirements.txt
```

### 2. Configure API Key

```bash
cp .env.example .env
# Edit .env and add your MiMo API key
```

### 3. Usage

```bash
# Stage your changes first
git add .

# Run the tool
python main.py
```

### Example Output

```
╭─ MiMo Smart Commit ─╮
│ AI-Powered Git Commit Message Generator │
╰──────────────────────╯

Analyzing 42 lines of changes...

╭─ Generated Commit Message ─╮
│ feat: add user authentication with JWT tokens │
╰────────────────────────────╯

Use this commit message? [y/n]:
```

## How It Works

1. Reads your staged git diff (`git diff --cached`)
2. Sends the diff to MiMo-V2.5 API with a specialized prompt
3. MiMo analyzes the code changes and generates a descriptive commit message
4. You review and confirm — then it commits automatically

## Token Usage

Each commit message generation uses approximately **500-1500 tokens** depending on diff size. The tool truncates large diffs to stay efficient.

## License

MIT

---

Built with Xiaomi MiMo API for the **MiMo Orbit 100T Token Program**
