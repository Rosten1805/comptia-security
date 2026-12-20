# Hashing, ataques al hash y salting

> **Objetivo SY0-701 1.4** (hashing, salting, key stretching) y **2.4** (ataques de colisión y cumpleaños).

## Qué es el hashing

Una **función hash** transforma una entrada de **cualquier tamaño** en una salida de **longitud fija** (el hash o resumen).

- Es **unidireccional**: a partir del hash no se puede obtener la entrada.
- **No cifra ni oculta** nada: sirve para comprobar la **integridad**.

> 💡 Un exprimidor: metes cualquier fruta y siempre sale un vaso del mismo tamaño. Pero con el zumo no puedes reconstruir la fruta.

**Hashing ≠ cifrado**: el cifrado se puede revertir con la clave; el hash no se revierte nunca.

## Propiedades de una buena función hash

| Propiedad | Qué significa |
|---|---|
| **Determinista** | La misma entrada da **siempre** el mismo hash |
| **Efecto avalancha** | Cambiar un solo carácter cambia el hash **por completo** |
| **Resistencia a colisiones** | Muy difícil encontrar dos entradas con el mismo hash |
| **Resistencia a preimagen** | Imposible deducir la entrada desde el hash |
| **Rapidez** | Se calcula rápido |

## Algoritmos

| Algoritmo | Tamaño | Estado |
|---|---|---|
| **MD5** | 128 bits | **Roto** (colisiones). Solo para comprobaciones no críticas |
| **SHA-1** | 160 bits | **Roto** (colisiones demostradas en 2017) |
| **SHA-2** (SHA-256, SHA-512) | 256 / 512 bits | **Seguro**, estándar actual |
| **SHA-3** | Variable | Seguro, diseño distinto a SHA-2 |
| **RIPEMD-160** | 160 bits | Usado en algunas criptomonedas |
| **HMAC** | — | Hash **con clave**: verifica integridad **y** autenticidad del mensaje |

## Para qué se usa

- **Integridad**: comparar el hash de un archivo descargado con el publicado por el fabricante.
- **Almacenar contraseñas**: se guarda el hash, nunca la contraseña.
- **Firmas digitales**: se firma el hash del mensaje ([firmas digitales](04-firmas-digitales.md)).
- **Blockchain**, análisis forense (demostrar que la evidencia no ha cambiado).

## Ataques al hash

| Ataque | Cómo funciona | Defensa |
|---|---|---|
| **Colisión** | Encontrar dos entradas **distintas** con el **mismo hash** (permitiría falsificar un documento firmado) | Usar SHA-256 o superior |
| **Cumpleaños** (*birthday attack*) | Aprovecha la estadística para hallar colisiones con **mucho menos esfuerzo** del esperado. En una clase de **23 personas**, hay un **50 %** de probabilidad de que dos cumplan años el mismo día | Hashes largos |
| **Pass-the-hash** (PtH) | Robar el **hash** de una contraseña y **usarlo directamente** para autenticarse, sin descifrarla. Típico de Windows/NTLM mal configurado (herramienta: Mimikatz) | Parches, MFA, mínimo privilegio, Credential Guard, Kerberos en vez de NTLM |
| **Diccionario / fuerza bruta offline** | Calcular hashes de muchas contraseñas candidatas y compararlos con los robados | Salting y key stretching |
| **Tablas arcoíris** (*rainbow tables*) | Tablas **precalculadas** de hash → contraseña | **Salting** |

## Salting

Añadir una **cadena aleatoria (la sal)** a la contraseña **antes** de calcular el hash.

- Dos usuarios con la **misma contraseña** obtienen **hashes distintos**.
- Las **tablas arcoíris** dejan de servir: habría que precalcularlas para cada sal.

### Cómo se guarda

1. El sistema guarda el **hash de (contraseña + sal)** y **la sal** (la sal **no es secreta**).
2. Al iniciar sesión: toma la contraseña introducida, le añade la sal guardada, calcula el hash y lo compara.

| Ataque | Cómo ayuda la sal |
|---|---|
| Diccionario | Cada hash es único, aunque las contraseñas coincidan |
| Tablas arcoíris | Las tablas precalculadas se vuelven inútiles |
| Filtración de la base de datos | Revertir los hashes cuesta muchísimo más |

Una **pimienta** (*pepper*) es parecida, pero es **secreta** y se guarda fuera de la base de datos.

## Otras técnicas

### Estiramiento de claves (*key stretching*)

Aplicar la función hash **miles de veces** para que cada intento cueste más tiempo. Al usuario legítimo le cuesta milisegundos; al atacante que prueba millones, una eternidad.

Algoritmos: **PBKDF2**, **bcrypt**, **scrypt**, **Argon2**.

### Nonce (*number used once*)

Valor **único de un solo uso** que se añade a cada transacción o autenticación. Evita los **ataques de repetición**: un mensaje capturado no sirve otra vez porque su nonce ya se usó.

### Límite de intentos

**Bloquear la cuenta** tras varios intentos fallidos frena la fuerza bruta **online** (no la offline sobre hashes robados).

## 🎯 Claves para el examen

- Hash = **integridad**, unidireccional, longitud fija. **No es cifrado.**
- **MD5 y SHA-1 están rotos**; usa **SHA-256** o superior.
- **Salting** → derrota las **tablas arcoíris** y hace únicos los hashes iguales.
- **Key stretching** (PBKDF2, bcrypt) → ralentiza la fuerza bruta.
- **Colisión** = dos entradas, mismo hash. **Cumpleaños** = forma probabilística de encontrar colisiones.
- **Pass-the-hash** = autenticarse con el hash, sin conocer la contraseña.
- **Nonce** → contra la repetición.

## ✅ Autoevaluación

1. Dos usuarios tienen la contraseña "Gato123" y sus hashes almacenados son diferentes. ¿Por qué?
2. ¿Qué ataque queda inutilizado por el salting?
3. ¿Por qué bcrypt es mejor que SHA-256 "a secas" para guardar contraseñas?
4. ¿Qué propiedad hace que cambiar una coma en un contrato cambie todo su hash?
5. ¿La sal debe mantenerse en secreto?

<details>
<summary>Respuestas</summary>

1. Porque a cada contraseña se le añadió una sal aleatoria distinta antes del hash.
2. Los ataques con tablas arcoíris (precalculadas).
3. Porque aplica key stretching: es deliberadamente lento, lo que frena la fuerza bruta; SHA-256 es muy rápido.
4. El efecto avalancha.
5. No; se guarda junto al hash. Su función es hacer único cada hash, no ser secreta.
</details>
