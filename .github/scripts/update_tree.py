import os
import re

ROOT_NAME = "Jeshu-Denzil-Deve"
MAX_DEPTH = 2
EXCLUDE = {".git", ".github", "node_modules", "__pycache__", ".venv", "venv", ".idea", ".vscode"}


def count_files(path):
    return sum(len(files) for _, _, files in os.walk(path))


def list_dirs(path):
    return sorted(
        d for d in os.listdir(path)
        if os.path.isdir(os.path.join(path, d))
        and d not in EXCLUDE
        and not d.startswith(".")
    )


def build(path, prefix="", depth=1):
    lines = []
    dirs = list_dirs(path)
    for i, d in enumerate(dirs):
        last = i == len(dirs) - 1
        branch = "└── " if last else "├── "
        full = os.path.join(path, d)
        n = count_files(full)
        label = f"{n} file{'s' if n != 1 else ''}"
        lines.append(f"{prefix}{branch}📁 {d}/  ({label})")
        if depth < MAX_DEPTH:
            ext = "    " if last else "│   "
            lines.extend(build(full, prefix + ext, depth + 1))
    return lines


tree = "\n".join([f"{ROOT_NAME}/"] + build("."))
block = f"<!--REPO_TREE-->\n```\n{tree}\n```\n<!--/REPO_TREE-->"

with open("README.md", encoding="utf-8") as f:
    content = f.read()

new = re.sub(
    r"<!--REPO_TREE-->.*?<!--/REPO_TREE-->",
    lambda _: block,
    content,
    flags=re.DOTALL,
)

if new != content:
    with open("README.md", "w", encoding="utf-8") as f:
        f.write(new)
    print("README updated")
else:
    print("No changes")
