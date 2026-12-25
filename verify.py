"""Check the asymptotic formula for three primes in arithmetic progression using a local Mathlib build.

python verify.py [--replay] PATH_TO_MATHLIB
With --replay, Lean's kernel checks every declaration again from the compiled file.
"""
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile
import time

ROOT = Path(__file__).resolve().parent
LEAN = "leanprover/lean4:v4.33.1"
MATHLIB = "0df444a360eaa60ab8c11dca51a86af692955474"
HASHES = {
    "OMAStatements/S_mo_452479.lean": "6211e380181c04a33816b979d72213ec38585072be844df38b5447ac0af3770b",
    "PrimeProgressions.lean": "4e33f053ac7f264040f0de6c6d0e584885799e0168cf8f4f7c7da89d10014b86",
}
GUARD = """import PrimeProgressions
example : type_of% @_root_.OMA.S_mo_452479.main := _root_.OMA.solution
#print axioms _root_.OMA.solution
"""


def require(ok, message):
    if not ok:
        raise SystemExit(message)


def main():
    args = [a for a in sys.argv[1:] if a != "--replay"]
    require(len(args) == 1, "Usage: python verify.py [--replay] PATH_TO_MATHLIB")
    lib = Path(args[0]).resolve()
    require((lib / ".lake/build/lib/lean/Mathlib.olean").is_file(), "Build the Mathlib cache first. See VERIFY.md.")
    rev = subprocess.check_output(["git", "-C", str(lib), "rev-parse", "HEAD"]).decode().strip()
    require(rev == MATHLIB, "Unexpected Mathlib revision")
    for name, digest in HASHES.items():
        data = (ROOT / "lean" / name).read_bytes()
        require(hashlib.sha256(data).hexdigest() == digest, "Changed input: " + name)
    print("Both files are identical to the originals of 7 December 2026.")
    # A Mathlib checkout may be standalone or a Lake dependency.
    deps = lib.parent if lib.parent.name == "packages" else lib / ".lake/packages"
    builds = [lib / ".lake/build/lib/lean"]
    for pkg in json.loads((lib / "lake-manifest.json").read_text(encoding="utf-8"))["packages"]:
        path = deps / pkg["name"] / ".lake/build/lib/lean"
        if path.is_dir():
            builds.append(path)
    started = time.monotonic()
    with tempfile.TemporaryDirectory(prefix="primes-") as temp:
        work = Path(temp)
        env = dict(os.environ, LEAN_PATH=os.pathsep.join(map(str, [work, *builds])), ELAN_TOOLCHAIN=LEAN)

        def run(*args, tool="lean"):
            p = subprocess.run([tool, *args], cwd=work, env=env, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
            output = p.stdout.decode("utf-8", errors="replace")
            if p.returncode:
                print(output[-5000:])
                raise SystemExit(p.returncode)
            return output

        version = run("--version").strip()
        require("version 4.33.1" in version, version)
        print(version, "\nMathlib", rev, flush=True)
        for name in HASHES:
            (work / name).parent.mkdir(exist_ok=True)
            shutil.copyfile(ROOT / "lean" / name, work / name)
            output = run("-j4", "-R", ".", "-o", name[:-5] + ".olean", name)
            print("Compiled", name, "after", round(time.monotonic() - started), "s,", output.count(": warning:"), "warnings", flush=True)
        (work / "Guard.lean").write_bytes(GUARD.encode("utf-8"))
        output = run("-j4", "Guard.lean")
        print("OMA.solution has the type of the original statement.")
        found = re.findall(r"'OMA\.solution' depends on axioms:\s*\[([^\]]*)\]", output)
        require(len(found) == 1, output[-1500:])
        axioms = {x.strip() for x in found[0].split(",")}
        require(axioms == {"propext", "Classical.choice", "Quot.sound"}, repr(axioms))
        print("Axioms:", ", ".join(sorted(axioms)))
        if "--replay" in sys.argv:
            print(run("-v", "PrimeProgressions", tool="leanchecker").strip()[-500:])
            print("Replayed PrimeProgressions in the kernel.")
        print("Elapsed seconds:", round(time.monotonic() - started))


if __name__ == "__main__":
    main()
