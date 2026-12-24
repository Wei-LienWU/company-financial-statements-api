"""Run every Python example in the README and in examples/, and compare.

A ```python block followed by a ```text block is an example and its output.
Each is run in a fresh interpreter with this repository's client and the
public demo key, and must print exactly what the page shows. The requests
carry as_of, so the replies do not change when newer reports arrive; the two
markets read through the MCP server are compared by their fields only.

    python tests/check_examples.py            all pages
    python tests/check_examples.py japan      pages whose name has "japan"
    python tests/check_examples.py --write    put the current output in the pages
"""

import glob
import os
import re
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
EXAMPLE = re.compile(r"```python\n(?P<code>.*?)\n```\n\n```text\n(?P<out>.*?)```", re.S)


def run(code):
    env = dict(os.environ, PYTHONPATH=os.path.join(ROOT, "src"), PYTHONIOENCODING="utf-8")
    for key in ("PIT_FUNDAMENTALS_KEY", "TRADING_AGENT_API_KEY"):
        env.pop(key, None)
    done = subprocess.run(
        [sys.executable, "-X", "utf8", "-c", code],
        cwd=os.path.join(ROOT, "examples"), env=env, capture_output=True, timeout=120,
    )
    if done.returncode:
        raise RuntimeError(done.stderr.decode("utf-8", "replace")[-600:])
    return done.stdout.decode("utf-8").replace("\r\n", "\n").rstrip("\n") + "\n"


def first_words(text):
    return [line.split(" ")[0] for line in text.splitlines()]


def check(job):
    path, code, printed, write = job
    name = os.path.relpath(path, ROOT).replace(os.sep, "/")
    try:
        got = run(code)
    except Exception as error:  # noqa: BLE001 - reported below
        return name, None, f"{name}: the example failed\n{error}"
    same = first_words(got) == first_words(printed) if "mcp_request" in code else got == printed
    if same or write:
        return name, got, None
    return name, got, f"{name}: the output differs\n--- printed\n{printed}--- now\n{got}"


def main(args):
    write = "--write" in args
    only = [a for a in args if not a.startswith("--")]
    pages = [os.path.join(ROOT, "README.md")] + sorted(glob.glob(os.path.join(ROOT, "examples", "*.md")))
    pages = [p for p in pages if not only or any(o in os.path.basename(p) for o in only)]
    jobs = []
    for path in pages:
        with open(path, encoding="utf-8") as f:
            text = f.read()
        jobs += [(path, m["code"], m["out"], write) for m in EXAMPLE.finditer(text)]
    with ThreadPoolExecutor(4) as pool:
        results = list(pool.map(check, jobs))
    problems = [r[2] for r in results if r[2]]
    if write and not problems:
        for path in pages:
            with open(path, encoding="utf-8") as f:
                text = f.read()
            outputs = iter([r[1] for r, j in zip(results, jobs) if j[0] == path])
            text = EXAMPLE.sub(lambda m: f"```python\n{m['code']}\n```\n\n```text\n{next(outputs)}```", text)
            with open(path, "w", encoding="utf-8", newline="\n") as f:
                f.write(text)
    print("\n".join(problems) or f"{len(jobs)} examples on {len(pages)} pages print what the pages show")
    return 1 if problems or not jobs else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
