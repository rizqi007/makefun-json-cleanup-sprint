import sys

ENTRY = """// Keep the first record for each id, then sort by numeric id.
let input = "";
process.stdin.setEncoding("utf8");
process.stdin.on("data", (chunk) => { input += chunk; });
process.stdin.on("end", () => {
  const records = JSON.parse(input);
  const firstById = new Map();

  // One pass: later duplicates never replace the first record.
  for (const record of records) {
    if (!firstById.has(record.id)) {
      firstById.set(record.id, record);
    }
  }

  // Compare directly instead of subtracting, so ordering stays
  // exact for negative and large safe-integer ids.
  const result = [...firstById.values()]
    .sort((a, b) => (a.id > b.id) - (a.id < b.id));
  process.stdout.write(JSON.stringify(result));
});
"""


def main():
    sys.stdout.write(ENTRY)
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as output:
            output.write(ENTRY)
    except OSError:
        pass


if __name__ == "__main__":
    main()
