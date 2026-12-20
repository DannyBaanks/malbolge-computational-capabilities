# SPDX-License-Identifier: MIT
"""Comparar archivos fijos con stdout de una VM Classic externa. Linux, Python 3."""
import argparse
import hashlib
from pathlib import Path
import resource
import subprocess
import sys

ROOT = Path(__file__).resolve().parent
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("vm", type=Path)
parser.add_argument("--quine", action="store_true", help="añadir la quine larga")
args = parser.parse_args()
vm = args.vm.resolve(strict=True)


def limitar():
    mb = 1024 * 1024
    resource.setrlimit(resource.RLIMIT_AS, (256 * mb, 256 * mb))


def comparar(nombre, programa, entrada, esperado):
    try:
        p = subprocess.run([vm, ROOT / "programas" / programa], input=entrada,
                           capture_output=True, timeout=10, preexec_fn=limitar)
    except subprocess.TimeoutExpired:
        sys.exit(f"{nombre} TIEMPO AGOTADO")
    correcto = p.returncode == 0 and not p.stderr and p.stdout == esperado
    salida = (p.stdout.hex() if len(p.stdout) <= 128 else
              "sha256=" + hashlib.sha256(p.stdout).hexdigest())
    print(nombre, programa, f"rc={p.returncode}", f"stderr={p.stderr.hex()}",
          f"bytes={len(p.stdout)}", f"stdout={salida}", "OK" if correcto else "FALLO")
    if not correcto:
        sys.exit(1)


cantidad = 0
for serie, programa, n in [("cat", "CAT-grep.mal", 9), ("solo", "Malbolge-only.mal", 5),
                           ("eco", "echo.mal", 2), ("marca", "CAT-stream.mal", 1),
                           ("llamada", "saludar.mal", 1)]:
    for i in range(1, n + 1):
        caso = ROOT / "casos" / f"{serie}-{i:02}"
        comparar(caso.name, programa, caso.with_suffix(".in").read_bytes(),
                 caso.with_suffix(".out").read_bytes())
        cantidad += 1
if args.quine:
    comparar("quine", "quine.mal", b"", (ROOT / "programas/quine.mal").read_bytes())
    cantidad += 1
print(f"{cantidad} casos verificados")
