# Estación QO-100 · guía general

**BricoHams** · Radioafición · Hazlo tú mismo · <https://bricohams.org>
Autores: Anatol EA5KAO, Diego EA5JEF, Pedro Roca Molina.

Colores de los diagramas: azul `#12263f`, naranja `#e8871e`, gris `#5b6b7b`.

Esta carpeta resume cómo montar una estación para el satélite geoestacionario **Es'hail-2 / QO-100**:

- [configuraciones.md](configuraciones.md): catálogo de configuraciones con diagramas de bloques.
- [equipos.md](equipos.md): tablas de equipos por categoría.
- [diagramas/](diagramas/): SVG generados por [`tools/diagramas_estacion.py`](../../tools/diagramas_estacion.py).

> Las cifras proceden de un curso de iniciación y de AMSAT-DL (véase *Fuentes*). Son orientativas: verifica siempre con tu hardware y con la normativa vigente.

## 1. El satélite en pocas líneas

| Dato | Valor |
|---|---|
| Satélite | Es'hail-2 / QO-100 (Qatar-OSCAR 100), primer satélite de radioaficionados geoestacionario |
| Lanzamiento / servicio | 15 nov 2018 / operativo desde abril de 2019 |
| Altura | ≈ 35 780 km (cinturón de Clarke) |
| Posición | **25,9° E** según AMSAT-DL. El curso indica 25,8° E (véase la nota de apuntado) |
| Arquitectura | *Bent-pipe*: recibe y retransmite sin demodular |
| Control | Doha (Catar) y Bochum (Alemania) |
| Subida (TX) | Banda S, 2,4 GHz, polarización **RHCP** |
| Bajada (RX) | Banda X, 10 GHz |
| Transpondedor NB | 2,7 kHz máx., SSB y CW, **dúplex completo obligatorio**; bajada en polarización **lineal vertical** |
| Transpondedor WB | 8 MHz, DATV (DVB-S2); bajada en polarización **lineal horizontal** |

Referencias de frecuencia (balizas y límites de banda según AMSAT-DL, no todos figuran en el curso): subida NB 2400,050–2400,300 MHz, bajada NB 10489,550–10489,800 MHz. La baliza CW inferior está en **10489,550 MHz**.

## 2. Qué necesita una estación

- **Solo escuchar (RX):** parábola + LNB de 10 GHz + bias-T + SDR USB + software. No requiere licencia de transmisión.
- **Transmitir (TX):** además, una cadena de 2,4 GHz: transceptor o SDR → (up-converter) → amplificador → hélice/feed con polarización circular a derechas, más una referencia de frecuencia estable.
- **Dúplex completo:** hay que oír la propia bajada mientras se transmite; por eso se necesita siempre la cadena RX.

Los montajes concretos están en [configuraciones.md](configuraciones.md).

## 3. Tamaño de parábola y cobertura

| Situación | Parábola orientativa (curso) |
|---|---|
| Cerca del pico de cobertura | 60 cm |
| Pico −2 dB | 75–80 cm (el curso da 75 cm en la versión inglesa y 80 cm en la española) |
| Fuera de huella o zonas lluviosas del borde de cobertura | ≥ 89–90 cm |
| TX 5 W nominal de subida con parábola de 75 cm y 22,5 dBi | referencia del curso |
| DATV (WB) a 333 kbps o 1 Mbps | 120/150 cm o hasta 220 cm con unos 100–120 W; con menos potencia, 125 o 66 kbit/s de símbolo |

Eficiencia de apertura citada: offset 60–80 %, foco primario 50–70 %, rejilla 40–60 %. Ganancia a 11 GHz para un plato de 150 cm: 38,1 dBi (60 % de eficiencia, según la calculadora citada en el curso).

## 4. Polarizaciones

| Enlace | Polarización |
|---|---|
| Subida (2,4 GHz) | RHCP (circular a derechas) |
| Bajada NB (10 GHz) | Lineal **vertical** |
| Bajada WB (10 GHz) | Lineal **horizontal** |

El LNB selecciona vertical/horizontal con la tensión de alimentación (sección 7); la rotación del propio LNB (*skew*) se ajusta al apuntar.

## 5. LNB, oscilador local y frecuencia intermedia

Los LNB universales usados tienen **LO = 9750 MHz**: `FI = RF − 9750 MHz`.

| RF (bajada) | FI |
|---|---|
| 10489,550 MHz (baliza CW) | **739,550 MHz** |
| 10489,800 MHz (extremo superior NB) | 739,800 MHz |

Procedimiento del curso para hallar el LO real: apuntar a mano, buscar la baliza CW en 739,550 MHz con un SDR y, una vez oída, introducir en el software el LO calculado y sintonizar 10489,550 MHz. Modelos citados: Octagon HQ, Bullseye 10 GHz y Televes universal 7475.

## 6. Estabilidad de frecuencia: GPSDO y referencias

Los LO baratos derivan con la temperatura. Datos del curso:

| Equipo | Estabilidad LO |
|---|---|
| HiDes BU-500 | 2,5 ppm (−30 a +75 °C) |
| SG-Labs | ±1 ppm a 20 °C, ±2,5 ppm en temperatura |
| DXPatrol MK2 | TCXO interno de 10 MHz, 0,5 ppm; entrada GPSDO de 10 MHz opcional |
| ADALM-Pluto | ±25 ppm |

A 2,4 GHz, 1 ppm son 2,4 kHz de error de subida; para modos digitales (FT8/FT4) el curso indica que es **fundamental un GPSDO de 10 MHz**. Los convertidores de recepción 144/432 MHz admiten además una referencia de 25 MHz para su PLL y la tensión del LNB. El curso solo cita referencias de 25 MHz (PLL de los convertidores RX) y de 10 MHz (GPSDO); otras referencias de 27 MHz no aparecen en el curso.

## 7. Apuntado

Variables: **azimut, elevación y offset de polarización** (más el LO del LNB).

1. Obtener azimut y elevación con una herramienta de cálculo (p. ej. Satlex o los apuntadores web citados en el curso).
2. Fijar la elevación con la escala o un inclinómetro; montar el mástil a nivel y orientar el azimut con una brújula.
3. Sintonizar la baliza CW de 10489,550 MHz y ajustar alternativamente azimut y elevación.
4. Girar el LNB (*skew*; el curso cita un offset de unos 30° para la orientación) hasta el **máximo S/N de la baliza**.

> **Posición orbital:** AMSAT-DL da **25,9° E**; el curso dice **25,8° E**. La diferencia (0,1°) es despreciable para una parábola pequeña, pero usa 25,9° al calcular y deja que la baliza decida el ajuste fino.

### 7.1 Apuntado de referencia

**Método de cálculo.**
- El observador se coloca sobre el elipsoide WGS84 y el satélite en el plano ecuatorial, a 42 164 172 m del centro de la Tierra. Con eso se calcula el vector de visión.
- El **azimut** es verdadero, no magnético. Para usar la brújula, corrige la declinación magnética local.
- El **offset de polarización** (*skew*) es el ángulo entre la vertical local y el eje de la Tierra, los dos vistos sobre el plano perpendicular a la línea de visión.
  - Signo **negativo**: gira el LNB en sentido **antihorario visto desde detrás de la parábola**, mirando al satélite.
  - Es el mismo convenio que usa el apuntador de BATC.
- RadiCodex hace este cálculo de forma nativa, sin conexión, igual que Satlex.

**Contraste con BATC.** Estación de referencia en IM98IB (38,0823° N, 1,2536° W). Apuntador de BATC/AMSAT-UK (<https://eshail.batc.org.uk/point/>, con TLE 2026.340) frente al cálculo BricoHams con QO-100 a 25,9° E:

| Valor | BATC | BricoHams | Diferencia |
|---|---|---|---|
| Azimut verdadero | 140,3° | 140,2° | 0,1° |
| Azimut magnético | 139,1° | — (sin modelo de declinación) | — |
| Elevación | 37,6° | 37,6° | 0,0° |
| Offset de polarización | −30,1° | −30,4° | 0,3° |

La diferencia de 0,3° en el offset se debe a que BATC usa la órbita real del día y nosotros la posición nominal. Es menor que el ajuste fino que se hace con la baliza.

**Otras posiciones calculadas** (QO-100 a 25,9° E):

| Lugar | Azimut | Elevación | Offset |
|---|---|---|---|
| Madrid | 138,8° | 34,3° | −30,3° |
| Valencia | 142,1° | 36,9° | −28,5° |
| Tenerife | 117,7° | 33,4° | −51,3° |
| Londres | 148,0° | 26,2° | −19,4° |

**Procedimiento de ajuste.**
1. Fija la elevación y el azimut calculados.
2. Gira el LNB el offset calculado; ese es el **valor de partida**.
3. Afina el giro buscando la **máxima S/N de la baliza** de 10489,550 MHz, como indica el curso.

En España salen unos 30°, igual que en el curso.

## 8. Alimentación del LNB (bias-T)

| Polarización | Tensión (curso) |
|---|---|
| Vertical (NB) | +12 a +14 V (habitualmente 13 V) |
| Horizontal (WB) | +16 a +18 V (habitualmente 18 V) |

Un bias-T económico es un condensador (≈200 nF) hacia el SDR, una inductancia (≈300 µH) y una fuente de 12 V. **El curso no menciona el tono de 22 kHz**; no es necesario con un LNB de LO fijo de 9750 MHz.

## 9. Aspectos legales

- Transmitir exige **licencia de radioaficionado** y respetar la normativa nacional. El servicio de aficionados por satélite en 2400–2450 MHz es **secundario**: eres responsable de tus emisiones.
- **Plan de bandas NB:** máx. 2700 Hz de ancho; sin FM ni modos FM digitales (C4FM, D-STAR…); no transmitir por debajo de la baliza CW inferior ni por encima de la superior; mantener libres las **bandas de guarda** alrededor de las balizas CW y BPSK; no superar nunca el nivel de la baliza.
- **LEILA:** sistema de aviso de sobremodulación; emite un tono de alerta si saturas el transpondedor. Si suena, **reduce la potencia**.

## 10. Seguridad RF

- A 2,4 GHz, 5 W con una parábola de 80 cm equivalen a ≈ 1000 W de PIRE (cifra del curso, medida con un medidor de radiación). En el **campo cercano** delante del feed la exposición puede superar los límites.
- No transmitir con personas o animales cerca; **nunca mirar al feed ni asomarse delante de la parábola con el TX activo**.
- Apagar el TX antes de manipular el feed; usar un PTT con parada de seguridad.

## 11. Instalación exterior

- **Mecánica:** fijar bien la parábola (parte baja de una torre o pared); el viento crece mucho con el diámetro.
- **Estanqueidad:** cajas IP65 o superiores, prensaestopas y conectores sellados; materiales resistentes a la corrosión (aluminio, acero galvanizado, fibra SMC).
- **Refrigeración:** el PA de 2,4 GHz disipa calor; usa disipador y, en caja cerrada, ventilación forzada con filtro (véase el armario en [configuraciones.md](configuraciones.md)).
- **Puesta a tierra:** el curso no la trata; conecta mástil, caja y fuentes a una tierra común y protege el coaxial contra descargas según la normativa local (dato general, no del curso).
- **Cables a 2,4 GHz:** tiradas mínimas; coaxial de baja pérdida tipo Aircell 7 o superior; evitar RG-58 y conectores PL/UHF; usar SMA, BNC o N. Cada dB de pérdida antes del feed se paga dos veces: potencia y calor.

## English summary

QO-100 (Es'hail-2) is a geostationary amateur satellite (25.9° E per AMSAT-DL; the course quotes 25.8° E). Uplink: 2.4 GHz RHCP; downlink: 10 GHz, NB linear vertical, WB linear horizontal. A 9750 MHz LNB turns the 10489.550 MHz beacon into a 739.550 MHz IF. RX needs dish + LNB + bias-T (13 V V / 18 V H; no 22 kHz tone mentioned) + SDR; TX adds an up-converter or 2.4 GHz SDR, a PA and a helix/feed, ideally GPSDO-locked. Point on the CW beacon for maximum S/N. Transmitting needs an amateur licence; respect the NB band plan, guard bands and the LEILA alarm. Beware near-field 2.4 GHz exposure; weatherproof, cool and ground the outdoor box and use low-loss coax.

---

Fuentes: Curso Iniciación QO-100 de EA5EN (datos técnicos resumidos, sin copiar texto ni imágenes); AMSAT-DL (posición orbital)
