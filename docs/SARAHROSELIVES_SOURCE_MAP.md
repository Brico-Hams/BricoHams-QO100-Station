# Fuentes SarahRoseLives para estación satelital BricoHams

Fecha: 2026-12-07. Mapa para [BricoHams-QO100-Station](https://github.com/Brico-Hams/BricoHams-QO100-Station).

| Fuente | Aplicación | Correspondencia |
|---|---|---|
| [Orbit](https://github.com/SarahRoseLives/Orbit) | Tracker de satélites amateur Flutter; README dice que UI es prototipo. | Referencia de UI/seguimiento orbital; licencia no confirmada, no copiar código. |
| [InmarScope](https://github.com/SarahRoseLives/InmarScope) | Decoder satelital Inmarsat L-band multi-SDR. | GPL-3; otra banda/servicio, no decoder QO-100. Mantener separado. |
| [PocketAERO](https://github.com/SarahRoseLives/PocketAERO) | Decoder Inmarsat AERO Android/RTL-SDR USB OTG. | GPL-3; referencia Android/SDR, no decoder QO-100. |
| [DM32EMU](https://github.com/SarahRoseLives/DM32EMU) | Emulación DM-32UV y GPS simulado. | MIT; ayuda solo firmware DM-32, no a la cadena satelital. |

No reutilizar frecuencias, planes ni geometrías orbitales sin comprobación independiente. Para QO-100 se conserva la cadena prevista de IC-9700, LNB/conversión de 2.4 GHz, control CAT/rotor y cálculos QO-100 propios.