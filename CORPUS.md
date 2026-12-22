# Qué conserva un programa Malbolge al hacerlo más corto

**Investigación · [DannyBaanks](https://github.com/DannyBaanks)** · [Créditos de esta edición](MANUSCRITO.md)

**Corte del 20 de diciembre de 2026.** El Cat de 7 972 celdas aparece como programa de BolgeForge, caso de geometría en MalbolgArt, utilidad de PureEpoch y referencia funcional de UNIECO. Su SHA-256 permite seguir la misma imagen entre los cuatro estudios. El Cat publicado después ocupa 7 596 celdas. Reproduce las mismas ocho entradas de esta edición. Para atribuirle la geometría del anterior haría falta medirlo de nuevo.

[Reproducir](GUIA.md#corpus-de-seis-repositorios) · [Inventario por ruta](evidencia/corpus.tsv) · [Imágenes ejecutadas](evidencia/seleccion.tsv) · [Casos](casos/corpus.tsv) · [Resultados estrictos](evidencia/corpus-mb_ref.tsv) · [Resultados de Olmstead](evidencia/corpus-olmstead.tsv)

## 1. Seis repositorios, tres unidades de cuenta

La tabla enlaza las revisiones públicas consultadas. Contamos cada ruta de Git terminada en `.mal`, `.mb` o `.malbolge`, sin distinguir mayúsculas. Esto incluye copias, ejemplos de otros dialectos, controles rotos a propósito y archivos de auditoría. Quedan fuera fuentes HeLL, código generador, binarios de la VM y material local sin versionar.

| Repositorio y función | Rutas | SHA-256 distintos dentro del repo | Rutas admitidas por mb_ref | Rechazadas |
|---|---:|---:|---:|---:|
| [MALBOLGE](https://github.com/DannyBaanks/MALBOLGE/tree/a71cc9c8cad7c60f358869f8fa680e45641503ec) · épocas y lectura de estado | 170 | 168 | 47 | 123 |
| [MalbolgeFree](https://github.com/DannyBaanks/MalbolgeFree/tree/e26461be505c58931e94338f97619996b0999c83) · perfiles de memoria | 14 | 13 | 13 | 1 |
| [MalbolgArt](https://github.com/DannyBaanks/MalbolgArt/tree/688f507d47a55be7f1dbc984bbf4882e41b066ed) · trazas y controles | 4 | 4 | 4 | 0 |
| [Malbolge-PureEpoch](https://github.com/DannyBaanks/Malbolge-PureEpoch/tree/632059a05d44a62bccc5df8938a21eb9d5904704) · recuperación y continuidad | 116 | 105 | 107 | 9 |
| [BolgeForge](https://github.com/DannyBaanks/BolgeForge/tree/a8f726b157bb4275d3b1ec7f0f958df8315a323c) · síntesis, compresión y oráculo | 45 | 37 | 36 | 9 |
| [MALBOLGE-MB-DATABASE](https://github.com/DannyBaanks/Malbolge-MB-Database/tree/6426b2669c9b28612f6a09e2c83fe5c3cf7e5397) · imágenes compiladas y comparativas | 792 | 440 | 707 | 85 |
| **Unión** | **1 141** | **736** | **914** | **227** |

**Archivo.** Se calcula SHA-256 antes de retirar blancos. Hay 24 huellas presentes en más de un repositorio. Por ejemplo, el saludo de 64 bytes (serie `hello40`, por el nombre histórico `hello_world_40.mb`) aparece en MALBOLGE, Free y la base con nombres distintos. La identidad acredita los bytes compartidos. Para establecer dirección de copia hacen falta documentos o cambios de Git adicionales.

**Carga.** Al aplicar el [cargador estricto](evidencia/carga.tsv) con cero pasos, 516 de las 736 imágenes distintas llegan al límite y 220 dan `INVALID_OPCODE`. Esto mide compatibilidad con ese cargador. El caso `cross_3pow19.mal` de Free, por ejemplo, usa otro perfil. La columna `sin_blancos` del inventario solo representa celdas iniciales cuando la imagen es válida.

**Ejecución.** Seleccionamos 48 rutas, incluidas dos revisiones históricas adicionales de Cat, con 41 huellas distintas. Las 314 ejecuciones comunes a Olmstead y mb_ref coinciden en salida, diagnóstico vacío y retorno 0. Se añadieron en mb_ref seis rechazos, tres prefijos de ejecución de Truth Machine y un control de EOF. Contabilizamos 324 ejecuciones en ese motor. Las repeticiones de la misma imagen bajo distintos nombres comprueban la procedencia del resultado.

## 2. Cómo se ahorran 19 270 celdas

La operación costosa que ataca [BolgeForge](https://github.com/DannyBaanks/BolgeForge/blob/a8f726b157bb4275d3b1ec7f0f958df8315a323c/tools/resynthesize.py) es preparar el estado que espera la rutina principal. El constructor observa el punto donde termina la inicialización lineal, sintetiza un preámbulo más corto y desplaza la rutina en bloques de 94 celdas. La decodificación depende de la dirección módulo 94. Ese desplazamiento conserva la fase de decodificación de los caracteres trasladados. Las direcciones guardadas como datos también requieren ajuste.

| Programa | Bytes de referencia | Celdas de referencia | Celdas comprimidas | Ahorro | Reducción | Prueba por imagen |
|---|---:|---:|---:|---:|---:|---|
| Cat | 9 503 | 9 382 | 8 254 | 1 128 | 12,02 % | 8 flujos de 0 a 65 536 bytes |
| Digital Root | 32 596 | 32 136 | 26 308 | 5 828 | 18,14 % | 6 números, incluido cero |
| Adder | 57 283 | 56 476 | 44 914 | 11 562 | 20,47 % | 100 pares, de 0 + 0 a 999 + 999 |
| 99 Bottles | 22 807 | 22 561 | 21 809 | 752 | 3,33 % | Salida íntegra de 11 459 bytes |
| **Total** | **122 189** | **120 555** | **101 285** | **19 270** | **15,98 %** | |

El [registro de reconstrucción](evidencia/reconstruccion.txt) muestra que los cuatro constructores regeneraron las imágenes publicadas byte a byte. Para Cat el constructor comprueba siete casos y nuestra batería añade el flujo de 64 KiB. En Adder se cruzan diez operandos fijados de antemano, con espacio entre ellos y LF al final. El dominio probado contiene cien pares de un millón posibles en 0…999. En 99 Bottles el criterio es la coincidencia de la huella de toda la salida de referencia.

**Por qué importa la fecha.** La auditoría del 20 de octubre separó ejecutar imágenes ya publicadas de poder reconstruirlas. Las nuevas síntesis de Digital Root y Adder fallaban incluso con cero. La [reparación](https://github.com/DannyBaanks/BolgeForge/blob/a8f726b157bb4275d3b1ec7f0f958df8315a323c/docs/repairs/2026-10-20/REPORT.md) fijó los puntos de transferencia en 31 802 y 55 802. Los archivos anteriores permanecen identificados en el inventario. Esta edición comprobó los generadores corregidos.

## 3. La trayectoria de Cat

| Imagen | Celdas | Ahorro desde 9 382 | Comienzo de SHA-256 | Qué la distingue |
|---|---:|---:|---|---|
| Lutter, referencia | 9 382 | 0 | `ce04a6f2` | Control histórico |
| Comprimida, k=12 | 8 254 | 1 128 | `b4ddd5ec` | Entra en el total de cuatro programas |
| 24 oct., k=15, `1fa556c` | 7 972 | 1 410 | `0d298645` | Imagen que midió MalbolgArt |
| 25 oct., k=18, `3d7b664` | 7 690 | 1 692 | `0e14c807` | Arranque compacto |
| Candidata k=19 | 7 596 | 1 786 | `80b9dca9` | Informe de búsqueda, 7 056 operaciones |
| 26 oct., k=19, `7b4fbac` | 7 596 | 1 786 | `dd8f9b10` | Publicada, 7 080 operaciones |

Los [identificadores completos](evidencia/hitos.tsv) y las [huellas](evidencia/seleccion.tsv) resuelven dos discrepancias del relato original. Los ahorros de 564 y 1 692 que aún figuran junto a 7 596 en el README de BolgeForge corresponden a k=18. El Cat publicado ahorra **658** frente al comprimido y **1 786** frente a la referencia, un **19,04 %** de esta última. Sustituir la fila Cat por k=19 daría 100 627 celdas y un ahorro de 19 928, el 16,53 %. Es un total alternativo.

El [informe de búsqueda](https://github.com/DannyBaanks/BolgeForge/blob/a8f726b157bb4275d3b1ec7f0f958df8315a323c/docs/evidence/2026-10-25-cat-k19-frontier/REPORT.md) documenta un intento que cabía en memoria y solo instalaba 60 de 124 valores. Conservaba punteros del diseño anterior. La [reconstrucción de la imagen publicada](evidencia/k19.json) dio 124 de 124, con transferencia en la celda 7 281. La candidata y la publicación ocupan lo mismo y tienen hashes diferentes. Las seis filas devolvieron exactamente los ocho flujos, incluidos todos los valores de byte y EOF sin salida adicional.

El [veredicto UNIECO del 11 de noviembre](https://github.com/DannyBaanks/Malbolge-MB-Database/blob/6426b2669c9b28612f6a09e2c83fe5c3cf7e5397/vm_malbolge/evidence/unieco_strict_relocation_v1/VERDICT.md) conserva k=15 como `reference_cat_functional.mb`. PureEpoch lo conserva en `cat_real.mal` y `boss5_cat_real.mal`. Con `ABCD` la referencia termina tras cuatro bytes. El candidato reubicado de UNIECO devuelve esos mismos cuatro, añade 1 166 bytes `a8` y agota 100 000 pasos. Una comprobación que se detuviera en el primer prefijo correcto aprobaría ambas imágenes.

## 4. La familia de quines y la geometría observada

Las cinco imágenes de BolgeForge coinciden byte a byte con los cinco archivos `.mb` de [la escalera de la base](https://github.com/DannyBaanks/Malbolge-MB-Database/tree/6426b2669c9b28612f6a09e2c83fe5c3cf7e5397/quine). Para m=281 se añade la misma fuente en Free y PureEpoch. Probamos cada quine de la tabla con stdin vacío. Las dos VM devolvieron el archivo completo con todos sus blancos y terminaron. Los pasos proceden de los [informes históricos de MalbolgArt](evidencia/trazas.tsv).

| Imagen | Bytes reproducidos | Celdas | Pasos en geometry_metrics.json | Direcciones comunes a C y D |
|---|---:|---:|---:|---:|
| Lutter 2012 | 59 032 | 59 032 | Sin traza en la serie | — |
| Lutter 2015 | 59 852 | 59 032 | 69 547 436 | 96 |
| m=308 | 58 709 | 57 904 | 68 218 362 | 96 |
| m=293 | 55 850 | 55 084 | 64 897 488 | 96 |
| m=287 | 54 706 | 53 956 | 63 568 038 | 96 |
| m=284 | 54 134 | 53 392 | 62 902 923 | 96 |
| m=281 | 53 562 | 52 828 | 62 239 851 | 96 |

Frente a Lutter 2015, m=281 ahorra 6 290 bytes de archivo y 6 204 celdas. **C ∩ D** cuenta las direcciones que ambos registros visitaron alguna vez, incluso en instantes distintos. Para Lutter 2015, m=281 y m=284 recalculamos la intersección desde los conjuntos de PureEpoch. De las 96 direcciones, [49 permanecen fijas y 47 se desplazan](evidencia/intersecciones.tsv) en 3 102 y 2 820 posiciones hacia abajo respectivamente. Es compatible con la reubicación en múltiplos de 94. En las trazas de Cat k=15, Digital Root y Adder aparecen 15, 59 y 89 direcciones comunes respectivamente.

En MalbolgArt el resumen narrativo y los JSON discrepan. Por ejemplo, para m=287 indican 63 565 997 y 63 568 038 pasos. Conservamos la medición del JSON asociado al programa por SHA-256. En esta edición comprobamos los datos guardados y repetimos la salida. La regeneración de esas trayectorias queda pendiente.

## 5. Qué cambia al cambiar de máquina o de entrada

- **MALBOLGE.** La lectura de cinco celdas se investiga en `evidence/READOUT_LINE_CONSOLIDADO.md`. El archivo `winner_T10.mb` devuelve los cinco caracteres `88999` sin entrada en ambas VM. La observación de salida deja abierta la cuestión de si el estado después de leer permite otra lectura.
- **MalbolgeFree.** El [estudio F10](https://github.com/DannyBaanks/MalbolgeFree/blob/e26461be505c58931e94338f97619996b0999c83/evidence/f10_quine_epochal_20261018.json) identifica la quine de Lutter 2015 por su hash. Su registro Zig documenta 59 852 bytes en Classic, un LF en `pure_fixed` y cero bytes tras un ensanchamiento a 11 trits en `epochal`. Los tres perfiles parten de la misma imagen. Aquí se repitió solamente Classic.
- **PureEpoch y MalbolgArt.** Con los bytes hexadecimales `01 01`, M1e normal y los controles `no_restore` y `force_retry_failure` imprimen `V`. Con `01 03` solo el normal imprime `V`. Los controles terminan sin salida. M2 devuelve `VV` ante tres bytes 01 y M3 devuelve `VVV` ante cuatro. El mismo M3 figura en PureEpoch, MalbolgArt y la base. Estos flujos sirven para comparar las imágenes. La recuperación interna requiere además inspeccionar el registro de respaldo y las transiciones.
- **Límites de la visualización.** La sonda de 94 celdas emite `Q`. En los informes se conserva también `NONPRINTABLE_PC` en el paso 442 de la traza toroidal E-T3. La etiqueta «normal» del archivo no garantiza éxito en cada entrada. El período de un modelo sintético y la ejecución Classic de una imagen tienen criterios de prueba diferentes.

## 6. Otras pruebas y contraejemplos de BolgeForge

| Caso | Resultado comprobado | Límite |
|---|---|---|
| Cuadrado de un dígito | El ejemplo derivado de LMAO, 42 189 bytes, y el selector nativo, 39 406, devuelven los diez cuadrados con LF | Dos construcciones separadas. La multiplicación de dos argumentos queda abierta. |
| Truth Machine | Original de 90 bytes, variante de 90 e independiente de 120. Con `0` emiten `0` y terminan. Con `1` el comprobador encuentra períodos de 408 pasos y 17 unos por vuelta | La prueba usa registros y memoria completa. Los prefijos de 200 000 pasos en C solo sirven de contraste. |
| FizzBuzz | La conversión de angel_p_57 ocupa 3 590 bytes y emite los 413 bytes esperados con stdin vacío | La coincidencia de las cien líneas deja abierto el cálculo interno de divisibilidad. |
| Hello y ROT13 | El ejemplo de 89 bytes emite `Hello, world.` y ROT13 transforma las tres entradas | Completan los ocho programas de referencia junto a las cuatro comparativas y las dos quines de Lutter. |
| Rechazos | MicroCat, dos candidatos de Cat y el antiguo FizzBuzz fallan en la celda 1. La Truth Machine de 103 bytes falla en la 8 y el selector Q/C en la 34 | El [registro de carga](evidencia/carga.tsv) conserva el diagnóstico de cada archivo, incluidas las copias. |

Informes de ciclo reproducidos para [90 bytes](evidencia/truth_machine_classic_90b.mal.json), [variante de 90](evidencia/truth_machine_variant_90b.mal.json) y [120 celdas](evidencia/tm_independent_v5.mal.json). La comparación con Cat-grep vuelve a la pregunta del [manuscrito](MANUSCRITO.md). Un eco puede emitir cada byte en cuanto llega. Un filtro que debe devolver el comienzo de la línea necesita conservarlo hasta que aparezca la coincidencia.
