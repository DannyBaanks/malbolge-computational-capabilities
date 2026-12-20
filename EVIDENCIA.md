# Índice de evidencia

[La matriz de afirmaciones](evidencia/matriz.tsv) es una tabla UTF-8 separada por tabulaciones. Cada fila identifica proposición, hipótesis, unidad, responsabilidad externa, revisión, artefacto, método, entrada, criterio, evidencia histórica y repetición de esta edición. Las rutas de los registros son relativas a `evidencia/`. Las rutas de laboratorio son relativas a la raíz indicada por [fuentes.tsv](evidencia/fuentes.tsv). Los identificadores de siete dígitos se resuelven en [hitos.tsv](evidencia/hitos.tsv).

| ID | Evidencia primaria de esta edición | Qué revisar |
|---|---|---|
| S01–S02 | [Pasajes de los originales](REFERENCIAS.md) | Símbolos en §2.2, ramas en el apéndice y alcance de la completitud débil. |
| S03 | [eco-01](casos/eco-01.in) y [eco-02](casos/eco-02.in) | La segunda entrada está vacía. La salida es un byte a8. |
| H01–H02 | [Inventario histórico](evidencia/archivo.tsv) y [ejecuciones](evidencia/recorrido.tsv) | Integridad de E31-A, observación de la celda 86 y distinción entre expediente y acuse. |
| H03–H06 | [Cronología](GENEALOGIA.md) y [controles](evidencia/recorrido.tsv) | Cargador, restauración, codificación y alcance de los informes. |
| H07–H09 | [Recorrido](evidencia/recorrido.tsv) | PC de emisión repetida, contraejemplo de rev y vectores de utilidades. |
| C01 | [Imagen](programas/saludar.mal) y [observación de saltos](evidencia/recorrido.tsv) | Fila program.mb de observe. |
| G01–G02, G04 | [Ejecuciones externas](evidencia/externos.tsv) | Puertas, prefijo y paquete MBG4. |
| G03, G05–G08 | [Olmstead](evidencia/edicion-olmstead.txt), [mb_ref](evidencia/edicion-mb_ref.txt), [PureEpoch](evidencia/edicion-malrun.txt) y [referencias](evidencia/contraste.tsv) | Compara marca-01 y cat-01, después cat-04 y cat-05. |
| Q01–Q02 | [Fuente de la quine](programas/quine.mal) y [huellas de las representaciones](evidencia/archivo.tsv) | Igualdad completa frente a igualdad tras quitar blancos. |
| Q03 | [Ejecución inicial](evidencia/recurrencia.txt), [descarga limpia](evidencia/recurrencia-limpia.txt) y [límite externo](evidencia/externos.tsv) | Recurrencia de memoria y registros frente a repetición de salida. |
| B01–B02 | [Corpus](evidencia/corpus.tsv) y [carga](evidencia/carga.tsv) | Cruzar repositorio y ruta antes de agrupar por SHA-256. |
| B03–B06 | [Reconstrucción](evidencia/reconstruccion.txt), [k=19](evidencia/k19.json), [selección](evidencia/seleccion.tsv) y [trazas](evidencia/trazas.tsv) | Puntos de transferencia, sumas de celdas e identidad del Cat observado. |
| B07–B09 | [Quines](CORPUS.md#4-la-familia-de-quines-y-la-geometría-observada), [intersecciones](evidencia/intersecciones.tsv) e [informes de origen](evidencia/estudios.sha256) | Comparar bytes completos antes de contar celdas. Separar los perfiles de Free. |
| B10–B15 | [Casos](casos/corpus.tsv), [mb_ref](evidencia/corpus-mb_ref.tsv), [Olmstead](evidencia/corpus-olmstead.tsv) y [pruebas de ciclo](CORPUS.md#6-otras-pruebas-y-contraejemplos-de-bolgeforge) | Controles de M1e, EOF, ciclos, cuadrados, FizzBuzz y lectura. |
| F01–F02 | [Argumentos del §5](MANUSCRITO.md) | Hipótesis de almacenamiento y acceso a los canales. |

**DEMONSTRATED** significa que se verificó el enunciado en el alcance de la fila. Una afirmación sobre lo que dice un documento puede comprobarse por lectura. **INFERRED** indica una conclusión razonada bajo las hipótesis expuestas. **NOT_DEMONSTRATED** señala falta de prueba suficiente. **REFUTED** identifica un contraejemplo a la afirmación exacta.

## Registro de ejecución

20 de diciembre de 2026, Linux x86-64, Python 3.12.3, GCC 13.3.0, Zig 0.16.0, GNU grep 3.11 y ZiGrep con versión declarada `zgrep 0.4.0-dev`. Las [huellas de los ejecutables](evidencia/ejecutables.tsv) identifican cada compilación local. La igualdad se exige en las fuentes usadas y las respuestas, no en binarios generados en directorios diferentes.

1. En MalbolGrep se ejecutó primero `printf 'XXCATXYZ\nGATO\nCACAT\n' | ./malrun CAT-grep.mal`. La salida coincide con [cat-01.out](casos/cat-01.out), rc 0. Los [registros iniciales](evidencia/olmstead.txt) de [ambos C](evidencia/mb_ref.txt) y [Zig](evidencia/malrun.txt) preceden a la incorporación del saludo. Se compararon con los tres binarios originales y con recompilaciones. Los archivos edicion-* incluyen también la llamada.
2. El C de Olmstead y mb_ref comparten tablas y una operación por pares de trits. mb_ref añade comprobaciones y presupuesto. PureEpoch Zig calcula por trits individuales. El archivo malrun.zig solo carga, precarga datos, cuenta pasos y transmite bytes. Los tres procesos son ejecuciones separadas. No se postula independencia total de diseño ni igualdad de todo el estado terminal por observar stdout.
3. En [contraste.tsv](evidencia/contraste.tsv) se aplicó a cada entrada de la serie correspondiente `LC_ALL=C grep -F CAT` o `LC_ALL=C grep -Fo Malbolge` y se repitió con `zigrep`. Los datos se pasaron por stdin. Se conservaron por separado rc, stderr, stdout y comparación con el archivo .out. Las referencias nunca intervinieron en la VM.
4. En [recorrido.tsv](evidencia/recorrido.tsv) los programas se ejecutaron sin argumentos adicionales con cada uno de los motores compilados, 10 s y 256 MiB. Cada fila contiene el hash de la imagen y los flujos en hexadecimal. La columna rc para observe contiene el estado del observador. Para repetir una observación se usa `tools.observe.run` de PureEpoch 632059a con los bytes de la fuente, la entrada indicada y 50 000 pasos. Se leen memory[86], las direcciones pre[1] de pasos con output o los pares pre[1], post[1] de los dos saltos. Este observador usa otra implementación y no inyecta memoria. Los archivos boss* proceden de candidates, los tres controles rechazados de Autobolge/artifacts, y program.mb es la imagen local saludar.mal.
5. En [externos.tsv](evidencia/externos.tsv) se aplicó `mb_ref IMAGEN` a cada puerta y al prefijo, y `mbgrep --run-chain joya.mbg` a la cadena, con 10 s por proceso. Para la última fila se aplicó `mb_ref ouroboros_v2_m308_58709b.mal 204605317` con stdin vacío. Antes de almacenar el hash de salida se compararon los 176 127 bytes con tres copias consecutivas de la fuente. El código 2 y el diagnóstico MAX_STEPS son esperados en ese control. La [prueba de recurrencia](GUIA.md) compara todas las palabras y los tres registros con memcmp y comparaciones directas, sin depender de ese hash. Se limitó a 613 épocas, 256 MiB y 300 s.
6. Las pruebas de la [guía](GUIA.md) se repitieron en una copia Git sin enlaces locales, con conversión automática de líneas activada y fuentes de intérpretes descargadas de revisiones públicas. Coincidieron los registros edicion-* completos. En el ensayo largo variaron los tiempos, con las mismas fronteras, pasos y registros.

## Cómo leer el corpus

La [guía](GUIA.md#corpus-de-seis-repositorios) permite comprobar las tablas completas y repetir las reconstrucciones. Se usaron archivos de revisiones públicas descargadas sin conversión de líneas. El segundo intérprete estricto se compiló desde `BolgeForge/oracle/mb_ref.c`. Su fuente difiere de la copia de PureEpoch usada para la batería inicial. Con GCC y `-O2` ambos binarios locales dieron la misma huella que la fila local mb_ref de [ejecutables.tsv](evidencia/ejecutables.tsv).

- En [seleccion.tsv](evidencia/seleccion.tsv), cada ruta usa todos los casos de su serie. Los campos de entrada y salida literales se leen en hexadecimal. Una entrada vacía agota stdin inmediatamente. `@256` y `@4096` repiten la secuencia 00…ff una y dieciséis veces. `@65536` sigue el flujo determinista de `tests/test_cat_streaming.py` de BolgeForge.
- `eco` exige igualdad de bytes con la entrada y `fuente` con el archivo. `sha256:` exige la huella de la salida completa. En los registros, las salidas de hasta 128 bytes se muestran en hexadecimal y el guion representa cero bytes. Los diagnósticos se conservan en hexadecimal. Un guion en la columna de presupuesto usa los valores por defecto.
- En [trazas.tsv](evidencia/trazas.tsv) cada fila viene de `MalbolgArt/results/SERIE/geometry_metrics.json`. Se verificó el hash del programa frente al inventario, la procedencia adjunta y la igualdad entre suma de cardinalidades y unión más intersección. En PureEpoch se leyeron como enteros los conjuntos `torus/sets/{lutter,m281,m284}/{C,D,intersection}.txt`. Se intersectaron C y D por programa y se cotejaron con el tercer archivo. Tras separar el conjunto común a los tres, se ordenaron los restantes por dirección para calcular los desplazamientos.

## Cómo localizar material no incluido

Para un archivo público, combina el propietario y repositorio de origin, sin la terminación .git, con el SHA completo y la ruta del archivo en la forma `https://raw.githubusercontent.com/PROPIETARIO/REPOSITORIO/SHA/RUTA`. Para MBG4 se necesita el entorno original documentado en MalbolGrep y sus dependencias de compilación. Se registra como validación local. Los archivos históricos sin remoto público no son requisitos del verificador. Se conservan sus identificadores para cotejo del archivo original.
