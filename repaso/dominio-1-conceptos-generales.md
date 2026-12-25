# Dominio 1 · Conceptos generales de seguridad (12 %)

## 03 · Categorías y tipos de controles (obj. 1.1)

**Autenticación** = ¿quién eres? → **Autorización** = ¿qué puedes hacer? (siempre después). **Defensa en profundidad** = varias capas; si una falla, sigue la siguiente.

| Categoría (*cómo / quién lo aplica*) | Idea | Ejemplos |
|---|---|---|
| **Técnico** (lógico) | Lo aplica la tecnología, automático | Firewall, cifrado, antivirus, reglas RBAC |
| **Gestión** (administrativo) | **Decide / planifica** | Políticas, evaluación de riesgos, planes de formación |
| **Operativo** | **Personas ejecutando** el día a día | Rotar credenciales, revisar permisos, hacer backups, guardias siguiendo procedimiento |
| **Físico** | Tangible | CCTV, cerraduras, vallas, bolardos, guardias |

| Tipo (*qué hace / cuándo*) | Qué hace | Ejemplo |
|---|---|---|
| **Directivo** | Dice la norma | Política, AUP, procedimiento |
| **Disuasorio** | Desanima, **no impide** | Cartel "zona vigilada", banner legal de login |
| **Preventivo** | **Bloquea** antes | ACL, cerradura, IPS, puerta con tarjeta |
| **Detectivo** | **Solo avisa/registra** | Logs, IDS, SIEM, cámaras |
| **Correctivo** | Arregla **después** | Restaurar backup, parchear tras incidente, reimagen |
| **Compensatorio** | **Plan B** si el control ideal no es viable | Legacy sin MFA → VLAN aislada; sin RBAC → VPN + filtro IP |

- Un control puede ser de **varios tipos** (guardia = preventivo + disuasorio + detectivo).
- Combina siempre **categoría + tipo**: CCTV = físico + detectivo · política de contraseñas = gestión + directivo · IPS = técnico + preventivo · restaurar backup = operativo + correctivo.
- Pistas: *"no es posible", "alternativa", "legacy"* → compensatorio.

## 04 · Conceptos fundamentales (obj. 1.2)

**Seg. de la información** protege los **datos** (en cualquier formato) · **Seg. de sistemas** protege la **infraestructura** que los procesa (joyas vs. caja fuerte). Dificultades: amenazas internas y **seguridad vs. comodidad** (controles incómodos → la gente los esquiva).

### CIA y su opuesto DAD

| CIA | Garantiza | Controles | DAD (ataque) | Ejemplo |
|---|---|---|---|---|
| **Confidencialidad** | Solo lo ven autorizados | **Cifrado**, control de acceso, enmascaramiento (`****1234`), seg. física, formación, DLP | **Disclosure** | Fuga, repo público, shoulder surfing |
| **Integridad** | Datos completos, correctos, sin cambios no autorizados | **Hash**, firma digital, checksum (solo errores accidentales), permisos de escritura, versiones, auditoría | **Alteration** | Cambiar cuenta de una factura, update manipulado |
| **Disponibilidad** | Accesible cuando se necesita | **Redundancia**: balanceo, RAID, backups probados, varios ISP, UPS/generador, BCP/DRP | **Denial / Destruction** | DDoS, ransomware, incendio |

- Privacidad ≠ confidencialidad: privacidad = **uso adecuado** de datos personales. Sujeto = quien pide acceso; objeto = recurso.
- Un hash **detecta** cambios, no los impide. Auditorías: automatizadas (diarias), internas (periódicas), externas (anuales).
- Nueves: **99,9 % ≈ 8 h 46 min/año · 99,99 % ≈ 52 min · 99,999 % ≈ 5 min**. Más nueves = más coste.
- Ransomware puede atacar los **tres** pilares (filtra, cifra, deniega). En el examen elige el efecto **principal** del escenario.

### No repudio

Evidencia para que nadie pueda **negar** una acción (autenticidad + integridad + trazabilidad + responsabilidad).
**Firma digital:** hash del mensaje → firmado con **clave privada del emisor** → receptor verifica con **clave pública del emisor** y recalcula el hash.

| Mecanismo | Integridad | Autenticidad | Confidencialidad | No repudio |
|---|:-:|:-:|:-:|:-:|
| Hash sin clave | Sí | No | No | No |
| Cifrado | No | No | Sí | No |
| MAC/HMAC (secreto compartido) | Sí | Sí, entre quienes comparten | No | No |
| **Firma digital** | Sí | Sí | No (firmar no oculta) | Sí |

Refuerzos: certificados, sellos de tiempo, logs inalterables, cuentas individuales + MFA. **Cuentas compartidas destruyen el no repudio.** Logs normales = *accountability*, no siempre no repudio.

### AAA: autenticación → autorización → contabilidad (*accounting*)

- **Factores:** algo que **sabes** (contraseña, PIN) · **tienes** (token, smartcard, móvil) · **eres** (huella, iris) · **haces** (forma de teclear/caminar) · **dónde estás** (red, geolocalización).
- **MFA = factores de tipos distintos.** Contraseña + PIN o + pregunta secreta **no** es MFA.
- Personas → factores/MFA/SSO · **Dispositivos/sistemas → certificados, 802.1X, API keys**. Servidores AAA: **RADIUS, TACACS+**.
- Principios de autorización: **mínimo privilegio, necesidad de saber, separación de funciones, denegación por defecto**.

| Modelo | Decide | Ejemplo |
|---|---|---|
| **DAC** | Propietario del recurso | El creador comparte su archivo |
| **MAC** | Etiquetas centrales obligatorias | "Secreto" exige habilitación |
| **RBAC** | Rol / puesto | Rol RR. HH. ve expedientes |
| **ABAC** | Atributos + contexto | Finanzas + equipo gestionado + horario |
| **ACL** | Lista quién-qué sobre un recurso | — |

- Riesgos: **privilege creep** (permisos acumulados), contratistas sin caducidad, grupos mal hechos → recertificación, accesos temporales, alta/cambio/baja.
- **Contabilidad** = logs: "¿quién hizo qué, cuándo, desde dónde?" (usuario, hora, IP, recurso, acción, resultado). Herramientas: **Syslog** (centraliza), **SIEM** (correlaciona y alerta), **Wireshark** (tráfico), Visor de eventos / `/var/log`. Logs con **NTP**, acceso limitado, protegidos y retenidos.

### Zero Trust

**Nunca confiar implícitamente, verificar siempre** (usuarios, dispositivos, apps). Estar dentro de la red/VPN ≠ autorizado. Principios: **verificar explícitamente · mínimo privilegio · asumir la brecha**. Señales: identidad, estado del dispositivo, ubicación, hora, sensibilidad, comportamiento.

| Plano de **control** (decide) | Plano de **datos** (aplica) |
|---|---|
| **Adaptive identity** (pide más pruebas si sube el riesgo) | **Subject/System** (quien pide) |
| **Threat scope reduction** (mínimo privilegio, microsegmentación) | **PEP** – Policy Enforcement Point (el portero) |
| **Policy-driven access control** | **Implicit trust zones** (detrás del PEP; cuanto más pequeñas, mejor) |
| **Policy Engine (PE)** → **decide** · **Policy Administrator (PA)** → **comunica / crea la sesión** (PE + PA = PDP) | |

Flujo: **sujeto → PEP → PE decide → PA ordena → PEP permite/bloquea**, con vigilancia continua. Controles: MFA adaptativa, JIT, **microsegmentación (frena movimiento lateral)**, postura del dispositivo, cifrado, logs. Es una **estrategia**, no un producto.

### Análisis de brecha (*gap analysis*)

**Estado actual vs. estado deseado** (política, ley, NIST/ISO 27001) → plan de acción.
Pasos: **alcance → documentar actual (evidencias) → definir deseado medible → identificar brechas → priorizar por riesgo → plan** (responsable, fecha, recursos, criterio de cierre) → reevaluar.
Brechas **técnicas** (sin MFA, sin logs) y **de proceso** (no se revisan permisos, sin baja). Comprar tecnología no cierra una brecha de proceso.
**Brecha** = diferencia actual/deseado · **Riesgo** = probabilidad × impacto. Se complementan (el riesgo prioriza las brechas).

## Trampas del dominio 1

- Gestión **decide** / Operativo **ejecuta**. Disuasorio **no bloquea**. Detectivo **no arregla**.
- Cifrado → C · Hash → I · Redundancia → A · Firma digital → I + autenticidad + no repudio.
- Firma con **privada del emisor**; cifrar para alguien con **pública del receptor**.
- *Accounting* = trazabilidad, no dinero. **PE decide, PA comunica, PEP aplica.**
