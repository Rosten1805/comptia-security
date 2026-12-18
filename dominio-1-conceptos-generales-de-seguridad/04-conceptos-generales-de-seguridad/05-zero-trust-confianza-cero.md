# Zero Trust (confianza cero)

> **Objetivo SY0-701 1.2** — Resumir los conceptos fundamentales de seguridad.

## Del perímetro a la verificación continua

El modelo tradicional trataba la red corporativa como un castillo: una vez dentro de la muralla, el usuario recibía mucha confianza. La nube, el teletrabajo, los móviles y los servicios distribuidos han debilitado ese perímetro.

**Zero Trust** elimina la confianza implícita basada únicamente en la ubicación de red. Cada solicitud de acceso se evalúa según identidad, dispositivo, recurso, contexto y riesgo.

> Regla mental: **nunca confiar implícitamente; verificar explícitamente** (*never trust, always verify*). Se aplica a usuarios, dispositivos, aplicaciones y transacciones.
>
> 💡 Como un banco en el que **cada puerta** te pide identificación, aunque ya estés dentro.

No significa “bloquearlo todo” ni desconfiar personalmente de los empleados. Significa que la confianza no se hereda por estar conectado a una red interna.

## Tres principios

| Principio | Aplicación |
|---|---|
| **Verificar explícitamente** | Autenticar y autorizar usando toda la información disponible |
| **Usar mínimo privilegio** | Dar acceso limitado, específico y durante el tiempo necesario |
| **Asumir la brecha** | Diseñar como si un atacante ya estuviera dentro y limitar su movimiento |

## Señales para tomar una decisión

La autorización puede considerar:

- Identidad, rol y nivel de privilegio.
- Estado de seguridad y propiedad del dispositivo.
- Ubicación, red y hora.
- Sensibilidad del recurso solicitado.
- Comportamiento habitual y nivel de riesgo.
- Fortaleza y antigüedad de la autenticación.

Ejemplo: una analista accede normalmente desde Madrid con un portátil corporativo. Una solicitud nocturna desde otro país y un dispositivo desconocido puede bloquearse o exigir MFA adicional.

## Plano de control y plano de datos

Zero Trust separa **dónde se decide** de **dónde se aplica**. El temario SY0-701 enumera estos componentes literalmente, así que conviene saberse los nombres en inglés:

### Plano de control (*control plane*): se decide

| Componente | Qué es |
|---|---|
| **Adaptive identity** (identidad adaptativa) | No basta con usuario y contraseña: se valora el contexto (ubicación, dispositivo, hora, comportamiento) y se piden más pruebas si el riesgo sube |
| **Threat scope reduction** (reducción del alcance de la amenaza) | Limitar a qué puede llegar un usuario o un atacante: mínimo privilegio y microsegmentación |
| **Policy-driven access control** (control de acceso basado en políticas) | Las reglas no son fijas; se adaptan según roles, riesgo y contexto |
| **Policy Engine (PE)** (motor de políticas) | **Decide**: permitir, denegar o revocar |
| **Policy Administrator (PA)** (administrador de políticas) | **Ejecuta la decisión del PE**: establece o corta la sesión enviando órdenes al PEP (genera tokens/credenciales de sesión) |

> PE + PA juntos forman el **PDP** (*Policy Decision Point*) en el modelo NIST SP 800-207. El curso lo llama "PAP"; en el examen verás **Policy Administrator**.

### Plano de datos (*data plane*): se aplica

| Componente | Qué es |
|---|---|
| **Subject/System** (sujeto/sistema) | Quien solicita acceso: persona, dispositivo, aplicación |
| **Policy Enforcement Point (PEP)** (punto de aplicación) | El "portero": intercepta la solicitud y abre o cierra la conexión según le indique el PA |
| **Implicit trust zones** (zonas de confianza implícita) | Zona detrás del PEP donde ya se ha verificado el acceso; cuanto más pequeña, mejor |

### Flujo simplificado

1. El **sujeto** solicita acceso a un recurso.
2. El **PEP** intercepta la solicitud y la pasa al plano de control.
3. El **PE** evalúa políticas y señales (IAM, estado del dispositivo, threat intel, logs) y **decide**.
4. El **PA** comunica la decisión al PEP y crea o deniega la sesión.
5. El **PEP** permite o bloquea el tráfico. La sesión se sigue vigilando: si el riesgo cambia, se revoca.

## Controles habituales

- MFA y autenticación adaptativa.
- Mínimo privilegio y acceso justo a tiempo.
- Microsegmentación para reducir el movimiento lateral.
- Comprobación continua del estado del dispositivo.
- Cifrado de comunicaciones.
- Registro y análisis centralizado de la actividad.
- Identidades específicas para usuarios, aplicaciones y cargas de trabajo.

## Ejemplo: Wi-Fi corporativo

En una red tradicional, conectarse al Wi-Fi puede permitir ver carpetas e impresoras. En Zero Trust, la conexión por sí sola no concede acceso:

1. Se autentica al usuario.
2. Se valida el dispositivo.
3. Se evalúa el contexto.
4. Se autoriza únicamente el recurso necesario.
5. Se registra y supervisa la sesión.

## Implantación progresiva

1. Identificar datos, recursos y flujos críticos.
2. Conocer usuarios, dispositivos y dependencias.
3. Diseñar políticas basadas en riesgo.
4. Aplicarlas inicialmente a un alcance controlado.
5. Medir, supervisar y ajustar continuamente.

Zero Trust es una **arquitectura y estrategia**, no un único producto que se compra y activa.

## 🎯 Claves para el examen

- Estar “dentro” de la red no equivale a estar autorizado.
- **PE decide → PA comunica/gestiona la sesión → PEP aplica.**
- Plano de control: *adaptive identity*, *threat scope reduction*, *policy-driven access control*, *Policy Administrator*, *Policy Engine*.
- Plano de datos: *implicit trust zones*, *subject/system*, *Policy Enforcement Point*.
- Microsegmentación limita el movimiento lateral y el radio de impacto.
- La verificación puede ser continua, no solo al iniciar sesión.
- Zero Trust combina identidad, estado del dispositivo, contexto, mínimo privilegio y monitorización.

## ✅ Autoevaluación

1. ¿Por qué una VPN no basta por sí sola para implementar Zero Trust?
2. ¿Qué componente ejecuta una decisión de permitir o denegar?
3. ¿Qué control reduce el movimiento lateral de un atacante?
4. ¿Qué componente del plano de control toma la decisión de acceso?
5. Un sistema pide MFA extra porque el usuario se conecta desde otro país a las 3:00. ¿Qué concepto es?

<details>
<summary>Respuestas</summary>

1. Porque entrar por la VPN no debe generar confianza implícita; aún hay que evaluar identidad, dispositivo, contexto y recurso.
2. El punto de aplicación de políticas (PEP).
3. La microsegmentación (*threat scope reduction*).
4. El Policy Engine (PE).
5. Identidad adaptativa (*adaptive identity*).
</details>
