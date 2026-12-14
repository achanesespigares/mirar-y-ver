# Mirar y ver · la colección

Portada de la colección «Mirar y ver · cómo piensa tu código» (AC Institut), en
<https://mirar-y-ver.antonychanes.com>.

- `sitio/index.html`: el cuadro comparativo. Doce lenguajes y ocho preguntas,
  con las cifras medidas en el proyecto común de contar palabras y una ficha
  por lenguaje. Cada casilla enlaza con el capítulo del libro que la respalda.
- `sitio/libros/<libro>.json`: lo de cada libro, uno por archivo para que cada chat
  toque solo el suyo: sus ocho casillas del cuadro (`texto`, `tipo` m/c/e/n/p y
  `ruta` del capítulo) y su ficha (`si`, `no`, `coste`), o `null` si no está escrita.
  `herramientas/comprobar.py --red` lo comprueba antes de publicar, también las rutas.
- `sitio/coleccion.json`: la lista única de libros publicados. Al publicar un
  libro se cambia aquí, y lo leen los widgets «El mismo hilo» de todos.

Cada libro vive en su propio subdominio: `python.`, `r.`, `julia.`, `sage.`,
`lean.`, `matlab.`, `sql.`, `c.`, `cpp.`, `rust.`, `haskell.` y `go.antonychanes.com`.
