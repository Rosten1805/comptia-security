# No repudio

> **Objetivo SY0-701 1.2** — Resumir los conceptos fundamentales de seguridad.

## Qué significa

El **no repudio** aporta evidencias para que una persona o sistema no pueda negar de forma creíble haber realizado una acción, como enviar un mensaje, aprobar una operación o firmar un documento.

Metáfora: se parece a una carta certificada con acuse de recibo. Quedan pruebas del envío y de la recepción.

El no repudio combina varias garantías:

| Garantía | Pregunta que responde |
|---|---|
| **Autenticidad** | ¿Quién originó la acción? |
| **Integridad** | ¿El contenido permanece igual? |
| **Trazabilidad** | ¿Qué ocurrió, cuándo y desde dónde? |
| **Responsabilidad** | ¿A quién se atribuye la acción? |

## La herramienta principal: firma digital

Una firma digital no es una imagen de una firma manuscrita. Es un mecanismo criptográfico:

1. El emisor calcula el **hash** del mensaje.
2. Firma ese hash usando su **clave privada**.
3. Envía el mensaje junto con la firma.
4. El receptor verifica la firma con la **clave pública** del emisor.
5. El receptor calcula de nuevo el hash del mensaje y compara los resultados.

Si la comprobación es correcta, se obtiene evidencia de que el titular de la clave privada firmó el contenido y de que este no cambió después.

> La clave privada debe permanecer bajo el control exclusivo de su titular. Si se comparte o roba, la atribución deja de ser fiable.

## Qué aporta cada mecanismo

| Mecanismo | Integridad | Autenticidad | Confidencialidad | No repudio |
|---|:---:|:---:|:---:|:---:|
| Hash sin clave | Sí | No | No | No |
| Cifrado de datos | No necesariamente | No necesariamente | Sí | No |
| MAC/HMAC con secreto compartido | Sí | Sí, entre quienes comparten la clave | No | No: cualquiera con el secreto pudo generarlo |
| Firma digital | Sí | Sí | No por sí sola | Sí, si las claves e identidades están bien gestionadas |

Para obtener también confidencialidad, el mensaje debe cifrarse mediante un proceso adicional.

## Evidencias complementarias

La firma digital es la respuesta típica de examen, pero el no repudio se fortalece con:

- Certificados digitales que vinculan una identidad con una clave pública.
- Sellos de tiempo confiables.
- Registros de auditoría protegidos contra modificaciones.
- Identidades individuales y autenticación multifactor.
- Recibos, confirmaciones y cadenas de custodia.

Los logs ordinarios proporcionan **accountability**, pero por sí solos pueden no ser suficientes para no repudio si un administrador puede alterarlos o si varias personas comparten una cuenta.

## Casos de uso

- Firma de contratos y documentos oficiales.
- Aprobación de transferencias o compras.
- Firma de código y actualizaciones de software.
- Correo electrónico firmado.
- Registro de acciones administrativas sensibles.

Ejemplos:

- Si Ana firma digitalmente una orden de compra, la organización puede comprobar quién la aprobó y que el importe no se modificó después.
- La confirmación de una compra online firmada por la tienda impide que esta diga "nosotros no enviamos eso".
- Una app de seguro de coche que se activa con tu huella registra cómo conduces: no puedes negar que eras tú.

> 💡 La firma digital es como una cámara de seguridad invisible que siempre graba: aunque alguien lo niegue, la prueba existe.

## Relación con CIA y AAA

El no repudio no es una letra de CIA, pero complementa especialmente la **integridad**. También necesita una autenticación sólida y una contabilidad fiable para atribuir acciones a identidades concretas.

## 🎯 Claves para el examen

- **Firma digital → integridad + autenticidad + no repudio.**
- **Cifrado → confidencialidad.** Firmar no oculta el contenido.
- Un hash solo indica si los datos cambiaron; no identifica por sí mismo a quien lo creó.
- Las cuentas compartidas debilitan la trazabilidad y el no repudio.
- El remitente firma con su **clave privada** y el receptor verifica con la **clave pública del remitente**.

## ✅ Autoevaluación

1. ¿Por qué un hash sin firma no proporciona no repudio?
2. ¿Con qué clave se crea una firma digital?
3. ¿Una firma digital mantiene secreto el mensaje?

<details>
<summary>Respuestas</summary>

1. Porque cualquiera puede calcularlo y no vincula el contenido con una identidad.
2. Con la clave privada del firmante.
3. No. Para conseguir confidencialidad hace falta cifrarlo por separado.
</details>
