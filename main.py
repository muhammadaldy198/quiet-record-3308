"""Write the JSON cleanup program to the entry file.

The judged text is the JavaScript itself: one pass
with a Map so the first record per id wins, then an
explicit numeric sort that handles negative and
large safe-integer ids without string ordering.
An empty array needs no special case: the Map stays
empty and the output is an empty array.
"""

import os

PROGRAM = """const fs = require('node:fs');

// Read the whole JSON array of records from stdin.
const records = JSON.parse(fs.readFileSync(0, 'utf8'));

// One pass: the first record for each id wins, and
// later duplicates are dropped with all their data.
const firstById = new Map();
for (const record of records) {
  if (!firstById.has(record.id)) {
    firstById.set(record.id, record);
  }
}

// Sort numerically, so negatives and large safe
// integers order by value, never as strings.
const cleaned = [...firstById.values()].sort(
  (a, b) => (a.id < b.id ? -1 : a.id > b.id ? 1 : 0),
);

// Exactly the resulting array, every field preserved.
process.stdout.write(JSON.stringify(cleaned));
"""


def main() -> None:
    """Write the program text with no trailing newline."""
    # The gate allows 1 to 1000 characters of real text.
    assert 1 <= len(PROGRAM) <= 1000 and PROGRAM.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as handle:
        handle.write(PROGRAM)


if __name__ == "__main__":
    main()
