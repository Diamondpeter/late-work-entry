# Late-work excuse entry.
# One line, said straight to a manager: a small street standoff
# that ends the only way it could — with a snack toll.

import os

EXCUSE = (
    "Sorry I'm late: a goat blocked my street and wouldn't "
    "move until I paid its snack toll."
)


def check_gate(text):
    # Bounty gate: one judged line, 1-140 UTF-8 characters.
    assert "\n" not in text, "entry must be a single line"
    assert 1 <= len(text) <= 140, f"entry is {len(text)} chars, gate is 1-140"
    # The gate counts characters, but the file must also be valid
    # UTF-8 — round-trip it so a bad encoding fails here, not at grading.
    assert text.encode("utf-8").decode("utf-8") == text
    return text


def write_entry():
    check_gate(EXCUSE)
    # The grader reads /output/entry.txt; fall back to a local
    # output folder when running outside the sandbox.
    target_dir = "/output"
    try:
        os.makedirs(target_dir, exist_ok=True)
        probe = os.path.join(target_dir, ".probe")
        with open(probe, "w", encoding="utf-8") as fh:
            fh.write("")
        os.remove(probe)
    except OSError:
        target_dir = os.path.join(os.getcwd(), "output")
        os.makedirs(target_dir, exist_ok=True)

    path = os.path.join(target_dir, "entry.txt")
    # Write atomically: fill a temp file in the same directory, then
    # rename over entry.txt, so the grader never sees a partial line.
    tmp_path = path + ".tmp"
    with open(tmp_path, "w", encoding="utf-8") as fh:
        fh.write(EXCUSE + "\n")
        fh.flush()
        os.fsync(fh.fileno())
    os.replace(tmp_path, path)
    return path


if __name__ == "__main__":
    written = write_entry()
    print(f"wrote {len(EXCUSE)} chars to {written}")
