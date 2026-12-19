# NextAI Docs Skill

`nextai-docs` is an official lightweight skill for AI coding agents integrating the [NextAI](https://www.nextairouter.com) AI model gateway.

Instead of bundling stale API schemas, it keeps only stable NextAI integration rules and a routing table pointing to the live clean Markdown pages on [docs.nextairouter.com](https://docs.nextairouter.com).

## Install

```bash
npx skills add NextAI-Nova/nextai-skills@nextai-docs
```

This shallow-clones `NextAI-Nova/nextai-skills` and copies `nextai-docs/` into `.agents/skills/nextai-docs/`. Re-run the same command to update.

For agents without CLI installation, share the web-readable mirror directly:

- https://docs.nextairouter.com/skill.md

## What it enforces

- **Never guess model IDs**: verify live models via `GET https://www.nextairouter.com/v1/models`.
- **Protocol-accurate Base URLs**: OpenAI compatible uses `/v1`; Anthropic compatible and Gemini native do not use `/v1`.
- **Live doc routing**: fetch `https://docs.nextairouter.com/llms.txt` or the exact `.md` doc before coding.
- **API key safety**: read from `NEXTAI_API_KEY`; never commit or hardcode real keys.
- **Async media & error triage**: use `/v1/materials` (not `/v1/files`), handle all video terminal states, and troubleshoot by HTTP status code with `X-Oneapi-Request-Id`.

## Validate

```bash
python3 nextai-docs/scripts/validate_nextai_docs.py
```

Optionally verify every cited `https://docs.nextairouter.com/...` URL against a built help-center `dist/` directory:

```bash
python3 nextai-docs/scripts/validate_nextai_docs.py --help-center-dist /path/to/ai-gateway-help-center/dist
```

## Links

- Documentation index: https://docs.nextairouter.com/llms.txt
- Web-readable skill: https://docs.nextairouter.com/skill.md
- NextAI Console: https://www.nextairouter.com
- GitHub: https://github.com/NextAI-Nova/nextai-skills
