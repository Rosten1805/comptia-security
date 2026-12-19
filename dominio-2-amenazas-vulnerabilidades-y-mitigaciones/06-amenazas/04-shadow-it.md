# Shadow IT (TI en la sombra)

> **Objetivo SY0-701 2.1** — Comparar y contrastar los actores de amenazas y sus motivaciones habituales.

## Qué es

**Shadow IT** es el uso de tecnología (software, hardware, servicios en la nube…) dentro de la organización **sin la autorización ni el conocimiento del departamento de TI**.

> 💡 En una fábrica todos deben llevar casco homologado. Un trabajador trae el suyo, decorado y sin comprobar. Parece útil, pero puede no protegerle.

En el temario aparece como **actor de amenaza**, aunque normalmente es una **amenaza interna no maliciosa**: el empleado no quiere hacer daño, solo trabajar más cómodo.

## Por qué ocurre

- Procesos de aprobación internos **lentos**.
- Restricciones que **dificultan el trabajo** diario.
- **Falta de formación** sobre los riesgos.
- Herramientas personales o de terceros **al alcance de un clic**.

Ejemplo: el correo corporativo no deja enviar un archivo grande a un cliente, así que el empleado lo sube a su Google Drive personal sin avisar a nadie.

## Tipos comunes

| Tipo | Ejemplos |
|---|---|
| Software no autorizado | Apps de mensajería, extensiones del navegador |
| Hardware no gestionado | USB, discos externos, routers Wi-Fi propios |
| Servicios en la nube personales | Dropbox, Google Drive, iCloud, herramientas de IA |
| BYOD mal implantado | Móviles y portátiles personales sin control de seguridad |

## Riesgos

| De seguridad | Organizativos |
|---|---|
| Exposición de datos sensibles | Incumplimiento normativo (GDPR, HIPAA…) |
| Datos sin cifrar ni respaldar | TI no puede dar soporte a lo que no conoce |
| Entrada de malware o software no fiable | **Aumento de la superficie de ataque** |
| Puntos de acceso no controlados (Wi-Fi inseguras) | Fragmentación tecnológica |

La clave: **no se puede proteger lo que no se sabe que existe**. Ningún parche, backup ni monitorización cubre esos activos.

## Cómo prevenirlo y gestionarlo

- **Monitorización continua** de la red y de los activos para descubrir dispositivos y software no autorizados (inventario, CASB para la nube).
- **Gestión de cambios** con un proceso claro y ágil para pedir nuevas herramientas.
- **Formación y concienciación** sobre los riesgos.
- **Políticas claras** de uso aceptable: qué está permitido y qué no.
- **Modelos BYOD seguros**: MDM y alternativas como COPE (*Corporate-Owned, Personally Enabled*) o CYOD (*Choose Your Own Device*).
- Ofrecer **alternativas aprobadas** que sean igual de cómodas; si la herramienta oficial es mala, la gente buscará otra.

> 💡 Como tener cámaras y un registro de entradas en casa: si alguien instala una ventana nueva sin avisarte, por ahí puede entrar un ladrón.

## Relación con otros objetivos

| Objetivo | Relación |
|---|---|
| 2.1 | Actor de amenaza interno no malicioso |
| 2.2 | Abre nuevos vectores de amenaza |
| 4.2 | Gestión de activos e inventario |
| 5.6 | Concienciación en seguridad |

## 🎯 Claves para el examen

- "Departamento que contrata un SaaS sin pasar por TI" → **Shadow IT**.
- Es **interno** y normalmente **no malicioso**; la motivación es la comodidad o la eficiencia.
- Su principal efecto: **aumenta la superficie de ataque** y genera activos sin gestionar.
- Mitigación: **descubrimiento de activos**, políticas, formación y procesos de aprobación ágiles.

## ✅ Autoevaluación

1. ¿Por qué Shadow IT se considera un actor de amenaza si el empleado no tiene mala intención?
2. Marketing usa una herramienta online de diseño con datos de clientes sin informar a TI. ¿Qué riesgo normativo aparece?
3. Nombra dos medidas técnicas para detectar Shadow IT.

<details>
<summary>Respuestas</summary>

1. Porque introduce activos y datos sin controlar, lo que aumenta la superficie de ataque.
2. Incumplimiento de normas de protección de datos como GDPR.
3. Monitorización de red e inventario de activos, y un CASB para servicios en la nube (también MDM para dispositivos).
</details>
