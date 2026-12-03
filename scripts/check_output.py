# Tooling. Exempt from knowledge.md.
import os
import sys

CODE_EXTENSIONS = {".html", ".css", ".js", ".json"}
ASSET_EXTENSIONS = {
    ".png", ".jpg", ".jpeg", ".gif", ".svg", ".webp", ".avif", ".ico",
    ".woff", ".woff2", ".ttf", ".otf",
    ".mp4", ".webm", ".mp3", ".ogg", ".wav",
}
ASSET_DIR = "assets"
EXACT_FILES = {".gitattributes": "* text=auto eol=lf"}


def main():
    target = sys.argv[1] if len(sys.argv) > 1 else "./output"
    if not os.path.isdir(target):
        print(f"FAIL: Output folder does not exist: {target}")
        sys.exit(1)

    failures = []
    for root, dirs, files in os.walk(target, followlinks=False):
        dirs[:] = [d for d in dirs if d != ".git"]
        rel_root = os.path.relpath(root, target)

        for d in list(dirs):
            d_path = os.path.join(root, d)
            if os.path.islink(d_path):
                failures.append((d_path, "Symbolic link not allowed"))
            elif d.startswith("."):
                failures.append((d_path, "Hidden folder not allowed"))

        for f in files:
            f_path = os.path.join(root, f)
            rel_path = f if rel_root == "." else os.path.join(rel_root, f)
            rel_posix = rel_path.replace("\\", "/")

            if os.path.islink(f_path):
                failures.append((rel_posix, "Symbolic link not allowed"))
                continue

            if f in EXACT_FILES:
                if rel_root != ".":
                    failures.append((rel_posix, f"{f} must be in repo root"))
                else:
                    with open(f_path, "r", encoding="utf-8") as fh:
                        content = fh.read().strip()
                    if content != EXACT_FILES[f]:
                        failures.append((rel_posix, f"Content must be exactly: {EXACT_FILES[f]}"))
                continue

            if f.startswith("."):
                failures.append((rel_posix, "Hidden file not allowed"))
                continue

            _, ext = os.path.splitext(f)
            ext = ext.lower()
            if not ext:
                failures.append((rel_posix, "File has no extension"))
                continue

            if ext in CODE_EXTENSIONS:
                continue
            if ext in ASSET_EXTENSIONS:
                top_dir = rel_posix.split("/", 1)[0] if "/" in rel_posix else ""
                if top_dir != ASSET_DIR:
                    failures.append((rel_posix, f"Asset file must be inside {ASSET_DIR}/"))
                continue

            failures.append((rel_posix, f"Extension '{ext}' is not in allow-list"))

    if failures:
        for path, reason in failures:
            print(f"FAIL: {path} — {reason}")
        print(f"Total failures: {len(failures)}")
        sys.exit(1)

    print(f"OK: Output repo '{target}' passed all checks.")


if __name__ == "__main__":
    main()
