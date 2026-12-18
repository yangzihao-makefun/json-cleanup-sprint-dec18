#!/usr/bin/env python3
"""JSON cleanup sprint, judged as text.

The entry text is a Node program: one pass into a
Map so the first record per id wins and later
duplicates never overwrite it, then a comparison
sort (never subtraction, so large safe integers
keep their sign), fields preserved untouched,
empty array in, empty array out.
"""

import os

LIMIT = 1000  # gate cap for this bounty
PROGRAM = """// Keep the first record per id, sort by numeric id.
let data = "";
process.stdin.setEncoding("utf8");
process.stdin.on("data", (chunk) => { data += chunk; });
process.stdin.on("end", () => {
  const records = JSON.parse(data || "[]");
  const firstById = new Map();
  for (const record of records) {
    if (!firstById.has(record.id)) firstById.set(record.id, record);
  }
  const kept = [...firstById.values()];
  kept.sort((a, b) => (a.id < b.id ? -1 : a.id > b.id ? 1 : 0));
  process.stdout.write(JSON.stringify(kept));
});"""


def text():
    assert len(PROGRAM) <= LIMIT
    return PROGRAM


def main():
    target = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(target, exist_ok=True)
    with open(os.path.join(target, "entry.txt"), "w") as handle:
        handle.write(text() + "\n")
    print(text())


if __name__ == "__main__":
    main()
