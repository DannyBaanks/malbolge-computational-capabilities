# Capacidades computacionales de Malbolge clásico
## Estado, composición y autonomía

**¿Quién decide qué línea imprimir?** En la misma entrada, un programa de Malbolge devuelve cuatro marcas y otro devuelve las dos líneas seleccionadas. La diferencia es dónde se conservan los bytes leídos antes de conocer el resultado.

[Recorrido desde E31-A hasta MalbolGrep](GENEALOGIA.md) · [Manuscrito](MANUSCRITO.md) · [Guía de reproducción](GUIA.md) · [Índice de evidencia](EVIDENCIA.md)

### Una demostración en Linux

Desde la raíz del repositorio, con Bash, curl y GCC. El programa de búsqueda ya está ensamblado. Solo se descarga el intérprete C de Olmstead, que se comprueba antes de compilar.

```bash
(
  set -e
  sha256sum --quiet -c SHA256SUMS
  mkdir -p .local
  ep=https://raw.githubusercontent.com/DannyBaanks/Malbolge-PureEpoch/632059a05d44a62bccc5df8938a21eb9d5904704
  curl -fsSL "$ep/vendor/olmstead_original.c" -o .local/olmstead_original.c
  (cd .local && head -1 ../evidencia/interpretes.sha256 | sha256sum --quiet -c -)
  cc -O2 .local/olmstead_original.c -o .local/olmstead
  printf 'XXCATXYZ\nGATO\nCACAT\n' | .local/olmstead programas/CAT-grep.mal
)
```

```text
XXCATXYZ
CACAT
```

El intérprete recibe un archivo y un flujo de bytes. El patrón está fijado en la imagen. Con el intérprete ya compilado, `python3 verificar.py .local/olmstead --quine` comprueba 19 casos sin red.

### Resultados del 20 de diciembre de 2026

| Estudio | Resultado reproducido | Alcance |
|---|---|---|
| E31-A, agosto | Dos semillas dejan 49 y 50 en la celda 86 | El resultado está en memoria. La salida está vacía. |
| Quine m=281 | 53 562 bytes idénticos y parada | Dos ejecutores C. |
| Bucle y retorno | Una misma dirección emite n veces. Otra imagen llama y retorna. | Dígitos 0–9 y una función literal. |
| Ouroboros v2 | Memoria y registros iguales en las épocas 1 y 613 | Un proceso. Verificación larga opcional. |
| CAT-stream | `54 00 54 00` | La selección material de las líneas queda al anfitrión. |
| CAT-grep, 56 571 bytes | Siete salidas iguales a grep y dos desbordamientos previstos | La primera coincidencia debe **terminar** a más tardar en el byte 6. |
| Malbolge-only, 55 479 bytes | Cinco salidas iguales a grep -Fo Malbolge | Solo coincidencias, incluidas dos contiguas. |

**Límite operativo.** Con `XXXXCAT\nCAT\n` la primera T está en la posición 7. La imagen emite un byte NUL, termina con código 0 y omite la siguiente línea. Esa restricción pertenece al programa. Los resultados no establecen equivalencia general con grep.

### Material para revisión

La [matriz de 26 afirmaciones](evidencia/matriz.tsv) distingue reproducción, evidencia histórica, inferencias y contraejemplos. La [procedencia](PROCEDENCIA.md) identifica cada programa y su licencia. Las [referencias](REFERENCIAS.md) señalan los pasajes originales de 1998, 2005 y 2010. El [manifiesto SHA-256](SHA256SUMS) cubre los archivos distribuidos.

Esta edición conserva ejemplos congelados y un verificador de bytes. Los laboratorios, generadores, binarios nativos y correspondencia privada quedan fuera. Los antecedentes que dependen de archivos de acceso restringido se identifican por separado.

### Licencias y cita

La investigación y las anotaciones originales se publican bajo [CC BY 4.0](LICENSES/CC-BY-4.0.txt). El [verificador](verificar.py) se distribuye bajo [MIT](LICENSES/MIT.txt). Los ejemplos conservan sus licencias MIT o GPL-3.0-o-posterior. Consulta el [detalle por archivo](LICENSE.md).

Para citar un resultado, indica el título de la obra, el año, el identificador de la [afirmación](evidencia/matriz.tsv) y el enlace permanente al commit consultado. Así se puede localizar la misma versión de los programas y los controles.
