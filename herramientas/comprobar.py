"""Comprueba los archivos sitio/libros/<libro>.json antes de publicar.

- Cada libro tiene sus ocho casillas, con texto y un tipo válido.
- Una casilla que no está pendiente lleva la ruta del capítulo que la respalda.
- La ficha, si está escrita, sigue el molde: 3 o 4 «Elige…», 2 «Mejor otro…»
  y «Lo que cuesta», y cada frase lleva su dato y su ruta.
- sitio/usos.json, la entrada «según para qué»: cada opción lleva un pro y un contra, con su ruta.
- Una ruta es del propio libro, salvo que al lado diga «libro»: entonces es de ese otro.
- Los libros sin columna en el cuadro (Git, IA, el volumen 2 de Python…) llevan otro molde: partes con su número de capítulos
  y los capítulos ya escritos, cada uno con su ruta.
- Todos los libros están en sitio/coleccion.json.
- Con --red, cada ruta tiene que ser una página publicada del libro
  (se mira en https://<libro>.antonychanes.com/myst.xref.json).

Uso: python3 herramientas/comprobar.py [--red]
"""
import json
import sys
import urllib.request
from pathlib import Path

LIBROS = ["c", "cpp", "rust", "go", "haskell", "python", "r", "julia", "mojo", "typescript", "matlab", "sage", "lean", "rattle", "sql"]
APARTE = ["algoritmos", "git", "ia", "programar", "ciberseguridad", "frontend", "docker", "librerias"]  # sin columna en el cuadro: salen en «Alrededor del código»
CLAVES = ["ejecutar", "memoria", "falta", "falla", "tipos", "a-la-vez", "probar", "otro-lenguaje"]
TIPOS = {"m", "c", "e", "n", "p"}

raiz = Path(__file__).resolve().parent.parent / "sitio" / "libros"
red = "--red" in sys.argv
fallos = []
paginas = {}


def pagina_existe(libro, ruta):
    if libro not in paginas:
        url = f"https://{libro}.antonychanes.com/myst.xref.json"
        with urllib.request.urlopen(url, timeout=30) as r:
            datos = json.load(r)
        paginas[libro] = {x["url"] for x in datos["references"] if x.get("kind") == "page"}
    return ruta.split("#")[0] in paginas[libro]


def mira_ruta(libro, donde, ruta):
    if not isinstance(ruta, str) or not ruta.startswith("/capitulos/"):
        fallos.append(f"{libro}: {donde}: la ruta tiene que empezar por /capitulos/ ({ruta!r})")
    elif red and not pagina_existe(libro, ruta):
        fallos.append(f"{libro}: {donde}: {ruta} no es una página publicada del libro")


for libro in LIBROS:
    archivo = raiz / f"{libro}.json"
    if not archivo.exists():
        fallos.append(f"falta {archivo.name}")
        continue
    d = json.loads(archivo.read_text(encoding="utf-8"))
    casillas = d.get("casillas", {})
    if sorted(casillas) != sorted(CLAVES):
        fallos.append(f"{libro}: las casillas tienen que ser exactamente {CLAVES}")
    for clave, c in casillas.items():
        if not c.get("texto"):
            fallos.append(f"{libro}: {clave}: sin texto")
        if c.get("tipo") not in TIPOS:
            fallos.append(f"{libro}: {clave}: tipo {c.get('tipo')!r}; vale m, c, e, n o p")
        if c.get("tipo") in {"m", "c", "e"}:
            if "ruta" not in c:
                fallos.append(f"{libro}: {clave}: una casilla que no está pendiente necesita su ruta")
            else:
                mira_ruta(c.get("libro", libro), clave, c["ruta"])
    f = d.get("ficha")
    if f is not None:
        if not 3 <= len(f.get("si", [])) <= 4:
            fallos.append(f"{libro}: la ficha lleva 3 o 4 frases «Elige… cuando»")
        if len(f.get("no", [])) != 2:
            fallos.append(f"{libro}: la ficha lleva 2 frases «Mejor otro cuando»")
        if not f.get("coste"):
            fallos.append(f"{libro}: falta «Lo que cuesta»")
        for lado in ("si", "no"):
            for n, x in enumerate(f.get(lado, []), 1):
                if not x.get("frase") or not x.get("dato"):
                    fallos.append(f"{libro}: ficha {lado} {n}: falta la frase o el dato")
                mira_ruta(x.get("libro", libro), f"ficha {lado} {n}", x.get("ruta"))
        if "coste_ruta" in f:
            mira_ruta(libro, "ficha coste", f["coste_ruta"])

for libro in APARTE:
    archivo = raiz / f"{libro}.json"
    if not archivo.exists():
        fallos.append(f"falta {archivo.name}")
        continue
    d = json.loads(archivo.read_text(encoding="utf-8"))
    for clave in ("nombre", "lema", "resumen", "partes", "capitulos"):
        if not d.get(clave):
            fallos.append(f"{libro}: falta «{clave}»")
    total = sum(p["capitulos"] for p in d.get("partes", []))
    numeros = [c["n"] for c in d.get("capitulos", [])]
    if numeros != sorted(set(numeros)) or any(not 1 <= n <= total for n in numeros):
        fallos.append(f"{libro}: los capítulos van en orden, sin repetir y entre 1 y {total}")
    for c in d.get("capitulos", []):
        if not c.get("titulo") or not c.get("pregunta"):
            fallos.append(f"{libro}: capítulo {c['n']}: falta el título o la pregunta")
        mira_ruta(libro, f"capítulo {c['n']}", c.get("ruta"))

coleccion = json.loads((raiz.parent / "coleccion.json").read_text(encoding="utf-8"))
if set(coleccion) != set(LIBROS + APARTE):
    fallos.append(f"coleccion.json no tiene los mismos libros: {sorted(set(coleccion) ^ set(LIBROS + APARTE))}")

usos = json.loads((raiz.parent / "usos.json").read_text(encoding="utf-8"))
for u in usos:
    if not any(o["primera"] for o in u["opciones"]):
        fallos.append(f"usos: {u['id']}: falta por dónde empezar")
    for o in u["opciones"]:
        if o["libro"] not in LIBROS:
            fallos.append(f"usos: {u['id']}: {o['libro']} no está en la colección")
        for lado in ("favor", "contra"):
            x = o[lado]
            if not x.get("frase"):
                fallos.append(f"usos: {u['id']}: {o['libro']}: sin {lado}")
            if "url" not in x:
                mira_ruta(x.get("libro", o["libro"]), f"usos {u['id']}", x.get("ruta"))

if fallos:
    print("\n".join(fallos))
    sys.exit(1)
escritas = sum(1 for l in LIBROS if json.loads((raiz / f"{l}.json").read_text())["ficha"])
pendientes = sum(
    1 for l in LIBROS for c in json.loads((raiz / f"{l}.json").read_text())["casillas"].values() if c["tipo"] == "p"
)
print(f"Bien: {len(LIBROS)} libros de lenguajes y {len(APARTE)} aparte, {escritas} fichas escritas, {pendientes} casillas pendientes, {len(usos)} usos" + (" (rutas comprobadas en la web)" if red else ""))
