# Prevención y formación en concienciación

> **Objetivo SY0-701 5.6**: implementar prácticas de concienciación en seguridad (*phishing campaigns*, *anomalous behavior recognition*, *user guidance and training*, *reporting and monitoring*).

## La formación: primera línea de defensa

Un firewall puede bloquear tráfico sospechoso, pero **no puede impedir que un usuario pulse un enlace malicioso**. Los usuarios sin formación son el **eslabón más débil**; los formados se convierten en un **sensor más** de la organización.

Estrategia recomendada:

1. **Formación constante**, no una charla al año.
2. **Simulaciones** de campañas de phishing.
3. **Retroalimentación y corrección** inmediatas.

## Campañas de phishing simuladas

**Objetivo**: comprobar si los empleados reconocen y evitan los correos de phishing.

1. **Envío** de correos falsos que imitan ataques reales.
2. **Medición**: quién pulsa el enlace, quién introduce datos y quién lo **reporta**.
3. **Análisis** y formación correctiva para quien cayó (en el momento, sin humillar).

Las métricas útiles a lo largo del tiempo: **tasa de clics** (debería bajar) y **tasa de reportes** (debería subir).

## Indicadores de un correo sospechoso

- **Urgencia**: "¡Actúa ya o perderás el acceso!".
- **Peticiones inusuales**: credenciales, datos bancarios.
- **URLs que no coinciden** con el texto del enlace.
- **Errores** ortográficos o gramaticales.
- **Remitentes dudosos**: `serviciocliente@bancofalso.net`.

## Reconocer comportamientos anómalos

La formación también enseña a detectar comportamientos raros, propios o de otros:

| Tipo | Ejemplo |
|---|---|
| **Arriesgado** (*risky*) | Usar dispositivos no autorizados, saltarse protocolos |
| **Inesperado** (*unexpected*) | Accesos a sistemas en horarios inusuales |
| **Involuntario** (*unintentional*) | Enviar por error un archivo sensible a quien no debía |

## Procedimiento de respuesta ante un phishing

1. **Reportar** el incidente al equipo de seguridad (con un botón de "Reportar phishing" en el correo es más fácil).
2. **Bloquear** el remitente y los enlaces.
3. **Comprobar** si se comprometieron cuentas (y cambiar contraseñas, revocar sesiones).
4. **Educar** al usuario afectado.

Clave: que reportar sea **fácil** y que **no haya castigo** por haber caído. Si la gente tiene miedo, oculta los errores y el incidente crece.

## Contenidos de un programa de concienciación

| Tema | Qué incluye |
|---|---|
| **Phishing e ingeniería social** | Reconocer los desencadenantes, verificar por otro canal |
| **Políticas y manuales** | Uso aceptable, qué información se puede compartir |
| **Contraseñas** | Gestor de contraseñas, MFA, no reutilizar |
| **Medios extraíbles** | No conectar USB desconocidos |
| **Seguridad física** | No dejar pasar a nadie detrás (tailgating), bloquear la pantalla, mesas limpias |
| **Teletrabajo** | Wi-Fi doméstica segura, VPN, entorno de trabajo |
| **Amenazas internas** | Cómo reportar comportamientos sospechosos |
| **Situaciones de riesgo** | Viajes, redes públicas |

### Ciclo de vida del programa

1. **Evaluación** inicial (¿dónde estamos?).
2. **Desarrollo** de contenidos adaptados a cada rol (no es lo mismo finanzas que desarrollo).
3. **Ejecución** (formación, simulacros).
4. **Monitorización y reporte** con métricas.
5. **Mejora** continua: las amenazas cambian y el programa también.

## Resumen de defensas contra la ingeniería social

| Capa | Medidas |
|---|---|
| **Personas** | Formación, simulaciones, cultura de reportar, verificación por otro canal |
| **Procesos** | Doble aprobación de pagos, protocolos de verificación telefónica, gestión de cambios |
| **Tecnología** | Filtros de correo, SPF/DKIM/DMARC, MFA, filtrado DNS/web, EDR |

## 🎯 Claves para el examen

- **Simulación de phishing** = medir y entrenar; el resultado debe llevar a **formación**, no a castigo.
- Comportamientos anómalos: **arriesgado, inesperado, involuntario**.
- La formación debe ser **continua** y **adaptada al rol**.
- Métricas: baja la **tasa de clics**, sube la **tasa de reportes**.

## ✅ Autoevaluación

1. ¿Qué miden las campañas de phishing simuladas?
2. Un empleado envía por error un Excel con datos de clientes a un proveedor equivocado. ¿Qué tipo de comportamiento anómalo es?
3. ¿Por qué no conviene castigar a quien cae en un simulacro?
4. ¿Cuál es el primer paso cuando un usuario sospecha que ha recibido un phishing?

<details>
<summary>Respuestas</summary>

1. Si los empleados reconocen el phishing: quién hace clic, quién introduce datos y quién lo reporta.
2. Involuntario (unintentional).
3. Porque genera miedo y la gente deja de reportar sus errores, lo que retrasa la detección de incidentes reales.
4. Reportarlo al equipo de seguridad.
</details>
