# Control de acceso (sujeto/objeto), mínimo privilegio y ACL

> **Objetivo SY0-701 2.5**: técnicas de mitigación (*access control: access control list, permissions; least privilege*).

## Qué es el control de acceso

Definir y hacer cumplir **quién puede acceder a qué** dentro de un sistema. Su propósito es limitar el acceso a los recursos solo a quien lo necesita.

Es el **fundamento de toda la seguridad**: sin control de acceso, cualquiera podría acceder a cualquier cosa.

### Sujeto y objeto

| Concepto | Qué es | Ejemplos |
|---|---|---|
| **Sujeto** | **Quien** intenta acceder | Una persona (usuario) o un proceso (un servicio del sistema) |
| **Objeto** | **Aquello** a lo que se intenta acceder | Archivos, carpetas, impresoras, aplicaciones, bases de datos |

> 💡 En una oficina, el **sujeto** es el empleado que quiere consultar un documento; el **objeto**, el documento. La cerradura del cajón, la llave o la tarjeta son los **mecanismos** de control de acceso.

### Relación con la tríada CIA

| Pilar | Cómo lo protege el control de acceso |
|---|---|
| **Confidencialidad** | Solo quien tiene permiso **ve** la información |
| **Integridad** | Limita quién puede **modificar** un objeto |
| **Disponibilidad** | Los recursos están accesibles para los **autorizados** cuando los necesitan |

### Métodos

- **ACL** (listas de control de acceso).
- **Permisos del sistema operativo** (leer, escribir, ejecutar).
- **Firewalls** (reglas de tráfico).
- **Cifrado** (solo quien tiene la clave accede).

Ejemplo: Luis debe acceder solo a los informes financieros. Su cuenta tiene permisos sobre la carpeta "Finanzas" y se le niega "Recursos Humanos". Además, la carpeta está cifrada y Luis necesita su tarjeta de identificación digital para abrirla.

### Principios

1. **Mínimo privilegio**: solo el acceso necesario para el trabajo.
2. **Necesidad de saber** (*need to know*): aunque tengas privilegios altos, solo accedes a lo estrictamente necesario para la tarea concreta.
3. **Autenticación**: verificar la identidad del sujeto.
4. **Autorización**: decidir qué puede hacer después de autenticarse.

Los modelos de control de acceso (MAC, DAC, RBAC, ABAC, basado en reglas) se ven en el dominio 4 (IAM).

## Principio de mínimo privilegio

**Toda persona, proceso o sistema debe tener solo los permisos estrictamente necesarios para sus tareas, y ni uno más.**

### Dónde se aplica

| Ámbito | Cómo |
|---|---|
| **Usuarios y roles** | Cada usuario accede solo a las herramientas de su puesto. Un asistente de ventas no necesita informes financieros ni sistemas de desarrollo |
| **Cuentas administrativas** | Los administradores usan **dos cuentas**: una **estándar** para el día a día (correo, navegar) y otra **privilegiada** solo para tareas críticas |
| **Software y procesos** | Las aplicaciones se ejecutan con el menor privilegio posible; nunca como administrador si no es indispensable |

### Ejemplos

1. **Finanzas**: Carla registra pagos. Si además pudiera **autorizarlos**, se abriría la puerta a errores o fraude interno (esto es también **separación de funciones**).
2. **Administrador**: Luis tiene una cuenta con permisos totales, pero lee el correo con una cuenta sin privilegios. Si abre un adjunto con malware, el daño queda limitado.
3. **Aplicación web**: una app que genera informes solo necesita **lectura** en la base de datos. Si la comprometen, no puede modificar datos.

Ayuda a evitar el **aumento de privilegios** (*privilege creep*): cuando alguien cambia de puesto y acumula permisos de los anteriores. Por eso hay que **revisar los accesos** periódicamente.

## ACL (*Access Control List*)

Un **conjunto de reglas** que dice **quién puede acceder a qué recursos y cómo**.

> 💡 La lista de invitados de una fiesta privada: si tu nombre está, entras; si no, no pasas.

### Tipos según el entorno

| Entorno | Qué controla | Ejemplo |
|---|---|---|
| **Dispositivos de red** (firewalls, routers) | Tráfico entre **IPs, puertos y protocolos** | Permitir solo HTTPS (443) desde la red interna hacia Internet |
| **Sistemas de archivos** | Acceso a archivos y carpetas por **usuario o grupo** | Un usuario puede leer un archivo pero no modificarlo |
| **Aplicaciones y servicios** | Acciones dentro del sistema | Ver, modificar o eliminar registros |

### Cómo funciona una ACL de red

1. **Evaluación en orden**: las reglas se leen de arriba abajo.
2. **Gana la primera coincidencia**: si la regla permite, se concede; si deniega, se bloquea. No se siguen leyendo las demás.
3. **Denegación implícita al final** (*implicit deny*): lo que no está permitido expresamente se **deniega por defecto**.

Ejemplo: "Permitir tráfico al puerto 443 solo desde 192.168.1.10". Todo lo demás se rechaza.

Consecuencia práctica: **el orden importa**. Una regla amplia de "permitir todo" arriba anula las restricciones que haya debajo.

## 🎯 Claves para el examen

- **Sujeto** = quién accede; **objeto** = a qué se accede.
- **Mínimo privilegio** = solo lo necesario. **Necesidad de saber** = solo la información necesaria para la tarea.
- Administradores con **dos cuentas** (estándar y privilegiada).
- ACL: **orden secuencial**, **primera coincidencia**, **denegación implícita** al final.

## ✅ Autoevaluación

1. En "Ana abre el archivo nominas.xlsx", ¿quién es el sujeto y quién el objeto?
2. Una ACL tiene primero "permitir todo el tráfico" y después "denegar el puerto 23". ¿Se bloquea Telnet?
3. ¿Por qué un administrador no debería leer el correo con su cuenta de administrador?
4. ¿Qué pasa con el tráfico que no coincide con ninguna regla de una ACL?

<details>
<summary>Respuestas</summary>

1. Ana es el sujeto; el archivo es el objeto.
2. No: la primera regla coincide y permite todo; la segunda nunca se evalúa.
3. Porque si abre un adjunto malicioso, el malware se ejecuta con privilegios de administrador.
4. Se deniega por la regla implícita de denegación.
</details>
