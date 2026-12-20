"""Gate + determinism checks. Run: python3 test_entry.py"""

import hashlib
import importlib.util
import os
import subprocess
import sys

CAP = 120
HERE = os.path.dirname(os.path.abspath(__file__))


def load_line():
    spec = importlib.util.spec_from_file_location(
        "entry_main", os.path.join(HERE, "main.py"))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod.entry_text()


def main():
    line = load_line()
    assert isinstance(line, str) and line.strip(), "empty"
    assert "\n" not in line, "more than one line"
    assert 1 <= len(line) <= CAP, f"{len(line)} chars over cap {CAP}"
    line.encode("utf-8")  # UTF-8 encodable
    hashes = []
    for _ in range(2):
        out = subprocess.run([sys.executable, os.path.join(HERE, "main.py")],
                             capture_output=True, check=True)
        with open("/output/entry.txt", "rb") as fh:
            data = fh.read()
        assert data.decode("utf-8") == line, "file != LINE"
        assert out.stdout.decode("utf-8").strip() == line, "stdout != LINE"
        hashes.append(hashlib.sha256(data).hexdigest())
    assert hashes[0] == hashes[1], "two runs differ"
    print(f"OK {len(line)}/{CAP} chars sha256={hashes[0]}")


if __name__ == "__main__":
    main()
