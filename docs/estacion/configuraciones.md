# Catálogo de configuraciones de estación QO-100

**BricoHams** · Radioafición · Hazlo tú mismo · <https://bricohams.org>

Cada configuración incluye su diagrama de bloques (Mermaid; GitHub lo dibuja) y, cuando existe, un SVG. Las frecuencias de 144/432 MHz → 2,4 GHz usan el LO típico de los up-converters (1968 MHz para 432 MHz) como dato general; el curso solo cita las frecuencias de entrada. Vuelve al [resumen](README.md) o a [equipos.md](equipos.md).

Leyenda de ubicación: **[P]** en la parábola/exterior, **[S]** en el shack/interior.

Los precios del curso aparecen en una diapositiva sin asignar con claridad a cada equipo; solo se indican los inequívocos.

---

## A. Pluto SDR a 2,4 GHz directo + PA (sin up-converter)

![Config A](diagramas/config-a-pluto-directo.svg)

```mermaid
flowchart LR
  subgraph TX["TX 2,4 GHz (RHCP)"]
    PC1["PC · software SDR [S]"] -->|USB| PLUTO["ADALM-Pluto [S]<br/>2400,05-2400,30 MHz · +7 dBm"]
    PLUTO -->|2,4 GHz| PA["PA Wi-Fi 2,4 GHz [P]<br/>hasta 2,5 W / 34 dBm"]
    PA --> FEED["Hélice / feed RHCP [P]"]
  end
  subgraph RX["RX 10 GHz (NB vertical)"]
    LNB["LNB LO 9750 MHz [P]"] -->|10489,55 MHz| BT["Bias-T 13 V [S]"]
    BT -->|FI 739,55 MHz| SDR["SDR RX [S]"] -->|USB| PC2["PC · SDRconsole [S]"]
  end
  PSU["Fuentes 28 / 12 / 5 V [P]"] -.-> PA
  PSU -.-> LNB
  PTT["Interruptor / relé PTT"] -.-> PA
```

- **Fuente:** foto 1 (placa en la parábola) y diapositiva de Pluto + amplificadores Wi-Fi.
- **Potencias:** Pluto ≈ +7 dBm (5 mW), LO ±25 ppm; PA modificado ≈ 2,5 W (34 dBm).
- **Alimentación:** la placa de la foto muestra carriles tipo 28 V / 12 V / 5 V, dos convertidores DC-DC con visualizador de tensión y condensadores de filtrado; el reparto exacto por equipo no está confirmado.
- **Control:** interruptor y conmutación manual del PA; PTT por software o relé.
- **Pros:** muy compacta, económica, la misma base sirve para DATV. **Contras:** LO ±25 ppm (necesita corrección o referencia externa), poca potencia sin PA grande, requiere filtrar armónicos.

---

## B. Transceptor/SDR en 144 o 432 MHz + up-converter + PA

![Config B](diagramas/config-b-upconverter.svg)

```mermaid
flowchart LR
  subgraph TX["TX"]
    RIG["Transceptor 144,500 / 432,250 MHz [S]"] -->|IF VHF/UHF| UP["Up-converter → 2,4 GHz [S o P]"]
    GPS["GPSDO 10 MHz"] -.->|ref.| UP
    UP -->|2,4 GHz, 0,15-2,5 W| PA["PA 2,4 GHz 5/12 W [P]"]
    PA --> HEL["Hélice 4 vueltas 18,8 dBi [P]"]
  end
  subgraph RX["RX"]
    LNB["LNB 9750 MHz [P]"] -->|10489,55 MHz| BT["Bias-T 12 V"]
    BT -->|FI 739,55 MHz| DRX["SDR o Down RX 144/432 [S]"] --> PC["PC · SDRconsole"]
  end
  PS["Fuente 12 V"] -.-> UP
  PS -.-> PA
```

Variantes de up-converter (potencias y precios del curso):

| Up-converter | Entrada | Salida | Referencia / estabilidad | Notas |
|---|---|---|---|---|
| HiDes BU-500 | VHF/UHF | 500 mW | LO 2,5 ppm (−30…+75 °C) | foto 6 |
| SG-Labs | 432 MHz, 0,2 W | 2,5 W | ±1 ppm a 20 °C, ±2,5 ppm | 228 € |
| DXPatrol MK2 | 28/144/432/1200 MHz, 0,1–3 W | 150 mW (0,2 W en otra diapositiva) | TCXO 10 MHz 0,5 ppm, GPSDO opcional | MK4 en fotos 2 y 4 |
| Kuhne | 144/432 MHz, 0,5 W | 20 W | — | — |

- **Referencia EA5EN:** IC-705 + DXPatrol 432→2400 MHz + GPSDO DXPatrol + PA DXPatrol 5/12 W + hélice EA5LU de 4 vueltas (18,8 dBi, 21 V) + parábola offset de 150 cm + LNB Bullseye de 10 GHz + bias-T de 12 V.
- **Frecuencias:** 432,250 MHz → ≈ 2400,250 MHz; 144,500 MHz → ≈ 2400,5 MHz (LO típicos).
- **Variante «sistema conjunto» o «TX/RX independiente»:** el curso distingue ambos montajes (dos antenas o hélice + LNB en un mismo plato).
- **Alimentación:** 12 V CC para el conjunto; hélice «21 V» según la etiqueta de la diapositiva.
- **Control:** PTT del transceptor; sin secuenciador explícito en el curso.
- **Pros:** SSB/CW cómodo con el transceptor habitual, buena estabilidad con GPSDO. **Contras:** más equipos y coste; las pérdidas del cable entre up-converter y PA desaparecen si el PA va junto al feed.

---

## C. HackRF + Raspberry Pi en caja remota (PC / exterior)

![Config C](diagramas/config-c-hackrf-pi.svg)

```mermaid
flowchart LR
  RPI["Raspberry Pi 4B"] -->|USB| H1["HackRF One #1 (TX)"]
  H1 -->|2,4 GHz| AMP["Amplificador EP-AB003"] --> BPF["Filtro paso banda 2,4 GHz"] --> FEED["Feed RHCP [P]"]
  LNB["LNB [P]"] -->|10 GHz| BT["Bias-T"] --> LNA["LNA SPF5189Z"] -->|FI| H2["HackRF One #2 (RX)"] -->|USB| RPI
  RLY["Placa de relés 5/12 V"] -.->|PTT/conmutación| AMP
  ATX["Fuente ATX 12 V / 5 V"] -.-> RLY
  ATX -.-> AMP
  ATX -.-> RPI
```

- **Fuente:** foto 3 (torre de PC con dos HackRF One, amplificador Wi-Fi EP-AB003, módulo LNA SPF5189Z, filtro paso banda de 2,4 GHz, bias-T, placa de relés 5/12 V, fuente ATX y Raspberry Pi 4B). El orden exacto de la cadena no se aprecia: el esquema es una interpretación razonable.
- **Control:** la Raspberry Pi maneja los relés; el acceso remoto se resuelve con el software de la estación (véase [acceso remoto](../help/acceso-remoto.md)).
- **Pros:** muy barato, fácil de repetir, todo en una caja. **Contras:** el HackRF TX es un SDR de baja potencia con un LO de precisión limitada; filtrar bien el PA antes del feed.

---

## D. Solo recepción (RX)

![Config D](diagramas/config-d-solo-rx.svg)

```mermaid
flowchart LR
  DISH["Parábola offset 60-90 cm"] --> LNB["LNB LO 9750 MHz"]
  LNB -->|10489,55-10489,80 MHz| BT["Bias-T 12-14 V (V) / 16-18 V (H)"]
  BT -->|FI 739,55-739,80 MHz| SDR["RTL-SDR / Airspy / SDRplay"]
  SDR -->|USB| PC["SDRconsole · AO40Rcv · Zadig (RTL)"]
```

- **Pasos del curso:** instalar el controlador con Zadig (RTL-SDR), añadir el SDR en SDRconsole, definir el *converter* con el LO medido y sintonizar la baliza.
- **Sin SDR propio:** WebSDR públicos (véase *enlaces* del curso) y receptores como OpenWebRX.
- **Costes del curso:** SDR RX comerciales de 45 a 190 € (precios sin asignar con certeza a cada modelo; el Airspy y el SDRplay están en la franja alta).
- **Pros:** barato y sin licencia. **Contras:** el RTL-SDR deriva en frecuencia y su ganancia es modesta; un bias-T propio o del SDR debe cubrir 13/18 V.

---

## E. Transceptores Icom: IC-705, IC-905 e IC-970H

```mermaid
flowchart LR
  subgraph IC705["IC-705 + up-converter (config. B)"]
    A["IC-705 432 MHz"] --> B["Up-converter"] --> C["PA 2,4 GHz"]
  end
  subgraph IC905["IC-905: 2,4 GHz nativo"]
    D["IC-905 1,2-2,4-5,6-10,5 GHz"] --> E["Feed / PA externo opcional"]
  end
  subgraph OLD["Radio UHF antigua con módulo 2400 MHz"]
    F["Icom IC-970H · salida 1 W"] --> G["Feed o PA"]
  end
```

- **IC-705:** transceptor de la estación de referencia de EA5EN con up-converter DXPatrol; precio no indicado.
- **IC-905:** cubre 1,2, 2,4, 5,6 y 10,5 GHz; el curso da un precio de ≈ 5600 €.
- **IC-970H:** radio UHF antigua con módulo de 2400 MHz y 1 W de salida (el curso escribe «ICOM-970H»).
- **IC-9700:** el curso **no lo menciona**; su uso sería equivalente al de un transceptor de 432 MHz con up-converter (config. B).
- **Pros:** estación «todo en uno» con operación como un equipo de HF. **Contras:** coste elevado (IC-905); sustituyen el SDR de TX pero no el LNB/SDR de RX.

---

## F. DATV banda ancha (WB)

```mermaid
flowchart LR
  ENC["Codificador DVB-S2 (PC / transmisor)"] --> PLUTO["ADALM-Pluto +7 dBm"]
  PLUTO --> A1["Amplificador Wi-Fi 1"] --> A2["Amplificador Wi-Fi 2 (en serie)"] --> BIG["PA 100-120 W (para 333 kbps-1 Mbps)"]
  BIG --> DISH["Parábola 120/150/220 cm · RHCP"]
  LNB["LNB (polarización horizontal 16-18 V)"] --> BT["Bias-T 18 V"] --> RXS["Receptor DVB-S2 / SDR"]
```

- **Hardware del curso:** Pluto (el más usado) con **dos amplificadores Wi-Fi en serie**, transmisores DVB-S2 de radiodifusión o de fabricación propia, y amplificador de **100–120 W** para llegar a 333 kbps o 1 Mbps con parábolas de **120/150 o 220 cm** (PIRE de 53 dBW con 2,4 m y 100 W). Con menos potencia: 125 o 66 kbit/s de símbolo.
- **RX:** polarización horizontal (16–18 V en el LNB) y mayor S/N (8 MHz de ancho).
- **Pros:** vídeo e imágenes por satélite. **Contras:** mucho más caro y complejo que la NB; mayor exposición RF.

---

## G. Armario en la parábola (fotos 5 y 6)

![Armario en la parábola](diagramas/armario-en-la-parabola.svg)

```mermaid
flowchart TB
  SW["Interruptor general"] --> PSU["Fuente"]
  PSU --> INJ["Inyector LNB"]
  PSU --> FANS["Ventiladores entrada/salida"]
  PSU --> RLY["Placa de relés"]
  PSU --> PA["PA con disipador"]
  GPS["GPSDO DXPatrol"] -->|10 MHz| UPC["Up-converter HiDes BU-500 / DXPatrol MK4"]
  IFIN["FI desde el shack"] --> ATT["Atenuador"] --> UPC --> PA --> OUT["Salida N/SMA al feed"]
  RLY --> PA
  BZ["Zumbador"] -.-> RLY
```

- **Foto 2:** caja gris estanca con DXPatrol MK4, PA grande con disipador con aletas, puentes SMA semirrígido/RG316, entrada DC con conector de barril y paso N/SMA.
- **Foto 4:** caja sobre placa perforada con MK4, módulo PA con bornes IN / OUT / FWD / SWR / PTT / 28 V, DC-DC con toroide, inyector bias-T/LNB y coaxial a la parábola.
- **Foto 5:** caja junto a la parábola con ventilador, placa de relés, GPSDO DXPatrol, PA con disipador, zumbador y prensaestopas.
- **Foto 6:** caja etiquetada con interruptor general, fuente, inyector de LNB, ventiladores de extracción y entrada, amplificador, atenuador y HiDes BU-500.
- **Potencias:** la del BU-500 es 500 mW; el PA depende del módulo (tensión típica de 28 V para el módulo de la foto 4).
- **Pros:** cables cortos al feed, pérdidas mínimas, bien refrigerado. **Contras:** electrónica expuesta al clima y al calor; exige sellado y mantenimiento.

---

## H. Equipo completo DXPatrol sin GPSDO (diapositiva del curso)

Conjunto que incluye LNB con referencia de 25 MHz, **Down RX converter**, **amplificador de 2,4 GHz**, **up-converter 432→2400 MHz**, entrada de 10 MHz opcional y fuente de 12 V CC. Es la configuración B con el convertidor RX de DXPatrol, que inyecta la tensión del LNB y la referencia de 25 MHz; el PLL puede disciplinarse con GPS.

```mermaid
flowchart LR
  RIG["Transceptor 432 MHz"] --> UP["UP TX converter 432→2400"] --> PA["Amplificador 2,4 GHz"] --> FEED["Feed"]
  LNB["LNB"] -->|10 GHz| DRX["DOWN RX converter + 25 MHz"] --> RXRIG["Receptor 144/432"]
  REF["10 MHz opcional"] -.-> UP
  PSU["Fuente 12 V CC"] -.-> UP
  PSU -.-> DRX
```

---

## I. LimeSDR + PA Wi-Fi EDUP

LimeSDR (+10 dBm, 10 mW; ≈ 140 €) con amplificador Wi-Fi EDUP modificado. Modificaciones del curso: cambiar el conector SMA macho por hembra, puentear los pines 4 y 5 del ADA4851 (quita el VOX de TX), mejorar la alimentación del bias, eliminar los conmutadores de entrada/salida (gana 0,5–1 dB; difícil), quitar los conectores y soldar cables. Resultado ≈ 2,5 W (34 dBm). Misma arquitectura que A con otro SDR.

---

## English summary

Catalogue of nine station layouts derived from the EA5EN course and six photographed builds: (A) Pluto 2.4 GHz direct + PA, (B) 144/432 MHz transceiver + up-converter (DXPatrol MK2/MK4, SG-Labs, Kuhne, HiDes BU-500) + PA, (C) dual HackRF + Raspberry Pi 4B remote enclosure, (D) RX-only, (E) Icom IC-705/IC-905/IC-970H options (IC-9700 not mentioned), (F) WB DATV with Pluto, series Wi-Fi amplifiers and 100–120 W, (G) dish-side weatherproof cabinet, (H) full DXPatrol kit, (I) LimeSDR + modified EDUP PA. Each lists chains, frequencies, power, supplies, control, location and trade-offs.

---

Fuentes: Curso Iniciación QO-100 de EA5EN (datos técnicos resumidos, sin copiar texto ni imágenes); AMSAT-DL (posición orbital)
