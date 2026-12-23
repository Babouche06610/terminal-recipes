#!/usr/bin/env python3
"""Runs every recipe in recipes/ in an empty folder, then writes README.md.

    python3 build.py          write the README
    python3 build.py --check  fail if it is out of date (used by CI)
    python3 build.py -k word  only run the recipes whose title contains the word

A recipe:

    ## Title
    One or two sentences.
    --- setup      creates the problem (not shown)
    --- run        the commands people copy
    --- check      must succeed, or the recipe is wrong (not shown)

`<name>` in the commands is replaced by the variable $name from the setup.
A `--- output` line shows what the commands print.
"""
import pathlib
import re
import subprocess
import sys
import tempfile

ROOT = pathlib.Path(__file__).resolve().parent
PRELUDE = (ROOT / "prelude.sh").read_text(encoding="utf-8")


def slug(title):
    return re.sub(r"[^\w\- ]", "", title.lower()).replace(" ", "-")


def load():
    chapters = []
    for path in sorted((ROOT / "recipes").glob("*.md")):
        head, *blocks = re.split(r"^## ", path.read_text(encoding="utf-8"), flags=re.M)
        recipes = []
        for block in blocks:
            title, rest = block.split("\n", 1)
            text, *parts = re.split(r"^--- (\w+)\n", rest, flags=re.M)
            parts = dict(zip(parts[::2], (p.strip("\n") for p in parts[1::2])))
            if set(parts) - {"setup", "run", "check", "output"} or "run" not in parts:
                sys.exit(f"{path.name}: '{title}' has a wrong part")
            recipes.append({"title": title, "text": text.strip(), **parts})
        chapters.append((head.strip().removeprefix("# "), recipes))
    return chapters


def run(recipe):
    commands = re.sub(r"<(\w+)>", r'"$\1"', recipe["run"])
    script = "\n".join([
        PRELUDE, recipe.get("setup", ""), "echo @@@", commands, "echo @@@", recipe.get("check", "")])
    with tempfile.TemporaryDirectory() as folder:
        done = subprocess.run(["bash", "-eo", "pipefail", "-c", script], cwd=folder, timeout=60,
                              capture_output=True, text=True, stdin=subprocess.DEVNULL)
    if done.returncode or done.stdout.count("@@@") != 2:
        return None, (done.stdout + done.stderr).strip()
    return done.stdout.split("@@@")[1].strip("\n"), ""


def main():
    chapters, only = load(), sys.argv[sys.argv.index("-k") + 1].lower() if "-k" in sys.argv else ""
    count = failed = 0
    toc, body = [], []
    for name, recipes in chapters:
        toc.append(f"**{name}**\n")
        body += [f"## {name}", ""]
        for r in recipes:
            if only not in r["title"].lower():
                continue
            count += 1
            output, error = run(r)
            if output is None:
                failed += 1
                print(f"FAILED: {r['title']}\n{error}\n")
                continue
            toc.append(f"- [{r['title']}](#{slug(r['title'])})")
            body += [f"### {r['title']}", "", r["text"], "", "```sh", r["run"], "```", ""]
            if "output" in r:
                body += ["```text", output, "```", ""]
        toc.append("")
    print(f"{count} recipes run, {failed} failed")
    if failed or only:
        sys.exit(bool(failed))
    intro = (ROOT / "intro.md").read_text(encoding="utf-8").replace("{count}", str(count))
    outro = (ROOT / "outro.md").read_text(encoding="utf-8")
    text = "\n".join([intro, *toc, *body, outro])
    target = ROOT / "README.md"
    if "--check" not in sys.argv:
        target.write_text(text, encoding="utf-8")
    elif target.read_text(encoding="utf-8") != text:
        sys.exit("README.md is out of date. Run python3 build.py")


if __name__ == "__main__":
    main()
