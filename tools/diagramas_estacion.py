#!/usr/bin/env python3
"""Genera los diagramas de bloques de docs/estacion/diagramas/*.svg.

BricoHams · https://bricohams.org · Radioafición · Hazlo tú mismo.
Solo biblioteca estándar. Uso: python tools/diagramas_estacion.py
"""
import os
from xml.sax.saxutils import escape

NAVY = "#12263f"
ORANGE = "#e8871e"
GREY = "#5b6b7b"
W, H = 1000, 560
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "docs", "estacion", "diagramas")


class Svg:
    def __init__(self, title, desc, subtitle=""):
        self.title, self.desc = title, desc
        self.parts = []
        self.parts.append(f'<rect x="0" y="0" width="{W}" height="{H}" fill="#ffffff"/>')
        self.parts.append(f'<rect x="0" y="0" width="{W}" height="56" fill="{NAVY}"/>')
        self.text(24, 36, title, 22, "#ffffff", bold=True)
        if subtitle:
            self.text(W - 24, 36, subtitle, 13, ORANGE, anchor="end")
        self.parts.append(
            f'<text x="{W-24}" y="{H-14}" font-size="13" text-anchor="end" fill="{GREY}" '
            f'font-family="Arial, sans-serif"><tspan fill="{ORANGE}" font-weight="bold">BricoHams</tspan> · bricohams.org</text>'
        )

    def text(self, x, y, s, size=14, color=NAVY, bold=False, anchor="start"):
        w = ' font-weight="bold"' if bold else ""
        self.parts.append(
            f'<text x="{x}" y="{y}" font-size="{size}" fill="{color}" text-anchor="{anchor}"{w} '
            f'font-family="Arial, sans-serif">{escape(s)}</text>'
        )

    def box(self, x, y, w, h, lines, where="shack"):
        stroke = ORANGE if where == "dish" else NAVY
        self.parts.append(
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="#ffffff" stroke="{stroke}" stroke-width="2"/>'
        )
        lines = [ln for ln in lines if ln]
        n = len(lines)
        top = y + h / 2 - (n - 1) * 9 + 4
        for i, line in enumerate(lines):
            self.text(x + w / 2, round(top + i * 18, 1), line, 14 if i == 0 else 12,
                      NAVY if i == 0 else GREY, bold=(i == 0), anchor="middle")

    def arrow(self, pts, label="", lx=None, ly=None):
        d = "M " + " L ".join(f"{x} {y}" for x, y in pts)
        self.parts.append(
            f'<path d="{d}" fill="none" stroke="{NAVY}" stroke-width="2" marker-end="url(#ah)"/>'
        )
        if label:
            if lx is None:
                lx = (pts[0][0] + pts[-1][0]) / 2
            if ly is None:
                ly = (pts[0][1] + pts[-1][1]) / 2 - 8
            self.text(lx, ly, label, 11, ORANGE, bold=True, anchor="middle")

    def note(self, x, y, s, size=12, color=GREY):
        self.text(x, y, s, size, color)

    def legend(self, y=H - 40):
        self.parts.append(f'<rect x="24" y="{y-12}" width="18" height="12" fill="#fff" stroke="{ORANGE}" stroke-width="2"/>')
        self.text(48, y - 2, "En la parábola / exterior", 12, GREY)
        self.parts.append(f'<rect x="230" y="{y-12}" width="18" height="12" fill="#fff" stroke="{NAVY}" stroke-width="2"/>')
        self.text(254, y - 2, "En el shack / interior", 12, GREY)

    def save(self, name):
        os.makedirs(OUT, exist_ok=True)
        svg = (
            f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
            f'role="img" aria-labelledby="t d">\n'
            f'<title id="t">{escape(self.title)}</title>\n<desc id="d">{escape(self.desc)}</desc>\n'
            f'<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" '
            f'orient="auto-start-reverse"><path d="M 0 0 L 10 5 L 0 10 z" fill="{NAVY}"/></marker></defs>\n'
            + "\n".join(self.parts) + "\n</svg>\n"
        )
        with open(os.path.join(OUT, name), "w", encoding="utf-8", newline="\n") as f:
            f.write(svg)


def chain(s, y, items, labels, bw=150, bh=84, x0=30):
    """Fila horizontal de cajas; items = [(lineas, donde)], labels = etiqueta de cada enlace."""
    n = len(items)
    gap = (W - 2 * x0 - n * bw) / (n - 1)
    xs = []
    for i, (lines, where) in enumerate(items):
        x = x0 + i * (bw + gap)
        xs.append(x)
        s.box(round(x), y, bw, bh, lines, where)
    for i, lab in enumerate(labels):
        a = xs[i] + bw
        b = xs[i + 1]
        s.arrow([(round(a), y + bh // 2), (round(b), y + bh // 2)], lab, (a + b) / 2, y + bh // 2 - 8)
    return xs


def cfg_a():
    s = Svg("Config. A · Pluto SDR 2,4 GHz directo + PA",
            "Cadena TX con ADALM-Pluto a 2,4 GHz más amplificador y cadena RX con LNB, bias-T y SDR de recepción.",
            "QO-100 · TX 2,4 GHz / RX 10 GHz")
    s.text(30, 92, "TX · subida 2400,050–2400,300 MHz (NB), polarización RHCP", 14, NAVY, bold=True)
    chain(s, 106, [
        (["PC", "SDR software", "SSB/CW/DATV"], "shack"),
        (["ADALM-Pluto", "TX 2,4 GHz directo", "≈ +7 dBm · LO ±25 ppm"], "shack"),
        (["PA 2,4 GHz", "EDUP modificado", "≈ 2,5 W (34 dBm)"], "dish"),
        (["Hélice / feed", "RHCP", "18,8 dBi (hélice 4 v.)"], "dish"),
    ], ["USB", "2,4 GHz", "2,4 GHz"], bw=170)
    s.text(30, 262, "RX · bajada 10489,550–10489,800 MHz, NB vertical", 14, NAVY, bold=True)
    chain(s, 276, [
        (["LNB 10 GHz", "LO 9750 MHz", "Bullseye / Octagon"], "dish"),
        (["Bias-T", "12–14 V (V)", "16–18 V (H)"], "shack"),
        (["SDR RX", "RTL-SDR / Airspy", "FI 739,55–739,80 MHz"], "shack"),
        (["PC", "SDRconsole", "monitorizar propio enlace"], "shack"),
    ], ["10489,55 MHz", "FI 739,55 MHz", "USB"], bw=170)
    s.note(30, 410, "Alimentación: PA y DC-DC según módulo (p. ej. carriles 28 / 12 / 5 V), conmutador general y PTT/relé hacia el PA.")
    s.note(30, 430, "Sin up-converter: el Pluto sintetiza 2,4 GHz; su LO ±25 ppm exige corrección en software o referencia externa.")
    s.legend()
    s.save("config-a-pluto-directo.svg")


def cfg_b():
    s = Svg("Config. B · Transceptor VHF/UHF + up-converter + PA",
            "Cadena TX con transceptor en 432 MHz, up-converter con referencia GPSDO, PA y hélice; cadena RX con LNB, bias-T y SDR.",
            "Basado en el curso QO-100 de EA5EN")
    s.text(30, 92, "TX · 432,250 MHz → 2400,250 MHz (SSB/CW)", 14, NAVY, bold=True)
    xs = chain(s, 106, [
        (["Transceptor", "IC-705", "432,250 / 144,500 MHz"], "shack"),
        (["Up-converter", "DXPatrol 432→2400", "salida ≈ 150 mW"], "shack"),
        (["PA 2,4 GHz", "DXPatrol 5/12 W", "12 V"], "dish"),
        (["Hélice EA5LU", "4 vueltas · 18,8 dBi", "RHCP en el foco"], "dish"),
    ], ["IF VHF/UHF", "2,4 GHz", "2,4 GHz"], bw=170)
    s.box(round(xs[1]), 214, 190, 56, ["GPSDO 10 MHz", "referencia"], "shack")
    s.arrow([(round(xs[1] + 95), 214), (round(xs[1] + 95), 190)], "10 MHz", xs[1] + 140, 206)
    s.text(30, 300, "RX · 10489,550 MHz → FI 739,550 MHz", 14, NAVY, bold=True)
    chain(s, 314, [
        (["LNB 10 GHz", "Bullseye · LO 9750", "parábola offset 150 cm"], "dish"),
        (["Bias-T", "12 V al LNB"], "shack"),
        (["SDR / Down RX", "144/432 + ref. 25 MHz", "opcional"], "shack"),
        (["PC", "SDRconsole", "balizas CW/BPSK"], "shack"),
    ], ["10489,55 MHz", "FI 739,55 MHz", "USB / audio"], bw=170)
    s.note(30, 440, "Variantes: HiDes BU-500 (500 mW), SG-Labs (2,5 W), Kuhne (0,5 W→20 W), DXPatrol MK2/MK4.")
    s.legend()
    s.save("config-b-upconverter.svg")


def cfg_c():
    s = Svg("Config. C · HackRF + Raspberry Pi en caja remota",
            "Estación remota con dos HackRF One, amplificador 2,4 GHz, filtro paso banda, LNA, bias-T, relés y Raspberry Pi 4B.",
            "Estación remota (PC / caja)")
    s.text(30, 92, "TX · HackRF 2,4 GHz directo", 14, NAVY, bold=True)
    chain(s, 106, [
        (["Raspberry Pi 4B", "SDR software", "control relés / PTT"], "shack"),
        (["HackRF One #1", "TX 2,4 GHz"], "shack"),
        (["PA 2,4 GHz", "EP-AB003", "5 V / 12 V"], "shack"),
        (["Filtro paso banda", "2,4 GHz", "salida N/SMA"], "shack"),
        (["Feed + parábola", "RHCP"], "dish"),
    ], ["USB", "2,4 GHz", "2,4 GHz", "coaxial"], bw=150)
    s.text(30, 262, "RX · LNB → bias-T → LNA → HackRF", 14, NAVY, bold=True)
    chain(s, 276, [
        (["LNB 10 GHz", "LO 9750 MHz"], "dish"),
        (["Bias-T", "alimenta LNB", "13 V / 18 V"], "shack"),
        (["LNA SPF5189Z", "módulo", "(posición dudosa)"], "shack"),
        (["HackRF One #2", "RX FI 739,55 MHz"], "shack"),
        (["Raspberry Pi 4B", "stream / OpenWebRX"], "shack"),
    ], ["coaxial", "FI", "FI", "USB"], bw=150)
    s.note(30, 410, "Alimentación: fuente ATX de PC (12 V / 5 V) y placa de relés 5/12 V para conmutar el PA y la polarización.")
    s.note(30, 430, "Estación operable a distancia: añade control remoto y seguridad en software (véase docs/help/acceso-remoto.md).")
    s.legend()
    s.save("config-c-hackrf-pi.svg")


def cfg_d():
    s = Svg("Config. D · Solo recepción (RX)",
            "Cadena de recepción mínima: parábola, LNB, bias-T, SDR USB y software de PC.",
            "Estación mínima de escucha")
    chain(s, 150, [
        (["Parábola", "offset 60–90 cm", "al satélite 25,9 ° E"], "dish"),
        (["LNB", "LO 9750 MHz", "Bullseye / Octagon"], "dish"),
        (["Bias-T", "12 V → V", "18 V → H"], "shack"),
        (["SDR RX", "RTL-SDR / Airspy", "SDRplay"], "shack"),
        (["PC", "SDRconsole / SDR#", "AO40Rcv telemetría"], "shack"),
    ], ["10489,55 MHz", "739,55 MHz", "FI", "USB"], bw=130)
    s.note(30, 290, "NB: 10489,550–10489,800 MHz → FI 739,550–739,800 MHz (polarización vertical).")
    s.note(30, 312, "WB: polarización horizontal (alimentar el LNB con 16–18 V).")
    s.note(30, 334, "Cable corto y de baja pérdida (Aircell 7 o mejor); conectores F/SMA/N. Sin transmisión: no requiere indicativo.")
    s.legend()
    s.save("config-d-solo-rx.svg")


def armario():
    s = Svg("Armario en la parábola · disposición",
            "Caja estanca junto a la parábola con interruptor general, fuente, inyector LNB, ventiladores de entrada y salida, PA, atenuador, up-converter, GPSDO y relés.",
            "Caja exterior ventilada")
    s.parts.append(f'<rect x="24" y="76" width="952" height="400" rx="10" fill="none" stroke="{ORANGE}" stroke-width="2" stroke-dasharray="10 6"/>')
    s.text(40, 98, "Caja estanca (IP65 o superior) con prensaestopas", 13, ORANGE, bold=True)
    s.box(40, 116, 130, 64, ["Interruptor", "general"], "dish")
    s.box(200, 116, 140, 64, ["Fuente", "12 V (+ DC-DC)"], "dish")
    s.box(370, 116, 150, 64, ["Inyector LNB", "bias-T 12-14 / 16-18 V"], "dish")
    s.box(550, 116, 130, 64, ["Relés / PTT", "secuenciador"], "dish")
    s.box(710, 116, 120, 64, ["GPSDO", "10 MHz"], "dish")
    for a, b in [(170, 200), (340, 370), (520, 550), (680, 710)]:
        s.arrow([(a, 148), (b, 148)])
    s.text(40, 222, "Cadena RF TX (de izquierda a derecha)", 13, NAVY, bold=True)
    s.box(40, 236, 120, 70, ["Entrada FI", "bulkhead N/SMA"], "dish")
    s.box(210, 236, 130, 70, ["Atenuador", "ajuste de nivel"], "dish")
    s.box(390, 236, 160, 70, ["Up-converter", "HiDes BU-500 /", "DXPatrol MK4"], "dish")
    s.box(600, 236, 160, 70, ["PA 2,4 GHz", "disipador con aletas"], "dish")
    s.box(810, 236, 150, 70, ["Salida 2,4 GHz", "al feed (N/SMA)"], "dish")
    for a, b, lab in [(160, 210, "FI"), (340, 390, ""), (550, 600, "2,4 GHz"), (760, 810, "2,4 GHz")]:
        s.arrow([(a, 271), (b, 271)], lab, (a + b) / 2, 262)
    s.arrow([(770, 180), (770, 208), (470, 208), (470, 236)], "ref. 10 MHz", 620, 202)
    s.text(40, 346, "Aire: ventilador de entrada abajo → flujo sobre el PA → ventilador de extracción arriba", 13, NAVY, bold=True)
    s.box(40, 360, 150, 56, ["Ventilador de", "entrada (filtro)"], "dish")
    s.box(230, 360, 150, 56, ["Ventilador de", "salida (extractor)"], "dish")
    s.box(420, 360, 190, 56, ["Zumbador / alarma", "ROE o temperatura"], "dish")
    s.box(650, 360, 150, 56, ["Cable LNB", "RX hacia el shack"], "dish")
    s.note(40, 446, "Alimentación: ventiladores y relés en carril 12 V; el PA puede requerir un carril propio (p. ej. 28 V según módulo).")
    s.note(40, 466, "Los ventiladores no deben dejar entrar agua: protegerlos con rejilla/filtro y sellar los prensaestopas.")
    s.legend(y=H - 16)
    s.save("armario-en-la-parabola.svg")


if __name__ == "__main__":
    for fn in (cfg_a, cfg_b, cfg_c, cfg_d, armario):
        fn()
    print("SVG generados en", os.path.normpath(OUT))
