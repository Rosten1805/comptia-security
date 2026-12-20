# Cifrado de disco completo y TPM

> **Objetivo SY0-701 1.4**: niveles de cifrado (*full-disk, partition, file, volume, database, record*) y herramientas (*TPM*).

## El problema

Un empleado se deja el portátil en un taxi. Dentro hay correos corporativos, datos sensibles y proyectos críticos. ¿Qué gravedad tiene el incidente? Depende de si el disco estaba **cifrado**.

Una contraseña de Windows **no protege el disco**: basta con sacarlo y conectarlo a otro ordenador para leerlo todo. El cifrado lo impide.

## Cifrado de disco completo (FDE)

Convierte **toda la información del disco** en ilegible sin la clave de descifrado: sistema operativo, archivos, archivos temporales y de intercambio.

### Niveles de cifrado

| Nivel | Qué cifra | Ejemplo |
|---|---|---|
| **Disco completo** (*full-disk*, FDE) | Todo el disco | BitLocker, FileVault, LUKS |
| **Partición** | Una partición concreta | Una partición de datos |
| **Volumen** | Un volumen lógico (puede abarcar varios discos) | BitLocker sobre un volumen |
| **Archivo** | Archivos individuales | EFS en Windows, un ZIP cifrado |
| **Base de datos** | La base de datos entera (TDE) | SQL Server TDE |
| **Registro** (*record*) | Filas o campos concretos | Solo la columna "número de tarjeta" |

Los **discos autocifrados** (**SED**, *Self-Encrypting Drives*, estándar **Opal**) cifran por hardware dentro del propio disco.

### Qué protege y qué no

| ✅ Protege | ❌ No protege |
|---|---|
| **Robo o pérdida** del dispositivo | El equipo **encendido y desbloqueado** (los datos ya están descifrados) |
| Extraer el disco y leerlo en otro equipo | Malware que corre con la sesión del usuario |
| | Datos que salen del equipo (correo, nube) |

Es decir, FDE protege los **datos en reposo**.

## TPM (*Trusted Platform Module*)

Un **microchip integrado en la placa base** que:

- **Almacena de forma segura las claves** de cifrado (las claves privadas no salen del chip).
- **Genera** claves y números aleatorios.
- **Mide el arranque** (*measured boot*): comprueba que el firmware y el cargador de arranque no han sido modificados. Si detecta cambios (por ejemplo, un bootkit), **no libera la clave**.
- Permite la **atestación** (*attestation*): demostrar a un servidor remoto que el equipo arrancó en un estado íntegro.

Ejemplo: **BitLocker** en Windows guarda su clave en el TPM. Al arrancar, si todo está intacto, el TPM entrega la clave automáticamente; si alguien manipuló el arranque o movió el disco a otro equipo, no.

### Ventajas de cifrado + TPM

| Ventaja | Por qué |
|---|---|
| **Protección física** | El disco cifrado no se puede leer fuera del equipo |
| **Claves seguras** | La clave nunca sale del chip |
| **Arranque seguro** | Detecta manipulaciones en el arranque |
| **Ideal para movilidad** | Portátiles de empleados que viajan |

### Caso real

Un CEO pierde su portátil en el transporte público. Gracias a **BitLocker + TPM**, los datos siguen seguros. La protección no depende de la contraseña del usuario, sino de la arquitectura de hardware. Es buena práctica añadir un **PIN de arranque** (TPM + PIN).

**Clave de recuperación**: si cambia el hardware o falla el TPM, hace falta. Debe guardarse **fuera del equipo** (en el directorio de la empresa, por ejemplo).

## TPM frente a HSM

| | TPM | HSM |
|---|---|---|
| Dónde está | **Chip en la placa** de un equipo | **Dispositivo dedicado** (tarjeta, appliance, nube) |
| Alcance | **Un equipo** | **Toda la organización**, muchas claves |
| Uso típico | Cifrado de disco, arranque medido | CA de la PKI, claves de pagos, servidores |

Ver [HSM](08-hsm.md).

## 🎯 Claves para el examen

- **Portátil perdido o robado** → la mitigación es **cifrado de disco completo (FDE)**.
- **TPM** = chip en la placa que guarda las claves del equipo y verifica el arranque.
- FDE protege **datos en reposo**; no sirve con el equipo encendido y desbloqueado.
- Cifrar solo ciertos campos de una base de datos → **cifrado a nivel de registro**.
- **SED** = disco que se cifra a sí mismo por hardware.

## ✅ Autoevaluación

1. Si el portátil tiene contraseña de Windows pero no cifrado, ¿qué puede hacer quien lo robe?
2. ¿Qué hace el TPM si detecta que el cargador de arranque ha sido modificado?
3. Una aplicación solo necesita proteger la columna "número de la seguridad social". ¿Qué nivel de cifrado usarías?
4. ¿Protege FDE contra un ransomware que se ejecuta con la sesión del usuario?

<details>
<summary>Respuestas</summary>

1. Sacar el disco y leer todos los datos desde otro equipo.
2. No libera la clave de descifrado, así que el disco no se desbloquea.
3. Cifrado a nivel de registro (o de campo/columna) en la base de datos.
4. No: con la sesión abierta los datos están descifrados para cualquier proceso del usuario.
</details>
