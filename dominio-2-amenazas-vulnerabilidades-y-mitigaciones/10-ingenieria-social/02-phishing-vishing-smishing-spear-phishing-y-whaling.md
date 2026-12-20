# Phishing, vishing, smishing, spear phishing y whaling

> **Objetivo SY0-701 2.2**: vectores de amenaza (*message-based: email, SMS, IM; voice call*) e ingeniería social (*phishing, vishing, smishing*).

## Phishing

El atacante **engaña a una persona para que revele información sensible** (credenciales, datos bancarios) o instale malware, **haciéndose pasar por una entidad de confianza**. El canal principal es el **correo electrónico** y se envía **de forma masiva**.

Ejemplo: te llega un mensaje de "tu banco" diciendo que tu cuenta está bloqueada y que pulses un enlace para "verificar tu identidad". Al hacerlo, entregas tus credenciales al atacante.

Otro: un correo de una "empresa de mensajería" dice que tienes un paquete retenido y te lleva a una web falsa para "confirmar la dirección".

**Por qué funciona tan bien**: aprovecha la confianza humana y no necesita vulnerar ningún sistema.

### Indicadores de un correo sospechoso

| Indicador | Ejemplo |
|---|---|
| **Urgencia** | "¡Actúa ya o perderás el acceso!" |
| **Peticiones inusuales** | Credenciales, datos bancarios, comprar tarjetas regalo |
| **URL que no coincide** | El texto del enlace dice una cosa y al pasar el ratón apunta a otra |
| **Errores** ortográficos o gramaticales | |
| **Remitente dudoso** | `serviciocliente@bancofalso.net` |
| **Adjuntos inesperados** | Facturas, documentos "urgentes" con macros |
| **Saludo genérico** | "Estimado cliente" |

## Spear phishing

Phishing **dirigido** a una persona o grupo concreto, con **información personalizada** (nombre, cargo, proyectos, compañeros) para resultar creíble. Tiene **mucho más éxito** que el masivo.

| Phishing genérico | Spear phishing |
|---|---|
| Masivo: miles de destinatarios | Una persona o un grupo pequeño |
| Mensaje genérico | Mensaje personalizado |
| Espera que "alguien" caiga | Investiga a la víctima antes (OSINT, redes sociales) |

Ejemplo: un empleado recibe un correo de "contabilidad" con su nombre, pidiéndole revisar un documento de "ajuste salarial". El archivo contiene malware.

## Whaling ("caza de ballenas")

Spear phishing dirigido a **altos directivos** (CEO, CFO, directores). Son "peces gordos" con acceso a información sensible y capacidad de aprobar pagos.

Ejemplo: el CEO recibe un correo de una supuesta "autoridad gubernamental" que le pide descargar urgentemente un documento legal. Por su cargo y la presión, lo abre sin verificar.

## Vishing (*voice phishing*)

Ingeniería social por **llamada telefónica**.

Ejemplo: te llama tu "banco" por actividad sospechosa en tu cuenta y te pide, con urgencia, confirmar tus datos. Después descubres que tu cuenta está vacía. El atacante usó un **número falsificado** (*caller ID spoofing*) para que pareciera el del banco.

**Por qué es eficaz**:

- Aprovecha la **confianza** en bancos y organismos públicos.
- Se dirige a personas con menos conocimientos tecnológicos, como las **personas mayores**.
- El teléfono **no se asocia** con amenazas tanto como el correo.
- La voz genera **más confianza** y presión en tiempo real. Hoy además existen **voces clonadas con IA** (*deepfakes*).

**Prevención**:

- **Colgar y llamar al número oficial** de la entidad.
- No dar información por teléfono **si no has iniciado tú la llamada**.
- Pedir un número de caso y verificarlo por otro canal.
- MFA, y proteger especialmente a las personas mayores.

## Smishing (*SMS phishing*)

Phishing por **mensajes de texto** (SMS, y también WhatsApp u otras apps de mensajería).

Ejemplo: "Tu cuenta de MercadoPago ha sido bloqueada por actividad inusual. Inicia sesión aquí: www.mercado-seguro.xyz". Señales: la URL no es la oficial, el mensaje genera ansiedad y la web es casi idéntica a la real.

**Cómo funciona**:

1. Mensaje que simula ser de una organización de confianza.
2. Contiene un **enlace trampa** (a menudo acortado).
3. El enlace lleva a una web falsa que pide datos, o descarga malware.
4. El atacante usa los datos para robar dinero, identidades o accesos.

**Prevención**: no pulsar enlaces de SMS no solicitados, entrar siempre por la app o web oficial, software de seguridad móvil que filtre mensajes, y formación (ninguna entidad seria pide datos sensibles por SMS).

## Comparativa

| Técnica | Canal | Objetivo |
|---|---|---|
| **Phishing** | Correo | Masivo |
| **Spear phishing** | Correo (u otros) | Persona o grupo concreto |
| **Whaling** | Correo (u otros) | Altos directivos |
| **Vishing** | Voz / teléfono | Cualquiera |
| **Smishing** | SMS / mensajería | Cualquiera, en el móvil |
| **BEC** | Correo corporativo comprometido o falsificado | Finanzas y RR. HH. ([ver tema](04-suplantacion-de-identidad-bec-y-pretexting.md)) |

Otra variante: el **quishing**, phishing con **códigos QR**.

## Contramedidas

| Técnicas del atacante | Contramedidas |
|---|---|
| Urgencia (actuar sin verificar) | **Formación** y simulaciones |
| Miedo (amenazas) | **Políticas claras** de verificación |
| Confianza (suplantar identidades conocidas) | **Filtros de correo**, **SPF/DKIM/DMARC** |
| Robo de credenciales | **MFA** (mejor si es resistente al phishing, como FIDO2) |

Y el **principio de Zero Trust**: ningún mensaje, usuario o sistema es de confianza por defecto.

## 🎯 Claves para el examen

- **Phishing** = correo masivo; **spear** = dirigido; **whaling** = directivos; **vishing** = voz; **smishing** = SMS.
- Pista para spear phishing: el mensaje usa **datos personales concretos** de la víctima.
- Pista para whaling: la víctima es el **CEO, CFO** u otro alto cargo.
- Defensas: **formación + simulaciones**, **filtrado de correo**, **SPF/DKIM/DMARC**, **MFA**, **verificar por otro canal**.

## ✅ Autoevaluación

1. El director financiero recibe un correo personalizado de un "bufete de abogados" con un adjunto sobre una demanda. ¿Qué técnica es?
2. Un SMS dice que tu paquete está retenido y que pagues 1,99 € en un enlace. ¿Qué técnica es?
3. ¿Qué haces si te llama "tu banco" pidiendo un código que te acaba de llegar por SMS?
4. ¿Qué diferencia al spear phishing del phishing?

<details>
<summary>Respuestas</summary>

1. Whaling (spear phishing dirigido a un alto directivo).
2. Smishing.
3. No darlo nunca; colgar y llamar al número oficial del banco.
4. El spear phishing está dirigido a una persona o grupo concreto y usa información personalizada; el phishing es masivo y genérico.
</details>
