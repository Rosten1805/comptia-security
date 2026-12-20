# Supervisión activa

> **Objetivo SY0-701 2.5**: técnicas de mitigación (*monitoring*). Las herramientas se amplían en el dominio 4 (4.4, 4.5).

## Qué es

El **examen continuo y activo** del estado de los sistemas, las aplicaciones y el tráfico de red, para garantizar que todo funcione **correctamente y de forma segura**.

> 💡 Como tener cámaras y sensores en un edificio: ves qué pasa en cada rincón, detectas problemas y actúas antes de que el daño sea mayor.

## Qué se supervisa

- **Tráfico de red** (entrante y saliente).
- **Actividad de los usuarios**.
- **Estado de sistemas y aplicaciones**.

**Objetivo**: detectar anomalías, fallos de seguridad y cuellos de botella de rendimiento.

## Herramientas

| Herramienta | Qué hace | Ejemplo |
|---|---|---|
| **SIEM** (*Security Information and Event Management*) | **Centraliza y correlaciona los logs** de muchas fuentes, detecta patrones anómalos, genera alertas y ayuda a responder | Detecta que un usuario inicia sesión a la vez en varios servidores desde ubicaciones distintas |
| **DLP** (*Data Loss Prevention*) | **Inspecciona** correos, archivos y transferencias y **bloquea la fuga** de información sensible | Alguien intenta enviar fuera de la empresa una hoja con datos financieros clasificados y la DLP lo bloquea |
| **IDS** (*Intrusion Detection System*) | **Detecta** tráfico sospechoso y **alerta** | |
| **IPS** (*Intrusion Prevention System*) | Además de alertar, **bloquea** automáticamente | Un atacante intenta explotar una vulnerabilidad conocida y el IPS corta la conexión |
| **Firewall** | Controla el flujo entre redes según políticas | De **red** (protege la infraestructura) y de **host** (protege cada equipo) |
| **EDR / XDR** | Supervisa el comportamiento en los endpoints y responde (aislar el equipo, matar procesos) | |

**IDS vs. IPS**: el IDS es **pasivo** (vigila y avisa); el IPS es **activo** e **inline** (está en el camino del tráfico y puede bloquear). Un IPS mal ajustado puede bloquear tráfico legítimo (falsos positivos).

## Por qué la supervisión debe ser continua

- **Detectar comportamientos anómalos** a tiempo.
- **Identificar fallos** antes de que interrumpan el servicio.
- **Mejorar el rendimiento**.
- **Responder rápido** a los incidentes.

Ejemplo: la red va lenta. La monitorización muestra que un servidor consume todo el ancho de banda, por una mala configuración o por un ataque.

### Base de referencia (*baseline*)

Para saber qué es "anómalo", primero hay que saber qué es **normal**: tráfico habitual, horarios, volúmenes. Las alertas se disparan por desviaciones respecto a esa línea base.

## 🎯 Claves para el examen

- **SIEM** = centralizar y **correlacionar logs**, alertas.
- **DLP** = impedir la **fuga de datos**.
- **IDS** detecta y alerta; **IPS** detecta y **bloquea**.
- La supervisión debe ser **continua** y basarse en una **línea base** de lo normal.

## ✅ Autoevaluación

1. ¿Qué herramienta impediría que un empleado envíe por correo un archivo con números de tarjeta?
2. ¿Qué diferencia hay entre IDS e IPS?
3. ¿Qué herramienta correlaciona un inicio de sesión fallido en el firewall con otro en el controlador de dominio?

<details>
<summary>Respuestas</summary>

1. Una DLP.
2. El IDS detecta y alerta; el IPS además bloquea el tráfico malicioso.
3. Un SIEM.
</details>
