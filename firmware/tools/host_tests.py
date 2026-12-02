#!/usr/bin/env python3
"""Build and run the unit tests of the portable core on the build host.

The portable core (firmware/lib/resonance_core) contains no device code, so
it is compiled here with the host C++ compiler and exercised without a board.
Each firmware/tests/test_*.cpp is one test program with its own main().

    python3 firmware/tools/host_tests.py            # build and run everything
    python3 firmware/tools/host_tests.py settings   # only test_settings.cpp

Exit code 0 when every program passes, 1 otherwise, 2 when no compiler or no
test program was found.
"""
import os
import shutil
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

FIRMWARE = Path(__file__).resolve().parent.parent
CORE = FIRMWARE / "lib" / "resonance_core" / "src"
TESTS = FIRMWARE / "tests"
OUT = FIRMWARE.parent / "tmp" / "host_tests"
FLAGS = ["-std=gnu++17", "-O1", "-g", "-Wall", "-Wextra", "-Werror",
         "-fsanitize=address,undefined", "-fno-sanitize-recover=all"]
LINK_FLAGS = ["-fsanitize=address,undefined"]


def compile_one(compiler: str, source: Path, obj: Path) -> bool:
    """Compiles one source; its diagnostics go to the terminal."""
    obj.parent.mkdir(parents=True, exist_ok=True)
    return subprocess.run([compiler, *FLAGS, f"-I{CORE}", f"-I{TESTS}", "-c", str(source),
                           "-o", str(obj)]).returncode == 0


def main() -> int:
    compiler = os.environ.get("CXX") or shutil.which("g++") or shutil.which("clang++")
    if not compiler:
        print("host_tests: no C++ compiler found (g++ or clang++)", file=sys.stderr)
        return 2
    wanted = sys.argv[1:]
    programs = sorted(p for p in TESTS.glob("test_*.cpp")
                      if not wanted or p.stem[len("test_"):] in wanted)
    if not programs:
        print("host_tests: no test program selected", file=sys.stderr)
        return 2
    OUT.mkdir(parents=True, exist_ok=True)
    # The core is compiled once and linked into every program (it used to be
    # compiled again for each one), and the compilations run side by side.
    # Every object is built afresh on each call: nothing stale is ever linked.
    core_sources = sorted(CORE.glob("*.cpp"))
    core_objects = [OUT / "core" / (p.stem + ".o") for p in core_sources]
    test_objects = [OUT / "tests" / (p.stem + ".o") for p in programs]
    jobs = max(1, os.cpu_count() or 1)
    with ThreadPoolExecutor(max_workers=jobs) as pool:
        core_ok = list(pool.map(lambda pair: compile_one(compiler, *pair), zip(core_sources, core_objects)))
        test_ok = list(pool.map(lambda pair: compile_one(compiler, *pair), zip(programs, test_objects)))
    core_fine = all(core_ok)
    if not core_fine:
        for source, ok in zip(core_sources, core_ok):
            if not ok:
                print(f"FAIL {source.name}: the core does not compile")
    failed = 0
    for program, obj, ok in zip(programs, test_objects, test_ok):
        binary = OUT / program.stem
        if not ok or not core_fine or subprocess.run([compiler, *LINK_FLAGS, str(obj),
                                                      *map(str, core_objects), "-o", str(binary)]).returncode != 0:
            print(f"FAIL {program.name}: does not compile")
            failed += 1
            continue
        print(f"== {program.name}")
        if subprocess.run([str(binary)]).returncode != 0:
            failed += 1
    print(f"host_tests: {len(programs)} program(s), {failed} failed")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
