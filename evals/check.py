"""Check saved skill replies against cases.json. Standard library only, calls no model.

python -X utf8 evals/check.py REPLIES_DIR [REPLIES_DIR ...]

Each directory holds one <case id>.md per case: the full reply, with the prompt in a code block.
The "criteria" in cases.json need judgment, so grade those by hand or with a separate model.
"""
import json
import re
import sys
from pathlib import Path


def extract(reply):
    """The first code block, honoring outer fences longer than the ones inside."""
    m = re.search(r"^(`{3,}|~{3,})[^\n]*\n(.*?)^\1\s*$", reply, re.S | re.M)
    return m.group(2).strip() if m else ""


def check(case, prompt):
    fails = [f"missing {p}" for p in case["must"] if not re.search(p, prompt)]
    return fails + [f"should not contain {p}" for p in case["must_not"] if re.search(p, prompt)]


def main(dirs):
    cases = json.loads(Path(__file__).with_name("cases.json").read_text(encoding="utf-8"))
    failed = False
    for d in map(Path, dirs):
        words, total, fails, kept = 0, 0, [], []
        for case in cases:
            prompt = extract((d / f"{case['id']}.md").read_text(encoding="utf-8"))
            if not prompt:  # "nothing to change" is a valid answer; judge it by hand
                kept.append(case["id"])
                continue
            total += len(case["must"]) + len(case["must_not"])
            words += len(prompt.split())
            fails += [f"{case['id']}: {f}" for f in check(case, prompt)]
        print(f"{d}: {total - len(fails)}/{total} checks, {words} words, no rewrite: {', '.join(kept) or 'none'}")
        for f in fails:
            print(f"  FAIL {f}")
        failed |= bool(fails)
    return failed


if __name__ == "__main__":
    assert extract("x\n````\na\n```\nb\n```\n````\ny") == "a\n```\nb\n```"
    assert check({"must": ["a"], "must_not": ["b"]}, "b") == ["missing a", "should not contain b"]
    sys.exit(main(sys.argv[1:]) if sys.argv[1:] else __doc__)
