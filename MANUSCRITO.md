# Capacidades computacionales de Malbolge clásico. Estado, composición y autonomía

**Autor de la investigación · [DannyBaanks](https://github.com/DannyBaanks)**

Primera edición · 20 de diciembre de 2026

DannyBaanks dirigió la investigación y definió las preguntas de este estudio. Para preparar esta edición utilizó Codex como asistente de redacción, organización de fuentes y reproducción de pruebas. La [procedencia](PROCEDENCIA.md) detalla las contribuciones de terceros.

## Resumen

Dos programas reciben los mismos veinte bytes. Uno devuelve una decisión por línea y otra al final del archivo. El otro imprime las dos líneas aceptadas. ¿Qué tuvo que cambiar dentro de Malbolge para que desapareciera la copia externa de líneas? Estudiamos esta pregunta mediante imágenes clásicas congeladas, tres ejecutores y una reconstrucción de sus antecedentes. En la imagen que selecciona líneas, la primera coincidencia debe completarse a más tardar en el sexto byte. Una segunda imagen emite únicamente coincidencias y admite en las pruebas un prefijo de 128 bytes. El contraste permite separar la memoria necesaria para reconocer un literal de la requerida para reproducir un prefijo. El estudio de seis repositorios aporta otra comparación. Cuatro programas regenerados ocupan un 15,98 % menos de celdas que sus referencias y conservan las respuestas de la batería. Una variante de eco permite examinar por separado la fidelidad de un prefijo y la detección del fin de entrada.

## 1. Definiciones

Sea N = 3¹⁰ = 59 049. Una configuración se representa por (M,A,C,D,I,O,h). M contiene N palabras de diez trits. El acumulador A y los punteros C y D toman valores entre 0 y N−1. I es la entrada pendiente, O la salida acumulada de solo escritura y h indica ejecución, parada o una condición de bloqueo observada. La proyección interna omite los dos canales. Los contadores y trazas del observador quedan fuera.

Seguimos el [intérprete C de Olmstead](REFERENCIAS.md) en entradas bien formadas. Se descartan blancos, se comprueban las posiciones de las instrucciones y se completa la memoria desde las dos palabras anteriores mediante `op(M[i−1], M[i−2])`. Los registros arrancan en cero. Para una celda gráfica se consulta XLAT1 en (M[C]−33+C) módulo 94. Los símbolos siguientes son los decodificados.

| Símbolo | Efecto antes del avance |
|---|---|
| `j`, `i` | D ← M[D] o C ← M[D], respectivamente |
| `*` | Rotación ternaria de M[D] a la derecha. Se copia el resultado a A y a M[D]. |
| `p` | A y M[D] reciben op(A,M[D]). Para cada trit se elige la fila de la celda y la columna de A en la tabla 100 / 102 / 221. |
| `/` | Consume el siguiente byte en A o asigna 59048 ante EOF. |
| `<` | Añade el byte bajo de A a O. |
| `v` | Termina inmediatamente. |
| `o` y símbolos sin efecto durante la ejecución | Continúan al paso de sustitución. |

Tras un paso ordinario se sustituye la celda señalada por el **C resultante** usando XLAT2[M[C]−33]. Se incrementan C y D módulo N. El destino de un salto puede sufrir esa sustitución. Solo se consideran recorridos con índice de sustitución válido. Ante una celda de instrucción no gráfica, el texto de 1998 describe fin, el bucle C hace `continue` sin avance y los controles modernos detectan bloqueo o error. Un límite de tiempo, un agotamiento de pasos y `v` tienen significados distintos.

Llamamos **autonomía operativa** respecto de una tarea a que, fijados la imagen y el flujo, sus decisiones y la construcción de su respuesta se produzcan por esos pasos. El intérprete puede cargar, transportar bytes y detener una ejecución por presupuesto. En una composición declaramos además quién conserva datos, escoge conexiones y decide lanzar otra VM.

## 2. Trabajo previo y semántica de entrada y salida

La especificación de 1998 y el C conservado difieren. El artículo de Iizawa y colaboradores (2005) permite ver ambas convenciones en un mismo documento. El [expediente E31-A](GENEALOGIA.md) ya había registrado el problema en agosto. La consulta del PDF original en esta edición confirma el contraste siguiente.

| Fuente | `<` | `/` |
|---|---|---|
| Olmstead, texto, apartado Commands | Lee | Escribe |
| Iizawa et al., §2.2, p. 2 del PDF | Entrada | Salida |
| Iizawa et al., apéndice, apartado 1, pp. 5–6 | Escribe mediante putc | Lee mediante getc |
| Olmstead, función exec del C | Escribe | Lee |

«Apéndice C» es el nombre utilizado por el expediente para el listado en lenguaje C. El PDF consultado lo numera **1** bajo el rótulo de apéndice. La discrepancia textual no resuelve la intención de los autores. El programa `ubO` decodifica a `/ < v`. Con `AB` imprime solo `A`. Con entrada vacía emite `a8` hexadecimal, el byte bajo de 59048. Las dos observaciones fijan la convención de esta edición.

Nagasaka y colaboradores (2010, §§2–6) desarrollan una traducción desde programas N en forma normal, con módulos de ensamblador de alto y bajo nivel. Su calificación de completitud **débil** está ligada al tamaño fijo de memoria y registros. La construcción explica cómo implementar operaciones de ese modelo bajo restricciones de representación. Una VM concreta no adquiere palabras ilimitadas por admitir la traducción. El término tampoco acredita universalidad de las redes estudiadas aquí. Véanse los [originales y sus huellas](REFERENCIAS.md).

## 3. Método

Se fijaron las [revisiones y licencias](PROCEDENCIA.md) antes de comparar resultados. HeLL expresa rutinas y celdas simbólicas. LMAO ensambla y añade inicialización. En MalbolGrep los enlaces de fallo del reconocimiento de prefijos se calculan al construir la fuente. En ejecución el programa decide si avanza o vuelve a probar el byte recibido con un prefijo compatible. Cambiar el literal exige otra imagen.

La batería entrega cada archivo de entrada a un proceso nuevo. El [verificador](verificar.py) exige código cero, stderr vacío y stdout idéntico al archivo esperado. Para la quine usa la propia fuente como patrón de comparación. No ejecuta el resultado. Se imponen 10 segundos y 256 MiB de espacio de direcciones por proceso. Los [presupuestos por motor](GUIA.md) son adicionales. Se conserva la evidencia de los controles negativos y se comparan aparte las referencias externas. Son pruebas de vectores fijos, sin estimación estadística sobre entradas desconocidas.

La [matriz](evidencia/matriz.tsv) distingue evidencia previa de reproducción, incluida la inspección documental. Un rechazo de carga localiza un desacuerdo anterior a la primera instrucción. La igualdad de salida no basta para acreditar memoria, posiciones de salto ni ausencia de ayuda externa. Para esas preguntas se inspeccionan las rutas de ejecución, el código del adaptador y, cuando se indica, las trazas.

## 4. Resultados

### 4.1. Una tarea, cinco repartos de trabajo

| Diseño | Lectura y estado | Desplazamiento y comparación | Decisión, emisión y fin |
|---|---|---|---|
| Puertas | Python lee y forma bits. Cada VM recibe dos. | Python recorre ventanas y encadena EQ, AND y OR. | Cada puerta emite un bit y para. Python elige qué línea enviar a un programa de eco y cuándo terminar. |
| Prefijo | Zig guarda la línea. CAT.mal lee hasta tres bytes. | Zig proporciona ventanas. La VM comprueba el comienzo. | La VM emite un byte o ninguno y para. El adaptador interpreta la longitud y copia la línea. |
| CAT-stream | El adaptador retiene stdin. La VM consume bytes y mantiene el prefijo. | La VM reintenta prefijos sin reinicio por ventana. | T o NUL al LF y al EOF, luego parada. Zig copia las líneas y decide el código de proceso. |
| MBG4, 0.4 | Zig conserva el texto y vectores. Cada fragmento tiene estado clásico propio. | Zig empareja el final actual i con i−longitud del fragmento. Otra imagen reconoce TT. | Las VM terminan por invocación. Zig programa repeticiones, agrupa por línea y emite el texto seleccionado. |
| Salida directa | Una VM lee y conserva el progreso. CAT también guarda bytes. | La VM compara, reintenta y decide sobre el flujo. | La propia VM imprime y termina. El adaptador entrega la salida cruda. |

En la prueba de compuertas, con pares 00, 01, 10 y 11, las secuencias fueron `1001`, `0001` y `0111`. El comparador CAT.mal devolvió `58` hexadecimal para `CAT\n` y nada para `XXXCAT\n`. El paquete `joya.mbg` separa un literal en fragmentos de 8, 8 y 4 bytes. Aceptó la línea continua y descartó la que intercala un signo de interrogación. El módulo TT comprueba la conjunción de marcas cuya distancia ya fijó Zig. Véanse los [registros externos](evidencia/externos.tsv) y la [cronología](GENEALOGIA.md).

### 4.2. El byte que completa CAT

Con `XXCATXYZ\nGATO\nCACAT\n` el clasificador genera `54 00 54 00`. El último cero corresponde al registro vacío al llegar a EOF. La imagen directa devuelve `XXCATXYZ\nCACAT\n`. El caso `CACAT` exige conservar la posibilidad de un segundo inicio tras el fallo del primero.

| Caso | Observación en los tres ejecutores |
|---|---|
| cat-02, cat-08 | Sin coincidencia o entrada vacía, cero bytes y retorno 0. |
| cat-03 | Prefijos repetidos y dos aciertos en una línea. Cada línea aceptada se imprime una vez. |
| cat-09, cat-04 | La primera T ocupa las posiciones 5 y 6, contando desde 1. Se conserva la línea. |
| cat-05 | La C empieza en 5 y la T termina en 7. Sale solo `00`. Se pierde el siguiente `CAT\n`. |
| cat-06 | La línea ya emitida se conserva. Salida completa `43 41 54 0a 00`. |
| cat-07 | Una línea larga rechazada no dispara el desbordamiento. Pasado un acierto temprano se emite un sufijo largo. Al final se agrega LF a la línea aceptada sin terminador. |

En [HeLL](fuentes/CAT-grep.hell), las posiciones slot0 a slot5 retienen el inicio. FULL difiere la señal de exceso hasta el acierto. SEEN habilita la emisión y la rutina overflow emite cero y ejecuta HALT. Esto explica por qué una línea larga sin acierto no invalida las siguientes. El dominio previsto es texto sensible a mayúsculas, separado por LF y sin NUL.

### 4.3. Solo coincidencias

`Malbolge-only.mal` imprime el literal seguido de LF por cada ocurrencia aceptada. La serie solo-01 a solo-05 cubre repeticiones contiguas, caso diferente, separación por LF, entrada vacía, final sin LF y un prefijo largo. En solo-02 se obtienen tres coincidencias. La [comparación](evidencia/contraste.tsv) con GNU grep y ZiGrep encuentra las mismas salidas en los cinco casos. Un literal sin borde propio como `Malbolge` no discrimina por sí solo todas las políticas posibles de solapamiento. La rutina de emisión vuelve al inicio tras una aceptación.

Solo se comparó stdout con `-Fo Malbolge` y `-F CAT`. Para CAT hay acuerdo en siete de nueve casos. Los dos desacuerdos son los controles con desbordamiento. Cuando no hay coincidencia los buscadores de referencia devuelven 1 y las VM terminan con 0. No se evaluaron expresiones regulares, opciones de contexto, rendimiento comparable ni paridad general.

### 4.4. De la salida al estado

El ejemplo de llamada de 39 932 bytes produce un saludo fijo. La distinción respecto de imprimirlo en línea está en dos cambios del contador de programa, recogidos en [recorrido.tsv](evidencia/recorrido.tsv). Se reproducen los saltos de llamada y retorno del mapa original. Una llamada a una función literal de uso único no demuestra recursión.

La quine m=281 produce sus 53 562 bytes y para. Si un proceso la reinicia después, ese proceso decide cuántas generaciones existen. En cambio, Ouroboros v2 emite su fuente de 58 709 bytes repetidamente con entrada vacía. El verificador histórico recompilado compara memoria y registros al emitir el último byte de cada bloque, antes de la sustitución y del avance. Observa igualdad con la primera frontera en la 613, con A=10, C=28793 y D=28718. La traza que muestrea después del avance sitúa C y D una posición más adelante. Hay 41 733 783 684 pasos entre las fronteras comparadas. La prueba separada en mb_ref obtuvo tres copias y acabó por presupuesto. No se observó HALT allí.

La igualdad completa y el determinismo con EOF estable permiten inferir repetición futura de esa trayectoria. La observación efectiva es finita. La salida no se ejecuta como una nueva máquina. El estudio de [representación 4D](GENEALOGIA.md) exige a su vez separar reconstrucción de bytes, igualdad tras normalizar y ejecución de instrucciones.

### 4.5. Compresión y comportamiento observable

El [estudio del corpus](CORPUS.md) compara imágenes por SHA-256 y mide su tamaño en bytes de archivo y en celdas iniciales. Las seis revisiones contienen 736 secuencias de bytes distintas entre las extensiones estudiadas. El cargador de BolgeForge admite 516 a presupuesto cero. Para contrastar comportamiento se fijó una selección de 41 imágenes distintas que incluye revisiones históricas y controles negativos. El [segundo verificador](verificar_corpus.py) compara las salidas y los códigos esperados con un límite externo de 20 segundos por proceso.

La síntesis de Cat, Digital Root, Adder y 99 Bottles reduce de 120 555 a 101 285 la suma de celdas iniciales. Los cuatro resultados se reconstruyeron exactamente. En 115 entradas distribuidas entre las cuatro tareas, cada referencia y su versión comprimida satisfacen los mismos criterios en dos intérpretes. Cada ejecución sigue disponiendo de 59 049 palabras. El ahorro de celdas de fuente deja una región mayor a la inicialización automática de la VM.

La rama posterior de Cat permite relacionar esta medición con el filtro de líneas. El eco de 7 596 celdas procesa un flujo de 65 536 bytes y termina en EOF porque puede emitir a medida que lee. Ese ensayo no mide capacidad para guardar 65 536 bytes. Por otra parte, el candidato reubicado de UNIECO conserva un prefijo de cuatro bytes y después emite copias de `a8`. Un protocolo que consumiera únicamente los primeros cuatro bytes ocultaría la diferencia de terminación. La prueba debe observar también qué llega después del último dato válido.

## 5. Discusión formal

**Estado fijo.** Si h tiene k valores, la proyección interna tiene a lo sumo k·N^(N+3) configuraciones. El límite cuenta incluso estados inalcanzables. Para una red fija se multiplican los límites de sus VM, los estados del coordinador y, por canal de capacidad b sobre alfabeto Σ, la suma de |Σ|ⁱ para i de 0 a b. Con coordinador finito y canales acotados el producto sigue siendo finito. Un búfer del anfitrión que crece con la entrada, como los vectores de MBG4, debe contarse aparte.

**Reconocer.** Para un patrón fijo de longitud m basta recordar la longitud del prefijo más largo del patrón que es sufijo de lo leído. Una transición se determina con esa longitud y el próximo byte. Una bandera adicional indica si hubo acierto en la línea. Este argumento de estados finitos no garantiza que cualquier tabla quepa en una imagen clásica.

**Reproducir.** Supongamos lectura de una sola pasada, salida irrevocable, sin almacenamiento externo ni relectura. Considérense los 2ⁿ prefijos de longitud n sobre X e Y. Antes de ver CAT no se puede emitir parte de ellos porque la continuación inmediata LF obligaría a descartarlos. Para n suficientemente grande dos prefijos distintos dejan el mismo estado interno. Añadir a ambos `CAT\n` exige salidas diferentes aunque la continuación y el estado coincidan. Hay contradicción. Conservar el prefijo, releerlo o restringir el dominio cambia las hipótesis. Seis es una elección concreta de almacenamiento de esta imagen.

## 6. Amenazas a la validez

Los dos motores C comparten tablas y estructura. Los tres ejecutores pueden coincidir en un error. La inspección de fuentes y los controles con bytes invisibles reducen esa ambigüedad sin proporcionar una prueba de equivalencia de intérpretes. Las pruebas de stdin no certifican latencia interactiva. El adaptador Zig lee hasta EOF antes de avanzar. El ensamblado puede variar por relleno. Se identifican las imágenes por hash. Las conclusiones históricas apoyadas solo en expedientes se distinguen de las demostraciones que viajan con la edición.

## 7. Preguntas abiertas y conclusión

¿Qué cambia si un programa emite la dirección del siguiente destinatario? Un transporte fijo puede entregar ese dato. Si el coordinador lo interpreta, crea máquinas o elige otra transición según el contenido, esa parte del cálculo le pertenece. Una propuesta de almacenamiento ampliable debe definir quién asigna, escribe, lee y conserva direcciones y qué recurso puede crecer sin cota. Para afirmar universalidad de una extensión faltaría una simulación general con codificación efectiva, correspondencia de pasos, resultados y parada.

En el corpus verificado una imagen puede reconocer un patrón fijo y emitir la respuesta directamente. La frontera aparece al pedirle que reconstruya lo leído antes de conocer la decisión. Cambiar la salida requerida cambia la memoria necesaria. Esa diferencia observable permite evaluar autonomía operativa sin confundirla con la completitud débil de la literatura o con la universalidad de un sistema ampliado.
