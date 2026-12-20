# Cifrado simétrico, asimétrico e híbrido

> **Objetivo SY0-701 1.4**: soluciones criptográficas (cifrado, intercambio de claves, algoritmos).

## Parte 1: cifrado simétrico

Usa **la misma clave para cifrar y descifrar**.

> 💡 Un candado de bicicleta: tu amigo y tú tenéis copias de la misma llave; cualquiera de los dos puede cerrarlo o abrirlo.

### Características

- **Una sola clave compartida**.
- **Rápido y eficiente**: ideal para grandes volúmenes (cifrar un disco entero cada día con AES-256 es mucho más rápido que con cifrado asimétrico).
- **Menos cálculo** matemático.

### Desventajas

| Problema | Explicación |
|---|---|
| **Distribución de la clave** | ¿Cómo le das la clave al otro sin que la intercepten? |
| **Escalabilidad** | Cada pareja de usuarios necesita su propia clave |
| **Sin no repudio** | Los dos tienen la misma clave, así que no se puede probar quién cifró |

**Número de claves** para *n* usuarios: **n(n − 1) / 2**. Con 10 personas hacen falta **45** claves; con 100, 4950.

### Algoritmos simétricos

| Algoritmo | Clave | Estado |
|---|---|---|
| **DES** | 56 bits | **Obsoleto**, roto |
| **3DES** | 112/168 bits efectivos | **Retirado**; solo sistemas heredados |
| **RC4** | Variable (flujo) | **Obsoleto** (roto en WEP y TLS) |
| **Blowfish** | Hasta 448 bits | Antiguo; sustituido por Twofish |
| **Twofish** | Hasta 256 bits | Seguro (finalista de AES) |
| **AES** | **128, 192, 256 bits** | **Estándar actual** |
| **ChaCha20** | 256 bits (flujo) | Moderno, rápido en móviles |

Usos: cifrado de discos, **datos de las sesiones TLS/HTTPS**, VPN, Wi-Fi (WPA2/WPA3 usan AES).

## Parte 2: cifrado asimétrico

Usa **dos claves matemáticamente relacionadas**: una **pública** (se comparte con todo el mundo) y una **privada** (secreta). Lo que cifra una, **solo lo descifra la otra**.

> 💡 Un buzón con ranura: cualquiera puede echar cartas (con la clave pública), pero solo el dueño tiene la llave para abrirlo (clave privada).

### Dos usos, dos direcciones

| Objetivo | Se cifra con… | Se descifra con… | Resultado |
|---|---|---|---|
| **Confidencialidad** | La clave **pública del receptor** | La clave **privada del receptor** | Solo el receptor puede leerlo |
| **Autenticidad / no repudio** (firma) | La clave **privada del emisor** | La clave **pública del emisor** | Cualquiera verifica que lo envió él |

Ejemplo: Ana quiere enviar un mensaje secreto a Bruno → lo cifra con la **pública de Bruno** → solo Bruno, con su **privada**, puede leerlo.

### Ventajas y desventajas

- ✅ Elimina el problema de compartir la clave; permite **firmas digitales** y **no repudio**; ideal para establecer conexiones (HTTPS).
- ❌ **Lento** para grandes volúmenes; hay que custodiar muy bien la clave privada.

### Algoritmos asimétricos

| Algoritmo | Se basa en | Para qué | Notas |
|---|---|---|---|
| **RSA** | Dificultad de **factorizar** números enormes | Cifrar, firmar, intercambiar claves | Claves de 2048 bits (estándar) a 4096; lento con claves grandes |
| **ECC** (curva elíptica) | Problemas matemáticos en **curvas elípticas** | Cifrar, firmar (ECDSA), intercambio (ECDH) | **Claves pequeñas**: ECC-256 ≈ RSA-3072. Ideal para **móviles e IoT** (un smartwatch con el móvil) |
| **Diffie-Hellman** (DH) | Logaritmo discreto | **Solo acordar una clave compartida** por un canal inseguro | **No cifra datos**; dos routers acuerdan una clave para su túnel VPN |
| **ElGamal** | Basado en DH | Cifrar y firmar | Seguro, pero consume más recursos |

Contexto de examen: servidor potente → RSA vale; **móvil o IoT → ECC**; **acordar claves → Diffie-Hellman** (ECDHE en su versión moderna, que da *forward secrecy*).

## Parte 3: criptografía híbrida

Combina lo mejor de ambos: el **asimétrico para intercambiar una clave**, y el **simétrico para cifrar los datos**. Es lo que se usa en la vida real (TLS/HTTPS, VPN, correo cifrado).

> 💡 Cierras la caja fuerte con los datos usando una llave rápida (simétrica), y envías esa llave dentro de otra caja que solo el destinatario puede abrir (asimétrica).

### Cómo funciona

1. El emisor genera una **clave simétrica de sesión** aleatoria.
2. Cifra los **datos** con esa clave (rápido).
3. Obtiene la **clave pública del receptor**.
4. Cifra la **clave de sesión** con esa clave pública.
5. Envía los datos cifrados + la clave de sesión cifrada.
6. El receptor descifra la clave de sesión con su **clave privada**.
7. Con la clave de sesión, descifra los datos.

En cada comunicación nueva se genera una **clave de sesión nueva**: si una se compromete, solo afecta a esa sesión.

## Resumen comparativo

| | Simétrico | Asimétrico | Híbrido |
|---|---|---|---|
| Claves | 1 | 2 (par) | Ambas |
| Velocidad | Alta | Baja | Alta para los datos |
| Distribución de claves | Problema | Resuelto | Resuelto |
| No repudio | No | Sí | Sí (con firma) |
| Ejemplo | AES | RSA, ECC | TLS |

## 🎯 Claves para el examen

- **TLS usa asimétrico para intercambiar la clave y simétrico para cifrar los datos** = criptografía híbrida.
- Para enviar algo **confidencial** a alguien: cifras con **su clave pública**. Para **firmar**: usas **tu clave privada**.
- **n(n−1)/2** claves en simétrico.
- **ECC** = misma seguridad con claves más cortas → móviles/IoT.
- **Diffie-Hellman** acuerda claves pero **no cifra**.
- **AES** es el simétrico de referencia; **DES/3DES/RC4** son débiles.
- El simétrico **no ofrece no repudio**.

## ✅ Autoevaluación

1. ¿Cuántas claves simétricas hacen falta para que 6 personas puedan comunicarse por parejas?
2. Bruno quiere enviar un archivo confidencial a Ana. ¿Con qué clave lo cifra?
3. ¿Por qué no se cifra todo el tráfico web solo con RSA?
4. ¿Qué algoritmo elegirías para un dispositivo IoT con batería limitada?
5. ¿Qué hace exactamente Diffie-Hellman?

<details>
<summary>Respuestas</summary>

1. 6 × 5 / 2 = 15.
2. Con la clave pública de Ana.
3. Porque el cifrado asimétrico es muy lento para grandes volúmenes; se usa solo para intercambiar una clave simétrica.
4. ECC.
5. Permite que dos partes acuerden una clave secreta compartida a través de un canal inseguro, sin enviarla.
</details>
