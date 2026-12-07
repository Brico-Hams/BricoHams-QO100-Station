# Equipos para una estación QO-100

**BricoHams** · Radioafición · Hazlo tú mismo · <https://bricohams.org>

Tablas por categoría. La columna *Config.* remite a las letras de [configuraciones.md](configuraciones.md). «—» = no indicado en el curso. Los precios son los que aparecen en el curso, sin garantía de vigencia.

## LNB

| Equipo | Función | Datos clave | Config. |
|---|---|---|---|
| Octagon HQ | Convertir 10 GHz a FI | LO 9750 MHz | A, B, C, D |
| Bullseye 10 GHz | Ídem (estación de EA5EN) | LO 9750 MHz | B, H |
| Televes universal 7475 | Ídem | LO 9750 MHz | D |

Para localizar el LO real: baliza CW 10489,550 MHz → FI 739,550 MHz.

## GPSDO y referencias

| Equipo | Función | Datos clave | Config. |
|---|---|---|---|
| GPSDO 10 MHz (opciones de 160 € y 66 €) | Referencia estable para up-converter y FT8/FT4 | 10 MHz | B, G, H |
| GPSDO DXPatrol | Referencia del up-converter | 10 MHz | B, G |
| TCXO interno (DXPatrol MK2) | Referencia sin GPS | 10 MHz, 0,5 ppm | B |
| Referencia de 25 MHz | Disciplinar el PLL de los convertidores RX 144/432 | 25 MHz | H |

## SDR de recepción

| Equipo | Función | Datos clave | Config. |
|---|---|---|---|
| RTL-SDR | RX económico de la FI | requiere Zadig (controlador) | D |
| Airspy | RX de la FI | — | D |
| SDRplay | RX de la FI | — | D |
| Down RX converter DXPatrol 144/432 | Convertir la FI a 144/432 MHz, inyecta LNB y referencia | ref. 25 MHz, control GPS | B, H |

Rango de precios del curso para SDR RX: 45 a 190 € (reparto por modelo sin confirmar).

## SDR y transceptores de TX

| Equipo | Función | Datos clave | Config. |
|---|---|---|---|
| ADALM-Pluto | TX directo a 2,4 GHz; DATV | +7 dBm (5 mW), LO ±25 ppm | A, F |
| LimeSDR | TX directo | +10 dBm (10 mW), ≈ 140 € | I |
| HackRF One | TX/RX SDR | — (foto 3) | C |
| IC-705 | Transceptor 432 MHz hacia up-converter | — | B |
| IC-905 | Transceptor 1,2/2,4/5,6/10,5 GHz | ≈ 5600 € | E |
| IC-970H | Radio UHF antigua con módulo de 2400 MHz | 1 W | E |

## Bias-T / inyectores

| Equipo | Función | Datos clave | Config. |
|---|---|---|---|
| Bias-T económico | Alimentar el LNB y separar la FI | C ≈ 200 nF, L ≈ 300 µH, 12 V CC | A, B, C, D |
| Inyector LNB (caja exterior) | Idem dentro del armario | 12–14 V (V) / 16–18 V (H) | C, G |

## Up-converters

| Equipo | Entrada | Salida | Estabilidad LO | Precio | Config. |
|---|---|---|---|---|---|
| HiDes BU-500 | VHF/UHF | 500 mW | 2,5 ppm | — | G |
| SG-Labs | 432 MHz, 0,2 W | 2,5 W | ±1 ppm a 20 °C; ±2,5 ppm | 228 € | B |
| DXPatrol MK2 | 28/144/432/1200 MHz, 0,1–3 W | 150 mW (0,2 W) | 0,5 ppm TCXO | — | B, H |
| DXPatrol MK4 | — (fotos 2 y 4) | — | — | — | G |
| Kuhne | 144/432 MHz, 0,5 W | 20 W | — | — | B |

## Amplificadores de potencia 2,4 GHz

| Equipo | Función | Datos clave | Config. |
|---|---|---|---|
| EDUP 2400 modificado | Subir 5 mW–150 mW a ≈ 2,5 W | 34 dBm tras las modificaciones | A, I |
| Módulo Wi-Fi genérico 1 W | PA básico | 1 W, 5 V CC | A |
| DXPatrol 2,4 GHz | PA comercial | 5/12 W | B, H |
| EP-AB003 | PA Wi-Fi de la foto 3 | — | C |
| PA con disipador (fotos 2, 4, 5) | PA exterior | bornes IN/OUT/FWD/SWR/PTT/28 V (foto 4) | G |
| PA 100–120 W | DATV | 333 kbps–1 Mbps | F |

Dos amplificadores Wi-Fi en serie con Pluto se usan para DATV.

## LNA y filtros

| Equipo | Función | Datos clave | Config. |
|---|---|---|---|
| Módulo LNA SPF5189Z | Preamplificación de la FI (foto 3) | — | C |
| Filtro paso banda 2,4 GHz | Limpiar armónicos del TX | — | C |

## Feeds y antenas de TX

| Equipo | Función | Datos clave | Config. |
|---|---|---|---|
| Hélice 4 vueltas EA5LU | Alimentador RHCP | 18,8 dBi | B |
| Hélices de EA2AZW, DC8PAT, DM4DS | Alternativas de TX helicoidal | — | B |
| Patch, POTY, feed dual | **No descritos en el curso** | — | — |

## Parábolas

| Tipo | Eficiencia | Notas |
|---|---|---|
| Offset | 60–80 % | no sombrea; la más común |
| Foco primario | 50–70 % | el LNB tapa parte de la señal |
| Rejilla/malla | 40–60 % | se deforma con el viento |

Marcas citadas con eficiencia: Televes 75 %, Gibertini 75 %, Fracarro 70 %, Tecatel/Ikusi/Fagor 65 %, Engel/Cahors 60 % (fibra SMC). Ganancia a 11 GHz: 38,1 dBi para 150 cm.

## Fuentes de alimentación

| Equipo | Función | Datos clave | Config. |
|---|---|---|---|
| Fuente 12 V CC | Alimentación general | 12 V | B, H |
| Fuente ATX de PC | Carriles 12 V y 5 V | foto 3 | C |
| Convertidores DC-DC con visualizador | Generar carriles | fotos 1 y 4 | A, G |

## Secuenciadores y relés

| Equipo | Función | Datos clave | Config. |
|---|---|---|---|
| Placa de relés 5/12 V | Conmutar PA, ventilador, LNB | foto 3, 5 | C, G |
| Bornes PTT del PA | Activar el PA | foto 4 | G |

El curso no describe un secuenciador de TX específico.

## Cajas y refrigeración

| Elemento | Función | Config. |
|---|---|---|
| Caja estanca gris (foto 2) | Alojar up-converter y PA | G |
| Caja sobre placa perforada (foto 4) | Montaje de pruebas | G |
| Ventiladores de entrada y salida, disipador con aletas | Evacuar calor del PA | G |
| Zumbador | Alarma local | G |
| Prensaestopas | Sellar el paso de cables | G |
| Torre de PC | Cobijo de la estación remota | C |

## Cableado y conectores

| Elemento | Función | Datos clave |
|---|---|---|
| Coaxial Aircell 7 o superior | Tiradas a 2,4 GHz | baja pérdida; evitar RG-58 |
| Semirrígido SMA / RG316 | Puentes cortos en la caja | fotos 2 y 4 |
| SMA, BNC, N | Conectores | evitar PL/UHF |
| Conector de barril DC | Entrada de alimentación | foto 2 |

## Software

| Programa | Función |
|---|---|
| SDRconsole (G4ELI) | Control del SDR y definición del *converter* |
| Zadig | Controlador USB de RTL-SDR |
| AO40Rcv | Decodificar la telemetría de la baliza BPSK |
| Software de Airspy | Recepción con Airspy |
| WebSDR públicos | Escucha sin hardware |

## English summary

Equipment tables per category (LNB, GPSDO/reference, SDR RX and TX, bias-T, up-converters, PAs, LNA/filters, feeds, dishes, PSUs, relays, enclosures, cabling, software) with function, key figures from the course and the configurations (A–I in configuraciones.md) that use each item. Patch, POTY and dual feeds are not covered by the source.

---

Fuentes: Curso Iniciación QO-100 de EA5EN (datos técnicos resumidos, sin copiar texto ni imágenes); AMSAT-DL (posición orbital)
