# Criptografía débil

> **Objetivo SY0-701 2.3**: vulnerabilidades criptográficas (*cryptographic*). La criptografía en sí se estudia a fondo en el objetivo **1.4** (sección 9).

## Qué es la criptografía

Una técnica para **ocultar información** de modo que solo quien tenga la **clave** pueda leerla.

> 💡 Un cofre con candado: puedes dárselo a cualquiera, incluso a un enemigo, pero solo quien tenga la llave podrá abrirlo.

## El mito: "si está cifrado, está seguro"

**No siempre.** Un sistema cifrado sigue siendo vulnerable si:

1. Usa **algoritmos débiles u obsoletos**.
2. Tiene **errores de implementación**.
3. **Gestiona mal las claves**.

## 1. Algoritmos obsoletos

**DES** (*Data Encryption Standard*) fue el estándar en los años 70; hoy se rompe con facilidad. Unos datos cifrados con DES están "cifrados", pero **no están seguros**: es una falsa sensación de seguridad.

| Algoritmo | Año | Tipo | Seguridad actual | Uso |
|---|---|---|---|---|
| **DES** | 1975 | Simétrico | Muy baja (clave de 56 bits) | No usar |
| **3DES** | 1998 | Simétrico | Débil, ya retirado | Solo sistemas heredados |
| **AES** | 2001 | Simétrico | Alta | Uso general |
| **RSA** | 1977 | Asimétrico | Alta con claves largas (2048 bits o más) | Cifrado asimétrico, firmas |
| **ECC** | 1985 | Asimétrico | Muy alta con claves cortas | Dispositivos con pocos recursos (móviles, IoT) |

Otros ejemplos de criptografía débil que conviene reconocer: **MD5** y **SHA-1** (hashes con colisiones conocidas), **RC4**, **WEP**, **SSL** y **TLS 1.0/1.1**.

## 2. Implementaciones débiles

Aunque el algoritmo sea bueno, la implementación puede romperlo todo:

- Un desarrollador **configura mal** el sistema (modos inseguros, aleatoriedad pobre).
- Se **envía la clave secreta por correo sin cifrar**.

Resultado: buen algoritmo, sistema vulnerable.

## 3. Gestión de claves: el talón de Aquiles

> **Principio clave**: el algoritmo puede ser público; **la clave es el verdadero secreto**. Sin la clave no se puede descifrar (principio de Kerckhoffs).

Errores comunes:

- **Claves predecibles** o poco aleatorias → facilitan la fuerza bruta.
- **Claves cortas**.
- **Almacenamiento inseguro**, por ejemplo en texto plano o dentro del código.
- **Compartir claves sin cifrar** → interceptables.
- No **rotar** ni **revocar** las claves.

## Mitigación

- Usar algoritmos y longitudes de clave actuales (AES-256, RSA 2048+, ECC, SHA-256 o superior).
- **Deshabilitar protocolos antiguos** (SSL, TLS 1.0/1.1) para evitar **ataques de degradación** (*downgrade*), en los que el atacante obliga a usar la versión más débil.
- Guardar las claves en hardware dedicado: **HSM**, **TPM**, **enclaves seguros**.
- Gestión del ciclo de vida de las claves: generación aleatoria, rotación, revocación.

## Conceptos relacionados (se ven en la sección de criptografía)

| Concepto | Qué es |
|---|---|
| **PKI** | Sistema que gestiona certificados digitales y claves públicas |
| **Intercambio de claves** | Métodos para compartir claves de forma segura |
| **Hashing y salting** | Proteger contraseñas |
| **Ofuscación y esteganografía** | Ocultar incluso que la información existe |
| **Ataques criptográficos** | Degradación (*downgrade*), colisión, cumpleaños |
| **Hardware criptográfico** | HSM, TPM, enclaves seguros |

## 🎯 Claves para el examen

- Algoritmos que debes reconocer como **débiles**: **DES, 3DES, RC4, MD5, SHA-1, WEP, SSL/TLS 1.0**.
- Algoritmos **fuertes**: **AES**, **RSA** con claves largas, **ECC**, **SHA-256**.
- **ECC** = misma seguridad con claves más cortas → ideal para **móviles e IoT**.
- La seguridad depende de la **clave**, no de que el algoritmo sea secreto.
- "El atacante fuerza a usar una versión antigua del protocolo" → **ataque de degradación** (*downgrade*).

## ✅ Autoevaluación

1. Un sistema usa AES-256, pero la clave está escrita en un archivo de configuración en texto plano. ¿Es seguro?
2. ¿Por qué se prefiere ECC en dispositivos IoT?
3. ¿Qué es un ataque de degradación y cómo se evita?
4. Ordena de más débil a más fuerte: AES, DES, 3DES.

<details>
<summary>Respuestas</summary>

1. No: el algoritmo es fuerte pero la gestión de la clave es débil; quien lea el archivo puede descifrarlo todo.
2. Ofrece la misma seguridad que RSA con claves mucho más cortas, lo que requiere menos cálculo, memoria y batería.
3. El atacante obliga a usar una versión antigua y débil de un protocolo; se evita deshabilitando las versiones inseguras.
4. DES, 3DES, AES.
</details>
