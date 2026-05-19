# MiMo Orbit 100T Token Program - Form Application

Berikut adalah isi yang bisa kamu copy-paste ke form aplikasi di http://100t.xiaomimimo.com/

---

## Project Name / Nama Proyek

```
MiMo Smart Commit - AI Git Commit Message Generator
```

## Project Description / Deskripsi Proyek

```
MiMo Smart Commit is a developer productivity CLI tool that uses Xiaomi MiMo-V2.5 API to automatically generate meaningful git commit messages from code diffs. It analyzes staged changes, understands the context of modifications, and produces commit messages following Conventional Commits format. This helps developers save time and maintain consistent commit history across projects.
```

## Use Case / Kegunaan

```
Developer Tooling - Automated commit message generation for software engineers. The tool integrates into daily git workflow, reducing friction in version control practices while improving commit quality and documentation.
```

## Target Users / Target Pengguna

```
Software developers, open-source contributors, and engineering teams who want consistent, descriptive commit messages without the manual effort of writing them.
```

## Tech Stack / Teknologi yang Digunakan

```
Python, OpenAI SDK (compatible with MiMo API), MiMo-V2.5 Model, Git CLI
```

## GitHub Repository URL

```
https://github.com/XiaoYan32-dev/Arweave-Academy
```

## Expected Token Usage / Estimasi Penggunaan Token

```
~500-1500 tokens per request. Estimated daily usage: 50-100 commits × 1000 tokens = 50,000-100,000 tokens/day for active development workflow.
```

## How MiMo API is Used / Cara Penggunaan API MiMo

```
The tool sends git diffs as user messages to MiMo-V2.5 chat completions endpoint with a specialized system prompt for generating Conventional Commits format messages. It uses low temperature (0.3) for consistent, deterministic outputs suitable for version control.
```

## Why MiMo? / Kenapa Memilih MiMo?

```
MiMo-V2.5 offers strong code understanding capabilities with efficient token usage. Its reasoning ability makes it ideal for analyzing code diffs and producing contextually accurate commit messages. The OpenAI-compatible API makes integration seamless.
```

---

## Tips Mengisi Form

1. **Jangan copy-paste mentah** — sesuaikan dengan gaya bahasa form-nya
2. **Kalau ada field "proof/demo"** — bisa screenshot terminal output dari tool ini
3. **Kalau ditanya estimasi token** — jawab realistis (~50K-100K/hari)
4. **Kalau ada field tambahan** — mention bahwa ini open-source dan bisa di-scale untuk tim

---

*Good luck dengan aplikasinya!*
