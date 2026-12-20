# Procedencia y condiciones de uso

## Material incluido

Cada programa es un archivo textual de Malbolge clásico. Se conservaron sus bytes de origen, incluso los blancos. Los nombres locales que cambian se indican en la tabla. El [manifiesto](SHA256SUMS) identifica cada archivo distribuido excepto el manifiesto mismo. El [inventario](evidencia/fuentes.tsv) resuelve las revisiones por repositorio y el [registro histórico](evidencia/hitos.tsv) por commit.

| Material local | Procedencia fijada | Condiciones conservadas |
|---|---|---|
| programas/CAT-grep.mal y programas/Malbolge-only.mal | MalbolGrep db85815, mismos nombres | Derivados del ejemplo de LMAO. Se acompañan con sus fuentes HeLL y [GPL-3.0-o-posterior](fuentes/COPYING). |
| programas/CAT-stream.mal | MalbolGrep 0f8ced5, mismo nombre, también en db85815 | Mismo origen y licencia que las dos anteriores. |
| fuentes/*.hell y fuentes/COPYING | MalbolGrep db85815, directorio sources | Ejemplo CAT de Matthias Lutter, copyright 2013–2017, modificado por MalbolGrep. El 20 de diciembre de 2026 se sustituyó solo la línea de contacto en cada comentario de cabecera por un aviso de omisión. Se conservan autor, avisos, fechas, texto legal e instrucciones. |
| programas/echo.mal | Malbolge-Translator 0a65415, zig/corpus/echo.mal | [MIT de Translator](fuentes/MIT-Translator) |
| programas/quine.mal | BolgeForge a8f726b, artifacts/candidate_m281_53562b.mal | [MIT de BolgeForge](fuentes/MIT-BolgeForge). Es la variante m=281. La fuente histórica de Lutter queda fuera de la distribución. |
| programas/saludar.mal | Malbolge-MB-Database 6426b26, python/evidence/classic_hola_tontos_v1/run01/hola_tontos/program.mb | [MIT de la base](fuentes/MIT-Database). El original se llama program.mb. |
| casos/llamada-01.out | Misma revisión y carpeta, native.stdout.raw, idéntico a python.stdout.raw | MIT de la base |
| Otros casos y registros, verificar.py, documentación y metadatos | Preparados para esta edición. Se retomaron el ejemplo público y controles de check_pure.py como datos de prueba. | El material editorial original se publica bajo CC BY 4.0 y el verificador bajo MIT. Consulta el [alcance por archivo](LICENSE.md). |

Para localizar el origen de los tres derivados, véanse [atribución de MalbolGrep](https://raw.githubusercontent.com/DannyBaanks/MalbolGrep/426f8b6209f6704733943462beff2cab2ee397f0/README.md) y [ejemplo de partida](https://raw.githubusercontent.com/DannyBaanks/Malbolge-MB-Database/6426b2669c9b28612f6a09e2c83fe5c3cf7e5397/third_party/lmao/example_cat_halt_on_eof.hell). Los archivos HeLL son las fuentes ya materializadas. El ensamblador admite `lmao -o salida.mal fuente.hell`. El relleno aleatorio puede cambiar los bytes. La comprobación usa las imágenes publicadas y no realiza síntesis. El directorio `fuentes` mantiene los avisos aplicables a estos ejemplos. No se extiende la GPL del ejemplo a todo el laboratorio.

## Orígenes externos

- **Motores.** Olmstead declara el C de 1998 de dominio público en su cabecera. mb_ref es la copia de referencia de PureEpoch con aviso de BolgeForge en vendor/BolgeForge_LICENSE. El adaptador Zig de MalbolGrep y la máquina Zig de PureEpoch se obtienen por revisión y hash. Se compilan aparte. La [guía](GUIA.md) no depende de una instalación de laboratorio.
- **Autoquine.** La imagen v2 y su instrumento de comparación se obtienen del repositorio original. No se encontró una licencia general de redistribución en el corte consultado. El archivo de resultados de la ejecución local sí se incluye. Los programas v1 permisivos, buscadores y sintetizadores quedan fuera.
- **Fuentes históricas.** El paquete E31-A 1.0.1 no tiene Git propio. La genealogía de octubre es un directorio versionado del repositorio local de colecciones. Las copias 4D se revisaron en la rama master de ISyCo, revisión `5f7133c070acccb8fc9f01296988532cf451b7ac`, en workspace/assembly/malbolge, sin modificaciones en las fuentes consultadas y sin remoto público utilizado. Solo se consignan huellas y resultados. No se distribuyen cartas, datos de contacto, archivos de laboratorio o documentos académicos.
- **Revisiones.** El inventario registra el estado del directorio en el corte consultado. El primer commit alcanzable por fecha de autor puede ser una importación. En MALDOOM había una excepción local preparada y en PureEpoch evidencia no rastreada. Se tomaron los archivos versionados. El directorio local ZigGrep corresponde al remoto ZiGrep. Su HEAD local adelantaba la referencia origin/main `25857079780800f834cf128c42b34c644aa6d499`. No se presupone correspondencia entre ese HEAD y el ejecutable instalado.
- **Acceso.** Una revisión local permite auditar el origen, sin garantizar que cada remoto sirva todos sus objetos. La parte validada para terceros se identifica por los comandos de la guía. Las demás fuentes son antecedentes o comprobaciones de esta edición. Ninguna se carga implícitamente en verificar.py.

## Corpus comparativo externo

Los seis árboles y las dos versiones anteriores de Cat se consultan en origen. El [estudio](CORPUS.md) enlaza revisiones inmutables. Las tablas incluyen metadatos, casos, mediciones y diagnósticos. El programa m=281 ya incluido en esta edición conserva su aviso original. La [guía](GUIA.md#corpus-de-seis-repositorios) descarga los otros materiales en un directorio local excluido de la publicación.

Se conserva la atribución del [catálogo de referencias de BolgeForge](https://github.com/DannyBaanks/BolgeForge/blob/a8f726b157bb4275d3b1ec7f0f958df8315a323c/reference/malbolge_org/README.md) a Matthias Lutter, Andrew Cooke, Sakai e Iizawa según el ejemplo. La Truth Machine de 90 bytes procede de [Weird Glyphs](https://codegolf.stackexchange.com/a/277557), CC BY-SA 4.0 según [la ficha de procedencia](https://github.com/DannyBaanks/BolgeForge/blob/a8f726b157bb4275d3b1ec7f0f958df8315a323c/docs/provenance/truth_machine_90b.json). El ejemplo de cuadrado derivado de LMAO permanece en su [directorio de origen](https://github.com/DannyBaanks/BolgeForge/tree/a8f726b157bb4275d3b1ec7f0f958df8315a323c/experiments/square_0_9_lmao_oracle) y la [referencia FizzBuzz](https://github.com/angel-p57/malbolge/tree/b2d278d36e65d66574d435d4cfeb1560b79ed593) se acredita a angel_p_57. Las licencias de esta edición cubren las aportaciones originales indicadas en [LICENSE.md](LICENSE.md).

## Apéndice de variantes

| Rama | Diferencia que impide transferir el resultado directamente a Classic |
|---|---|
| malbolge-lisp y MalbolgeLispSlop | Las versiones examinadas trabajan con Fast20 o Bolge19 y memoria de 3¹⁹. El evaluador, el intérprete anfitrión y el programa Lisp son unidades distintas. No establecen evaluación Lisp en 3¹⁰. |
| MalbolgeFree | La anchura w puede cambiar. Una comparación a anchura fija no transfiere automáticamente el resto de las operaciones. |
| LMFAO y la ruta Unshackled de MALDOOM | Cambian el modelo de recursos. Las fuentes de esta edición se ensamblaron con LMAO clásico. |
| Autobolge permisivo y autoquine v1.4 | Aceptar una posición inicial inválida o permitir ejecución sobre palabras no gráficas cambia el conjunto de recorridos admisibles. Son dos diferencias independientes. |
| Benebolge | Estudia otras reglas de modificación. El censo de operadores es una investigación comparativa, sin incorporar esas reglas al modelo usado aquí. |

El alcance editorial comprende resultados ya obtenidos, controles que acotan las afirmaciones y referencias. Se excluyen generadores, optimizadores, nuevas VM, herramientas privadas y ejecutables nativos.
