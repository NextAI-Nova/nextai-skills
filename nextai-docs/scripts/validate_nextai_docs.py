#!/usr/bin/env python3
"""Zero-dependency validation suite for the nextai-docs skill package."""

from __future__ import annotations

import argparse
import os
import re
import sys
import unittest
from pathlib import Path
from urllib.parse import urlparse

SKILL_DIR = Path(__file__).resolve().parent.parent
SKILL_MD = SKILL_DIR / "SKILL.md"
OPENAI_YAML = SKILL_DIR / "agents" / "openai.yaml"
README_MD = SKILL_DIR / "README.md"
DOCS_ORIGIN = "https://docs.nextairouter.com"
INSTALL_CMD = "npx skills add NextAI-Nova/nextai-skills@nextai-docs"

SECRET_PATTERNS = (
    ("bearer_token", re.compile(r"Bearer\s+[A-Za-z0-9._-]{16,}")),
    ("openai_style_key", re.compile(r"\bsk-[A-Za-z0-9]{20,}")),
    ("github_pat", re.compile(r"\bghp_[A-Za-z0-9]{20,}")),
    ("aws_access_key", re.compile(r"\bAKIA[0-9A-Z]{16}\b")),
    ("private_key_block", re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----")),
)

HELP_CENTER_DIST: Path | None = None


def parse_frontmatter(text: str) -> dict[str, str]:
    match = re.match(r"^---\n(.*?)\n---\n", text, re.DOTALL)
    if not match:
        raise AssertionError("SKILL.md is missing valid YAML frontmatter")
    data: dict[str, str] = {}
    for line in match.group(1).splitlines():
        line = line.strip()
        if not line or line.startswith("#") or ":" not in line:
            continue
        key, value = line.split(":", 1)
        data[key.strip()] = value.strip().strip('"').strip("'")
    return data


def extract_doc_urls(text: str) -> list[str]:
    pattern = re.compile(r"https://docs\.nextairouter\.com/[^\s)|>`]+")
    return sorted({m.group(0).rstrip(".,;:") for m in pattern.finditer(text)})


class NextAIDocsSkillTests(unittest.TestCase):
    def test_required_files_exist(self) -> None:
        self.assertTrue(SKILL_MD.is_file(), "SKILL.md missing")
        self.assertTrue(OPENAI_YAML.is_file(), "agents/openai.yaml missing")
        self.assertTrue(README_MD.is_file(), "README.md missing")

    def test_frontmatter_contract(self) -> None:
        text = SKILL_MD.read_text(encoding="utf-8")
        fm = parse_frontmatter(text)
        self.assertEqual(fm.get("name"), "nextai-docs")
        self.assertTrue(len(fm.get("description", "")) >= 30)

    def test_openai_yaml_keys(self) -> None:
        text = OPENAI_YAML.read_text(encoding="utf-8")
        for key in ("display_name:", "short_description:", "default_prompt:"):
            self.assertIn(key, text, f"agents/openai.yaml missing {key}")

    def test_readme_install_command(self) -> None:
        text = README_MD.read_text(encoding="utf-8")
        self.assertIn(INSTALL_CMD, text)
        self.assertIn(f"{DOCS_ORIGIN}/skill.md", text)

    def test_core_rules_and_status_codes(self) -> None:
        text = SKILL_MD.read_text(encoding="utf-8")
        for required in (
            "GET https://www.nextairouter.com/v1/models",
            "https://www.nextairouter.com/v1",
            "https://www.nextairouter.com",
            "NEXTAI_API_KEY",
            "/v1/materials",
            "/v1/video/tasks",
            "X-Oneapi-Request-Id",
            "attention_required",
        ):
            self.assertIn(required, text, f"SKILL.md missing core rule token: {required}")
        for code in ("`401`", "`402`", "`403`", "`404`", "`429`", "`5xx`", "`501`"):
            self.assertIn(code, text, f"SKILL.md missing troubleshooting status: {code}")

    def test_doc_urls_clean_and_exclude_deprecated_jimeng(self) -> None:
        urls = extract_doc_urls(SKILL_MD.read_text(encoding="utf-8"))
        urls += extract_doc_urls(README_MD.read_text(encoding="utf-8"))
        urls = sorted(set(urls))
        self.assertGreaterEqual(len(urls), 40, "Expected full routing table of public docs")
        for url in urls:
            parsed = urlparse(url)
            self.assertEqual(parsed.scheme, "https")
            self.assertEqual(parsed.netloc, "docs.nextairouter.com")
            self.assertNotIn("video/jimeng", parsed.path, f"Deprecated hidden page must not be cited: {url}")
            self.assertFalse(parsed.path.startswith("/help/"), f"Legacy redirect path must not be cited: {url}")
            self.assertFalse(parsed.path.endswith(".html"), f"Cite .md/.txt instead of .html: {url}")
            if parsed.path in ("", "/"):
                continue
            self.assertTrue(
                parsed.path.endswith((".md", ".txt")),
                f"Expected .md or .txt URL, got: {url}",
            )

    def test_no_secrets_in_skill_folder(self) -> None:
        for path in sorted(SKILL_DIR.rglob("*")):
            if not path.is_file() or path.suffix in {".pyc"}:
                continue
            if path.resolve() == Path(__file__).resolve():
                continue
            text = path.read_text(encoding="utf-8")
            for name, pattern in SECRET_PATTERNS:
                self.assertIsNone(
                    pattern.search(text),
                    f"Potential secret ({name}) found in {path.relative_to(SKILL_DIR)}",
                )

    def test_cross_check_against_help_center_dist(self) -> None:
        if HELP_CENTER_DIST is None:
            self.skipTest("Pass --help-center-dist or NEXTAI_HELP_CENTER_DIST to cross-check built docs")
        dist = HELP_CENTER_DIST.resolve()
        self.assertTrue(dist.is_dir(), f"Help center dist directory does not exist: {dist}")
        urls = extract_doc_urls(SKILL_MD.read_text(encoding="utf-8"))
        urls += extract_doc_urls(README_MD.read_text(encoding="utf-8"))
        for url in sorted(set(urls)):
            parsed_path = urlparse(url).path
            rel = "index.html" if parsed_path in ("", "/") else parsed_path.lstrip("/")
            target = dist / rel
            self.assertTrue(target.is_file(), f"Cited doc missing from help center dist: {url} -> {target}")


def main(argv: list[str] | None = None) -> int:
    global HELP_CENTER_DIST
    parser = argparse.ArgumentParser(description="Validate the nextai-docs skill package.")
    parser.add_argument(
        "--help-center-dist",
        default=os.environ.get("NEXTAI_HELP_CENTER_DIST", "").strip() or None,
        help="Optional path to built ai-gateway-help-center/dist for URL cross-checking.",
    )
    args, remaining = parser.parse_known_args(argv)
    if args.help_center_dist:
        HELP_CENTER_DIST = Path(args.help_center_dist)
    suite = unittest.defaultTestLoader.loadTestsFromTestCase(NextAIDocsSkillTests)
    result = unittest.TextTestRunner(verbosity=2).run(suite)
    return 0 if result.wasSuccessful() else 1


if __name__ == "__main__":
    raise SystemExit(main())
