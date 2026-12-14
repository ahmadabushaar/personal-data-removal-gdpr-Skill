# Personal Data Removal GDPR

Finds and removes your own personal data online: search engines, data brokers, GDPR requests and takedowns.

![license](https://img.shields.io/badge/license-MIT-green) ![language](https://img.shields.io/badge/language-EN-orange) ![format](https://img.shields.io/badge/format-Agent%20Skill%20(SKILL.md)-blue) ![secrets](https://img.shields.io/badge/secrets-gitleaks%20scanned-brightgreen)

> **Your own data only** (or a client who asked you in writing). Not for finding other people.

## What this is

An **Agent Skill**: a `SKILL.md` file with instructions, plus helper files (`references/`, `scripts/`, `assets/`). It follows the open [Agent Skills](https://agentskills.io) format, so it works with any AI agent or LLM, not one vendor. The agent loads it only when your request matches. The skill's instructions are written in English; the agent answers in your language.

## Features

- For your own data only (or a client who asked for their own audit), with consent and identity checks.
- Finds where your name, address, phone or photo appears: search engines, people-search and directory sites, data breaches.
- Builds an exposure register, then runs the takedowns with ready-made GDPR requests.
- Escalates legally when a site doesn't respond, and sets up ongoing monitoring.

## Example prompts

Just ask in plain language, in any language. For example:

> My home address shows up on Google, help me remove it

> Check if my email was in a data breach

> Remove my phone number from people-search sites

> Do a full digital footprint audit for my business

## What you get

An exposure register, sent removal requests, and a monitoring plan.

## Install

**Any coding agent** (Claude Code, OpenAI Codex, Gemini CLI, Cursor, GitHub Copilot, Windsurf and more), one command:

```bash
npx skills add ahmadabushaar/personal-data-removal-gdpr-Skill
```

**Manually:** clone this repo into your agent's skills folder, for example:

```bash
git clone https://github.com/ahmadabushaar/personal-data-removal-gdpr-Skill.git ~/.claude/skills/digital-footprint-protection   # Claude Code
git clone https://github.com/ahmadabushaar/personal-data-removal-gdpr-Skill.git .agents/skills/digital-footprint-protection     # Codex and other agents (project folder)
```

**Claude.ai / Claude Desktop:** download this repo as ZIP and upload it under *Settings → Capabilities → Skills*.

**Any chat LLM** (ChatGPT, Gemini, Mistral, local models): paste `SKILL.md` into the system prompt or custom instructions, and attach the files from `references/` when the instructions point to them.

## Before you run it

This skill includes scripts in `scripts/`. Read them before use, like any code you download. See [SECURITY.md](SECURITY.md).

## License

MIT.

<div dir="rtl">

## بالعربي

بتلاقي معلوماتك الشخصية المنشورة على النت (عنوان، رقم، صور، تسريبات) وبتساعدك تحذفها بطلبات GDPR جاهزة. لبياناتك أنت بس.

هاي سكل (Agent Skill) بتشتغل مع أي وكيل ذكاء اصطناعي أو أي LLM، مو بس Claude. ركّبها بأمر واحد: `npx skills add ahmadabushaar/personal-data-removal-gdpr-Skill`، أو انسخ محتوى `SKILL.md` كتعليمات للموديل اللي بتستعملو.

</div>

---

Made by [@ahmadabushaar](https://github.com/ahmadabushaar). More skills: see my profile.
