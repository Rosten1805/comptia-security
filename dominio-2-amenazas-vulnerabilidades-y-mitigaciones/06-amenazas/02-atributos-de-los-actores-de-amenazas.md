# Atributos de los actores de amenazas

> **Objetivo SY0-701 2.1** — Comparar y contrastar los actores de amenazas y sus motivaciones habituales.

El temario define **tres atributos** para comparar actores. Sumados a la motivación, permiten perfilar a cualquier atacante.

| Atributo | Escala | Pregunta |
|---|---|---|
| **Internal / external** (origen) | Interno ↔ externo | ¿Está dentro o fuera de la organización? |
| **Resources / funding** (recursos y financiación) | Limitados ↔ amplios | ¿Cuánto dinero, personal e infraestructura tiene? |
| **Level of sophistication / capability** (sofisticación) | Bajo ↔ alto | ¿Qué sabe hacer? |

## 1. Origen: interno vs. externo

### Interno
Personas **con acceso legítimo** (empleados, socios, contratistas) que lo usan de forma maliciosa **o negligente**.

- Ejemplo: un técnico de TI que, por venganza, copia información confidencial y la publica.
- Peligro: ya están dentro y conocen los sistemas; los controles perimetrales no los frenan.
- Defensas: control de acceso y mínimo privilegio, IAM, monitorización de usuarios privilegiados, separación de funciones.

### Externo
Individuos o grupos **sin acceso autorizado** que intentan conseguirlo.

- Ejemplo: un ciberdelincuente lanza una campaña de phishing para robar credenciales de empleados.
- Defensas: controles perimetrales, filtrado de correo, formación contra ingeniería social.

## 2. Recursos y financiación

| Limitados | Amplios |
|---|---|
| Herramientas gratuitas, scripts públicos, tutoriales | Presupuesto, personal experto, tecnología de punta |
| Poco personal e infraestructura | Laboratorios propios de ciberarmas |
| Ej.: adolescente que usa un keylogger visto en YouTube | Ej.: grupo estatal con analistas a tiempo completo |

Más recursos = ataques más largos, más persistentes y más difíciles de detectar.

## 3. Nivel de sofisticación y capacidad

| Bajo | Alto |
|---|---|
| Técnicas conocidas y herramientas simples | Malware a medida |
| No entiende lo que ejecuta (*script kiddie*) | Exploits **zero-day** propios |
| Ej.: lanzar un DDoS con una herramienta descargada | Ej.: un grupo APT dentro de una red durante meses sin ser visto |
| | Evasión de la detección (antivirus, EDR, SIEM) |

## APT: el máximo de los tres atributos

Una **APT** (*Advanced Persistent Threat*, amenaza persistente avanzada) es un grupo que entra en una red y **permanece oculto mucho tiempo** para espiar o robar datos con sigilo.

- **Advanced:** alta sofisticación.
- **Persistent:** se queda meses o años.
- Normalmente externo, con recursos amplios → estados-nación y grandes grupos criminales.

## Mapa de atributos por actor

| Actor | Origen | Recursos | Sofisticación | Motivación principal |
|---|---|---|---|---|
| **Estado-nación** | Externo | Muy altos | Muy alta | Espionaje, guerra, política |
| **Crimen organizado** | Externo | Altos | Alta | Dinero |
| **Hacktivista** | Externo (a veces interno) | Variables | Variable | Ideología |
| **Atacante sin habilidades** | Externo | Muy bajos | Muy baja | Fama, diversión, caos |
| **Amenaza interna** | **Interno** | Variables | Variable | Venganza, dinero, error |
| **Shadow IT** | **Interno** | — | — | Comodidad (no maliciosa) |

Los detalles de cada uno están en [Estado-nación, atacante sin habilidades, hacktivismo, crimen organizado](03-estado-nacion-atacante-sin-habilidades-hacktivismo-crimen-organizado.md) y [Shadow IT](04-shadow-it.md).

## 🎯 Claves para el examen

- Los tres atributos: **interno/externo**, **recursos/financiación** y **sofisticación/capacidad**.
- "Sin ser detectado durante meses" + "recursos ilimitados" → **APT / estado-nación**.
- "Usa herramientas que no entiende" → **atacante sin habilidades** (*unskilled attacker*).
- Interno no significa siempre malicioso: el error y la negligencia también cuentan.
- Contra internos fallan los controles perimetrales → **mínimo privilegio y monitorización**.

## ✅ Autoevaluación

1. ¿Qué atributo describe a un contratista con credenciales válidas?
2. Un grupo desarrolla un exploit zero-day propio. ¿Qué nivel de sofisticación tiene?
3. ¿Qué significan las letras de APT y qué actor la suele llevar a cabo?

<details>
<summary>Respuestas</summary>

1. Origen interno.
2. Alto.
3. *Advanced Persistent Threat*; normalmente estados-nación (o grandes grupos criminales).
</details>
