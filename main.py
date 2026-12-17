"""Write the JSON cleanup program (Node.js 22, standard library only).

The program reads a JSON array from stdin, keeps the first record for
each id, sorts survivors by ascending numeric id, and writes the
resulting JSON array to stdout with every field preserved.
"""

import os

ENTRY = """// JSON cleanup: keep the first record for each id, then sort by numeric id.
// Later duplicates, even with different fields, are dropped; every field of
// each surviving record is preserved exactly as parsed.
const fs = require('node:fs');

const records = JSON.parse(fs.readFileSync(0, 'utf8'));

// One pass: index the first record seen for each id.
const firstById = new Map();
for (const record of records) {
  if (!firstById.has(record.id)) {
    firstById.set(record.id, record);
  }
}

// Explicit comparison keeps negative and large safe-integer ids in
// numeric order, never string order.
const cleaned = [...firstById.values()].sort(
  (a, b) => (a.id < b.id ? -1 : a.id > b.id ? 1 : 0)
);

process.stdout.write(JSON.stringify(cleaned) + '\\n');
"""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
