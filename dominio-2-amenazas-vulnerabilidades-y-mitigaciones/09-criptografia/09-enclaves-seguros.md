# Enclaves seguros

> **Objetivo SY0-701 1.4**: herramientas criptográficas (*secure enclave*).

## Qué es

Un **enclave seguro** es una **zona aislada de la memoria y del procesador** de un dispositivo donde se procesan datos sensibles, **separada del sistema operativo** y del resto de aplicaciones. Es una "caja fuerte digital" integrada en el hardware.

Ejemplos: **Secure Enclave** de Apple (iPhone, Mac), **Intel SGX**, **ARM TrustZone**, AMD SEV.

## Por qué es importante

Mientras se procesan **contraseñas, claves criptográficas o datos biométricos** (huella, cara, iris), cualquier fuga compromete todo. El cifrado en reposo y en tránsito no protege los datos **mientras se usan**: en ese momento están descifrados en memoria. El enclave **aísla esa operación crítica** del entorno general.

Por eso es la herramienta asociada a la protección de los **datos en uso**.

## Cómo funciona

| Característica | Detalle |
|---|---|
| **Acceso exclusivo** | Solo el enclave accede a esos datos |
| **Aislamiento total** | Ningún otro proceso, **ni siquiera el administrador o el propio SO**, puede ver lo que ocurre dentro |
| **Protección activa** | Si detecta manipulación, puede bloquear la operación |
| **Memoria cifrada** | Lo que el enclave guarda en RAM está cifrado |

### Ejemplo: desbloqueo con la huella

1. Pones el dedo en el sensor.
2. El sensor envía los datos **directamente al enclave**.
3. El enclave compara la huella con la plantilla que guarda (que **nunca sale de él**).
4. Solo responde "sí" o "no" al sistema operativo.

Aunque el teléfono tuviera malware con privilegios de root, no podría leer tu huella.

## 🎯 Claves para el examen

- **Enclave seguro** = zona aislada del procesador para **datos en uso** (biometría, claves).
- Ni el **SO** ni el **administrador** pueden acceder a su contenido.
- TPM → claves del equipo y arranque; HSM → claves de la organización; **enclave** → procesamiento aislado en el dispositivo.

## ✅ Autoevaluación

1. ¿Qué estado de los datos protege especialmente un enclave seguro?
2. Un malware obtiene privilegios de administrador en un móvil. ¿Puede leer la plantilla de la huella guardada en el enclave?
3. ¿Qué devuelve el enclave al sistema operativo cuando verifica una huella?

<details>
<summary>Respuestas</summary>

1. Los datos en uso (mientras se procesan).
2. No: el enclave está aislado incluso del sistema operativo y del administrador.
3. Solo el resultado (coincide o no), nunca los datos biométricos.
</details>
