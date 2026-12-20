# De una celda a una línea completa

**Agosto a diciembre de 2026 · corte del 20 de diciembre.** El problema que une este recorrido es fácil de plantear. Si el terminal muestra la respuesta correcta, ¿quién la calculó? Para responder hay que mirar dentro de la máquina y a ambos lados de sus canales de entrada y salida.

El punto de partida documental es el índice local GENEALOGIA_MALBOLGE, auditoría del 20 de octubre y corrección del 24. Se conserva su [huella por documento](evidencia/archivo.tsv). Los identificadores cortos de esta narración se resuelven en el [registro de revisiones](evidencia/hitos.tsv) y los cortes consultados en el [inventario](evidencia/fuentes.tsv). Las fechas son las del documento o del autor del commit. Indican cuándo consta algo en el archivo disponible. Una sucesión de fechas por sí sola no establece que un proyecto usó código de otro.

## 13 de agosto · Una celda y dos preguntas

En E31-A, el resultado importante es invisible en la terminal. Dos archivos de 91 bytes fijan por separado los caracteres `0` y `1` como semillas. Una columna de operaciones `p` y pasos inertes actúa sobre las posiciones 80 a 90. Con memoria inicial de valor 48 o 49 en la posición 85, el resultado en la posición 86 es 49 o 50. Ambos programas paran sin imprimir. El informe de búsqueda registra 16 valores compatibles con sumar uno y 59 033 excepciones. Extender las dos observaciones a una suma general sería incorrecto.

El paquete **E31-A-Nagoya 1.0.1** conserva el oráculo, las comparaciones con Sensei y el expediente sobre entrada y salida de Iizawa. Al reconstruir el intérprete del artículo apareció una segunda pregunta. ¿Qué se debe ejecutar cuando el texto y el código asignan funciones opuestas a los mismos símbolos? Los programas de las semillas ni siquiera leen stdin. La evidencia sobre las instrucciones procede de pruebas separadas y de la lectura del artículo. El [manuscrito](MANUSCRITO.md) reproduce esa distinción con una fuente de tres bytes.

Según el testimonio del responsable del proyecto, la investigación se envió a Nagoya. El paquete contiene un borrador de carta. Esta edición no acredita la fecha de entrega, una respuesta ni un aval institucional. La pista documental pública sigue en Antivirusbolge, commit `dedba97` del 30 de agosto, archivos `evidence/IIZAWA_IO_DISCREPANCY.md` y `evidence/E31_A_CORRIGENDUM.md`. El segundo aclara que sí hubo dos extracciones del PDF y que coincidir en la dirección de lectura no implica manejar igual el fin de archivo. El oráculo y malbolge-rs registran 59048. Sensei comunicó falta de entrada.

**Comprobación de esta edición.** Coinciden los 39 SHA-256 declarados en el manifiesto. Las tres ejecuciones externas por semilla terminaron con salida vacía. La repetición con el observador de PureEpoch confirmó la celda 86. El contador da 79 instrucciones anteriores a la parada. El registro histórico incluye la parada y da 80. Véanse [archivo](evidencia/archivo.tsv) y [recorrido](evidencia/recorrido.tsv).

## 15 a 30 de agosto · Construir, inspeccionar, disentir

| Fecha | Línea documentada | Qué permite distinguir |
|---|---|---|
| 15 | Malbolge-Translator, `3a97819` | Un generador recibe el texto antes de ejecutar. La imagen resultante ya tiene fijada la salida. |
| 16 | Autobolge, `9b4bd56` | La búsqueda relacional pide que una misma fuente satisfaga varios pares de entrada y salida. El buscador trabaja fuera de la VM. |
| 19 | Walbolge, `ae7208a` | El análisis de la quine de Lutter permite seguir instrucciones y datos compartiendo memoria. Una traza es una observación. |
| 20–21 | Malbolge-Engine, malbolge-oracle y malbolge-differential | Separar el ejecutor C, el control en Python y el comparador permite atribuir una divergencia al cargador, al paso o a la E/S. |
| 26–30 | Webolge, Antivirusbolge y MALPAD | Se separan la impresión de texto fijo, el análisis de comportamiento y la edición que depende de entrada. |

El problema de representación ya estaba presente en las copias de Lutter del árbol de agosto. La fuente formateada mide 59 852 bytes. Al retirar blancos quedan 59 032 y entonces coincide con `quine_4d_raw.malbolge` y `quine_stripped.malbolge`. El diseño de `build_4d_quine.py` ordena un bloque de 29 516 posiciones como 2 × 2 × 47 × 157. La igualdad normalizada no certifica el recorrido que produjo el archivo. Tampoco basta para demostrar que un autómata celular ejecutó las transiciones de Malbolge. La [comparación de archivos](evidencia/archivo.tsv) deja explícito qué igualdad se verificó.

## Septiembre · Qué puede hacer el entorno

MalboGost y meowbolge aportan otras vías de generación y búsqueda de texto. En paralelo, MALPAD distingue emitir una orden de edición, representar el resultado y autorizar una escritura. Su tabla de hitos documenta una inversión de dos posiciones y deja abierto el cursor general. MALDOOM formula una condición útil para cualquier aplicación interactiva. Si el adaptador calcula la transición de juego, la prueba de autonomía falla. Su objetivo clásico y su ruta Unshackled requieren evaluaciones separadas.

La base Malbolge-MB-Database, iniciada el 2 de septiembre, organiza programas, registros y pruebas. El estudio celular A04C del 4 de septiembre (`b44cc77`, `f464c2d`) documenta transporte de valores y avance de un indicador de control bajo reglas locales. El dictamen de `vm_malbolge/cellular/A04C/VERDICTS.md` deja abierta la VM completa. El ejecutor Zig de MBIR del 12 de septiembre interpreta la representación intermedia. Un programa que funciona allí todavía requiere demostrar su traducción al conjunto clásico.

Tres formas de continuar un cálculo coexistían en septiembre.

1. **Pasar bytes.** MalbolgeAnchuring (`c1a1a3a`, día 5) ejecuta, sella la salida y la entrega a otro proceso. El anfitrión comprueba la integridad y ordena los procesos.
2. **Pasar estado.** Translator (`c091805`, día 7) conserva una instantánea. En `evidence/fresh_vm_continuation/evidence.json` la primera parte imprime `Hello` y la segunda `, World!`. Rustbolge añade otra implementación con reanudación el día 11. El entorno restaura el estado.
3. **Encadenar épocas.** MALBOLGE (`82076be`, día 17) describe una ejecución como transición entre estados transportados. El tamaño del registro externo, su lectura y el criterio para lanzar otra ejecución forman parte del modelo compuesto.

## Octubre · De observar memoria a leerla desde dentro

El informe del 4 de octubre `MALBOLGE/evidence/READOUT_LINE_CONSOLIDADO.md` pregunta si un contador de cinco celdas puede comunicar su valor desde el mismo programa. Con HeLL y LMAO se construyen circuitos de lectura y se comparan con un cálculo externo. Importan tanto el contenido emitido como el estado que deja la lectura. El informe distingue recuperación estática y lectura incremental. La segunda quedó abierta en esa serie.

El 16 y 17 de octubre el registro de la base pasa de la quine m=284 a m=281 (`8132578`, `c9a188a`, `e7e82b2`). El archivo de 53 562 bytes de BolgeForge coincide con la copia de la base. Hoy se reproduce incluyendo los saltos de línea en dos ejecutores C. Esto establece una igualdad de archivos bajo esos ejecutores. La prioridad mundial queda fuera del estudio.

El 18, [MalbolgeFree](CORPUS.md#5-qué-cambia-al-cambiar-de-máquina-o-de-entrada) documenta en F10 (`be39798`) que la quine de Lutter cambia de comportamiento al modificar la frontera de memoria. Ese mismo día BolgeForge registra cuatro compresiones (`b50355a`). El 20 repara la reconstrucción del sumador y de la raíz digital (`1dc5cb5`). El 22 aparecen dos formas de elevar un dígito al cuadrado y una variante de Truth Machine.

La auditoría del 24 obliga a revisar el índice original. Los programas Conveyor de Fibonacci, primos y π tenían hashes distintos con y sin saltos de línea. Además, el entorno permisivo aceptaba instrucciones que el cargador estricto rechaza. Se conserva el [rechazo en la celda 1](evidencia/recorrido.tsv) de las tres imágenes en mb_ref. El nombre del archivo tampoco indica si se calculó una sucesión o se materializó texto conocido.

Entre el 24 y el 26, [Cat pasa de 7 972 a 7 690 y a 7 596 celdas](CORPUS.md#3-la-trayectoria-de-cat). MalbolgArt (`2123d56`, día 25) conserva la traza del primero. En paralelo registra las direcciones de las cinco quines de BolgeForge y la de Lutter. Los conjuntos de PureEpoch permiten comprobar la estructura compartida de tres de ellas. El día 25 BolgeForge también conserva una Truth Machine de 120 celdas con el mismo período observado en la de 90.

El 25, PureEpoch separa restaurar una celda lógica de restaurar la máquina física. M1 incorpora registro de respaldo, decisión y reintento acotado. M2 y M3 estudian continuidad durante dos y tres épocas en la misma instancia. Los controles de `VERDICT.md` muestran por qué una salida final correcta puede ocultar una restauración que nunca ocurrió. En esta rama ya hay un vínculo material con la base, que incorpora el corpus en `ab8d34e`.

## Noviembre · Repetir una instrucción y volver al llamador

El 6 de noviembre la base documenta un límite de un comparador decimal. Una propuesta de direccionamiento producía 12 destinos distintos para 100 pares (`native_cmp2_build.json`). Esa negativa estaba ligada a parámetros y dominio. En diciembre, MalbolGrep utiliza el emisor para tablas de **dos bits**, con cuatro pares y otros parámetros. Las tres tablas se pueden comprobar recorriendo los cuatro pares. Así se entiende por qué ambos resultados son compatibles.

La línea de control de la base pasa por lectura repetida, pila de dos posiciones, despacho calculado y secuencias de bytecode (`094e607`, `b1fd325`, `630cf0e`, `2a7c247`). El 12 aparecen incremento con fin de entrada y movimiento de cinta (`7d2e34c`, `b2e7b23`). Esas piezas permiten plantear llamadas. La evidencia G5b registra el avance siguiente.

| Etapa | Qué se conserva |
|---|---|
| P1–P5c | Una bandera distingue llamadores y se comprueba el orden de retorno. |
| P6–P10 | Se comparte una operación, se separan variables y se ensayan llamadas anidadas y reentrada. |
| P11–P13 | Una pila de identificadores da paso a guardar la dirección numérica completa. |
| P14 y compilador v0, 24 de noviembre | Una función de salida literal se invoca y devuelve el control. El compilador genera instancias de uso único. |

El saludo de la demo es el ejemplo posterior `classic_hola_tontos_v1`. En su traza se comprueban los saltos 20048 → 20069 y 20606 → 20050. La prueba anterior P14 usaba otro mapa. Conservar ambas revisiones evita mezclar los contadores y posiciones de dos programas que miden lo mismo.

El 7 de noviembre la utilidad Cat de PureEpoch (`98a4bac`) conserva la imagen de 7 972 celdas. El 11, la base distingue el eco de esa referencia y la variante reubicada de UNIECO (`84e83e0`). Esta última sigue emitiendo el byte bajo de EOF al agotar la entrada. La [comparación con ABCD](CORPUS.md#3-la-trayectoria-de-cat) enlaza el problema semántico de agosto con la composición de programas de noviembre.

### El caso del bucle mal clasificado

En PureEpoch el primer Boss 3 despachaba a una tabla según la entrada. La auditoría `b487d18` y el contrato `645978b` explican por qué la salida sola era insuficiente. El 7 de noviembre `7c28b24` incorpora otra imagen. Repetimos los dígitos ASCII 0 a 9. Para cada n se observaron n emisiones de `1` en la misma dirección 29588 y parada. Esto resuelve la discrepancia entre el antiguo `VERDICT.md` y `BOSS3_FINAL_STATUS.md` para ese dominio.

También se contrastaron los ejemplos de utilidades del 7 de noviembre. Los [bytes crudos](evidencia/recorrido.tsv) incluyen eco de `00 ff`, conteo de `AB`, comparación, suma de `11`, orden de `10` y emisión de `00:59` seguida de `01:00`. El reloj por secuencias precompiladas y el caso de acarreo de Boss 13 se distinguen en `docs/UNIX_UTILITIES.md`. La salida por sí sola no prueba el mecanismo del acarreo.

**Contraejemplo reproducido.** Boss 6 devuelve `BA` para `AB`. Para `MALBOLGE` devuelve `AM`, tanto directamente en los tres ejecutores como mediante `tools/rev_real_cli.py -q`. El ejemplo largo del README anuncia `EGLOBLAM`. Las pruebas de dos posiciones en `tests/test_rev_real.py` sí son compatibles con la observación. Se descarta la inversión general para esa imagen.

## Diciembre · Repetir el programa o repetir su estado

La base separa el despacho externo y las operaciones ejecutadas en imágenes clásicas en los trabajos por lotes de finales de noviembre y el índice del 2 de diciembre (`7142266`). Aquí interesa esa frontera de ejecución. No se evalúan garantías criptográficas.

El 6 de diciembre, autoquine registra tres situaciones distintas. En v0 el entorno vuelve a lanzar la fuente tres veces. Un ciclo que emite bytes puede repetir estado sin reproducir su fuente. La línea v1.4 acepta una política permisiva para celdas no imprimibles. El salto decisivo para el criterio clásico es v2 (`a0cf7ac`). En una sola instancia se comprueba cada byte emitido y se compara la memoria completa más los registros en fronteras equivalentes. La primera igualdad con la frontera 1 ocurre en la 613. La [repetición local](evidencia/recurrencia.txt) verifica el intervalo de 612 épocas. La época 1 ya contiene el efecto del arranque.

## 20 de diciembre · El filtro que devuelve sus propias líneas

El historial de MalbolGrep reúne en su primer commit varios diseños. No permite fechar por separado la invención de cada uno. En la tabla, **orden** significa dependencia funcional y, cuando hay commits separados, precedencia comprobable. Todas las horas corresponden al mismo día y al huso UTC−6.

| Hora y commit | Qué se incorpora | Quién conserva la información que falta |
|---|---|---|
| 03:00 · `0f8ced5` | Compuertas, comparación de ventana y clasificador KMP por línea ya coexisten. | Python o Zig conserva líneas y ventanas. Con KMP la VM ya mantiene el prefijo. |
| 10:34 · `26e2a1e` | Marcador por posición, incluidos finales solapados. | El entorno conserva vectores de marcas. |
| 10:36 · `0032810` | Paquete MBG4, fragmentos y clasificador TT. | Zig desplaza las marcas y forma parejas. Malbolge comprueba su conjunción. |
| 10:36–10:37 · `52e6c26`, `01f8c18` | Se incorporan imágenes de puertas en lugar de punteros LFS y se documenta 0.4. | Se conserva el mismo reparto de trabajo. |
| 11:37 · `db85815` | Dos fuentes HeLL y dos programas que imprimen directamente. | CAT guarda seis bytes. El otro programa solo conserva el progreso del literal. |
| 11:37–11:50 · `2ef41dc`, `426f8b6` | Límites, regresiones y ejemplo de ejecución. | Son cambios de documentación y evidencia. |

Los vínculos directos se pueden inspeccionar. `verify.py` del proyecto original llama a `native_cmp2_gen.py` de la base para validar las puertas. Las fuentes HeLL declaran su origen en el ejemplo CAT de LMAO. `malrun.zig` usa el motor de PureEpoch. El trazado de Walbolge, el experimento con dos semillas y las quines ayudan a formular y comprobar las preguntas sobre autonomía. No se afirma que el filtro incorpore su código.

El resultado más fácil de ver es también el más informativo. Con idéntica entrada, la versión de marcas escribe cuatro bytes y la versión directa quince. Las [pruebas](GUIA.md) permiten observar quién puso cada byte en la salida.
