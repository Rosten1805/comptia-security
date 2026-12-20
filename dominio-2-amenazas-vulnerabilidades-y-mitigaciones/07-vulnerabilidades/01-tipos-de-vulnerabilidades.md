# Tipos de vulnerabilidades

> **Objetivo SY0-701 2.3**: explicar distintos tipos de vulnerabilidades. Se conecta con **2.5** (técnicas de mitigación), **4.3** (gestión de vulnerabilidades: escáneres, CVE, CVSS, parches) y **1.2** (tríada CIA).

## Qué es una vulnerabilidad

Una **vulnerabilidad** es una **debilidad** en un sistema, aplicación, red o proceso que una amenaza puede **explotar**.

> 💡 Si tu sistema es una casa, una puerta sin cerradura (o con una cerradura de juguete) es una vulnerabilidad: no ha entrado nadie todavía, pero cualquiera podría.

## Amenaza, vulnerabilidad y riesgo

Son tres conceptos distintos y el examen los mezcla a propósito:

| Concepto | Qué es | En la metáfora |
|---|---|---|
| **Amenaza** | Lo que puede causar daño (actor, malware, desastre) | El ladrón |
| **Vulnerabilidad** | La debilidad que se puede explotar | La puerta abierta |
| **Riesgo** | Probabilidad de que la amenaza explote la vulnerabilidad × impacto | Lo probable que es que el ladrón entre por esa puerta y se lleve algo |

Sin amenaza no hay riesgo aunque exista la vulnerabilidad, y al revés. Por eso se dice que **riesgo = amenaza × vulnerabilidad** (y el impacto que tendría).

Un término más: un **exploit** es el código o la técnica concreta que aprovecha una vulnerabilidad.

## Grandes familias de vulnerabilidades

| Familia | Ejemplos | Tema |
|---|---|---|
| **Mala configuración** | Contraseñas por defecto, puertos y servicios abiertos sin necesidad | [Mala configuración](09-mala-configuracion.md) |
| **Falta de parches** | Sistemas desactualizados con fallos ya conocidos y corregidos | [Vulnerabilidades de SO](05-vulnerabilidades-de-so-sqli-y-xss.md) |
| **Software / aplicaciones** | Inyección SQL, XSS, desbordamiento de búfer, condiciones de carrera | [Memoria y búfer](02-inyeccion-de-memoria-y-desbordamiento-de-bufer.md) |
| **Hardware y firmware** | BIOS/UEFI vulnerable, equipos sin soporte | [Hardware, VMs y cloud](06-hardware-maquinas-virtuales-y-cloud.md) |
| **Día cero** | Fallos que el fabricante aún no conoce, así que no hay parche | [Zero day](11-zero-day.md) |

### Lista oficial del objetivo 2.3

El examen organiza las vulnerabilidades así (memorízala, las preguntas suelen describir un caso y pedir la categoría):

- **Application**: memory injection, buffer overflow, race conditions (TOC/TOU), malicious update.
- **Operating system (OS)-based**.
- **Web-based**: SQL injection (SQLi), cross-site scripting (XSS).
- **Hardware**: firmware, end-of-life, legacy.
- **Virtualization**: VM escape, resource reuse.
- **Cloud-specific**.
- **Supply chain**: service provider, hardware provider, software provider.
- **Cryptographic**.
- **Misconfiguration**.
- **Mobile device**: side loading, jailbreaking.
- **Zero-day**.

## Vulnerabilidades típicas en firewalls y redes

- **Puertos abiertos** que transmiten en texto claro, como **80 (HTTP)** o **21 (FTP)**.
- **Credenciales débiles** o por defecto ("admin", "password").
- **Falta de cifrado** en las comunicaciones.

## Relación con la tríada CIA

Toda vulnerabilidad pone en peligro al menos un pilar:

- Una inyección SQL que filtra la base de datos → **confidencialidad**.
- Una actualización maliciosa que altera archivos → **integridad**.
- Un desbordamiento de búfer que tumba el servicio → **disponibilidad**.

## 🎯 Claves para el examen

- **Vulnerabilidad** = debilidad; **amenaza** = quien o qué la aprovecha; **riesgo** = probabilidad × impacto.
- "Se descubre un fallo para el que no existe parche" → **zero-day**. "Existe parche pero no se ha aplicado" → **falta de parcheo** (no es zero-day).
- Aprende las 11 categorías de 2.3 con sus subtipos en inglés: son las palabras que aparecerán en las respuestas.
- La gestión de vulnerabilidades (escanear, priorizar con CVSS, parchear, validar) es el objetivo **4.3**.

## ✅ Autoevaluación

1. Un servidor tiene el puerto 21 abierto sin necesidad. ¿Es una amenaza, una vulnerabilidad o un riesgo?
2. ¿Qué diferencia hay entre una vulnerabilidad y un exploit?
3. ¿En qué categoría de 2.3 encaja "una VM accede a la memoria que dejó otra VM apagada"?
4. Si no hay ningún actor interesado en atacar un sistema vulnerable, ¿cómo es el riesgo?

<details>
<summary>Respuestas</summary>

1. Una vulnerabilidad (mala configuración: un servicio innecesario expuesto, además en texto claro).
2. La vulnerabilidad es la debilidad; el exploit es el código o técnica que la aprovecha.
3. Virtualization → resource reuse.
4. Bajo: el riesgo combina amenaza y vulnerabilidad; sin amenaza, la probabilidad de explotación es mínima.
</details>
