# Tooling. Exempt from knowledge.md.
# Rules 9 to 11 (sentence length, paragraph length, banned modal words) are heuristics.
import os
import re
import sys

VALID_TRIGGERS = {"always_on", "model_decision", "glob", "manual"}
VALID_KEYS = {"trigger", "description", "globs"}
BANNED_MODALS = re.compile(r"\b(should|could|would|may|might)\b", re.IGNORECASE)


def check_rules(errors):
    rules_dir = os.path.join(".agents", "rules")
    if not os.path.isdir(rules_dir):
        errors.append("Missing .agents/rules/ directory.")
        return
    for root, dirs, files in os.walk(rules_dir):
        if root != rules_dir:
            for f in files:
                errors.append(f"Rule file in sub-folder not allowed: {os.path.join(root, f)}")
            continue
        for f in files:
            if not f.endswith(".md"):
                continue
            path = os.path.join(root, f)
            with open(path, "r", encoding="utf-8") as fh:
                lines = fh.read().splitlines()
            if not lines or lines[0].strip() != "---":
                errors.append(f"{path}: Line 1 must be '---'.")
                continue
            end_idx = None
            for i in range(1, len(lines)):
                if lines[i].strip() == "---":
                    end_idx = i
                    break
            if end_idx is None:
                errors.append(f"{path}: Missing closing '---' in frontmatter.")
                continue
            fm = {}
            for i in range(1, end_idx):
                line = lines[i]
                if line.strip().startswith("- "):
                    errors.append(f"{path}: YAML list '- ' not allowed in frontmatter.")
                    continue
                if ":" not in line:
                    errors.append(f"{path}: Invalid frontmatter line: {line}")
                    continue
                key, val = line.split(":", 1)
                key = key.strip()
                val = val.strip()
                if key not in VALID_KEYS:
                    errors.append(f"{path}: Invalid frontmatter key '{key}'.")
                fm[key] = val
            trig = fm.get("trigger", "")
            if trig not in VALID_TRIGGERS:
                errors.append(f"{path}: Invalid trigger '{trig}'.")
            if trig == "model_decision" and "description" not in fm:
                errors.append(f"{path}: model_decision rule must have description.")
            if trig == "glob" and "globs" not in fm:
                errors.append(f"{path}: glob rule must have globs.")
            for qkey in ("description", "globs"):
                if qkey in fm:
                    v = fm[qkey]
                    if not (len(v) >= 2 and v.startswith('"') and v.endswith('"')):
                        errors.append(f"{path}: {qkey} must be a single quoted string.")
                    if qkey == "globs" and (v == '""' or v.startswith("[")):
                        errors.append(f"{path}: globs cannot be empty or start with '['.")


def check_agents_md(errors):
    if not os.path.isfile("AGENTS.md"):
        errors.append("Missing AGENTS.md.")
        return
    with open("AGENTS.md", "r", encoding="utf-8") as fh:
        content = fh.read()
    lines = content.splitlines()
    if len(lines) > 60:
        errors.append(f"AGENTS.md has {len(lines)} lines (max 60).")
    if "knowledge.md" not in content:
        errors.append("AGENTS.md must mention knowledge.md.")


def check_ste_heuristics(errors):
    md_files = []
    for root, dirs, files in os.walk("."):
        dirs[:] = [d for d in dirs if d not in (".git", "output")]
        for f in files:
            if not f.endswith(".md"):
                continue
            if f in ("design.md", "knowledge.md"):
                continue
            md_files.append(os.path.join(root, f))
    for path in md_files:
        with open(path, "r", encoding="utf-8") as fh:
            text = fh.read()
        in_code = False
        in_fm = False
        body_lines = []
        for idx, line in enumerate(text.splitlines()):
            s = line.strip()
            if idx == 0 and s == "---":
                in_fm = True
                continue
            if in_fm:
                if s == "---":
                    in_fm = False
                continue
            if s.startswith("```"):
                in_code = not in_code
                continue
            if not in_code:
                body_lines.append(line)
        paragraphs = "\n".join(body_lines).split("\n\n")
        for p in paragraphs:
            p_clean = " ".join(
                l.strip() for l in p.splitlines()
                if l.strip() and not l.strip().startswith(("#", "|", "-", "*", ">")) and not re.match(r"^\d+\.", l.strip())
            )
            if not p_clean:
                continue
            sentences = [s.strip() for s in re.split(r"[.!?]+", p_clean) if s.strip()]
            if len(sentences) > 6:
                errors.append(f"{path}: Paragraph exceeds 6 sentences ({len(sentences)}).")
            for s in sentences:
                words = s.split()
                if len(words) > 25:
                    errors.append(f"{path}: Sentence exceeds 25 words ({len(words)}): {s[:60]}...")
                m = BANNED_MODALS.search(s)
                if m:
                    errors.append(f"{path}: Banned modal '{m.group(1)}' in: {s[:60]}...")


def main():
    errors = []
    check_rules(errors)
    check_agents_md(errors)
    if not os.path.isfile("knowledge.md"):
        errors.append("Missing knowledge.md in AI repo root.")
    if not os.path.isfile(".gitignore"):
        errors.append("Missing .gitignore.")
    else:
        with open(".gitignore", "r", encoding="utf-8") as fh:
            gi = fh.read()
        if "output" not in gi:
            errors.append(".gitignore must ignore the output folder.")
    check_ste_heuristics(errors)
    if errors:
        for e in errors:
            print(f"FAIL: {e}")
        print(f"Total failures: {len(errors)}")
        sys.exit(1)
    print("OK: All docs checks passed.")


if __name__ == "__main__":
    main()
