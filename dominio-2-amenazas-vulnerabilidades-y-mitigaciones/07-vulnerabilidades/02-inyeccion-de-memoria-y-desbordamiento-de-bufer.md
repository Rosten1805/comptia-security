# Inyección de memoria y desbordamiento de búfer

> **Objetivo SY0-701 2.3**: vulnerabilidades de aplicación (*memory injection*, *buffer overflow*).

## Inyección de memoria (*memory injection*)

Técnica en la que el atacante **introduce código malicioso en la memoria activa (RAM)** de un sistema mientras un programa legítimo se está ejecutando. Ese código puede cambiar el comportamiento del programa o darle al atacante acceso no autorizado.

> 💡 Estás escribiendo una carta en una hoja. Si alguien añade líneas al final sin que te des cuenta, el mensaje que envías ya no es el tuyo.

Lo peligroso es que el código malicioso **corre dentro de un proceso de confianza**, así que hereda sus permisos y es más difícil de detectar. Es la base de mucho malware **fileless** (sin archivos en disco), por ejemplo la **inyección de DLL** en Windows.

## Desbordamiento de búfer (*buffer overflow*)

Un **búfer** es una zona de memoria donde un programa guarda datos temporalmente. El **desbordamiento** ocurre cuando el programa intenta guardar **más datos de los que caben** y **sobrescribe la memoria contigua**.

> 💡 Sigues echando agua en una botella ya llena: el agua se derrama y moja todo lo que hay alrededor. En informática, lo que "se moja" puede ser código, contraseñas o instrucciones críticas del programa.

### Ejemplo paso a paso

1. **Entrada esperada**: el programa reserva espacio para un nombre de usuario de 8 letras.
2. **Entrada maliciosa**: el atacante introduce 50 letras; las 42 sobrantes sobrescriben instrucciones internas del programa.
3. **Resultado**: en vez de verificar al usuario, el programa salta al código que el atacante ha colocado (por ejemplo, abre una puerta trasera).

## Por qué son peligrosas

| Consecuencia | Pilar CIA |
|---|---|
| **Ejecución de código malicioso** directamente en el sistema | Integridad |
| **Acceso no autorizado**: robo de datos o control total | Confidencialidad |
| **Caída de la aplicación** (denegación de servicio, DoS) | Disponibilidad |

## Cómo se previenen

- **Programación segura**: validar el tamaño y el tipo de los datos **antes** de almacenarlos (*input validation*, comprobación de límites).
- **Lenguajes con gestión segura de memoria** cuando sea posible (Rust, Java, C#) frente a C/C++.
- **Escaneos de vulnerabilidades** y análisis de código (SAST/DAST) para detectar código inseguro.
- **Actualizaciones frecuentes**: la mayoría de estos fallos se corrigen con parches.
- **Protecciones del sistema operativo**:
  - **DEP** (*Data Execution Prevention*): marca zonas de memoria como "solo datos" para que no se pueda ejecutar código en ellas.
  - **ASLR** (*Address Space Layout Randomization*): coloca el programa en direcciones de memoria aleatorias, así el atacante no sabe adónde saltar.

## 🎯 Claves para el examen

- "Se introducen más datos de los que admite un campo y la aplicación se cuelga o ejecuta código" → **buffer overflow**.
- "Código malicioso insertado en la memoria de un proceso legítimo en ejecución" → **memory injection**.
- Defensas que debes asociar: **validación de entradas**, **DEP** y **ASLR**.
- Ambos son vulnerabilidades de **aplicación** dentro de 2.3.

## ✅ Autoevaluación

1. ¿Qué hace ASLR y por qué dificulta un buffer overflow?
2. Un formulario acepta 10 000 caracteres en el campo "código postal" y el servidor se reinicia. ¿Qué vulnerabilidad sospechas y qué control faltaba?
3. ¿Por qué la inyección de memoria es difícil de detectar para un antivirus tradicional?

<details>
<summary>Respuestas</summary>

1. Aleatoriza las direcciones de memoria del programa; el atacante no puede predecir dónde está el código al que quiere saltar.
2. Desbordamiento de búfer; faltaba validar la longitud de la entrada.
3. Porque el código vive en la memoria de un proceso legítimo y a menudo no deja archivos en disco que escanear.
</details>
