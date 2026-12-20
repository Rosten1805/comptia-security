# PKI, TLS/SSL y certificados digitales

> **Objetivo SY0-701 1.4**: PKI, certificados (CA, CRL, OCSP, CSR, autofirmados, comodín, raíz de confianza) y custodia de claves.

## Qué es la PKI

La **Infraestructura de Clave Pública** (PKI) es el **sistema completo** (hardware, software, personas, políticas y procedimientos) que **crea, gestiona, distribuye, valida y revoca** claves y certificados digitales. Permite confiar en comunicaciones a través de redes inseguras como Internet.

**PKI ≠ criptografía de clave pública**: la criptografía asimétrica es solo usar pares de claves; la PKI es **toda la infraestructura** de confianza alrededor (quién emite, quién verifica, cómo se revoca).

## Componentes

| Componente | Función |
|---|---|
| **Certificado digital** | Documento que **vincula una identidad con una clave pública** |
| **Par de claves** | Pública (en el certificado) y privada (nunca se comparte) |
| **CA** (Autoridad de Certificación) | **Emite** y **firma** los certificados con su clave privada |
| **RA** (Autoridad de Registro) | **Verifica la identidad** del solicitante antes de que la CA emita |
| **VA** (Autoridad de Validación) | Responde si un certificado **sigue siendo válido** (CRL u OCSP) |
| **CSR** (*Certificate Signing Request*) | Solicitud con la clave pública y los datos del solicitante |
| **Políticas y procedimientos** | Reglas de emisión, renovación, revocación |

### Jerarquía de confianza

- **CA raíz** (*root of trust*): la base de la confianza. Su certificado es **autofirmado** y viene preinstalado en navegadores y sistemas. Se suele mantener **offline**.
- **CAs intermedias**: firmadas por la raíz; son las que emiten los certificados del día a día. Si una se compromete, se revoca sin tocar la raíz.
- **Cadena de certificados**: servidor → intermedia → raíz. El navegador sigue la cadena hasta una raíz en la que confía.

## Cómo se obtiene un certificado

1. **Generar el par de claves** en el servidor. La clave privada **nunca sale de ahí**.
2. **Crear la CSR** con: nombre de la organización, **dominio**, país y **clave pública**.
3. La **RA verifica la identidad**: que el solicitante controla el dominio y, según el tipo, documentos legales de la organización.
4. La **CA emite el certificado** y lo **firma con su clave privada**.
5. El administrador **instala el certificado** en el servidor y activa HTTPS.
6. Cuando un usuario visita la web, su navegador **valida** el certificado (firma de la CA, fechas, dominio, revocación).

## Certificados digitales

Es el "pasaporte digital" de una persona, empresa, servidor o dispositivo.

### Estructura (estándar X.509)

| Campo | Contenido |
|---|---|
| Versión | Versión de X.509 |
| **Número de serie** | Identificador único asignado por la CA (se usa en la revocación) |
| Algoritmo de firma | Por ejemplo, SHA-256 con RSA |
| **Emisor** | La CA que lo firma |
| **Sujeto** | A quién se emite (el dominio en el campo CN o en el **SAN**) |
| **Clave pública** del sujeto | |
| **Periodo de validez** | Desde / hasta |
| Extensiones | SAN, usos de la clave, puntos de distribución de CRL, OCSP… |

### Tipos

| Tipo | Qué es |
|---|---|
| **Autofirmado** | Lo emite la propia organización sin CA externa. Útil internamente; los navegadores no confían en él |
| **De terceros** | Firmado por una CA pública de confianza (DigiCert, Let's Encrypt) |
| **DV** (validación de dominio) | Solo verifica que controlas el dominio |
| **OV** (validación de organización) | Verifica también que la organización existe |
| **EV** (validación extendida) | Verificación legal exhaustiva de la organización |
| **Comodín** (*wildcard*) | Cubre todos los subdominios de un nivel: `*.empresa.com` |
| **SAN** (*Subject Alternative Name*) | Un certificado para varios nombres distintos: `empresa.com`, `empresa.es`, `tienda.empresa.com` |

### Dónde se usan

HTTPS, firma de documentos y código, correo cifrado (S/MIME), VPN, autenticación de usuarios y **dispositivos** (802.1X).

## Revocación

Un certificado puede invalidarse antes de caducar (clave privada robada, empleado que se va, datos incorrectos).

| Método | Cómo funciona |
|---|---|
| **CRL** (*Certificate Revocation List*) | Lista publicada por la CA con los números de serie revocados. El cliente la descarga; puede estar desactualizada y ser grande |
| **OCSP** (*Online Certificate Status Protocol*) | El cliente pregunta **en tiempo real** por un certificado concreto: válido, revocado o desconocido |
| **OCSP stapling** | El **servidor** obtiene la respuesta OCSP firmada y la "grapa" al enviar su certificado; más rápido y más privado |

## Custodia de claves (*key escrow*)

Guardar **copias de las claves** en un depósito seguro (a veces con un tercero) para poder **recuperarlas**: por ejemplo, si un empleado se va y deja documentos cifrados.

**Riesgo**: si un atacante entra en ese depósito, obtiene muchas claves de golpe. El acceso debe estar **muy restringido y auditado** (a veces con varias personas a la vez, *M of N*).

## TLS (y el antiguo SSL)

**TLS** (*Transport Layer Security*) es el protocolo que protege las comunicaciones en Internet (HTTPS, correo, VPN). **SSL** es su predecesor y está **obsoleto e inseguro**, aunque se sigue diciendo "certificado SSL".

| Versión | Estado |
|---|---|
| SSL 2.0 / 3.0 | **Inseguros**, deshabilitar |
| TLS 1.0 / 1.1 | **Obsoletos**, deshabilitar |
| **TLS 1.2** | Aceptable |
| **TLS 1.3** | **Recomendado** (más rápido, solo cifrados seguros, forward secrecy obligatorio) |

> 💡 TLS es un túnel secreto entre tu navegador y el servidor.

### Qué aporta

- **Confidencialidad**: nadie más puede leer los datos.
- **Autenticación**: el certificado demuestra que hablas con el sitio real y no con un impostor.
- **Integridad**: detecta si los datos se alteran por el camino.

### Cómo se establece una conexión HTTPS (simplificado)

1. El navegador se conecta y el servidor le envía su **certificado**.
2. El navegador lo **valida**: firma de una CA de confianza, fechas, dominio y revocación.
3. Ambos **acuerdan una clave simétrica de sesión** (con intercambio de claves asimétrico, hoy normalmente ECDHE).
4. El resto de la comunicación va **cifrada con esa clave simétrica** (AES o ChaCha20).

Es el ejemplo perfecto de **criptografía híbrida**.

## 🎯 Claves para el examen

- **CA emite y firma**; **RA verifica la identidad**; **CRL/OCSP** comprueban la revocación.
- **CSR** = la petición con tu clave pública. La clave **privada nunca sale** del servidor.
- **OCSP** = consulta en tiempo real; **CRL** = lista descargable; **stapling** = el servidor adjunta la respuesta OCSP.
- **Comodín** `*.dominio.com` = muchos subdominios; **SAN** = varios nombres diferentes.
- **Autofirmado** = interno, sin confianza pública.
- **Key escrow** = copia de claves para recuperación; riesgo si se compromete.
- SSL y TLS 1.0/1.1 → **deshabilitar**; usar **TLS 1.2/1.3**.

## ✅ Autoevaluación

1. ¿Qué entidad comprueba que eres el dueño del dominio antes de emitir el certificado?
2. La clave privada de un servidor se ha filtrado. ¿Qué hay que hacer con su certificado y cómo se enteran los clientes?
3. Una empresa tiene `www`, `mail`, `vpn` y `tienda.empresa.com`. ¿Qué tipo de certificado simplifica la gestión?
4. ¿Qué diferencia hay entre CRL y OCSP?
5. ¿Por qué no se debe usar un certificado autofirmado en una tienda online pública?

<details>
<summary>Respuestas</summary>

1. La Autoridad de Registro (RA).
2. Revocarlo; los clientes lo detectan consultando la CRL u OCSP. Después, generar un nuevo par de claves y un nuevo certificado.
3. Un certificado comodín (*.empresa.com).
4. La CRL es una lista completa de certificados revocados que se descarga; OCSP consulta en tiempo real el estado de un certificado concreto.
5. Porque no lo firma una CA de confianza; los navegadores muestran una advertencia y no se puede verificar la identidad del sitio.
</details>
