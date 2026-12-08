"""Write one system-prompt line (max 200 characters) that fixes a real coding-agent
failure mode — hallucinated library APIs — to /output/entry.txt.

The line is pasteable unchanged into a system prompt or CLAUDE.md: it names the
exact behavior (open the real docs, quote the exact signature) and closes the
verification loop the agent would otherwise skip.
"""

import os

LINE = "Before calling any library function, open its real documentation and quote the exact signature; never write an API call from memory."

MAX_CHARS = 200


def main():
    assert 1 <= len(LINE) <= MAX_CHARS, len(LINE)
    assert LINE == LINE.strip()
    assert "\n" not in LINE
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
