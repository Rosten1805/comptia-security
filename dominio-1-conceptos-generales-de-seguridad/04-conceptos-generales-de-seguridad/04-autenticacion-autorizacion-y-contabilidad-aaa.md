# Autenticación, autorización y contabilidad (AAA)

> **Objetivo SY0-701 1.2** — Resumir los conceptos fundamentales de seguridad.

AAA estructura el control de acceso en tres preguntas y en este orden:

1. **Autenticación:** ¿quién eres?
2. **Autorización:** ¿qué puedes hacer?
3. **Contabilidad (*accounting*):** ¿qué hiciste?

> En algunos materiales, la tercera A se traduce como **auditoría**. En el modelo AAA significa *accounting*: registrar y atribuir la actividad para poder auditarla.

## Autenticación: demostrar la identidad

La autenticación verifica una identidad antes de permitir el acceso.

| Factor | Definición | Ejemplos |
|---|---|---|
| Algo que **sabes** | Conocimiento | Contraseña, PIN |
| Algo que **tienes** | Posesión | Tarjeta inteligente, token, teléfono |
| Algo que **eres** | Biometría física | Huella, rostro, iris |
| Algo que **haces** | Biometría conductual | Forma de escribir o caminar |
| Algún lugar donde **estás** | Ubicación | Red corporativa, geolocalización |

> 📝 El curso presenta 5 factores. En el temario de SY0-701 aparecen como factores **algo que sabes, algo que tienes, algo que eres y algún lugar donde estás**; el comportamiento (*algo que haces*) suele tratarse como biometría conductual.

La **autenticación multifactor (MFA)** usa factores de categorías diferentes. Contraseña + PIN no es MFA: ambos son “algo que sabes”. Si un factor se compromete, el otro sigue protegiendo.

> 💡 La autenticación es el portero de una fiesta privada: solo pasa quien está en la lista. Es el primer "brazo" de la confidencialidad.

### Autenticar personas y sistemas

El objetivo 1.2 distingue ambos casos:

| Qué se autentica | Cómo | Ejemplo |
|---|---|---|
| **Personas** | Factores anteriores, MFA, SSO | Empleado con contraseña + app de autenticación |
| **Sistemas/dispositivos** | Certificados digitales, 802.1X, claves de API | Un portátil corporativo se autentica en la red con su certificado antes de conectarse |

Los servidores AAA centralizan este proceso; los protocolos típicos son **RADIUS** y **TACACS+** (se ven en el Dominio 4).

## Autorización: decidir los permisos

La autorización ocurre después de autenticar al sujeto y determina a qué objetos puede acceder y qué operaciones puede realizar.

Principios esenciales:

- **Mínimo privilegio:** conceder solo los permisos necesarios.
- **Necesidad de saber:** acceder solo a la información requerida para la tarea.
- **Separación de funciones:** repartir una operación sensible entre varias personas.
- **Denegación por defecto:** si no existe permiso explícito, se rechaza el acceso.

### Modelos de control de acceso

| Modelo | Quién o qué decide | Ejemplo |
|---|---|---|
| **DAC** (*Discretionary Access Control*) | El propietario del recurso | El creador de un archivo concede lectura a otra persona |
| **MAC** (*Mandatory Access Control*) | Etiquetas y reglas centrales | “Secreto” requiere una habilitación equivalente |
| **RBAC** (*Role-Based Access Control*) | El rol laboral | El rol RR. HH. accede a expedientes de empleados |
| **ABAC** (*Attribute-Based Access Control*) | Atributos del sujeto, objeto y entorno | Finanzas + equipo administrado + horario laboral |

Las **ACL** especifican qué sujetos pueden realizar qué acciones sobre un recurso. Los grupos, roles y plataformas IAM permiten administrar estos permisos a escala.

### Riesgos de autorización

- **Acumulación de privilegios (*privilege creep*):** se conservan permisos de puestos anteriores.
- Cuentas de contratistas que no caducan.
- Permisos excesivos o grupos mal configurados.
- Falta de revisión cuando una persona cambia de función o abandona la empresa.

Se mitigan mediante recertificaciones periódicas, accesos temporales, procesos de alta/cambio/baja e IAM centralizado.

## Contabilidad: registrar la actividad

La contabilidad crea una pista cronológica que permite investigar incidentes y atribuir acciones.

> 💡 En una fiesta exclusiva: la invitación es la autenticación, la pulsera que limita las zonas es la autorización y las cámaras que graban todo son la contabilidad.

Para qué sirve:

- **Pista de auditoría:** registro cronológico de eventos.
- **Cumplimiento normativo:** GDPR, entre otras, exige conservar registros de acceso.
- **Análisis forense:** reconstruir los pasos de un atacante o de un error interno.
- **Optimización de recursos:** saber quién usa qué, cómo y cuándo.
- **Responsabilidad:** la gente se comporta mejor si sabe que hay supervisión.

Un registro útil puede incluir:

- Identidad del usuario o servicio.
- Inicio y fin de sesión.
- Fecha, hora y zona horaria.
- Dirección IP, dispositivo y ubicación.
- Recurso y acción solicitados.
- Resultado: permitido, denegado, error o cambio realizado.

| Herramienta | Función |
|---|---|
| **Servidor Syslog** | Centraliza los registros de muchos dispositivos |
| **SIEM** (*Security Information and Event Management*) | Correlaciona y analiza los logs en tiempo real y genera alertas |
| **Wireshark** | Captura y analiza el tráfico de red |
| **Logs del sistema** | Windows (Visor de eventos, sobre todo el registro de *Seguridad*) y Linux (`/var/log`) |

Ejemplo: el SIEM alerta de que un empleado intentó abrir un archivo confidencial a las 3:00 desde una red externa; gracias a los registros se responde rápido.

Los logs deben sincronizar el tiempo (NTP), limitar el acceso, protegerse contra alteraciones y conservarse según la política.

> 💡 "No existe seguridad sin visibilidad."

## Ejemplo completo

Carlos inicia sesión a las 08:00 con contraseña y token (**autenticación**). Su rol le permite leer el plan estratégico, pero no borrarlo (**autorización**). El sistema registra identidad, hora, IP, archivo y acción (**contabilidad**).

| Si falla... | Consecuencia |
|---|---|
| Autenticación | Un impostor puede usar una identidad ajena |
| Autorización | Un usuario válido obtiene permisos indebidos |
| Contabilidad | No existe visibilidad ni trazabilidad suficiente |

## 🎯 Claves para el examen

- Autenticación **primero**; autorización **después**.
- MFA exige al menos **dos tipos de factor**, no solo dos credenciales.
- **RBAC = rol**; **ABAC = múltiples atributos y contexto**; **DAC = propietario**; **MAC = etiquetas obligatorias**.
- Accounting no significa dinero: significa **logs, trazabilidad y responsabilidad**.
- “¿Quién hizo qué y cuándo?” apunta a contabilidad.
- Autenticar un **dispositivo** (no una persona) → certificados / 802.1X.

## ✅ Autoevaluación

1. ¿Contraseña + pregunta secreta es MFA?
2. ¿Qué modelo concede permisos según el puesto de trabajo?
3. ¿Qué A permite saber desde qué IP se eliminó un archivo?
4. ¿Qué principio limita los permisos a lo estrictamente necesario?

<details>
<summary>Respuestas</summary>

1. No; ambas son factores de conocimiento.
2. RBAC.
3. Contabilidad (*accounting*).
4. Mínimo privilegio.
</details>
