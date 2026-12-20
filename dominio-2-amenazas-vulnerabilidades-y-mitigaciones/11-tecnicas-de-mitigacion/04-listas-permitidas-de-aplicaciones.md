# Listas permitidas de aplicaciones

> **Objetivo SY0-701 2.5**: técnicas de mitigación (*application allow list*).

## Qué es

Un mecanismo que **solo permite ejecutar aplicaciones aprobadas** por la organización. Si un programa **no está en la lista, se bloquea por defecto**.

Antes se llamaba *whitelisting*; el examen usa **allow list** (y *deny list* para la contraria).

## Por qué es importante

- **Reduce las amenazas**: el malware y el software no autorizado no se ejecutan, aunque lleguen al equipo.
- **Evita compromisos**: un atacante no puede usar sus herramientas en el sistema.
- Funciona **incluso contra malware desconocido** (zero-day), porque no depende de firmas: lo que no está aprobado no corre.

## Permitir frente a bloquear

| | **Lista de permitidas** (*allow list*) | **Lista de bloqueadas** (*deny list*) |
|---|---|---|
| Regla | Solo se ejecuta lo que **está en la lista** | Se ejecuta todo **excepto** lo que está en la lista |
| Por defecto | **Denegar** | **Permitir** |
| Seguridad | **Máxima**, control estricto | Menor: el malware nuevo no está en la lista |
| Flexibilidad | Menor; hay que mantener la lista | Mayor |
| Ejemplo | Antivirus basado en firmas es en el fondo una deny list | |

## Ejemplo práctico

Una empresa solo necesita tres programas: un **navegador**, una **suite ofimática** y un **CRM**. Si un empleado intenta instalar un videojuego, **no se ejecuta** porque no está en la lista.

Beneficio doble: evita la pérdida de productividad y reduce el riesgo de infecciones por ejecutables con malware.

## Cómo identifica las aplicaciones

| Método | Ventaja | Inconveniente |
|---|---|---|
| **Hash** del ejecutable | Muy preciso | Cada actualización cambia el hash |
| **Firma digital / editor** (*publisher*) | Cubre todas las versiones de un fabricante | Confía en todo lo que firme ese fabricante |
| **Ruta** del archivo | Sencillo | Débil si el usuario puede escribir en esa ruta |

## Buenas prácticas

- **Probar antes de aprobar**: que la aplicación no genere conflictos.
- **Mantener la lista actualizada**: incluir nuevas versiones y retirar software obsoleto.
- **Documentación clara** y accesible para empleados y TI.
- **Gestión centralizada**: con **GPO** (políticas de grupo, AppLocker / WDAC en Windows), MDM en móviles, o el EDR.

Es especialmente útil en equipos con una **función fija**: quioscos, cajas registradoras, sistemas industriales, servidores.

## 🎯 Claves para el examen

- **Allow list** = solo lo aprobado se ejecuta (**denegar por defecto**). Más segura.
- **Deny list** = todo se ejecuta salvo lo bloqueado. Más flexible, menos segura.
- Mitigación eficaz contra **malware desconocido** y **software no autorizado**.
- Se despliega con **GPO** (AppLocker) o MDM.

## ✅ Autoevaluación

1. ¿Por qué una allow list protege contra un ransomware nuevo que ningún antivirus conoce?
2. ¿Qué inconveniente tiene identificar las aplicaciones por su hash?
3. Para un terminal de punto de venta que solo usa un programa, ¿allow list o deny list?

<details>
<summary>Respuestas</summary>

1. Porque el ransomware no está en la lista de aplicaciones aprobadas, así que no se ejecuta, sin necesidad de reconocerlo.
2. Cada actualización cambia el hash, y hay que actualizar la lista.
3. Allow list: el equipo tiene una función fija y solo necesita ese programa.
</details>
