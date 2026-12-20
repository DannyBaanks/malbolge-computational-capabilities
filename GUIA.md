# Guía de reproducción

```bash
printf 'XXCATXYZ\nGATO\nCACAT\n' | .local/olmstead programas/CAT-grep.mal
```

**Regla de la prueba.** Solo entrega el archivo de programa y los bytes de entrada al intérprete. Conserva toda la salida, incluidos los ceros. Nunca la guardes en una variable de shell.

## Primera ejecución

Desde la raíz de una copia nueva, en Linux con Bash, curl, GCC, coreutils y Python 3. Se requiere red para descargar el código fuente público del intérprete. Una vez compilado, la batería funciona sin conexión. El caso rápido no necesita Zig.

```bash
sha256sum --quiet -c SHA256SUMS
```

Sin salida si los archivos coinciden. Detente si informa diferencias.

```bash
mkdir -p .local
base=https://raw.githubusercontent.com/DannyBaanks
ep=$base/Malbolge-PureEpoch/632059a05d44a62bccc5df8938a21eb9d5904704
mg=$base/MalbolGrep/db8581563cc0ea2edc650aa7f54f2b9cb0d324bf
curl -fsSL "$ep/vendor/olmstead_original.c" -o .local/olmstead_original.c
(cd .local && head -1 ../evidencia/interpretes.sha256 | sha256sum -c -)
```

```text
olmstead_original.c: OK
```

Compila únicamente tras verificar la huella. El compilador no produjo mensajes.

```bash
cc -O2 .local/olmstead_original.c -o .local/olmstead
```

El primer comando de la guía debe imprimir

```text
XXCATXYZ
CACAT
```

Para comprobar todas las salidas en C, ejecuta

```bash
python3 verificar.py .local/olmstead --quine
```

Última línea de la [salida completa](evidencia/edicion-olmstead.txt)

```text
19 casos verificados
```

## Ver el límite y el cambio de formato

Con una línea válida antes del exceso y otra después, la última desaparece.

```bash
.local/olmstead programas/CAT-grep.mal < casos/cat-06.in | od -An -tx1
```

```text
 43 41 54 0a 00
```

El programa de marcas recibe la misma entrada que el ejemplo inicial.

```bash
.local/olmstead programas/CAT-stream.mal < casos/marca-01.in | od -An -tx1
```

```text
 54 00 54 00
```

Para el caso con 128 equis iniciales, ejecuta por separado

```bash
.local/olmstead programas/Malbolge-only.mal < casos/solo-02.in
```

```bash
/usr/bin/grep -Fo Malbolge < casos/solo-02.in
```

Ambos comandos imprimieron

```text
Malbolge
Malbolge
Malbolge
```

## Repetición en los otros motores

En la misma sesión, descarga las tres fuentes restantes. Repite las asignaciones de base, ep y mg si cambiaste de terminal.

```bash
curl -fsSL "$ep/vendor/mb_ref.c" -o .local/mb_ref.c
curl -fsSL "$ep/src/malbolge.zig" -o .local/malbolge.zig
curl -fsSL "$mg/malrun.zig" -o .local/malrun.zig
(cd .local && sha256sum -c ../evidencia/interpretes.sha256)
```

```text
olmstead_original.c: OK
mb_ref.c: OK
malbolge.zig: OK
malrun.zig: OK
```

```bash
cc -O2 .local/mb_ref.c -o .local/mb_ref
python3 verificar.py .local/mb_ref --quine
```

[Registro de mb_ref](evidencia/edicion-mb_ref.txt), última línea

```text
19 casos verificados
```

Con Zig 0.16.0

```bash
zig build-exe -O ReleaseSafe --dep mal -Mroot=.local/malrun.zig -Mmal=.local/malbolge.zig -femit-bin=.local/malrun
python3 verificar.py .local/malrun
```

[Registro de PureEpoch](evidencia/edicion-malrun.txt), última línea

```text
18 casos verificados
```

| Motor | Pasos y transporte |
|---|---|
| olmstead | No impone límite propio de pasos. Lee de stdin bajo demanda. |
| mb_ref | Por defecto 100 000 000 de pasos. Con un segundo argumento decimal se fija otro límite. |
| malrun | 500 000 + 100 000 × bytes de entrada. Precarga stdin, entrega los bytes al motor y descarga la salida en bloques de hasta 131 072 bytes. La quine larga excede su presupuesto con stdin vacío. |

El verificador limita cada proceso a 10 s y 256 MiB de espacio de direcciones. Solo se ensayan las imágenes identificadas. No es un entorno de aislamiento para ejecutar código arbitrario.

## Repetición opcional de la recurrencia

Este estudio utiliza el instrumento ya publicado por autoquine. Es independiente de la batería anterior. Se comprobaron por descarga limpia las dos fuentes. Comprueba **ambas huellas antes de compilar**.

```bash
u=https://raw.githubusercontent.com/DannyBaanks/autoquine/add09182304d5ecdf6c2dab9ba914bfc5cef366c/corpus/malbolge/v2
curl -fsSL "$u/verify_v2_h3a_strict.c" -o .local/v2.c
curl -fsSL "$u/ouroboros_v2_m308_58709b.mal" -o .local/v2.mal
sha256sum .local/v2.c .local/v2.mal
```

```text
f15be7f3f69d0ce2182cc1adc43d4992b19656bfffb3c5f57e0eab25d266b1bc  .local/v2.c
60b31bdb24535c9166f12e425633e466065b7e663d24cacf831e826cc94b4aae  .local/v2.mal
```

```bash
cc -O3 .local/v2.c -o .local/v2
(ulimit -v 262144; timeout 300 .local/v2 .local/v2.mal 613)
```

Última línea de la [ejecución limpia](evidencia/recurrencia-limpia.txt). El tiempo varía.

```text
DONE: 613/613 EXACT EPOCHS (97.46s, 41802004087 steps, H3a_hit_ep=613, 0/59049 strict Olmstead 1998)
```

El verificador de v2 parte de la imagen conocida y asume EOF. No valida por sí solo todos los códigos de carga. La comprobación independiente con mb_ref, que sí los valida, se describe en el [índice](EVIDENCIA.md).

## Interpretar la salida

| Señal | Lectura y acción |
|---|---|
| Verificador 0 | Todos los archivos esperados coincidieron. Revisa la última línea para saber qué batería se usó. |
| FALLO o tiempo agotado | Conserva el diagnóstico. Comprueba hashes, intérprete y presupuesto antes de interpretar el resultado. |
| VM 0 con cero bytes | Puede ser un rechazo normal de todas las líneas. Los buscadores de referencia devuelven 1 en ese caso. |
| VM 0 con 00 final en CAT-grep | Desbordamiento. No procesó las líneas siguientes. El mismo byte es una decisión normal en CAT-stream. |
| mb_ref 2 o timeout 124 | Presupuesto agotado. No acredita parada nativa ni refuta por sí solo una hipótesis. |

Los archivos .in y .out incluyen casos de tamaño cero y otros sin LF final. No los edites con herramientas que añadan un terminador. Los programas están protegidos de conversión automática por [.gitattributes](.gitattributes).
