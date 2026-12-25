# Dominio 4 · Operaciones de seguridad (28 %)

*Redactado a partir de la lista oficial de objetivos SY0-701 (4.1–4.9), no de los apuntes del curso: compáralo con tu material cuando lo tengas.*

## 17 · Técnicas de seguridad para los recursos (obj. 4.1)

**Secure baselines** = configuración segura de referencia: **establecer** (CIS Benchmarks, guías del fabricante, STIG) → **desplegar** (GPO, MDM, IaC, plantillas) → **mantener** (escanear desviaciones/*drift*, actualizar tras parches o cambios).

| Objetivo de hardening | Medidas clave |
|---|---|
| **Móviles** | MDM, cifrado, bloqueo con PIN/biometría, sin jailbreak/sideloading, borrado remoto, updates |
| **Estaciones de trabajo** | Parches, EDR, firewall de host, quitar admin local, FDE, deshabilitar servicios/USB, allow list |
| **Switches** | Deshabilitar puertos libres, port security/802.1X, VLANs, gestión por SSH (no Telnet), cambiar credenciales |
| **Routers** | ACLs, firmware al día, SSH, deshabilitar servicios innecesarios, gestión fuera de banda |
| **Infraestructura cloud** | IAM con mínimo privilegio y MFA, CSPM, cifrado, logs, grupos de seguridad, sin buckets públicos |
| **Servidores** | Rol mínimo, parches, cuentas de servicio con mínimo privilegio, logs al SIEM, HIDS/FIM |
| **ICS/SCADA** | Segmentación/air gap, parches planificados, IDS/IPS, acceso restringido (prima disponibilidad) |
| **Embebidos / RTOS** | Firmware firmado, wrappers (IPsec), segmentación, OTA, redundancia |
| **IoT** | Cambiar credenciales por defecto, firmware, VLAN propia |

**Wireless – instalación:** **site survey** (estudio del lugar: cobertura, interferencias, APs no autorizados) y **heat map** (mapa de calor de intensidad de señal) → colocar APs para cubrir lo necesario sin "fugar" señal fuera del edificio.

**Mobile solutions:** **MDM** (políticas, cifrado, borrado remoto, detección de root/jailbreak, allow list de apps, contenedorización corporativo/personal).

| Modelo | Propiedad | Control / privacidad |
|---|---|---|
| **BYOD** | Del empleado | Menor control, mayor riesgo; separar datos corporativos |
| **COPE** | **Empresa**, uso personal permitido | Mucho control |
| **CYOD** | Empresa; el empleado **elige** de una lista aprobada | Equilibrio |
| COBO (extra) | Empresa, solo uso laboral | Máximo control |

Conexiones: **celular** (no pasa por la red corporativa → menos visibilidad; riesgo de SIM swapping), **Wi-Fi** (evil twin, redes públicas → VPN), **Bluetooth** (bluejacking/bluesnarfing → desactivar cuando no se usa, no modo visible).

**Wireless security settings:** **WPA3** (**SAE** sustituye a la PSK, resiste diccionario offline, *forward secrecy*, 802.11w obligatorio; Personal vs. **Enterprise con 802.1X**) · **AAA/RADIUS** (autenticación centralizada) · protocolos criptográficos (**AES-CCMP/GCMP**; fuera TKIP/WEP) · protocolos de autenticación (**EAP-TLS**, PEAP, EAP-TTLS, EAP-FAST).

**Application security:** **validación de entradas** (frente a inyección/overflow) · **secure cookies** (atributos **Secure** = solo HTTPS, **HttpOnly** = no accesible por JavaScript/XSS, **SameSite** = frente a CSRF) · **análisis estático de código** (SAST, sin ejecutar) · **code signing** (integridad y origen del software). **Sandboxing** = ejecutar en entorno aislado. **Monitoring** = vigilar continuamente los recursos endurecidos.

## 18 · Gestión de activos (obj. 4.2)

| Fase | Claves |
|---|---|
| **Adquisición / procurement** | Proveedores aprobados (due diligence), requisitos de seguridad antes de comprar, evitar mercado gris, Shadow IT |
| **Asignación / accounting** | **Propietario** asignado (responsable) y **clasificación** del activo/dato |
| **Monitorización / tracking** | **Inventario** (CMDB, etiquetas, RFID) y **enumeración** (descubrir activos en la red con escaneos; detecta lo no inventariado) |
| **Eliminación / decommissioning** | **Sanitización** (sobrescritura, borrado criptográfico, secure erase), **destrucción** (triturar, incinerar, degaussing solo magnéticos), **certificación** (certificado de destrucción, sobre todo con terceros), **retención de datos** (conservar lo que exige la ley antes de destruir) |

"No se protege lo que no se conoce" → inventario + enumeración. Activo sin propietario = activo sin control.

## 19 · Gestión de vulnerabilidades (obj. 4.3)

**Identificación:**
- **Escaneo de vulnerabilidades**: **credencializado** (con usuario, ve más, menos falsos positivos) vs. no credencializado (vista del atacante); **con agente** vs. **sin agente**; activo vs. pasivo.
- **Seguridad de aplicaciones**: **análisis estático** (SAST, código sin ejecutar) · **dinámico** (DAST, app en ejecución, fuzzing) · **monitorización de paquetes** (dependencias/librerías vulnerables, SBOM, SCA).
- **Threat feeds**: **OSINT** (fuentes abiertas) · **propietarios/terceros** (de pago) · **organizaciones de intercambio** (ISAC por sector) · **dark web** (credenciales o datos filtrados).
- **Pentest** (explotar con autorización y ROE; caja negra/blanca/gris; *red team* ataca, *blue team* defiende, *purple* colabora).
- **Divulgación responsable** (el investigador avisa al fabricante antes de publicar) · **bug bounty** (recompensa a externos por fallos) · **auditoría de sistemas/procesos**.

**Análisis:**
- **Confirmación**: **falso positivo** (reporta un fallo que no existe) · **falso negativo** (no detecta uno real, **el peor**).
- **Priorizar** con **CVSS** (*Common Vulnerability Scoring System*, 0–10: crítica 9–10, alta 7–8,9, media 4–6,9, baja 0,1–3,9) y **CVE** (*Common Vulnerabilities and Exposures*, identificador único CVE-AAAA-NNNN).
- **Clasificación**, **factor de exposición** (¿expuesto a Internet?), **variables de entorno** (criticidad del activo en *tu* organización), **impacto en la organización/sector**, **tolerancia al riesgo**.

**Respuesta y remediación:** **parchear** · **seguro** (transferir) · **segmentación** · **controles compensatorios** (si no hay parche) · **excepciones** (temporales) y **exenciones** (permanentes), documentadas.
**Validación:** **reescanear** · **auditoría** · **verificación** de que la vulnerabilidad desapareció. **Reporte** a dirección y responsables (métricas, tendencias, estado).

## 20 · Alertas y monitorización (obj. 4.4)

Monitorizar **sistemas, aplicaciones e infraestructura**.

| Actividad | Qué es |
|---|---|
| **Agregación de logs** | Centralizar logs de muchas fuentes (SIEM, syslog) |
| **Alerting** | Avisar ante eventos/umbrales |
| **Scanning** | Escaneos periódicos de vulnerabilidades/configuración |
| **Reporting** | Informes y tendencias |
| **Archiving** | Conservar logs según retención (forense, cumplimiento) |
| **Respuesta y remediación** | **Cuarentena** (aislar equipo/archivo) · **alert tuning** (ajustar reglas para reducir falsos positivos y fatiga de alertas) · validar |

| Herramienta | Qué hace |
|---|---|
| **SCAP** | Estándar (NIST) para **automatizar** escaneos de configuración y cumplimiento con formatos comunes (CVE, CVSS, XCCDF, OVAL) |
| **Benchmarks** | Configuraciones de referencia (CIS) contra las que se compara |
| **Agentes / agentless** | Con agente: más detalle, consume recursos · sin agente: se consulta remotamente |
| **SIEM** | Agrega, **correlaciona** y alerta en tiempo real |
| **Antivirus** | Firmas + heurística |
| **DLP** | Detecta y bloquea fuga de datos (endpoint, red, nube) |
| **SNMP traps** | Mensajes que el dispositivo **envía por iniciativa propia** al gestor ante un evento (usar **SNMPv3**, cifrado y autenticado) |
| **NetFlow** | **Metadatos de flujos** (quién habla con quién, cuánto, puertos), no el contenido → detectar anomalías/exfiltración |
| **Escáneres de vulnerabilidades** | Nessus, OpenVAS, Qualys |

## 21 · Capacidades de la empresa (obj. 4.5)

- **Firewall:** reglas (primera coincidencia, deny implícito), **access lists**, **puertos/protocolos**, **screened subnets** (DMZ).
- **IDS/IPS:** **firmas** (conocidos) y **tendencias** (comportamiento/anomalías a lo largo del tiempo).
- **Filtro web:** **con agente** (en el equipo, protege fuera de la oficina) vs. **proxy centralizado** · **escaneo de URL** · **categorización de contenido** · **reglas de bloqueo** · **reputación** de sitios.
- **Seguridad del SO:** **Group Policy** (GPO: imponer configuración en equipos Windows del dominio) · **SELinux** (Linux, **MAC**: control de acceso obligatorio por etiquetas; modos *enforcing*/*permissive*).
- **Protocolos seguros:** elegir protocolo, puerto y método de transporte seguros.

| Inseguro | Seguro | Puerto seguro |
|---|---|---|
| HTTP 80 | **HTTPS** | 443 |
| Telnet 23 | **SSH** | 22 |
| FTP 20/21 | **SFTP** (sobre SSH) / FTPS | 22 / 990 |
| SMTP 25 | SMTPS / STARTTLS | 465 / 587 |
| POP3 110 / IMAP 143 | **POP3S / IMAPS** | 995 / 993 |
| LDAP 389 | **LDAPS** | 636 |
| SNMPv1/v2 161 | **SNMPv3** | 161/162 |
| DNS 53 | DNSSEC / DoH / DoT | 53 / 443 / 853 |
| RDP 3389 sin protección | RDP tras VPN/jump server + NLA | — |

- **Filtrado DNS:** bloquear la resolución de dominios maliciosos o de categorías prohibidas (vale para cualquier protocolo, no solo web).
- **Seguridad del correo:** **SPF** (servidores autorizados) · **DKIM** (firma) · **DMARC** (política + informes) · **pasarela de correo** (*gateway*: antispam, antimalware, sandbox de adjuntos, DLP).
- **FIM** (*File Integrity Monitoring*): alerta si cambian archivos críticos (hashes) → rootkits, alteraciones.
- **DLP**, **NAC** (postura + cuarentena), **EDR** (detección y respuesta en endpoints: aislar, matar procesos, forense) / **XDR** (correlaciona endpoint + red + nube + correo).
- **UBA/UEBA** (*User and Entity Behavior Analytics*): línea base del comportamiento de usuarios/entidades → detecta anomalías (insider, cuentas comprometidas, viaje imposible).
- **Honeypot** (señuelo para atraer y estudiar atacantes) · **honeynet** (red de honeypots) · **honeyfile / honeytoken** (archivo o credencial falsa que alerta si se toca). Tecnologías de engaño (*deception*).

## 22 · Gestión de identidad y acceso – IAM (obj. 4.6)

- **Aprovisionamiento / desaprovisionamiento:** alta con permisos según rol; **baja inmediata** al salir (evita cuentas huérfanas); cambios de puesto → revisar (privilege creep).
- **Asignación de permisos:** mínimo privilegio, por grupos/roles, revisiones periódicas.
- **Identity proofing:** verificar que la persona es quien dice **antes** de crear su identidad (documento, verificación presencial).
- **Federación:** confiar en identidades de **otra organización/proveedor** (entrar con la cuenta de Google o de un socio). **Interoperabilidad:** estándares comunes para que sistemas distintos se entiendan. **Atestación:** revisión/certificación periódica de que los accesos siguen siendo correctos.

| SSO / protocolo | Qué es | Pista |
|---|---|---|
| **SSO** | Un inicio de sesión para muchas apps | Comodidad; si cae la credencial, cae todo → MFA |
| **LDAP** (389 / **LDAPS 636**) | Protocolo para consultar **directorios** (Active Directory) | Directorio de usuarios |
| **SAML** | Estándar **XML** que intercambia **aserciones** de autenticación entre **IdP** (proveedor de identidad) y **SP** (proveedor de servicio) | SSO web empresarial |
| **OAuth 2.0** | **Autorización** delegada con **tokens** (dar a una app acceso a tus datos sin darle tu contraseña) | "Permitir que la app acceda a tu calendario" |
| **OIDC** (OpenID Connect) | Capa de **autenticación** sobre OAuth (token **JWT**) | "Iniciar sesión con Google" |
| Kerberos (extra) | Tickets en AD, puerto 88, usa timestamps (anti-replay) | — |

| Control de acceso | Decide | Ejemplo |
|---|---|---|
| **Obligatorio (MAC)** | **Etiquetas** de clasificación y habilitación del sistema | Militar, SELinux |
| **Discrecional (DAC)** | El **propietario** del recurso | Compartir tu archivo |
| **Basado en roles (RBAC)** | El **puesto** | Rol "Contabilidad" |
| **Basado en reglas** | **Reglas globales** que aplican a todos | ACL de firewall, "nadie accede fuera de horario" |
| **Basado en atributos (ABAC)** | Atributos de usuario, recurso y **contexto** | Finanzas + dispositivo gestionado + España |
| **Restricción horaria** | Hora/día | Solo de 8 a 18 h |
| **Mínimo privilegio** | Solo lo necesario | — |

**MFA:** factores **algo que sabes / tienes / eres / dónde estás** (de **tipos distintos**). Implementaciones: **biometría** (huella, cara, iris, voz; errores: **FAR** = falsa aceptación, **FRR** = falso rechazo, **CER** = punto donde se igualan, cuanto más bajo mejor) · **tokens hardware** (llavero con OTP) y **software** (app autenticadora: **TOTP** basado en tiempo, **HOTP** basado en contador) · **llaves de seguridad** (FIDO2/U2F, **resistentes al phishing**). SMS = el factor más débil (SIM swapping).

**Contraseñas:** mejores prácticas = **longitud** (lo que más pesa), **complejidad**, **no reutilizar**, **caducidad/expiración** (NIST hoy recomienda cambiar solo si hay sospecha), **edad mínima** (*age*: impide cambiarla varias veces seguidas para volver a la antigua) e **historial**. **Gestores de contraseñas**. **Passwordless** (FIDO2/passkeys, biometría, enlaces mágicos).

**PAM** (*Privileged Access Management*): **permisos just-in-time** (privilegios solo cuando se necesitan y durante un tiempo) · **password vaulting** (bóveda que guarda y rota las contraseñas privilegiadas; el admin no las conoce) · **credenciales efímeras** (temporales, caducan solas). Además: grabación de sesiones.

## Automatización y orquestación (obj. 4.7)

- **Casos de uso:** aprovisionar usuarios y recursos, **guard rails** (barreras que impiden configuraciones inseguras), **grupos de seguridad**, **creación de tickets**, **escalado**, habilitar/deshabilitar servicios y accesos, **CI/CD con pruebas**, **integraciones y APIs**. **SOAR** = orquestación y respuesta automatizada con *playbooks*.
- **Beneficios:** eficiencia/ahorro de tiempo, **imponer baselines**, configuraciones estándar, **escalar de forma segura**, **retención de empleados** (menos tareas repetitivas), **tiempo de reacción**, **multiplicador de fuerza**.
- **Consideraciones:** **complejidad**, **coste**, **punto único de fallo**, **deuda técnica**, **mantenimiento continuo** (*ongoing supportability*).

## 23 · Respuesta a incidentes (obj. 4.8 y 4.9)

**Proceso (en orden):** **Preparación** (plan, equipo CSIRT, herramientas, formación) → **Detección** → **Análisis** (confirmar, alcance, priorizar) → **Contención** (aislar para que no se extienda) → **Erradicación** (eliminar la causa: malware, cuentas) → **Recuperación** (restaurar y vigilar) → **Lecciones aprendidas** (mejorar el plan).

- **Formación** del equipo y del personal. **Pruebas:** **tabletop** (ejercicio de mesa, se discute un escenario sin tocar sistemas) vs. **simulación** (se ejecuta el escenario de forma práctica).
- **Análisis de causa raíz** (por qué ocurrió, no solo qué) · **threat hunting** (buscar **proactivamente** amenazas ocultas que no han saltado alertas, con hipótesis).

**Forense digital:**
- **Legal hold** = orden de **conservar** datos relevantes para un litigio (suspende la destrucción).
- **Cadena de custodia** = registro de quién tuvo la evidencia, cuándo y qué hizo → mantener su validez.
- **Adquisición** según **orden de volatilidad** (de más a menos volátil: **caché/registros de CPU → RAM → archivos temporales/swap → disco → logs remotos → backups/medios de archivo**); copia bit a bit (imagen) con **bloqueador de escritura** y **hash** para probar integridad.
- **Preservación** (guardar original intacto, trabajar sobre copias) · **Reporte** (informe objetivo) · **E-discovery** (localizar y entregar información electrónica en un proceso legal).

**Fuentes de datos para investigar (4.9):**

| Log | Qué aporta |
|---|---|
| **Firewall** | Conexiones permitidas/bloqueadas, IPs y puertos |
| **Aplicación** | Errores, accesos y acciones dentro de la app |
| **Endpoint** | Procesos, archivos, EDR |
| **Seguridad del SO** | Windows: Visor de eventos (Seguridad: logons, cambios de privilegios) · Linux: `/var/log` (auth.log, secure) |
| **IDS/IPS** | Alertas de firmas/anomalías |
| **Red** | Switches, routers, NetFlow, DNS, DHCP |
| **Metadatos** | Datos sobre los datos: cabeceras de correo, EXIF de fotos, fechas de archivo |

Otras fuentes: **escaneos de vulnerabilidades**, **informes automatizados**, **dashboards**, **capturas de paquetes** (pcap con Wireshark/tcpdump: el **contenido** completo, a diferencia de NetFlow).

## Trampas del dominio 4

- **COPE** = empresa con uso personal · **CYOD** = el empleado elige de una lista · BYOD = suyo. **Site survey / heat map** = colocar APs.
- Cookie **HttpOnly** → XSS · **Secure** → solo HTTPS · **SameSite** → CSRF.
- **Enumeración** = descubrir activos · sanitizar ≠ destruir · **certificado** de destrucción con terceros.
- **CVE** = identificador · **CVSS** = puntuación (0–10). Escaneo **credencializado** = más preciso. Falso **negativo** = el peor.
- **SCAP** = automatizar cumplimiento · **SNMP trap** = el dispositivo avisa solo · **NetFlow** = metadatos, **pcap** = contenido.
- **SELinux** = MAC en Linux · **GPO** = Windows. Honeytoken = credencial señuelo.
- **SAML** = XML, IdP/SP · **OAuth** = **autorización** · **OIDC** = **autenticación** sobre OAuth · LDAPS = **636**.
- **Basado en reglas** = reglas globales · **RBAC** = rol · **ABAC** = contexto. **FIDO2** = resistente al phishing · **CER** baja = mejor biometría.
- PAM: **JIT**, **vaulting**, **efímeras**. Automatización: riesgo de **SPOF** y **deuda técnica**.
- IR: **contención antes de erradicación**; lecciones aprendidas al final. **Tabletop** = discusión · simulación = práctica. **Threat hunting** = proactivo.
- Orden de volatilidad: **CPU/caché → RAM → swap → disco → remotos → archivos**. **Legal hold** = conservar · cadena de custodia = trazabilidad.
