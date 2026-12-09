#!/usr/bin/env python3
"""Validate vfat-docs Retype config, markdown links, images, and built HTML."""

from __future__ import annotations

import argparse
from html.parser import HTMLParser
from pathlib import Path
import re
import sys
import urllib.error
import urllib.parse
import urllib.request

REPO_ROOT = Path(__file__).resolve().parent.parent

FENCED_CODE_RE = re.compile(r"^```.*?^```", re.MULTILINE | re.DOTALL)
INLINE_CODE_RE = re.compile(r"`[^`\n]+`")
MD_IMAGE_RE = re.compile(r"!\[[^\]]*\]\(([^)]+)\)")
MD_LINK_RE = re.compile(r"(?<!!)\[[^\]]*\]\(([^)]+)\)")

EXTERNAL_SCHEMES = ("https://", "http://", "mailto:")
IGNORED_HTML_PREFIXES = ("https://", "http://", "//", "mailto:", "tel:", "data:", "javascript:", "#")
VOID_HTML_TAGS = frozenset(
    {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "param", "source", "track", "wbr"}
)
TEMPLATE_LINK_MARKER = "retype.com/guides/getting-started"


def parse_yaml_scalar(raw_value: str) -> str:
    value = raw_value.strip()
    if value and value[0] in ("'", '"') and len(value) >= 2 and value[-1] == value[0]:
        return value[1:-1]
    return value.split(" #", 1)[0].strip()


def parse_retype_config(config_path: Path) -> tuple[str | None, list[str], list[str]]:
    """Extract branding.logo, exclude entries, and links from retype.yml."""
    logo: str | None = None
    excludes: list[str] = []
    links: list[str] = []

    section: str | None = None
    for raw_line in config_path.read_text(encoding="utf-8").splitlines():
        stripped = raw_line.strip()
        if not stripped or stripped.startswith("#"):
            continue
        indent = len(raw_line) - len(raw_line.lstrip(" "))
        if indent == 0:
            key = stripped.split(":", 1)[0].strip()
            section = key
            continue

        if section == "branding" and stripped.startswith("logo:"):
            logo = parse_yaml_scalar(stripped.split(":", 1)[1])
        elif section == "exclude" and stripped.startswith("-"):
            excludes.append(parse_yaml_scalar(stripped[1:]))
        elif section == "links":
            item = stripped[1:].strip() if stripped.startswith("-") else stripped
            if item.startswith("link:"):
                links.append(parse_yaml_scalar(item.split(":", 1)[1]))

    return logo, excludes, links


def strip_code(markdown: str) -> str:
    text = FENCED_CODE_RE.sub("", markdown)
    return INLINE_CODE_RE.sub("", text)


def clean_md_target(raw_target: str) -> str:
    target = raw_target.strip()
    if target.startswith("<") and ">" in target:
        return target[1 : target.index(">")].strip()
    # Drop optional markdown link title, e.g. path/to/file "Title"
    parts = target.split()
    return parts[0] if parts else ""


def is_within(path: Path, root: Path) -> bool:
    try:
        path.resolve().relative_to(root.resolve())
        return True
    except ValueError:
        return False


def check_source_files(repo_root: Path) -> tuple[list[str], set[str]]:
    errors: list[str] = []
    external_urls: set[str] = set()
    referenced_images: set[Path] = set()

    config_path = repo_root / "retype.yml"
    if not config_path.is_file():
        return ["Missing retype.yml at repository root."], external_urls

    logo, excludes, config_links = parse_retype_config(config_path)
    if logo:
        logo_path = (repo_root / logo).resolve()
        if not logo_path.is_file() or not is_within(logo_path, repo_root):
            errors.append(f"retype.yml: branding.logo does not exist: {logo}")
        else:
            referenced_images.add(logo_path)
    else:
        errors.append("retype.yml: branding.logo is not configured.")

    for link in config_links:
        if TEMPLATE_LINK_MARKER in link:
            errors.append(f"retype.yml: placeholder Retype template link found: {link}")
        if link.startswith(("https://", "http://")):
            external_urls.add(link)

    if "README.md" not in excludes:
        errors.append("retype.yml: exclude list should include README.md to avoid superseded-page warnings.")
    if not any(entry.rstrip("/*") == "scripts" for entry in excludes):
        errors.append("retype.yml: exclude list should exclude scripts/** from published output.")

    md_files = sorted(
        p
        for p in repo_root.rglob("*.md")
        if not any(part.startswith(".") for part in p.relative_to(repo_root).parts)
    )

    for md_path in md_files:
        rel_md = md_path.relative_to(repo_root)
        cleaned = strip_code(md_path.read_text(encoding="utf-8"))

        for match in MD_IMAGE_RE.finditer(cleaned):
            target = clean_md_target(match.group(1))
            if not target or target.startswith(("https://", "http://")):
                continue
            target_no_query = urllib.parse.unquote(target.split("#", 1)[0].split("?", 1)[0])
            resolved = (
                (repo_root / target_no_query.lstrip("/")).resolve()
                if target_no_query.startswith("/")
                else (md_path.parent / target_no_query).resolve()
            )
            if not resolved.is_file() or not is_within(resolved, repo_root):
                errors.append(f"{rel_md}: broken image reference: {target}")
            else:
                referenced_images.add(resolved)

        for match in MD_LINK_RE.finditer(cleaned):
            target = clean_md_target(match.group(1))
            if not target or target.startswith("#"):
                continue
            if target.startswith(EXTERNAL_SCHEMES):
                if target.startswith(("https://", "http://")):
                    external_urls.add(target)
                continue

            target_no_query = urllib.parse.unquote(target.split("#", 1)[0].split("?", 1)[0])
            base = (
                (repo_root / target_no_query.lstrip("/")).resolve()
                if target_no_query.startswith("/")
                else (md_path.parent / target_no_query).resolve()
            )
            candidates = [base, base.with_suffix(".md"), base / "index.md"]
            if not any(c.is_file() and is_within(c, repo_root) for c in candidates):
                errors.append(f"{rel_md}: broken or scheme-less link target: {target}")

    img_dir = repo_root / "img"
    if img_dir.is_dir():
        for img_path in sorted(p for p in img_dir.rglob("*") if p.is_file()):
            if img_path.resolve() not in referenced_images:
                errors.append(f"Orphaned unreferenced image asset: {img_path.relative_to(repo_root)}")

    return errors, external_urls


class HtmlAssetCollector(HTMLParser):
    """Collect relative href/src references and header branding logo state."""

    def __init__(self) -> None:
        super().__init__()
        self.refs: list[tuple[str, str]] = []
        self.external_hrefs: list[str] = []
        self._in_branding_logo = False
        self._branding_depth = 0
        self.has_branding_logo_img = False

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        attr_map = {k.lower(): (v or "") for k, v in attrs}
        if tag == "a" and attr_map.get("id") == "retype-branding-logo":
            self._in_branding_logo = True
            self._branding_depth = 1
        elif self._in_branding_logo:
            if tag == "img" and attr_map.get("src"):
                self.has_branding_logo_img = True
            elif tag not in VOID_HTML_TAGS:
                self._branding_depth += 1

        if tag in ("a", "link") and "href" in attr_map:
            href = attr_map["href"].strip()
            if href.startswith(("https://", "http://")):
                self.external_hrefs.append(href)
            elif href and not href.startswith(IGNORED_HTML_PREFIXES):
                self.refs.append(("href", href))
        elif tag in ("img", "script", "source") and "src" in attr_map:
            src = attr_map["src"].strip()
            if src and not src.startswith(IGNORED_HTML_PREFIXES):
                self.refs.append(("src", src))

    def handle_endtag(self, tag: str) -> None:
        if self._in_branding_logo and tag not in VOID_HTML_TAGS:
            self._branding_depth -= 1
            if self._branding_depth <= 0:
                self._in_branding_logo = False
                self._branding_depth = 0


def check_built_output(output_dir: Path) -> list[str]:
    errors: list[str] = []
    if not output_dir.is_dir():
        return [f"Built output directory does not exist: {output_dir}"]

    for required in ("index.html", "CNAME", "robots.txt"):
        if not (output_dir / required).is_file():
            errors.append(f"Built output missing required file: {required}")

    if not ((output_dir / "sitemap.xml").is_file() or (output_dir / "sitemap.xml.gz").is_file()):
        errors.append("Built output missing sitemap.xml / sitemap.xml.gz.")

    for forbidden in ("scripts", "README.md"):
        if (output_dir / forbidden).exists():
            errors.append(f"Excluded path leaked into built output: {forbidden}")

    html_files = sorted(output_dir.rglob("*.html"))
    if not html_files:
        return errors + [f"No HTML files found in built output: {output_dir}"]

    for html_path in html_files:
        rel_html = html_path.relative_to(output_dir)
        parser = HtmlAssetCollector()
        parser.feed(html_path.read_text(encoding="utf-8", errors="replace"))

        if rel_html == Path("index.html") and not parser.has_branding_logo_img:
            errors.append("Built index.html is missing the branding logo <img> inside #retype-branding-logo.")

        for href in parser.external_hrefs:
            if TEMPLATE_LINK_MARKER in href:
                errors.append(f"{rel_html}: placeholder Retype template link in built HTML: {href}")

        for attr, ref in parser.refs:
            clean = urllib.parse.unquote(ref.split("#", 1)[0].split("?", 1)[0])
            if not clean:
                continue
            target = (
                (output_dir / clean.lstrip("/")).resolve()
                if clean.startswith("/")
                else (html_path.parent / clean).resolve()
            )
            exists = is_within(target, output_dir) and (
                target.is_file() or (target.is_dir() and (target / "index.html").is_file())
            )
            if not exists:
                errors.append(f"{rel_html}: broken relative {attr}: {ref}")

    return errors


def check_external_urls(urls: set[str]) -> list[str]:
    errors: list[str] = []
    for url in sorted(urls):
        req = urllib.request.Request(
            url,
            headers={"User-Agent": "Mozilla/5.0 (compatible; vfat-docs-check/1.0)"},
        )
        try:
            with urllib.request.urlopen(req, timeout=20) as resp:
                if resp.status >= 400:
                    errors.append(f"External URL returned HTTP {resp.status}: {url}")
        except urllib.error.HTTPError as exc:
            errors.append(f"External URL returned HTTP {exc.code}: {url}")
        except Exception as exc:
            errors.append(f"External URL failed ({exc}): {url}")
    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate vfat-docs sources and Retype output.")
    parser.add_argument(
        "--output-dir",
        type=Path,
        default=None,
        help="Path to the Retype-generated output directory to verify.",
    )
    parser.add_argument(
        "--check-external",
        action="store_true",
        help="Also verify HTTP 200 status for every external http(s) URL.",
    )
    args = parser.parse_args()

    errors, external_urls = check_source_files(REPO_ROOT)

    if args.output_dir is not None:
        errors.extend(check_built_output(args.output_dir.resolve()))

    if args.check_external:
        errors.extend(check_external_urls(external_urls))

    if errors:
        print("vfat-docs validation FAILED:", file=sys.stderr)
        for err in errors:
            print(f"  - {err}", file=sys.stderr)
        return 1

    print(
        f"vfat-docs validation PASSED "
        f"(checked {len(external_urls)} external URLs{' online' if args.check_external else ' syntactically'}"
        f"{f', output={args.output_dir}' if args.output_dir else ''})."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
