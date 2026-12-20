# SPDX-License-Identifier: MIT
"""Cotejar los seis árboles descargados y ejecutar las muestras fijas en Linux."""
import argparse
import csv
import hashlib
import json
from pathlib import Path
import resource
import subprocess
import sys

ROOT = Path(__file__).resolve().parent


def tabla(ruta):
    with (ROOT / ruta).open(encoding="utf-8", newline="") as archivo:
        return list(csv.DictReader(archivo, delimiter="\t"))


def sha(datos):
    return hashlib.sha256(datos).hexdigest()


def exigir(condicion, mensaje):
    if not condicion:
        sys.exit(mensaje)


def inventario(base):
    filas = tabla("evidencia/corpus.tsv")
    fuentes = {f["repositorio"]: f["HEAD"] for f in tabla("evidencia/fuentes.tsv")}
    grupos = {}
    for f in filas:
        repo, ruta = f["repositorio"], f["ruta"]
        datos = (base / repo / ruta).read_bytes()
        exigir(sha(datos) == f["sha256"] and len(datos) == int(f["bytes"])
               and len(b"".join(datos.split())) == int(f["sin_blancos"]), ruta)
        grupos.setdefault(f["sha256"], set()).add(repo)
    for f in filas:
        exigir(len(grupos[f["sha256"]]) == int(f["repos_con_ese_sha256"]), f["ruta"])
    for repo in sorted({f["repositorio"] for f in filas}):
        rutas = subprocess.check_output(
            ["git", "-C", base / repo, "ls-tree", "-r", "--name-only", "-z", fuentes[repo]]
        ).decode().split("\0")
        candidatas = [r for r in rutas if r.lower().endswith((".mal", ".mb", ".malbolge"))]
        exigir(candidatas == [f["ruta"] for f in filas if f["repositorio"] == repo], repo)
    claves = ("program_sha256", "status", "steps", "visited_c", "visited_d",
              "intersection_c_d", "union_c_d", "input_len", "output_len", "stdout_sha256")
    trazas = tabla("evidencia/trazas.tsv")
    for f in trazas:
        ruta = base / "MalbolgArt/results" / f["serie"] / "geometry_metrics.json"
        datos = ruta.read_bytes()
        d = json.loads(datos)
        exigir(sha(datos) == f["sha256_informe"] and d["program_sha256"] in grupos
               and [str(d[k]) for k in claves] == list(f.values())[1:-1]
               and d["visited_c"] + d["visited_d"] == d["union_c_d"] + d["intersection_c_d"], ruta)
    print(len(filas), "rutas,", len(grupos), "huellas,", sum(len(g) > 1 for g in grupos.values()),
          "compartidas,", len(trazas), "informes")


def limitar():
    resource.setrlimit(resource.RLIMIT_AS, (256 << 20, 256 << 20))


def carga(base, vm):
    """Presupuesto cero para observar solo la admisión del cargador."""
    print("repositorio", "ruta", "rc", "stderr_hex", sep="\t")
    for f in tabla("evidencia/corpus.tsv"):
        ruta = base / f["repositorio"] / f["ruta"]
        exigir(sha(ruta.read_bytes()) == f["sha256"], ruta)
        p = subprocess.run([vm.resolve(), ruta, "0"], input=b"", capture_output=True,
                           timeout=10, preexec_fn=limitar)
        exigir(not p.stdout and (p.returncode == 1 or
               (p.returncode == 2 and p.stderr == b"MAX_STEPS: 0 (HALT not reached)\n")), ruta)
        print(f["repositorio"], f["ruta"], p.returncode, p.stderr.hex(), sep="\t")


def entrada(valor):
    if valor == "@65536":
        return bytes(((i * 197 + 43) ^ (i >> 8)) & 255 for i in range(65536))
    if valor in ("@256", "@4096"):
        return bytes(range(256)) * (int(valor[1:]) // 256)
    return bytes.fromhex(valor)


def ejecutar(args):
    casos = tabla("casos/corpus.tsv")
    print("serie", "caso", "archivo", "rc", "stderr_hex", "bytes", "stdout", sep="\t")
    for programa in tabla("evidencia/seleccion.tsv"):
        ruta = args.base / programa["archivo"]
        fuente = ruta.read_bytes()
        exigir(sha(fuente) == programa["sha256"], ruta)
        for c in casos:
            if c["serie"] != programa["serie"]:
                continue
            comando = [args.vm.resolve(), ruta]
            if c["pasos_mb_ref"] != "-":
                if not args.estricto:
                    continue
                comando.append(c["pasos_mb_ref"])
            datos = entrada(c["stdin"])
            p = subprocess.run(comando, input=datos, capture_output=True,
                               timeout=20, preexec_fn=limitar)
            esperado = c["stdout"]
            if esperado.startswith("sha256:"):
                coincide = "sha256:" + sha(p.stdout) == esperado
            else:
                exacto = {"fuente": fuente, "eco": datos}.get(esperado)
                coincide = p.stdout == (bytes.fromhex(esperado) if exacto is None else exacto)
            print(c["serie"], c["caso"], programa["archivo"], p.returncode, p.stderr.hex(),
                  len(p.stdout), (p.stdout.hex() or "-") if len(p.stdout) <= 128 else "sha256:" + sha(p.stdout),
                  sep="\t")
            exigir(coincide and p.returncode == int(c["rc"]) and p.stderr.hex() == c["stderr_hex"],
                   f'Fallo en {ruta}, caso {c["caso"]}')


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("base", type=Path)
    parser.add_argument("--vm", type=Path, help="ejecutar los casos con este intérprete")
    parser.add_argument("--estricto", action="store_true", help="añadir controles propios de mb_ref")
    parser.add_argument("--carga", type=Path, metavar="MB_REF", help="probar solo la carga del corpus")
    args = parser.parse_args()
    if args.carga and (args.vm or args.estricto):
        parser.error("--carga se ejecuta por separado")
    if args.carga:
        carga(args.base, args.carga)
    elif args.vm:
        ejecutar(args)
    elif args.estricto:
        parser.error("--estricto requiere --vm")
    else:
        inventario(args.base)
