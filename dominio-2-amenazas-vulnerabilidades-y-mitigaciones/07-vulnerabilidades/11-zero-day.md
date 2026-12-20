# Zero day (día cero)

> **Objetivo SY0-701 2.3**: vulnerabilidades de día cero (*zero-day*).

## Qué es

Una **vulnerabilidad de día cero** es un fallo en software o hardware **desconocido por el fabricante**, o conocido pero **sin parche** todavía.

- Se llama "día cero" porque el fabricante ha tenido **cero días** para corregirla cuando empieza a explotarse.
- Se explota **antes de que exista un parche o actualización**.

Un **exploit de día cero** es el código que la aprovecha. Son muy valiosos: se venden caros y los usan sobre todo actores con recursos (estados-nación, APT, crimen organizado).

## Ciclo de vida de una vulnerabilidad

1. **Descubrimiento**: por un atacante o un investigador.
2. **Explotación**: antes de que se publique (aquí es zero-day).
3. **Notificación** al fabricante (opcional; los investigadores éticos la hacen de forma responsable).
4. **Parcheo**: el fabricante publica la solución.
5. **Mitigación**: las organizaciones aplican el parche.

Cuando el parche ya existe, deja de ser zero-day. Si la organización no lo aplica, el problema pasa a ser **falta de parcheo**, que es otra cosa.

## Ejemplo real

En 2017 se descubrió que un grupo de atacantes llevaba **meses** explotando un fallo desconocido de Windows. Microsoft publicó el parche solo cuando el fallo se hizo público, y para entonces muchas empresas ya estaban comprometidas.

(El mismo año, el exploit **EternalBlue**, filtrado de la NSA, fue usado por el ransomware **WannaCry**. Microsoft había publicado el parche dos meses antes, pero miles de equipos sin actualizar cayeron igualmente.)

## Cómo defenderse: defensa en profundidad

> **No se puede evitar lo que no se conoce, pero sí reducir su impacto.**

No hay parche ni firma de antivirus, así que la defensa se basa en **capas**: si una falla (el fallo de Windows), las demás siguen protegiendo (un firewall, un IDS/IPS).

- **Firewall perimetral**.
- **Segmentación de red**: limita hasta dónde llega el atacante.
- **Control de acceso granular** y **mínimo privilegio**: el exploit consigue solo los permisos de la cuenta comprometida.
- **Antivirus/EDR con análisis heurístico o de comportamiento**: detecta acciones sospechosas, no firmas conocidas.
- **Formación de los usuarios**: muchos zero-days llegan por un correo o un enlace.
- **Zero Trust**.
- **Threat intelligence** para enterarse cuanto antes y aplicar mitigaciones temporales mientras sale el parche.

## 🎯 Claves para el examen

- "Fallo sin parche disponible" → **zero-day**. "Fallo con parche que no se ha aplicado" → **no** es zero-day.
- Contra zero-days **no sirven las firmas**; sirven la **detección por comportamiento/heurística** y la **defensa en profundidad**.
- Se asocian a actores **sofisticados y con recursos** (APT, estados-nación).

## ✅ Autoevaluación

1. Microsoft publicó un parche hace tres meses y una empresa sin actualizar es atacada. ¿Es un ataque de día cero?
2. ¿Por qué un antivirus basado en firmas no detecta un exploit de día cero?
3. Nombra tres controles que reducen el impacto de un zero-day.

<details>
<summary>Respuestas</summary>

1. No: el parche existía; es una falta de gestión de parches.
2. Porque la firma solo existe cuando el malware o exploit ya se conoce y se ha analizado.
3. Por ejemplo: segmentación de red, mínimo privilegio y EDR con detección por comportamiento (también firewall, IDS/IPS y formación).
</details>
