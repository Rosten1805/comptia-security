# Gestión de la configuración y del cambio

> **Objetivo SY0-701 2.5**: técnicas de mitigación (*configuration enforcement*). La gestión del cambio se amplía en el objetivo **1.3**.

## Aplicación de la configuración (*configuration enforcement*)

El proceso de **establecer y mantener configuraciones predeterminadas y seguras** en sistemas, dispositivos de red y software, siguiendo las políticas de seguridad de la organización.

Ejemplo: configurar un firewall para permitir **solo el tráfico esencial** y bloquear todo lo demás.

No basta con configurar bien una vez: hay que **mantener** esa configuración y **detectar desviaciones** (*configuration drift*), porque con el tiempo alguien cambia algo "solo un momento" y se queda así.

### Herramientas

- **Líneas base** (*baselines*) y plantillas seguras (por ejemplo, **CIS Benchmarks**).
- **GPO** (políticas de grupo) en Windows para imponer la configuración en todos los equipos.
- **MDM** para móviles.
- **Infraestructura como código** y herramientas de gestión de la configuración (Ansible, Puppet) que corrigen las desviaciones automáticamente.
- **Escáneres** de cumplimiento que comparan cada equipo con la línea base.

### Impacto de una mala configuración

- **Puertos abiertos** sin autorización (21 FTP, 80 HTTP, **3389 RDP**) que permiten accesos indebidos.
- **Interrupciones** del servicio.
- Facilitar **ataques de red** o **exfiltración** de datos.

Ejemplo: un técnico abre el puerto de **escritorio remoto (RDP)** sin autorización y expone el servidor a ataques de fuerza bruta.

## Gestión del cambio (*change management*)

Proceso que garantiza que **ningún cambio se hace sin planificación, evaluación y aprobación**.

### Elementos de una buena solicitud de cambio

| Elemento | Qué incluye |
|---|---|
| **Justificación** | Por qué es necesario el cambio |
| **Análisis de impacto** | Qué consecuencias puede tener en los sistemas (y en la seguridad) |
| **Plan de implementación** | Cómo, cuándo (ventana de mantenimiento) y quién lo hará |
| **Plan de vuelta atrás** (*backout / rollback*) | Cómo restaurar el sistema si algo falla |
| **Pruebas** | Verificar el cambio en un entorno controlado antes de aplicarlo |
| **Aprobación** | Normalmente por un comité de cambios (**CAB**, *Change Advisory Board*) |
| **Documentación** | Registrar qué se cambió, cuándo y por quién |

Un buen proceso incluye **todos** estos elementos para garantizar la seguridad y la estabilidad.

### Por qué es un control de seguridad

- Evita **cambios no autorizados** (como el técnico que abre RDP por su cuenta).
- Permite **saber qué cambió** cuando algo falla o hay un incidente.
- Reduce el riesgo de que un cambio **rompa** un control de seguridad.
- Dificulta que un **interno malicioso** introduzca algo (por ejemplo, una bomba lógica) sin que nadie lo revise.

## 🎯 Claves para el examen

- **Configuration enforcement** = imponer y **mantener** la configuración segura (baselines, GPO, MDM) y corregir las desviaciones.
- **Gestión del cambio**: justificación, **análisis de impacto**, plan, **pruebas**, **plan de vuelta atrás**, aprobación (CAB), documentación.
- Un cambio sin aprobar, aunque sea "pequeño", es un riesgo de seguridad.

## ✅ Autoevaluación

1. Un administrador abre el puerto 3389 en el firewall "para probar algo" y se olvida de cerrarlo. ¿Qué proceso habría evitado el problema?
2. ¿Qué elemento de la gestión del cambio permite recuperarse si el cambio falla?
3. ¿Qué es la desviación de la configuración (*configuration drift*)?

<details>
<summary>Respuestas</summary>

1. La gestión del cambio (y la aplicación de la configuración, que habría detectado la desviación).
2. El plan de vuelta atrás (backout/rollback).
3. Que con el tiempo la configuración real de los sistemas se aleje de la línea base segura por cambios no controlados.
</details>
