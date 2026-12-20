# Suplantación de identidad, BEC y pretexting

> **Objetivo SY0-701 2.2**: ingeniería social (*impersonation*, *business email compromise*, *pretexting*). SPF, DKIM y DMARC se amplían en **4.5**.

## Parte 1: suplantación de identidad (*impersonation*)

El atacante **se hace pasar por otra persona o entidad** para manipular, engañar o robar información. Se basa en explotar la **confianza**.

> 💡 Alguien se viste de médico en un hospital, usa la jerga y actúa con seguridad. Mucha gente le creerá sin pedirle credenciales.

### Variantes

| Tipo | Qué hace | Ejemplo |
|---|---|---|
| **Suplantación directa** | Se hace pasar por una **persona** (compañero, jefe, soporte técnico) | Llama a una empleada "desde TI" y le pide sus credenciales para "arreglar su equipo" |
| **Suplantación de marca** | Imita a una **empresa** (logo, diseño, lenguaje) | Correo "del banco" con enlace a una web clonada ([ver tema](06-suplantacion-de-marca-y-typosquatting.md)) |
| **Typosquatting** | Registra **dominios con errores** de escritura | `suprmercado.com` en lugar de `supermercado.com` |
| **Watering hole** | Infecta una **web que frecuentan** las víctimas | Un foro técnico comprometido descarga un keylogger ([ver tema](05-watering-hole.md)) |

### Mitigación

- Formación y concienciación continua.
- **MFA**: reduce el impacto si roban credenciales.
- **Monitorización** y análisis de comportamiento para detectar accesos inusuales.
- Registrar y vigilar **dominios parecidos** al de la empresa.
- **Pasarelas de correo seguras** que detecten phishing.
- Simulacros y ejercicios de respuesta a incidentes.

Todo ello en **capas**: tecnología + formación del personal.

## Parte 2: BEC (*Business Email Compromise*)

El atacante **se infiltra en una cuenta de correo corporativa o la imita** para engañar a empleados, socios o clientes. El objetivo suele ser **conseguir transferencias de dinero** o información sensible. Afecta sobre todo a **finanzas y RR. HH.**

Es uno de los fraudes que más dinero cuesta a las empresas, y a menudo **no lleva malware**: es solo un correo convincente.

### Spoofing frente a hijacking

| | **Spoofing** (falsificación) | **Hijacking** (secuestro de cuenta) |
|---|---|---|
| ¿Tiene acceso a la cuenta? | **No** | **Sí** |
| Cómo lo hace | Falsifica la dirección del remitente o usa un dominio parecido para que el correo **parezca** legítimo | Ha robado las credenciales y envía desde la **cuenta real** |
| Ejemplo | Correo de `contabilidad@tufírma.com` (con una tilde falsa) pidiendo una transferencia urgente a una "nueva cuenta" | Un empleado cae en un phishing; desde su cuenta real, el atacante pide a sus compañeros transferencias o archivos |
| Detección | SPF/DKIM/DMARC, revisar el dominio | Más difícil: el correo es auténtico. MFA y detección de anomalías |

### Métodos típicos

- Ingeniería social muy elaborada.
- **Correos personalizados sin malware** (pasan los filtros antivirus).
- Enlaces a webs idénticas a las originales.
- **Urgencia** en transferencias o datos confidenciales.
- Cambios de **datos bancarios** de un proveedor ("hemos cambiado de banco, pagad a esta cuenta").
- Pedir a RR. HH. la lista de empleados y sus cuentas "para actualizar la nómina".

### Prevención técnica: autenticación del correo

| Protocolo | Qué hace |
|---|---|
| **SPF** (*Sender Policy Framework*) | Registro DNS que lista **qué servidores pueden enviar** correo en nombre del dominio |
| **DKIM** (*DomainKeys Identified Mail*) | **Firma criptográfica** del correo; demuestra que no se alteró y que viene del dominio |
| **DMARC** | **Política** que combina SPF y DKIM: dice qué hacer si fallan (nada, cuarentena o rechazar) y envía informes |

### Buenas prácticas para empleados

- Revisar **el dominio y la ortografía** del remitente (letras cambiadas, caracteres extraños).
- No pulsar enlaces de correos sospechosos.
- **Verificar por otro canal** cualquier petición de dinero o datos (llamar a un número conocido, no al del correo).
- Procedimiento de **doble aprobación** para pagos y cambios de cuenta bancaria.
- Formación periódica.

## Parte 3: pretexting

El atacante **inventa un escenario o una historia convincente** (el "pretexto") para ganarse la confianza de la víctima y obtener información o acceso.

### Características

- Se hace pasar por una figura legítima o de confianza.
- Usa una **narrativa verosímil y bien estructurada**.
- Apela a la urgencia, la autoridad o la necesidad de colaborar.
- Suele incluir **datos reales parciales** para resultar creíble (obtenidos por OSINT).

### Ejemplos

- **El proveedor de tóner**: alguien llama a una oficina como representante de una empresa de suministros: "Tenemos un problema con el pedido de tóner, ¿me confirma el modelo de impresora?". El dato parece inocente, pero sirve para preparar un ataque dirigido.
- **El banco**: el atacante dice ser del banco y avisa de movimientos sospechosos en la cuenta de la empresa; pide "verificar unos datos para detener el fraude". Con ellos accede a cuentas reales o prepara un spear phishing.

### Pretexting frente a suplantación

| Pretexting | Suplantación (*impersonation*) |
|---|---|
| Se **inventa un escenario** (una historia) | Se **adopta la identidad** de otra persona |
| Interacción prolongada y manipuladora | Puede ser rápida (usar credenciales robadas) |
| Requiere construir una narrativa | Usa acceso directo o credenciales falsas |

En la práctica van juntas: el atacante suplanta a alguien **y** cuenta una historia.

### Prevención

- **Formación continua**: identificar peticiones sospechosas aunque parezcan legítimas.
- **Protocolo de verificación**: ante una llamada inesperada, colgar y llamar al número oficial.
- **Limitar la información**: no compartir nada que la política no autorice.
- **Canal claro para reportar** intentos sospechosos.

## 🎯 Claves para el examen

- **BEC** = fraude por correo corporativo, normalmente para **transferencias**, a menudo **sin malware**.
- **Spoofing** = falsifica el remitente (sin acceso); **hijacking** = usa la cuenta real (con acceso).
- **SPF** = qué servidores pueden enviar; **DKIM** = firma; **DMARC** = política y avisos.
- **Pretexting** = **historia inventada**. **Impersonation** = **hacerse pasar por alguien**.
- Defensa común: **verificar por un canal independiente**.

## ✅ Autoevaluación

1. Un proveedor "habitual" envía un correo desde su cuenta real diciendo que ha cambiado de banco. Resulta que su cuenta estaba comprometida. ¿Es spoofing o hijacking?
2. ¿Qué protocolo permite al dominio receptor rechazar correos que fallan SPF y DKIM?
3. Alguien llama diciendo que hace una encuesta de satisfacción del departamento de TI y pregunta qué antivirus usáis. ¿Qué técnica es?
4. ¿Qué control de proceso evita que un BEC termine en una transferencia fraudulenta?

<details>
<summary>Respuestas</summary>

1. Hijacking (secuestro de cuenta): el atacante usa la cuenta real.
2. DMARC.
3. Pretexting (una historia inventada para obtener información).
4. Verificar los cambios bancarios y los pagos por otro canal (llamada a un número conocido) y exigir doble aprobación.
</details>
