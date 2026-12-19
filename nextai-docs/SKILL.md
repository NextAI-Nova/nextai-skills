---
name: nextai-docs
description: "Use when integrating, coding against, configuring CLI/IDE/desktop clients for, or troubleshooting errors with the NextAI AI model gateway (chat, responses, Anthropic messages, Gemini, images, videos, audio, embeddings, materials, webhooks, Claude Code, Codex CLI, Gemini CLI, OpenCode, VS Code, IntelliJ, Cherry Studio, OpenClaw)."
---

# NextAI Docs

Official guidance and live documentation router for integrating the **NextAI** unified AI model gateway.

- API & console origin: `https://www.nextairouter.com`
- Official documentation site: `https://docs.nextairouter.com`
- Full AI documentation index: `https://docs.nextairouter.com/llms.txt`
- Web-readable mirror of this skill: `https://docs.nextairouter.com/skill.md`
- Channel bundles:
  - API docs bundle: `https://docs.nextairouter.com/llms-api.txt`
  - Tool setup guides bundle: `https://docs.nextairouter.com/llms-tools.txt`

## 5 Non-Negotiable Rules

1. **Never guess or hardcode model IDs.** Model availability depends on account group, key restrictions, and live platform configuration. Before writing model names into code or tool configs, ask the user or verify with `GET https://www.nextairouter.com/v1/models` (header: `Authorization: Bearer $NEXTAI_API_KEY`). Use only exact returned model IDs.
2. **Match Base URL and auth header to the protocol.**

| Protocol / SDK | Base URL | Auth Header |
|---|---|---|
| OpenAI compatible (Chat, Responses, Embeddings, Rerank, Images, Videos, Audio, Moderations, Materials) | `https://www.nextairouter.com/v1` (**must include `/v1`**) | `Authorization: Bearer YOUR_API_KEY` |
| Anthropic compatible (`/v1/messages`, `/v1/messages/count_tokens`) | `https://www.nextairouter.com` (**no `/v1`**; SDK appends it) | `x-api-key: YOUR_API_KEY` + `anthropic-version: 2023-06-01` |
| Gemini native (`/v1beta/models/{model}:generateContent`) | `https://www.nextairouter.com` (**no `/v1`**; OpenCode `@ai-sdk/google` uses `/v1beta`) | `x-goog-api-key: YOUR_API_KEY` |
| OpenAI Realtime (WebSocket) | `wss://www.nextairouter.com/v1` | `Authorization: Bearer YOUR_API_KEY` (or WebSocket subprotocol in debug-only browser code) |

   All endpoints also accept `Authorization: Bearer YOUR_API_KEY`.
3. **Read the live `.md` doc before coding non-trivial integrations.** Fetch `https://docs.nextairouter.com/llms.txt` first when unsure which page applies, then fetch the specific `.md` page from the routing table below rather than guessing parameters or response shapes.
4. **Never leak API keys.** Always read keys from the `NEXTAI_API_KEY` environment variable or a local user config file. Never hardcode real `sk-xxx` keys into source code, logs, chat replies, or Git commits, and never ship high-privilege keys in frontend browser bundles.
5. **Follow async media rules and status-code troubleshooting.**
   - Use `POST /v1/materials` for reference media upload/storage (OpenAI `/v1/files`, `/v1/fine-tunes`, and `/v1/images/variations` return `501`).
   - Prefer `POST /v1/video/tasks` for video generation. Stop polling on all terminal/attention states (`completed`, `partial`, `failed`, `cancelled`, and `attention_required`).
   - Troubleshoot by HTTP status code: `401` (key/header format), `402` (token quota, account balance, or plan), `403` (IP allowlist, model limit, or group), `404` (missing/extra `/v1` or unavailable model in `/v1/models`), `429` & `5xx` (exponential backoff retry), `501` (switch to the documented NextAI endpoint). Record `X-Oneapi-Request-Id` when escalating issues.

## 4-Step Integration Workflow

1. Identify the user's goal (API call, async media + webhook, client/CLI/IDE setup, or error debugging).
2. Fetch the matching official `.md` page from the routing table below (or `https://docs.nextairouter.com/llms.txt`).
3. Confirm the protocol Base URL (rule 2) and remind or check live models via `GET /v1/models` (rule 1).
4. Write minimal working code using `$NEXTAI_API_KEY` and include basic error handling by HTTP status code.

## Scenario Routing Table

Fetch only the clean `.md` pages relevant to the current task:

| Category | Scenario | Official `.md` Doc |
|---|---|---|
| Overview | Full docs index & AI map | https://docs.nextairouter.com/llms.txt |
| Overview | Getting started overview | https://docs.nextairouter.com/index.md |
| Quick Start | Create & configure API Key, limits, env vars | https://docs.nextairouter.com/getting-started/api-key.md |
| Quick Start | Base URL & auth headers across protocols | https://docs.nextairouter.com/getting-started/base-url.md |
| Quick Start | Official OpenAI / Anthropic / Google GenAI SDK setup | https://docs.nextairouter.com/getting-started/sdk.md |
| Quick Start | Error codes, formats & retry rules | https://docs.nextairouter.com/getting-started/error-codes.md |
| Quick Start | List live available models (`GET /v1/models`) | https://docs.nextairouter.com/models/list-models.md |
| Text | OpenAI Chat Completions (`POST /v1/chat/completions`) | https://docs.nextairouter.com/text/chat-completions.md |
| Text | OpenAI Responses API (`POST /v1/responses`) | https://docs.nextairouter.com/text/responses.md |
| Text | Anthropic Messages API (`POST /v1/messages`) | https://docs.nextairouter.com/text/anthropic-messages.md |
| Text | Count input tokens (`POST /v1/messages/count_tokens`) | https://docs.nextairouter.com/text/count-tokens.md |
| Text | Gemini native (`generateContent` / SSE stream) | https://docs.nextairouter.com/text/gemini-generate-content.md |
| Image | Generate images (`POST /v1/images/generations`) | https://docs.nextairouter.com/image/generations.md |
| Image | Edit images (`POST /v1/images/edits`) | https://docs.nextairouter.com/image/edits.md |
| Image | Async image generation & polling | https://docs.nextairouter.com/image/tasks.md |
| Image | Gemini image generation (incl. Nano Banana) | https://docs.nextairouter.com/image/gemini-image.md |
| Image | Nano Banana multi-layer & transparent RGBA output | https://docs.nextairouter.com/image/nano-banana-layers.md |
| Video | Unified async video tasks overview | https://docs.nextairouter.com/video/overview.md |
| Video | OpenAI-compatible Videos API (`POST /v1/videos`) | https://docs.nextairouter.com/video/openai-videos.md |
| Video | Doubao Seedance video parameters | https://docs.nextairouter.com/video/doubao.md |
| Video | Kling video parameters & native format | https://docs.nextairouter.com/video/kling.md |
| Video | Vidu video parameters | https://docs.nextairouter.com/video/vidu.md |
| Video | Google Veo video parameters | https://docs.nextairouter.com/video/veo.md |
| Assets & Callbacks | Materials upload/list/download/delete (`/v1/materials`) | https://docs.nextairouter.com/getting-started/materials.md |
| Assets & Callbacks | Unified Webhooks & signature verification | https://docs.nextairouter.com/getting-started/webhooks.md |
| Audio & Extensions | Text-to-speech (`POST /v1/audio/speech`) | https://docs.nextairouter.com/audio/speech.md |
| Audio & Extensions | Speech-to-text (`POST /v1/audio/transcriptions`) | https://docs.nextairouter.com/audio/transcriptions.md |
| Audio & Extensions | Audio translation (`POST /v1/audio/translations`) | https://docs.nextairouter.com/audio/translations.md |
| Audio & Extensions | Suno music generation | https://docs.nextairouter.com/audio/suno.md |
| Audio & Extensions | OpenAI Realtime WebSocket | https://docs.nextairouter.com/realtime/openai-realtime.md |
| Audio & Extensions | Text embeddings (`POST /v1/embeddings`) | https://docs.nextairouter.com/embedding/embeddings.md |
| Audio & Extensions | Rerank (`POST /v1/rerank`) | https://docs.nextairouter.com/embedding/rerank.md |
| Audio & Extensions | Content moderation (`POST /v1/moderations`) | https://docs.nextairouter.com/moderation/moderations.md |
| CLI Tools | Claude Code CLI setup (no `/v1`) | https://docs.nextairouter.com/claude-code-cli.md |
| CLI Tools | Codex CLI setup (with `/v1`) | https://docs.nextairouter.com/codex-cli.md |
| CLI Tools | Gemini CLI setup (no `/v1`) | https://docs.nextairouter.com/gemini-cli.md |
| CLI Tools | OpenCode multi-provider setup | https://docs.nextairouter.com/opencode-guide.md |
| IDE Plugins | VS Code / Cursor / Trae setup | https://docs.nextairouter.com/vscode.md |
| IDE Plugins | IntelliJ IDEA / Android Studio / JetBrains setup | https://docs.nextairouter.com/intellij-idea.md |
| Clients | Cherry Studio setup | https://docs.nextairouter.com/cherry-studio.md |
| Clients | OpenClaw + Feishu bot setup | https://docs.nextairouter.com/openclaw-feishu.md |

> For image generation directly inside an agent workflow (with Image Brief confirmation and a local setup UI), use the sibling `image-forge` skill.
