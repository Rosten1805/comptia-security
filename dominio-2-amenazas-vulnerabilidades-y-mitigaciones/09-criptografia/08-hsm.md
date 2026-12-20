# HSM (*Hardware Security Module*)

> **Objetivo SY0-701 1.4**: herramientas criptográficas (*HSM*, *key management system*).

## Qué es

Un **HSM** es un dispositivo especializado (físico o en la nube) que realiza de forma segura las operaciones criptográficas de una organización:

- **Generar y destruir** claves.
- **Cifrar y descifrar**.
- **Firmar digitalmente**.
- **Gestionar el ciclo de vida** de las claves (creación, rotación, revocación, destrucción).

La idea clave: **las claves nunca salen del HSM**. Las aplicaciones le piden "firma esto" o "descifra esto", y el HSM devuelve el resultado sin exponer la clave.

> 💡 Una cámara acorazada con un empleado dentro: le pasas documentos por una ranura y te los devuelve sellados, pero el sello nunca sale de la cámara.

Además es **resistente a manipulaciones** (*tamper-resistant*): si detecta que alguien intenta abrirlo físicamente, **borra las claves**.

## Formatos

| Formato | Descripción |
|---|---|
| **Físico** | Tarjeta PCIe dentro de un servidor, o appliance de red independiente |
| **En la nube** | Servicio del proveedor (AWS CloudHSM, Azure Dedicated HSM) |
| **USB / tarjeta inteligente** | Versiones pequeñas para firmas personales o de código |

Ventajas del HSM en la nube: **escalabilidad**, **alta disponibilidad** y **cumplimiento** de estándares sin gestionar hardware propio.

## Usos típicos

- Guardar la clave privada de la **CA raíz** de una PKI.
- Claves de **pagos** (bancos, terminales de tarjetas; lo exige PCI DSS).
- **Firma de código** de un fabricante de software.
- Aceleración de TLS en servidores con mucho tráfico.
- Claves maestras del cifrado de bases de datos.

## Estándar FIPS 140-2 / 140-3

Norma del gobierno de EE. UU. (**NIST**) que certifica la seguridad de los módulos criptográficos. Tiene **4 niveles**:

| Nivel | Requisitos |
|---|---|
| **1** | Algoritmos aprobados; sin protección física especial (por ejemplo, un módulo de software) |
| **2** | Además, **evidencia de manipulación** (precintos, recubrimientos que muestran si se abrió) y autenticación por roles |
| **3** | Además, **resistencia a manipulación**: detecta intentos de acceso físico y **borra las claves**; autenticación por identidad |
| **4** | Máxima protección: resiste ataques ambientales (voltaje, temperatura) y responde a cualquier intrusión |

FIPS 140-3 es la versión actual y sustituye a la 140-2.

## Sistemas de gestión de claves (KMS)

Un **KMS** gestiona el ciclo de vida de las claves (creación, almacenamiento, distribución, rotación, revocación) a escala, a menudo **apoyándose en un HSM**. Los proveedores de nube ofrecen el suyo (AWS KMS, Azure Key Vault, Google Cloud KMS).

## Comparativa de hardware criptográfico

| | TPM | HSM | Enclave seguro |
|---|---|---|---|
| Qué es | Chip en la placa | Dispositivo dedicado | Zona aislada del procesador |
| Alcance | Un equipo | Toda la organización | Un dispositivo/proceso |
| Uso típico | Cifrado de disco, arranque medido | PKI, pagos, firma de código | Biometría, datos en uso |

## 🎯 Claves para el examen

- **HSM** = hardware dedicado para **generar, guardar y usar claves** a escala empresarial; las claves **no salen**.
- Escenario "proteger la clave privada de la CA" o "claves de muchos servidores" → **HSM**. Escenario "cifrado de disco de un portátil" → **TPM**.
- **Tamper-resistant**: borra las claves si lo manipulan.
- **FIPS 140-2/140-3** certifica módulos criptográficos en 4 niveles.

## ✅ Autoevaluación

1. Un banco necesita firmar millones de transacciones al día sin que la clave pueda copiarse. ¿Qué usa?
2. ¿Qué diferencia principal hay entre un TPM y un HSM?
3. ¿Qué ocurre en un HSM de nivel FIPS 3 si alguien intenta abrirlo?

<details>
<summary>Respuestas</summary>

1. Un HSM.
2. El TPM es un chip integrado en un equipo concreto; el HSM es un dispositivo dedicado que gestiona claves para toda la organización.
3. Detecta la manipulación y borra las claves.
</details>
