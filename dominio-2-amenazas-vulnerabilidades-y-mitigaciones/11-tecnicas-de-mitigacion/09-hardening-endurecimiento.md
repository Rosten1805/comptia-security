# Hardening (endurecimiento)

> **Objetivo SY0-701 2.5**: técnicas de mitigación (*hardening techniques*). El hardening por tipo de dispositivo se amplía en **4.1**.

## Qué es

El proceso de **reforzar la seguridad** de un sistema **eliminando vulnerabilidades y reduciendo su superficie de ataque**.

> 💡 Tu red es una casa: endurecerla es cerrar las ventanas que no usas, reforzar las cerraduras y quitar de en medio lo que un ladrón podría usar para entrar.

## Superficie de ataque

**Todos los puntos** por los que un atacante puede intentar entrar o interactuar con un sistema: puertos, servicios, aplicaciones, cuentas, interfaces.

Ejemplo: un sistema con **20 aplicaciones desactualizadas** tiene mucha más superficie de ataque que uno con **3 actualizadas**.

El hardening consiste, en el fondo, en **hacer esa superficie lo más pequeña posible**.

## Técnicas de hardening del objetivo 2.5

### 1. Cifrado

Protege la confidencialidad en **tránsito** y en **reposo**.

- Usar protocolos seguros (**HTTPS, SSH, SFTP**) y deshabilitar los obsoletos (**HTTP, Telnet, FTP**).
- Cifrado de disco completo en portátiles.

### 2. Deshabilitar puertos y protocolos innecesarios

**Cada puerto abierto es una puerta** para un posible ataque.

- Cerrar el puerto FTP (21) si no se transfieren archivos.
- Usar **firewalls** para bloquear los puertos que no se usan:
  - **Firewall de red**: protege el tráfico entre redes.
  - **Firewall de host**: protege cada equipo.

### 3. Software de protección del endpoint

**Defensa en capas desde el propio dispositivo**, combinando:

| Componente | Función |
|---|---|
| **Antivirus/antimalware** | Detectar y eliminar malware |
| **Firewall de host** | Controlar el tráfico de entrada y salida del equipo |
| **HIPS** (*Host-based IPS*) | Detectar y bloquear comportamientos maliciosos en el equipo |
| **EDR** | Supervisar, investigar y responder en el endpoint |

### 4. Cambiar las contraseñas por defecto

- **Problema**: muchos dispositivos vienen con `admin/admin`.
- **Riesgo**: es lo **primero** que prueban los atacantes (y los gusanos como Mirai).
- **Solución**: contraseñas **únicas, largas y complejas**.

### 5. Eliminar el software innecesario

Cada programa instalado puede tener vulnerabilidades.

1. **Identificar** el software que no se usa.
2. **Desinstalarlo**.
3. Resultado: **menos superficie de ataque** y menos riesgo.

Incluye el **bloatware** que traen los equipos de fábrica.

## Otras medidas habituales de hardening

- Aplicar **parches** y mantener el firmware actualizado.
- **Deshabilitar cuentas** que no se usan (invitado) y renombrar o proteger las administrativas.
- **Mínimo privilegio** y quitar los derechos de administrador a los usuarios.
- **Secure Boot** y protección de la BIOS/UEFI con contraseña.
- **Registros** (logs) activados y enviados al SIEM.
- Aplicar una **línea base segura** (CIS Benchmarks, guías del fabricante) y vigilar las desviaciones.
- Deshabilitar USB o el arranque desde medios externos donde no hagan falta.

## Resumen: técnicas de mitigación de la sección

| Técnica | Idea clave |
|---|---|
| Segmentación | Dividir la red para limitar el movimiento lateral |
| Aislamiento | Separar por completo (air gap, cuarentena) |
| Control de acceso / ACL | Quién accede a qué, y denegar por defecto |
| Mínimo privilegio | Solo los permisos necesarios |
| Allow list | Solo se ejecuta lo aprobado |
| Parches | Cerrar vulnerabilidades conocidas |
| Supervisión | Ver lo que pasa (SIEM, IDS/IPS, DLP) |
| Configuración y cambios | Configuración segura que se mantiene, cambios controlados |
| Desmantelamiento | Retirar los activos sin dejar brechas |
| **Hardening** | **Reducir la superficie de ataque** |

## 🎯 Claves para el examen

- Hardening = **reducir la superficie de ataque**.
- Técnicas de 2.5: **cifrado**, **protección del endpoint (EDR/HIPS)**, **firewall de host**, **deshabilitar puertos/protocolos**, **cambiar contraseñas por defecto**, **eliminar software innecesario**.
- Menos servicios, menos software y menos puertos = **menos puntos de entrada**.

## ✅ Autoevaluación

1. ¿Qué tienen en común cerrar puertos, desinstalar programas y deshabilitar servicios?
2. Un servidor web tiene abiertos los puertos 21, 23, 80 y 443. Solo sirve HTTPS. ¿Qué harías?
3. ¿Qué componentes combina una protección de endpoint en capas?
4. ¿Por qué cambiar las contraseñas por defecto es una de las primeras medidas?

<details>
<summary>Respuestas</summary>

1. Todos reducen la superficie de ataque.
2. Cerrar el 21 (FTP) y el 23 (Telnet), y redirigir el 80 a HTTPS o cerrarlo, dejando solo el 443.
3. Antimalware, firewall de host y HIPS (y a menudo EDR).
4. Porque las credenciales por defecto son públicas y es lo primero que prueban los atacantes y los gusanos automatizados.
</details>
