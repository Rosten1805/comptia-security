# Mala configuración (*misconfiguration*)

> **Objetivo SY0-701 2.3**: vulnerabilidades por mala configuración. Relacionado con **2.5** (hardening), **4.1** (endurecimiento de objetivos) y **4.3** (gestión de vulnerabilidades).

## Qué es

Una **configuración incorrecta o incompleta** de dispositivos, software o servicios que deja puertas abiertas a los ataques.

> 💡 Cerrar una puerta sin echar la llave: parece segura, pero cualquiera puede abrirla.

Es una de las causas más frecuentes de incidentes, sobre todo en la nube: no hace falta ningún exploit sofisticado, basta con encontrar lo que quedó abierto.

## Por qué ocurre

- La tecnología **cambia muy rápido**.
- **Falta de experiencia** técnica.
- Se dejan las **configuraciones por defecto**.
- Se instala software **sin revisar sus ajustes de seguridad**.

## Ejemplos comunes

### a) Configuraciones y credenciales por defecto

Dispositivos que vienen con usuario y contraseña estándar, como `admin/admin`. Un router doméstico conectado sin cambiar las credenciales expone toda la red. Las credenciales por defecto de miles de cámaras IoT fueron lo que aprovechó la botnet **Mirai**.

### b) Servicios innecesarios habilitados

Al instalar un sistema (por ejemplo Windows) se activan muchos servicios que no siempre se usan. **Cada servicio activo es una posible puerta de entrada.**

### c) Falta de endurecimiento (*hardening*)

- No deshabilitar funciones o puertos innecesarios.
- No revisar políticas de acceso ni permisos.

> 💡 Dejar todas las ventanas de casa abiertas cuando solo usas una.

### Otros ejemplos típicos

- **Permisos excesivos** (todo el mundo con acceso de administrador, carpetas compartidas con "Everyone").
- **Almacenamiento en la nube público** por error.
- **Mensajes de error detallados** que revelan versiones o rutas internas.
- **Registros (logs) desactivados**.
- **Cifrado desactivado** o protocolos inseguros habilitados (Telnet, FTP).

## Buenas prácticas

| Práctica | Por qué |
|---|---|
| **Cambiar todas las configuraciones por defecto** | Contraseñas fuertes y únicas desde el primer día |
| **Deshabilitar lo que no se usa** | Menos servicios = **menor superficie de ataque** |
| **Auditar la configuración** periódicamente | Escáneres de vulnerabilidades detectan desviaciones |
| **Usar líneas base seguras** (*baselines*, plantillas como CIS Benchmarks) | Todos los equipos parten de una configuración conocida y segura |
| **Documentar y validar cada cambio** | Gestión de cambios: saber quién cambió qué y por qué |
| **Formación continua** del personal técnico | La tecnología evoluciona y el conocimiento también debe hacerlo |

## Relación con otros objetivos

| Objetivo | Relación |
|---|---|
| 2.5 | Técnicas de mitigación: endurecimiento, segmentación, parches |
| 4.1 | Endurecimiento de objetivos: deshabilitar servicios, configuración segura |
| 4.3 | Escaneo de vulnerabilidades para encontrar malas configuraciones |

## 🎯 Claves para el examen

- "Dispositivo con `admin/admin`", "puerto abierto sin necesidad", "bucket público" → **misconfiguration**.
- La respuesta casi siempre es **hardening**: cambiar valores por defecto, deshabilitar servicios innecesarios, aplicar una **baseline** segura.
- Para detectarlas: **escaneo de vulnerabilidades** y auditorías de configuración.
- Para que no vuelvan a aparecer: **gestión de la configuración y del cambio**.

## ✅ Autoevaluación

1. Tras instalar un servidor web, siguen activos FTP y Telnet aunque nadie los usa. ¿Qué problema hay y qué haces?
2. ¿Qué es una baseline de seguridad?
3. ¿Qué vulnerabilidad explotó la botnet Mirai?

<details>
<summary>Respuestas</summary>

1. Servicios innecesarios (y en texto claro) que amplían la superficie de ataque; deshabilitarlos (hardening).
2. Una configuración segura de referencia que se aplica a todos los sistemas de un tipo y contra la que se comparan.
3. Credenciales por defecto en dispositivos IoT (una mala configuración).
</details>
