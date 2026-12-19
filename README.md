# NextAI Skills

Official NextAI skills for AI agents.

## Skills

### ImageForge

Generate and edit images through the fixed NextAI Code image API.

- Skill folder: [`image-forge`](./image-forge)
- API base: `https://www.nextairouter.com/v1`
- Get API Key: https://www.nextairouter.com

### NextAI Docs

Guide AI coding agents to live official NextAI documentation with strict Base URL, `/v1/models` verification, and API key safety rules.

- Skill folder: [`nextai-docs`](./nextai-docs)
- Web-readable mirror: https://docs.nextairouter.com/skill.md
- Full AI documentation index: https://docs.nextairouter.com/llms.txt

## Install

Skills are distributed from this GitHub repository; there is no npm or registry package.

```bash
npx skills add NextAI-Nova/nextai-skills@image-forge
npx skills add NextAI-Nova/nextai-skills@nextai-docs
```

`npx skills` shallow-clones the repository and copies the selected skill folder into `.agents/skills/<skill-name>/`, recording the source commit in `skills-lock.json`. Run the same command to update.

Other agents can clone the repository and point at the folder directly:

```bash
git clone https://github.com/NextAI-Nova/nextai-skills.git
```

## Development

Run tests:

```bash
cd image-forge
python3 scripts/test_image_forge.py
```

```bash
python3 nextai-docs/scripts/validate_nextai_docs.py
```

## Publishing

See [`PUBLISHING.md`](./PUBLISHING.md).
