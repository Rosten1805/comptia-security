# Análisis de brecha

> **Objetivo SY0-701 1.2** — Resumir los conceptos fundamentales de seguridad.

## Qué es

Un **análisis de brecha** (*gap analysis*) compara el estado actual con un estado deseado y determina qué falta para pasar de uno a otro.

```text
Estado actual  ── brecha ──>  Estado deseado
                        └──>  plan de acción
```

El estado deseado puede proceder de una política interna, un requisito legal (GDPR), un estándar (NIST, ISO 27001), una arquitectura objetivo o una buena práctica como mínimo privilegio.

Aplicado a la autorización, responde a cuatro preguntas: ¿quién **tiene** acceso?, ¿quién **debería** tenerlo?, ¿qué controles hay?, ¿qué falta para cumplir la política?

Metáfora: una orilla es la situación actual y la otra el objetivo. El análisis mide el río; el plan de remediación diseña el puente.

## Preguntas que responde

- ¿Qué controles existen y funcionan hoy?
- ¿Qué exige la situación objetivo?
- ¿Qué controles faltan o son insuficientes?
- ¿Qué personas, procesos y tecnologías se ven afectados?
- ¿Qué acciones, responsables, recursos y plazos cerrarán la brecha?

## Proceso paso a paso

### 1. Definir el alcance

Delimitar sistemas, datos, ubicaciones, procesos y requisitos. Un alcance como “toda la seguridad” no permite obtener conclusiones accionables.

### 2. Documentar el estado actual

Recoger evidencias: configuraciones, inventarios, entrevistas, políticas, permisos, diagramas, registros y resultados de pruebas.

### 3. Establecer el estado deseado

Convertir los requisitos en criterios concretos y medibles. Por ejemplo: “toda cuenta administrativa usa MFA resistente al phishing”.

### 4. Identificar y medir las brechas

Comparar requisito por requisito. No basta con afirmar “falta seguridad”; hay que describir la diferencia y su evidencia.

### 5. Priorizar

Considerar probabilidad, impacto, criticidad del activo, cumplimiento, dependencias, coste y esfuerzo. Las brechas de mayor riesgo suelen tratarse primero.

### 6. Crear el plan de acción

Para cada acción se asignan propietario, fecha, recursos, prioridad y criterio de cierre. Después se vuelve a evaluar para comprobar que la mejora funciona.

## Brechas técnicas y organizativas

| Tipo | Ejemplos |
|---|---|
| **Técnica** | No existe MFA, el sistema no soporta OAuth, faltan logs o segmentación |
| **Proceso/organizativa** | No se revisan permisos, no hay procedimiento de baja, faltan responsables o formación |

Una compra tecnológica no corrige por sí sola una brecha de proceso. El análisis debe cubrir personas, procesos y tecnología.

## Ejemplo aplicado a la autorización

| Elemento | Situación |
|---|---|
| **Estado actual** | Todos los empleados acceden a todos los archivos; no hay logs ni revisiones |
| **Estado deseado** | RBAC, mínimo privilegio, actividad registrada y revisión trimestral |
| **Brechas** | Permisos universales, falta de roles, ausencia de contabilidad y recertificación |
| **Acciones** | Inventariar accesos, diseñar matriz de roles, implantar IAM, activar logs y revisar permisos |
| **Criterio de cierre** | 100 % de cuentas vinculadas a un rol aprobado; accesos sensibles registrados y revisados |

Otro ejemplo: la organización desea ABAC, pero solo posee ACL estáticas. La brecha incluye tecnología compatible, atributos fiables, políticas, integración y capacitación.

## Análisis de brecha vs. evaluación de riesgos

| Análisis | Enfoque principal |
|---|---|
| **Brecha** | Diferencia entre lo que existe y lo que debería existir |
| **Riesgos** | Probabilidad e impacto de que una amenaza explote una vulnerabilidad |

Se complementan: el análisis de brecha descubre carencias y la evaluación de riesgos ayuda a priorizarlas.

## Proyecto práctico resuelto: seguridad integral

El curso propone analizar tres escenarios aplicando **todos** los conceptos de la sección. Esta es una posible solución.

### 1. Oficina remota con acceso VPN al servidor de archivos

| Aspecto | Propuesta |
|---|---|
| Activo y riesgo (CIA) | Archivos internos → **C** (robo de credenciales VPN da acceso a todo) |
| Control propuesto | Técnico: VPN con MFA y comprobación del estado del equipo |
| Autenticación | Contraseña (sabes) + app de autenticación o token (tienes) |
| Autorización | RBAC por departamento sobre las carpetas compartidas |
| No repudio | Cuentas individuales (nada de usuarios compartidos) + logs firmados |
| Integridad | Control de versiones y hashes en documentos críticos |
| Disponibilidad | Segundo concentrador VPN y backups del servidor de archivos |
| Contabilidad | Registrar conexiones VPN (usuario, IP, hora) y accesos a archivos → SIEM |
| Zero Trust | Estar en la VPN no da acceso a todo: acceso por aplicación y microsegmentación |
| Brecha detectada | VPN con solo contraseña y acceso completo a la red interna |
| Mejora | MFA + ZTNA/segmentación + revisión trimestral de permisos |

### 2. Aplicación web crítica para clientes

| Aspecto | Propuesta |
|---|---|
| Activo y riesgo (CIA) | Datos de clientes y servicio → **C** (fuga) y **A** (caída) |
| Control propuesto | Técnico: WAF, TLS, protección DDoS |
| Autenticación | MFA para clientes y administradores; certificados entre servicios |
| Autorización | RBAC (cliente, soporte, admin) + ABAC para operaciones sensibles |
| No repudio | Firma digital de transacciones y confirmaciones |
| Integridad | Validación de entradas, hashes, firma del código desplegado |
| Disponibilidad | Balanceador de carga, varias zonas, CDN, backups probados |
| Contabilidad | Logs de inicios de sesión, cambios de datos y acciones de admin |
| Zero Trust | Cada llamada a la API se autentica y autoriza; nada se confía por venir de la red interna |
| Brecha detectada | Un solo servidor y sin MFA para administradores |
| Mejora | Alta disponibilidad + MFA obligatorio para administración |

### 3. Endpoint móvil corporativo con datos sensibles

| Aspecto | Propuesta |
|---|---|
| Activo y riesgo (CIA) | Datos en el dispositivo → **C** (pérdida o robo del móvil) |
| Control propuesto | Técnico: MDM con cifrado y borrado remoto |
| Autenticación | Biometría (eres) + el propio dispositivo registrado (tienes) |
| Autorización | ABAC: acceso solo si el dispositivo cumple la política y según ubicación |
| No repudio | Certificado de dispositivo + cuenta individual |
| Integridad | Solo apps firmadas desde la tienda corporativa |
| Disponibilidad | Sincronización con la nube y backup automático |
| Contabilidad | Registro de accesos a datos corporativos desde el MDM |
| Zero Trust | Verificación continua del estado del dispositivo (parches, sin jailbreak) |
| Brecha detectada | Móviles personales sin gestionar accediendo al correo corporativo |
| Mejora | Inscripción obligatoria en MDM y separación de datos personales y corporativos |

## 🎯 Claves para el examen

- **Actual vs. deseado** es la señal inequívoca de un análisis de brecha.
- Identificar la brecha no es suficiente: debe convertirse en un plan medible con responsables y fechas.
- El estado deseado debe basarse en requisitos definidos, no en una impresión subjetiva.
- Las evidencias validan el estado actual; una reevaluación valida el cierre.
- La priorización basada en riesgo evita tratar todas las brechas como equivalentes.

## ✅ Autoevaluación

1. ¿Cuál es la diferencia entre una brecha y un riesgo?
2. ¿Qué debe definirse antes de recopilar evidencias?
3. Una empresa instala IAM, pero nunca revisa los roles. ¿La brecha está totalmente cerrada?

<details>
<summary>Respuestas</summary>

1. La brecha es la diferencia entre estado actual y deseado; el riesgo estima probabilidad e impacto de un evento adverso.
2. El alcance y los criterios del estado deseado.
3. No. Sigue existiendo una brecha de proceso y gobernanza.
</details>
