# Condiciones de carrera (*race conditions*)

> **Objetivo SY0-701 2.3**: vulnerabilidades de aplicación (*race conditions*: TOC y TOU).

## Qué es una condición de carrera

Ocurre cuando el resultado de un sistema **depende del orden o del momento** en que se ejecutan procesos **simultáneos**. Si un atacante consigue colarse entre dos pasos, cambia el resultado.

> 💡 Dos coches compiten: el que llegue primero decide el resultado. Si el atacante "gana la carrera", el sistema actúa con datos que ya no son los que comprobó.

## TOC/TOU (*Time of Check / Time of Use*)

Es la condición de carrera que pregunta el examen:

| Momento | Qué pasa |
|---|---|
| **TOC** (*Time of Check*) | El sistema **verifica** una condición (por ejemplo, que tienes permiso sobre un archivo) |
| *Ventana de ataque* | El atacante **altera el entorno** (cambia el archivo, el valor, el enlace) |
| **TOU** (*Time of Use*) | El sistema **actúa** basándose en la verificación anterior, que ya no es válida |

> 💡 Un guardia comprueba tu identificación (TOC) y se gira para abrir la puerta (TOU). Mientras está girado, alguien cambia tu carnet por uno falso. El guardia abre igualmente.

### Ejemplo clásico en código

1. El programa comprueba los permisos del archivo con `access()`.
2. **Ataque**: entre la comprobación y la apertura, el archivo se sustituye (por ejemplo, por un enlace al archivo de contraseñas del sistema).
3. El programa lo abre con `open()` creyendo que es el archivo legítimo y da acceso a algo que no debería.

Otro ejemplo: dos peticiones simultáneas para retirar dinero; ambas comprueban el saldo antes de que la primera lo descuente, y se retira el doble de lo permitido.

## Por qué ocurre

- **Mal diseño** de la secuencia del código.
- Suponer que **el entorno no cambia** entre un paso y el siguiente.

## Cómo prevenirlo

- **Operaciones atómicas**: que la verificación y el uso sean **inseparables** (o usar bloqueos, *locks*, sobre el recurso).
- **Validación fuerte de entradas**.
- **Monitorizar archivos sensibles** con hashes o firmas para detectar cambios.
- Herramientas como **HIPS** o **SELinux**, que restringen qué puede hacer cada proceso.

## Relación con otros objetivos

- Programación segura y seguridad de aplicaciones (4.1).
- Control de acceso y gestión de vulnerabilidades (4.3, 4.6).

## 🎯 Claves para el examen

- "El sistema comprueba algo y, antes de usarlo, el atacante lo cambia" → **TOC/TOU** (*race condition*).
- La mitigación clave es hacer las operaciones **atómicas** o usar **bloqueos**.
- Es una vulnerabilidad de **aplicación**.

## ✅ Autoevaluación

1. ¿Qué significan TOC y TOU?
2. Un programa comprueba que un archivo pertenece al usuario y, milisegundos después, lo abre con privilegios de administrador. ¿Dónde está el riesgo?
3. ¿Qué técnica de programación elimina la ventana entre comprobación y uso?

<details>
<summary>Respuestas</summary>

1. Time of Check (momento de la verificación) y Time of Use (momento en que se usa el resultado).
2. En la ventana entre ambos pasos: el atacante puede sustituir el archivo por otro (por ejemplo, un enlace a un archivo del sistema).
3. Operaciones atómicas o bloqueos (locks) sobre el recurso.
</details>
