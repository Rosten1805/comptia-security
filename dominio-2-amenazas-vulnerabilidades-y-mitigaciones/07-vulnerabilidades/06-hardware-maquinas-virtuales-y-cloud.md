# Hardware, máquinas virtuales y cloud

> **Objetivo SY0-701 2.3**: vulnerabilidades de hardware (*firmware*, *end-of-life*, *legacy*), de virtualización (*VM escape*, *resource reuse*) y específicas de la nube (*cloud-specific*).

## Parte 1: hardware

Una **vulnerabilidad de hardware** es un fallo en un componente físico que puede explotarse para comprometer la seguridad.

> 💡 Una puerta blindada no sirve de mucho si las bisagras están oxidadas. El software más seguro puede caer si corre sobre hardware vulnerable.

| Tipo | Qué es | Riesgo | Ejemplo | Recomendación |
|---|---|---|---|---|
| **Firmware** | Software básico que controla el hardware (BIOS/UEFI) | Fallos conocidos sin parchear; firmware de fuentes no fiables con malware | Actualizar la BIOS desde un enlace de un correo falso infecta el equipo **antes de que arranque el SO** | Descargar solo del fabricante y verificar integridad |
| **Fin de vida (EOL)** | El fabricante ya no da soporte ni actualizaciones | Nuevos fallos que nunca se parchearán | Un firewall sin actualizaciones con puertos abiertos que nadie vigila | Política de reemplazo según el ciclo de vida |
| **Legado (*legacy*)** | Equipos muy antiguos que siguen en uso por compatibilidad o coste | No soportan tecnologías modernas (WPA3, cifrado robusto) | Un router que solo admite **WEP**, que se rompe en minutos | Migrar gradualmente; documentar, justificar y **aislar** lo que quede |

**EOL vs. legacy**: EOL es una fecha oficial del fabricante (se acabó el soporte). Legacy describe que el equipo es antiguo y está desfasado tecnológicamente; muchas veces es también EOL, pero no siempre.

Conceptos relacionados: **Zero Trust** (no confiar ni en el hardware interno), **segmentación** para aislar el hardware vulnerable y **cadena de suministro** (verificar el hardware desde la fábrica).

## Parte 2: virtualización

La **virtualización** permite ejecutar varios sistemas operativos a la vez en una misma máquina física (VirtualBox, VMware, Hyper-V). El software que lo gestiona es el **hipervisor**.

> 💡 Una casa grande (el hardware) con varias habitaciones (máquinas virtuales), cada una con su inquilino (un SO). Cada uno debería vivir sin molestar a los demás… ¿y si uno atraviesa la pared?

### Escape de máquina virtual (*VM escape*)

El atacante ejecuta código dentro de una VM y **salta al host** (el hipervisor o la máquina física), desde donde puede controlar el hardware real y **todas las demás VMs**.

- Ejemplo: una aplicación maliciosa dentro de la VM aprovecha un fallo del software de virtualización para llegar al host. El inquilino perfora la pared y sale al pasillo principal.
- Impacto: **compromiso total**; se rompe el aislamiento entre sistemas.
- Suele aprovechar software de virtualización **desactualizado**.

### Reutilización de recursos (*resource reuse*)

Datos sensibles que quedan en **memoria o discos virtuales compartidos** y que otra VM puede leer.

- Ejemplo: una VM que procesaba datos confidenciales se apaga; otra arranca en el mismo host, recibe esa memoria sin limpiar y recupera datos que no debería ver.
- Impacto: pérdida de **confidencialidad**, sobre todo en entornos multiusuario y en la nube.

### Mitigación

- **Actualizar el hipervisor** y el software de virtualización.
- **Borrado seguro** de memoria y discos virtuales antes de reasignarlos.
- **Mínimo privilegio** y aislamiento fuerte entre VMs.
- **Monitorización** (SIEM, antivirus/EDR con soporte para VMs).

## Parte 3: la nube

La **computación en la nube** es usar recursos (almacenamiento, servidores, aplicaciones) de un proveedor a través de Internet: Google Drive, Dropbox, AWS. Cuando ves fotos de Google Drive en el móvil, ya la estás usando.

Modelos de despliegue: **on-premises** (en tus instalaciones, control total y responsabilidad total), **off-premises / nube** (en el proveedor, menos control) e **híbrido** (una mezcla). Cuanto menos control tienes, más dependes del proveedor.

### Vulnerabilidades comunes en la nube

| Vulnerabilidad | Descripción |
|---|---|
| **Fugas de datos** (*data breaches*) | Información sensible expuesta, muy a menudo por una mala configuración (un bucket de almacenamiento público) |
| **Credenciales débiles o mal gestionadas** | Contraseñas simples, reutilizadas, claves de acceso en el código |
| **APIs inseguras** | Interfaces mal diseñadas que permiten acceder a datos o funciones sin control |
| **Sistemas vulnerables** | Máquinas obsoletas o mal configuradas en la nube |
| **Secuestro de cuentas** (*account hijacking*) | Robo de accesos con phishing, sniffing, etc. |

### Qué es una API

La **API** es el "camarero" que lleva tu pedido (los datos) de la app al servidor y te trae la respuesta. Las apps de la nube se conectan a otros servicios con APIs (mapas, el tiempo…). Un camarero mal formado puede servir tu plato a la mesa equivocada: una API mal diseñada entrega tus datos a quien no debe.

### El problema de la accesibilidad global

La nube está disponible **24/7 desde cualquier parte del mundo**. Si tú puedes entrar desde cualquier sitio, un atacante también, salvo que haya buena autenticación. Por eso la **MFA** es imprescindible: algo que sabes + algo que tienes + algo que eres.

### Mitigación en la nube

- Contraseñas fuertes y únicas, y **MFA**.
- **Revisar las configuraciones** constantemente (permisos, almacenamiento público).
- **Segmentar** los datos críticos.
- **Monitorizar** con SIEM.
- **Formar a los usuarios** en phishing.

Se conecta con IAM y gestión de credenciales (dominio 4) y con las técnicas de mitigación (2.5). Más detalle en [ransomware y seguridad cloud](12-ransomware-y-seguridad-cloud.md).

## 🎯 Claves para el examen

- "Desde una VM se accede al hipervisor o a otras VMs" → **VM escape**.
- "Una VM ve datos que dejó otra en memoria o disco" → **resource reuse**.
- Firmware malicioso actúa **antes que el SO**, por eso es tan peligroso; defensa: fuentes oficiales, firma, **Secure Boot**.
- Hardware **legacy/EOL** que no se puede retirar → **aislar** (segmentación) y controles compensatorios.
- En la nube la causa número uno de fugas es la **mala configuración**; la defensa básica de cuentas es **MFA**.

## ✅ Autoevaluación

1. ¿Qué diferencia hay entre VM escape y resource reuse?
2. Una empresa mantiene un router que solo soporta WEP porque lo necesita una máquina antigua. ¿Qué haces?
3. ¿Por qué un firmware malicioso es más difícil de eliminar que un malware normal?
4. ¿Qué es una API insegura y qué riesgo supone en la nube?

<details>
<summary>Respuestas</summary>

1. VM escape: el atacante sale de la VM y llega al host u otras VMs. Resource reuse: datos sobrantes en memoria o disco compartido quedan accesibles para otra VM.
2. Documentarlo, aislarlo en un segmento propio sin acceso a la red principal y planificar su sustitución.
3. Porque se ejecuta antes que el sistema operativo y sobrevive a reinstalaciones del SO.
4. Una interfaz sin autenticación, validación o control adecuados; permite acceder a datos o funciones del servicio sin autorización.
</details>
