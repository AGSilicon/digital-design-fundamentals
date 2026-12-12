"""Build or serve the course from the repository's Markdown files."""

import argparse
from pathlib import Path
import re
import shutil
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / ".course-src"
CHAPTERS = sorted(ROOT.glob("0[1-8]_*/README.md"))
FENCE = re.compile(r"^ {0,3}(`{3,}|~{3,})(.*)$")
HEADING = re.compile(r"^(#{1,6})\s+(.+)$")


def normalize_headings(markdown):
    """Give legacy chapters one page title and numbered sections at level two."""
    section_index = (
        '<details markdown="1">\n<summary>Jump to a section</summary>\n\n'
        '[TOC]\n\n</details>\n\n'
    )
    markdown = re.sub(r"(?ms)^# Table of Contents\n.*?(?=^# 1\. Introduction\s*$)",
                      lambda match: section_index, markdown, count=1)
    lines = markdown.splitlines()
    fence = None
    section_level = None
    seen_title = False

    for index, line in enumerate(lines):
        marker = FENCE.match(line)
        if fence:
            if marker and marker[1][0] == fence[0] and len(marker[1]) >= len(fence) and not marker[2].strip():
                fence = None
            continue
        if marker:
            fence = marker[1]
            continue

        heading = HEADING.match(line)
        if not heading:
            continue
        hashes, title = heading.groups()
        level = len(hashes)
        if not seen_title:
            seen_title = True
            target = 1
        elif level == 1:
            section_level = 1
            target = 2
        elif section_level == 1:
            target = min(level + 1, 6)
        else:
            target = level
        lines[index] = f"{'#' * target} {title}"

    return "\n".join(lines) + "\n"


def stage():
    SOURCE.mkdir(exist_ok=True)
    shutil.copy2(ROOT / "README.md", SOURCE / "README.md")
    for chapter in CHAPTERS:
        target = SOURCE / chapter.relative_to(ROOT)
        target.parent.mkdir(exist_ok=True)
        target.write_text(normalize_headings(chapter.read_text(encoding="utf-8")), encoding="utf-8")
        for design_file in chapter.parent.glob("*.v"):
            shutil.copy2(design_file, target.parent / design_file.name)
    (SOURCE / "docs").mkdir(exist_ok=True)
    for page in ("README.md", "start-here.md", "visual-plan.md"):
        shutil.copy2(ROOT / "docs" / page, SOURCE / "docs" / page)
    shutil.copytree(ROOT / "assets", SOURCE / "assets", dirs_exist_ok=True)
    shutil.copytree(ROOT / "images", SOURCE / "images", dirs_exist_ok=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=["build", "serve"])
    parser.add_argument("--address", default="127.0.0.1:8000")
    args = parser.parse_args()
    stage()
    command = [sys.executable, "-m", "mkdocs", args.mode]
    if args.mode == "serve":
        command.extend(["--dev-addr", args.address])
    return subprocess.call(command, cwd=ROOT)


if __name__ == "__main__":
    sys.exit(main())
