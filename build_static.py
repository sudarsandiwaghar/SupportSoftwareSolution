"""
Static Site Generator for Support Software Solutions (SSS) Corporate Website.

Renders the Flask templates and Python content modules (`data/company.py`,
`data/industries.py`) into clean, self-contained static HTML/CSS/image files
ready for GitHub Pages (default output: `docs/`).

Usage:
    python build_static.py
    python build_static.py --output docs
    python build_static.py --base-url /sss-website/
"""

import argparse
import os
import re
import shutil
from pathlib import Path

from app import app
from data.industries import INDUSTRIES

BASE_DIR = Path(__file__).resolve().parent
STATIC_SRC_DIR = BASE_DIR / "static"

# Matches href="/..." or src="/..." (excluding protocol-relative "//...")
INTERNAL_ABS_ATTR_RE = re.compile(r'(?P<attr>href|src)=(?P<quote>["\'])/(?!/)(?P<path>[^"\']*)(?P=quote)')


def rewrite_links_for_depth(html_text: str, depth: int) -> str:
    """Convert Flask root-absolute internal links into relative paths for static hosting."""
    prefix = "../" * depth

    def _replace(match: re.Match) -> str:
        attr = match.group("attr")
        quote = match.group("quote")
        rel_path = match.group("path")

        if rel_path == "":
            target = prefix if prefix else "./"
        elif rel_path.startswith("#"):
            target = f"{prefix}{rel_path}" if prefix else rel_path
        else:
            target = f"{prefix}{rel_path}"

        return f"{attr}={quote}{target}{quote}"

    return INTERNAL_ABS_ATTR_RE.sub(_replace, html_text)


def rewrite_links_for_base_url(html_text: str, base_url: str) -> str:
    """Prefix root-absolute links with `base_url` (used for 404.html served at arbitrary paths)."""
    normalized = base_url if base_url.startswith("/") else f"/{base_url}"
    if not normalized.endswith("/"):
        normalized = f"{normalized}/"

    if normalized == "/":
        return html_text

    def _replace(match: re.Match) -> str:
        attr = match.group("attr")
        quote = match.group("quote")
        rel_path = match.group("path")
        return f"{attr}={quote}{normalized}{rel_path}{quote}"

    return INTERNAL_ABS_ATTR_RE.sub(_replace, html_text)


def clean_output_dir(output_dir: Path) -> None:
    """Clear previous build artifacts while preserving GitHub Pages CNAME if present."""
    if not output_dir.exists():
        output_dir.mkdir(parents=True, exist_ok=True)
        return

    for item in output_dir.iterdir():
        if item.name == "CNAME":
            continue
        if item.is_dir():
            shutil.rmtree(item)
        else:
            item.unlink()


def build_static_site(output_dir: Path, base_url: str = "/") -> list[Path]:
    """Render all Flask pages and copy static assets into `output_dir`."""
    output_dir = output_dir.resolve()
    clean_output_dir(output_dir)

    # Prevent GitHub Pages from running Jekyll processing on static assets/folders
    nojekyll_path = output_dir / ".nojekyll"
    nojekyll_path.write_text("", encoding="utf-8")

    generated_files: list[Path] = [nojekyll_path]
    client = app.test_client()

    # 1. Landing page -> <output_dir>/index.html
    resp_index = client.get("/")
    if resp_index.status_code != 200:
        raise RuntimeError(f"Expected 200 for '/', got {resp_index.status_code}")
    index_html = rewrite_links_for_depth(resp_index.data.decode("utf-8"), depth=0)
    index_path = output_dir / "index.html"
    index_path.write_text(index_html, encoding="utf-8")
    generated_files.append(index_path)

    # 2. Seven industry detail pages -> <output_dir>/industries/<slug>/index.html
    for ind in INDUSTRIES:
        slug = ind["slug"]
        route = f"/industries/{slug}/"
        resp_ind = client.get(route)
        if resp_ind.status_code != 200:
            raise RuntimeError(f"Expected 200 for '{route}', got {resp_ind.status_code}")

        ind_html = rewrite_links_for_depth(resp_ind.data.decode("utf-8"), depth=2)
        ind_dir = output_dir / "industries" / slug
        ind_dir.mkdir(parents=True, exist_ok=True)
        ind_path = ind_dir / "index.html"
        ind_path.write_text(ind_html, encoding="utf-8")
        generated_files.append(ind_path)

    # 3. Branded 404 page -> <output_dir>/404.html
    resp_404 = client.get("/__static_build_404_probe__")
    if resp_404.status_code != 404:
        raise RuntimeError(f"Expected 404 for unknown route, got {resp_404.status_code}")
    page_404_html = rewrite_links_for_base_url(resp_404.data.decode("utf-8"), base_url=base_url)
    page_404_path = output_dir / "404.html"
    page_404_path.write_text(page_404_html, encoding="utf-8")
    generated_files.append(page_404_path)

    # 4. Copy static assets -> <output_dir>/static/
    static_dest_dir = output_dir / "static"
    if STATIC_SRC_DIR.exists():
        shutil.copytree(STATIC_SRC_DIR, static_dest_dir, dirs_exist_ok=True)
        for root, _, files in os.walk(static_dest_dir):
            for filename in sorted(files):
                generated_files.append(Path(root) / filename)

    return generated_files


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Build static HTML output from the Support Software Solutions Flask app."
    )
    parser.add_argument(
        "--output",
        default="docs",
        help="Output directory for generated static files (default: docs)",
    )
    parser.add_argument(
        "--base-url",
        default="/",
        help="Root base URL path for 404.html links (default: /, or /<repo-name>/ for GitHub Pages subpath)",
    )
    args = parser.parse_args()

    out_path = (BASE_DIR / args.output) if not Path(args.output).is_absolute() else Path(args.output)
    files = build_static_site(out_path, base_url=args.base_url)

    print(f"Static build complete in: {out_path}")
    for file_path in files:
        rel = file_path.relative_to(out_path)
        size = file_path.stat().st_size
        print(f"  - {rel.as_posix()} ({size} bytes)")


if __name__ == "__main__":
    main()
