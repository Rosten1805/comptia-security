# Ransomware y seguridad cloud

> **Objetivos SY0-701 2.3** (vulnerabilidades *cloud-specific*) y **2.4** (ransomware como indicador de actividad maliciosa).
>
> Este tema no tenía material propio en las diapositivas del curso: está redactado a partir del temario oficial SY0-701 para cerrar la sección. El ransomware se verá en detalle en la sección 8.

## Parte 1: ransomware

### Qué es

Malware que **cifra los archivos** de la víctima (o bloquea el sistema) y **exige un rescate**, normalmente en criptomonedas, a cambio de la clave para descifrarlos. Ataca sobre todo la **disponibilidad**.

### Cómo entra: aprovecha las vulnerabilidades de esta sección

| Vía de entrada | Vulnerabilidad relacionada |
|---|---|
| Correo de phishing con adjunto o enlace | Factor humano |
| RDP expuesto a Internet con contraseña débil | [Mala configuración](09-mala-configuracion.md) |
| Sistema sin parchear (WannaCry usó EternalBlue en Windows) | Falta de parches / [SO](05-vulnerabilidades-de-so-sqli-y-xss.md) |
| Actualización troyanizada de un proveedor | [Cadena de suministro](07-cadena-de-suministro-vulnerabilidades-y-ataques.md) |
| Exploit desconocido | [Zero day](11-zero-day.md) |

### Doble extorsión

Los grupos actuales, además de cifrar, **roban los datos antes** y amenazan con publicarlos. Así atacan también la **confidencialidad**, y tener copias de seguridad ya no basta para no pagar.

**Ransomware as a Service (RaaS)**: los desarrolladores alquilan el ransomware a afiliados a cambio de un porcentaje. Permite atacar a gente con poca habilidad técnica.

### Indicadores típicos

- Archivos con extensiones nuevas y una **nota de rescate** en cada carpeta.
- Picos de actividad de disco (cifrado masivo).
- Borrado de las copias de seguridad y de las instantáneas de volumen (*shadow copies*).

### Prevención y respuesta

- **Copias de seguridad** frecuentes, **offline o inmutables** y probadas (regla 3-2-1: 3 copias, 2 soportes, 1 fuera de la oficina).
- **Parchear** y **endurecer** (cerrar RDP, MFA).
- **EDR** y monitorización.
- **Segmentación** para que no se propague por toda la red.
- **Mínimo privilegio**.
- **Formación** contra el phishing.
- Tener un **plan de respuesta a incidentes**: aislar los equipos afectados en cuanto se detecta.

## Parte 2: vulnerabilidades específicas de la nube

### Modelo de responsabilidad compartida

Es la idea clave de la seguridad en la nube: **el proveedor protege la nube; el cliente protege lo que pone en ella**. Cuánto le toca a cada uno depende del modelo de servicio:

| Responsabilidad | IaaS | PaaS | SaaS |
|---|---|---|---|
| Instalaciones físicas, hardware, red del proveedor | Proveedor | Proveedor | Proveedor |
| Sistema operativo | **Cliente** | Proveedor | Proveedor |
| Aplicación | **Cliente** | **Cliente** | Proveedor |
| **Datos, identidades y accesos** | **Cliente** | **Cliente** | **Cliente** |

En todos los modelos, **los datos y quién accede a ellos son siempre responsabilidad del cliente**. Muchas brechas en la nube vienen de clientes que creían que "eso ya lo hace el proveedor".

### Vulnerabilidades típicas

- **Mala configuración**: almacenamiento (buckets S3, blobs) público por error, grupos de seguridad que abren todos los puertos. Es la causa número uno.
- **Gestión de identidades y accesos débil**: sin MFA, permisos excesivos, cuentas root usadas en el día a día.
- **Claves de acceso y secretos expuestos**: claves API publicadas en repositorios de código.
- **APIs inseguras**.
- **Secuestro de cuentas** (*account hijacking*).
- **Multitenencia**: varios clientes comparten la misma infraestructura; un fallo de aislamiento puede exponer datos de otros ([resource reuse](06-hardware-maquinas-virtuales-y-cloud.md)).
- **Falta de visibilidad y registro**: logs desactivados, nadie revisa la actividad.
- **Shadow IT** en la nube: servicios contratados sin que TI lo sepa.

### Mitigación

- Entender bien qué te toca en el **modelo de responsabilidad compartida**.
- **MFA** obligatoria y **mínimo privilegio** en IAM.
- **CSPM** (*Cloud Security Posture Management*): herramientas que vigilan continuamente la configuración y avisan de buckets públicos o puertos abiertos.
- **CASB** (*Cloud Access Security Broker*): controla y da visibilidad sobre el uso de servicios en la nube, incluido el Shadow IT.
- **Cifrado** de datos en reposo y en tránsito, con gestión de claves propia si es posible.
- **Gestión de secretos** (no guardar claves en el código).
- **Registro y monitorización** (logs del proveedor enviados al SIEM).
- **Copias de seguridad** fuera del propio proveedor o en otra cuenta, también contra el ransomware.

## 🎯 Claves para el examen

- Ransomware = ataque a la **disponibilidad** (y a la confidencialidad si hay doble extorsión). La mejor defensa para recuperarse: **copias de seguridad offline/inmutables y probadas**.
- **Responsabilidad compartida**: los **datos** y el **acceso** son siempre del cliente, en IaaS, PaaS y SaaS.
- En IaaS el cliente parchea el **sistema operativo**; en SaaS, no.
- "Bucket de almacenamiento accesible públicamente" → **mala configuración en la nube**. Herramienta para detectarlo: **CSPM**.
- **CASB** = visibilidad y control del uso de la nube (y del Shadow IT).

## ✅ Autoevaluación

1. Una empresa usa un SaaS de CRM y sus datos se filtran porque un empleado compartió un informe con un enlace público. ¿De quién es la responsabilidad?
2. ¿Por qué las copias de seguridad deben estar offline o ser inmutables frente al ransomware?
3. En IaaS, ¿quién parchea el sistema operativo de la máquina virtual?
4. ¿Qué es la doble extorsión?

<details>
<summary>Respuestas</summary>

1. Del cliente: los datos y los accesos son siempre su responsabilidad, también en SaaS.
2. Porque el ransomware busca y cifra o borra las copias accesibles desde la red; una copia offline o inmutable no puede alterarse.
3. El cliente.
4. Cifrar los datos y, además, robarlos y amenazar con publicarlos si no se paga.
</details>
