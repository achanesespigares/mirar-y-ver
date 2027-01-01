# Mirar y ver · la colección

Portada de la colección «Mirar y ver · cómo piensa tu código» (AC Institut), en
<https://mirar-y-ver.antonychanes.com>.

- `sitio/index.html`: el cuadro comparativo. Quince lenguajes y ocho preguntas,
  con las cifras medidas en el proyecto común de contar palabras y una ficha
  por lenguaje. Cada casilla enlaza con el capítulo del libro que la respalda.
- `sitio/libros/<libro>.json`: lo de cada libro, uno por archivo para que cada chat
  toque solo el suyo: sus ocho casillas del cuadro (`texto`, `tipo` m/c/e/n/p y
  `ruta` del capítulo) y su ficha (`si`, `no`, `coste`), o `null` si no está escrita.
  `herramientas/comprobar.py --red` lo comprueba antes de publicar, también las rutas.
- `sitio/libros/algoritmos.json`, `git.json`, `ia.json`, `programar.json`, `ciberseguridad.json`, `frontend.json`, `docker.json` y `librerias.json` (el volumen 2 de Python): los ocho libros sin columna en el cuadro llevan otro molde y salen
  en «Alrededor del código»: `partes` (título y número de capítulos) y `capitulos`, solo los ya escritos
  (`n`, `titulo`, `pregunta` y `ruta`). Al publicar un capítulo nuevo, se añade ahí.
- `sitio/usos.json`: la entrada «Según para qué»: qué lenguaje para cada uso, con un pro
  y un contra por opción. `primera` marca por dónde empezar;
  `nombre` cambia la etiqueta (Python con pandas) y `nota` añade un aviso al final.
- En los tres sitios, una `ruta` es del propio libro. Si el dato está en el libro de otro
  lenguaje, se añade `libro`.
- `sitio/coleccion.json`: la lista única de libros publicados. Al publicar un
  libro se cambia aquí, y lo leen los widgets «El mismo hilo» de todos.

Cada libro vive en su propio subdominio: `python.`, `r.`, `julia.`, `sage.`,
`mojo.`, `typescript.`, `lean.`, `rattle.`, `matlab.`, `sql.`, `c.`, `cpp.`, `rust.`, `haskell.`, `go.`,
`algoritmos.`, `git.`, `ia.`, `programar.`, `ciberseguridad.`, `frontend.`, `docker.` y `librerias.antonychanes.com`.
