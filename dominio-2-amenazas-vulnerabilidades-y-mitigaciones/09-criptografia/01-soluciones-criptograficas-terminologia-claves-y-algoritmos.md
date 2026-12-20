# Soluciones criptográficas: terminología, claves y algoritmos

> **Objetivo SY0-701 1.4**: explicar la importancia de usar soluciones criptográficas adecuadas. Los ataques criptográficos son del objetivo **2.4**.

## Qué es la criptografía

El arte y la ciencia de **proteger la información** volviéndola ininteligible para quien no está autorizado. Aporta **confidencialidad**, **integridad**, **autenticidad** y **no repudio**.

> 💡 Escribes una carta en un idioma inventado que solo conocéis tu amigo y tú. Aunque alguien la intercepte, no la entiende. Ese "idioma secreto" es la base de la criptografía.

## Terminología

| Término | Qué es |
|---|---|
| **Criptografía** | Crear sistemas para proteger la información |
| **Criptoanálisis** | Estudiar cómo **romper** o debilitar esos sistemas. Lo usan atacantes y defensores (para medir la robustez) |
| **Criptología** | El campo completo: criptografía + criptoanálisis |
| **Texto plano** (*plaintext*) | La información legible |
| **Texto cifrado** (*ciphertext*) | La información ya cifrada |
| **Algoritmo / cifrador** (*cipher*) | Los pasos matemáticos que transforman uno en otro (AES, RSA) |
| **Clave / criptovariable** | El valor secreto que personaliza el algoritmo |

```
Texto plano ──(algoritmo + clave)──► Texto cifrado ──(algoritmo + clave)──► Texto plano
```

### Algoritmo y clave

- El **algoritmo** es una receta de cocina: todo el mundo puede conocerla, pero sin el ingrediente secreto (la clave) el resultado no es el mismo.
- La **clave** es la combinación de una caja fuerte: saber cómo funciona la caja no sirve sin la combinación.

**Principio de Kerckhoffs**: un sistema debe seguir siendo seguro **aunque todo el mundo conozca el algoritmo**, siempre que la clave sea secreta. La seguridad está en la clave, no en ocultar el método.

Las claves pueden ser **efímeras**: en una app de mensajería segura se genera una clave temporal por mensaje o por sesión; si alguien rompe una, no puede leer las demás (*perfect forward secrecy*).

## Longitud de la clave

A **más bits, más combinaciones** y más difícil la **fuerza bruta** (probar todas las claves posibles). Cada bit extra **duplica** el número de combinaciones: una clave de 256 bits no es "el doble" de fuerte que una de 128, es 2¹²⁸ veces más.

Pero el tamaño no lo es todo: también importa el **diseño del algoritmo**. Una clave de 256 bits en un algoritmo roto no protege.

**Rotación de claves**: cambiarlas periódicamente limita el daño si una se filtra.

## Estados de los datos

| Estado | Ejemplo | Cómo se protege |
|---|---|---|
| **En reposo** (*at rest*) | Archivos en disco, bases de datos, copias de seguridad | Cifrado de disco, de base de datos, de archivo |
| **En tránsito** (*in transit / in motion*) | Navegación web, correo, VPN | TLS, IPsec, SSH |
| **En uso** (*in use*) | Datos en la RAM o la CPU mientras se procesan | Enclaves seguros, cifrado homomórfico |

## Los dos grandes tipos de cifrado

| | Simétrico | Asimétrico |
|---|---|---|
| Claves | **Una** compartida | **Par**: pública + privada |
| Velocidad | **Rápido** | **Lento** |
| Uso ideal | Grandes volúmenes de datos | Intercambio de claves, firmas |
| Ejemplos | AES, 3DES, Blowfish, Twofish, ChaCha20 | RSA, ECC, Diffie-Hellman, ElGamal |
| Metáfora | Caja fuerte con una sola llave que tienen los dos | Buzón: cualquiera echa cartas, solo el dueño abre |

Se detallan en [cifrado simétrico, asimétrico e híbrido](02-cifrado-simetrico-asimetrico-e-hibrido.md).

## Cifrado por bloques y por flujo

| Tipo | Cómo funciona | Ideal para | Ejemplos |
|---|---|---|---|
| **Por bloques** (*block cipher*) | Divide los datos en bloques fijos (por ejemplo, 128 bits) y cifra cada uno | Archivos, discos, bases de datos | AES, 3DES |
| **Por flujo** (*stream cipher*) | Cifra bit a bit o byte a byte, en tiempo real | Comunicaciones en tiempo real, dispositivos con pocos recursos | ChaCha20, RC4 (obsoleto) |

> 💡 Bloques = hacer paquetes y enviarlos. Flujo = enviar letra a letra según escribes.

**Sustitución** (cambiar cada símbolo por otro, como el cifrado César) y **transposición** (reordenar los símbolos, como un puzle) son las operaciones básicas; los algoritmos modernos como AES aplican **muchas rondas** de ambas.

## Herramientas y técnicas (se ven en los siguientes temas)

| Herramienta | Qué hace |
|---|---|
| **TPM** | Chip en la placa que guarda claves del equipo |
| **HSM** | Hardware dedicado a generar y proteger claves a gran escala |
| **KMS** (*Key Management System*) | Almacenar, distribuir y rotar claves |
| **Enclave seguro** | Zona aislada del procesador para datos sensibles |

| Técnica | Qué hace |
|---|---|
| **Hashing** | Huella única e irreversible de un dato |
| **Salting** | Añadir datos aleatorios antes del hash |
| **Firma digital** | Prueba de origen e integridad |
| **Ofuscación** | Esteganografía, tokenización, enmascaramiento |

## Ataques criptográficos (objetivo 2.4)

| Ataque | Qué hace |
|---|---|
| **Degradación** (*downgrade*) | Fuerza el uso de un algoritmo o protocolo más débil |
| **Colisión** | Encontrar dos entradas distintas con el mismo hash |
| **Cumpleaños** (*birthday*) | Usa la probabilidad para encontrar colisiones mucho antes de lo esperado |
| **Fuerza bruta** | Probar todas las claves posibles |

La **computación cuántica** es una amenaza futura para el cifrado asimétrico actual (RSA, ECC); de ahí la **criptografía poscuántica**.

## 🎯 Claves para el examen

- **Kerckhoffs**: el algoritmo puede ser público; la **clave** es el secreto.
- **Más longitud de clave = más resistencia** a la fuerza bruta.
- Tres estados de los datos: **reposo, tránsito, uso**.
- Simétrico = rápido, una clave, problema de distribución. Asimétrico = par de claves, lento, resuelve la distribución.
- **Bloques** para almacenamiento; **flujo** para tiempo real.

## ✅ Autoevaluación

1. ¿Qué diferencia hay entre criptografía y criptoanálisis?
2. ¿Por qué no es un problema que el algoritmo AES sea público?
3. Los datos de un informe que se está procesando en la memoria RAM, ¿en qué estado están?
4. ¿Qué tipo de cifrado conviene para una videollamada?

<details>
<summary>Respuestas</summary>

1. La criptografía crea sistemas de protección; el criptoanálisis estudia cómo romperlos.
2. Por el principio de Kerckhoffs: la seguridad depende de que la clave sea secreta, no el algoritmo.
3. En uso.
4. Cifrado de flujo (por su velocidad en tiempo real), aunque en la práctica también se usan cifrados de bloque en modos que funcionan como flujo.
</details>
