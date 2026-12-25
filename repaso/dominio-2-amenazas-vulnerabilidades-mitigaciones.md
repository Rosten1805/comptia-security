# Dominio 2 · Amenazas, vulnerabilidades y mitigaciones (22 %)

## 06 · Amenazas, actores y vectores (obj. 2.1 y 2.2)

**Actor de amenaza** = persona/grupo con **intención, medios y oportunidad**. **Intención** = *qué* quiere · **Motivación** = *por qué*.

| Motivación | Ejemplo | Actor típico |
|---|---|---|
| **Data exfiltration** | Robar BD de clientes para venderla | Crimen org., APT |
| **Espionage** | Observar en silencio mucho tiempo | Estado-nación, competidor |
| **Service disruption** | DDoS en Black Friday | Hacktivista, crimen org. |
| **Blackmail** | Ransomware con doble extorsión | Crimen org. |
| **Financial gain** | Troyano bancario | Crimen org. |
| **Philosophical/political** | Defacement de una petrolera | Hacktivista |
| **Ethical** | *Whistleblowing* (aunque sea ilegal) | Interno, hacktivista |
| **Revenge** | Exempleado borra registros | Amenaza interna |
| **Disruption/chaos** | "A ver qué pasa" | Sin habilidades |
| **War** | Cortar electricidad en un conflicto | Estado-nación |

**Atributos:** **interno/externo** · **recursos/financiación** · **sofisticación/capacidad**. **APT** (*Advanced Persistent Threat*) = máximo en todo: oculto meses/años, normalmente estado-nación.

| Actor | Origen | Recursos | Sofist. | Busca | Rasgos clave |
|---|---|---|---|---|---|
| **Estado-nación** | Ext. | Muy altos | Muy alta | Espionaje, guerra, sabotaje infra. crítica, desinformación, dinero (Corea del Norte) | APT, **falsa bandera** (*Olympic Destroyer*), *Stuxnet* (USB → red air-gapped) |
| **Crimen organizado** | Ext. | Altos | Alta | **Dinero** | Funciona como empresa; ransomware, cobro en cripto. Defensa: segmentación + backups aislados |
| **Hacktivista** | Ext. (a veces int.) | Variables | Variable | Atención para su causa (**no se esconde**) | Defacement, DDoS, **doxxing**, filtraciones |
| **Sin habilidades** (*script kiddie*) | Ext. | Muy bajos | Muy baja | Fama, diversión, caos | Usa herramientas que **no entiende** (LOIC); va a por lo fácil → parches, hardening |
| **Amenaza interna** | **Int.** | Var. | Var. | Venganza, dinero **o error** | Maliciosa o negligente; mínimo privilegio, separación de funciones, UEBA, baja inmediata |
| **Shadow IT** | **Int.** | — | — | **Comodidad** (no maliciosa) | TI sin autorización (SaaS, Drive personal, USB, router propio, BYOD) |

**Shadow IT:** surge por procesos lentos, restricciones y falta de formación. Riesgos: datos sin cifrar/backup, malware, incumplimiento (GDPR), **más superficie de ataque** ("no se protege lo que no se conoce"). Mitigación: **descubrimiento de activos/inventario, CASB**, gestión de cambios ágil, AUP, formación, MDM/COPE/CYOD, alternativas aprobadas cómodas.

**Vector** = el camino de entrada · **Superficie de ataque** = todos los puntos expuestos.

| Vector | Detalle |
|---|---|
| **Mensajes** | Email (phishing), SMS (smishing), IM |
| **Imágenes** | Código oculto en imágenes (esteganografía, campaña *Stegano*) |
| **Archivos** | .zip, .docx con macros, .pdf, .exe → antimalware, bloquear macros, sandbox |
| **Voz** (vishing) | Suplanta banco/soporte con urgencia |
| **Extraíbles** | USB infectado, **baiting** (USB en el aparcamiento) → bloquear USB, sin autorun |
| **Software vulnerable** | **Client-based** (agente instalado) vs. **agentless** (vía navegador, fallo en servidor) |
| **Sin soporte (EOL)** | Sin parches (Win 7, Server 2008) → retirar o **aislar + compensatorio** |
| **Redes inseguras** | Wi-Fi (evil twin), cableada (puertos sin 802.1X), Bluetooth (bluejacking/bluesnarfing) |
| **Puertos abiertos** | Telnet, FTP, RDP expuesto sin necesidad |
| **Credenciales por defecto** | admin/admin en IoT, cámaras (botnet **Mirai**) |
| **Cadena de suministro** | **MSP**, **vendors** (*SolarWinds*), **suppliers** (hardware alterado) |
| **Humanos** | Ingeniería social (sección 10) |

**Reducir superficie:** quitar software/puertos/cuentas sin uso, mínimo privilegio, parchear, cambiar credenciales por defecto, aislar EOL, inventario. Defensa en capas: técnica, física, humana.

## 07 · Vulnerabilidades (obj. 2.3)

**Amenaza** = quien/qué causa daño (el ladrón) · **Vulnerabilidad** = la debilidad (puerta abierta) · **Riesgo** = probabilidad × impacto · **Exploit** = código/técnica que aprovecha la vulnerabilidad.

**Lista oficial 2.3:** *Application* (memory injection, buffer overflow, race conditions TOC/TOU, malicious update) · *OS-based* · *Web-based* (SQLi, XSS) · *Hardware* (firmware, EOL, legacy) · *Virtualization* (VM escape, resource reuse) · *Cloud-specific* · *Supply chain* (service, hardware, software provider) · *Cryptographic* · *Misconfiguration* · *Mobile* (side loading, jailbreaking) · *Zero-day*.

| Vulnerabilidad | Qué es | Defensa clave |
|---|---|---|
| **Memory injection** | Código malicioso en la RAM de un proceso legítimo (hereda permisos, **fileless**, inyección de DLL) | EDR, parches |
| **Buffer overflow** | Más datos de los que caben → sobrescribe memoria contigua → crash o ejecución de código | **Validación de entradas, DEP** (memoria "solo datos"), **ASLR** (direcciones aleatorias), lenguajes seguros (Rust, Java), SAST/DAST |
| **Race condition TOC/TOU** | Entre la **comprobación** (TOC) y el **uso** (TOU) el atacante cambia el recurso (archivo por enlace, doble retirada de saldo) | **Operaciones atómicas / locks**, hashes de archivos, HIPS, SELinux |
| **Malicious update** | Update falso o legítimo comprometido (por canal oficial = supply chain, SolarWinds) | **Code signing**, verificar hash, solo fuentes oficiales, WSUS, probar antes |
| **OS-based** | Escalada de privilegios, malware, robo de datos, rastreo; SO **EOL** sin parches (XP, 7) | Parchear (probando antes, no dejar de parchear); EOL → aislar + compensatorio |
| **SQLi** | SQL en un campo (`' OR '1'='1`) → ataca al **servidor/BD** | **Consultas parametrizadas**, validación, mínimo privilegio en la cuenta de BD, WAF |
| **XSS** | Script (`<script>`) que se ejecuta en el **navegador de la víctima** (roba cookies). **Reflejado** (enlace, requiere clic) · **Almacenado** (en BD, afecta a todos, el peor) · **DOM** (solo navegador) | **Codificación de salida, CSP**, sanear entradas, frameworks seguros, WAF |
| **Firmware** | BIOS/UEFI malicioso actúa **antes del SO** | Solo fabricante, firma, **Secure Boot** |
| **EOL vs. legacy** | EOL = fecha oficial sin soporte · Legacy = antiguo/desfasado (router solo WEP), no siempre EOL | Reemplazo por ciclo de vida; **aislar** lo que quede |
| **VM escape** | Desde una VM se salta al **hipervisor/host** y a todas las VMs | Actualizar hipervisor, aislamiento |
| **Resource reuse** | Memoria/disco virtual no limpiado que lee otra VM (multitenencia) | **Borrado seguro** antes de reasignar |
| **Supply chain** | Ataque **indirecto** vía proveedor de **hardware** (chips falsos), **software** (SolarWinds: ~18 000 orgs, update de Orion firmado) o **servicio/MSP** (afecta a todos sus clientes) | **Due diligence**, cláusulas/derecho a auditar, **SBOM**, distribuidores autorizados, monitorización |
| **Criptográfica** | Algoritmo débil, mala implementación (clave por email) o **mala gestión de claves** (cortas, predecibles, en el código, sin rotar) | AES-256, RSA 2048+, ECC, SHA-256; desactivar SSL/TLS 1.0-1.1 (evita **downgrade**); HSM/TPM |
| **Misconfiguration** | admin/admin (Mirai), servicios innecesarios, sin hardening, permisos "Everyone", bucket público, errores detallados, logs/cifrado off, Telnet/FTP | **Hardening**: cambiar defaults, desactivar lo sobrante, **baselines (CIS)**, escaneos, gestión de cambios |
| **Móviles** | Sin updates, Wi-Fi pública, PIN débil, **jailbreak (iOS)/root (Android)** quitan protecciones, **sideloading** (apps fuera de tienda) | **MDM** (detecta jailbreak, bloquea sideloading, cifra, borrado remoto), VPN, no root |
| **Zero-day** | Fallo **sin parche** (fabricante con 0 días). Si hay parche y no se aplica → **falta de parcheo**, no zero-day | **Defensa en profundidad**, segmentación, mínimo privilegio, **EDR heurístico/comportamiento** (no firmas), threat intel |

- **Débiles:** DES (56 bits), 3DES, RC4, MD5, SHA-1, WEP, SSL, TLS 1.0/1.1. **Fuertes:** AES, RSA largo, **ECC (claves cortas → móviles/IoT)**, SHA-256. **Kerckhoffs:** el algoritmo puede ser público, la **clave** es el secreto.
- Redes/firewalls: puertos en claro (80 HTTP, 21 FTP), credenciales débiles, sin cifrado.
- **WannaCry** usó **EternalBlue** (parche existía 2 meses antes → falta de parcheo).
- **Nube:** accesible 24/7 desde cualquier sitio → **MFA**. Fugas (bucket público, causa nº 1), credenciales débiles/claves en código, **APIs inseguras**, account hijacking, multitenencia, falta de logs, Shadow IT. Modelos: on-premises (control total), nube, híbrido.

**Ransomware:** cifra y pide rescate (cripto) → **disponibilidad**; **doble extorsión** (roba antes) → también confidencialidad. **RaaS** = alquiler a afiliados. Indicadores: extensiones nuevas, nota de rescate, picos de disco, borrado de shadow copies. Defensa: **backups offline/inmutables probados (3-2-1: 3 copias, 2 soportes, 1 fuera)**, parches, cerrar RDP + MFA, EDR, segmentación, mínimo privilegio, plan de respuesta (aislar).

| Responsabilidad compartida | IaaS | PaaS | SaaS |
|---|---|---|---|
| Físico, hardware, red | Proveedor | Proveedor | Proveedor |
| Sistema operativo | **Cliente** | Proveedor | Proveedor |
| Aplicación | **Cliente** | **Cliente** | Proveedor |
| **Datos, identidades, accesos** | **Cliente** | **Cliente** | **Cliente** |

**CSPM** = vigila la configuración cloud (bucket público) · **CASB** = visibilidad/control del uso de la nube y Shadow IT · cifrado, gestión de secretos, logs al SIEM, backups fuera del proveedor.

## 08 · Indicadores de actividad maliciosa (obj. 2.4)

**Vector de amenaza** = vía posible (ventana abierta) · **Vector de ataque** = método concreto usado (entrar y robar).

| Malware | Rasgo clave | Detalle / defensa |
|---|---|---|
| **Virus** | Se adjunta a archivos y **necesita acción del usuario** | Tipos: macro, boot sector (antes del SO), programa, **polimórfico** (cambia código → evade firmas), **metamórfico** (se reescribe entero), **fileless** (en memoria, PowerShell), script |
| **Gusano** | Se propaga **solo** por la red (puertos/servicios vulnerables) | Consume ancho de banda, DoS, crea botnets → parches, firewall, **VLANs**, mínimo privilegio |
| **Troyano** | **Se disfraza** de legítimo, **no se replica** | **RAT** (control remoto), bancario, **dropper/downloader** (instala otro malware), espía → fuentes verificadas, allow lists |
| **Ransomware** | Cifra y pide rescate; doble extorsión | Víctima: **aislar → no pagar → notificar → documentar → verificar limpieza → restaurar** |
| **Rootkit** | **Privilegios root + ocultación** (modifica kernel/SO) | Modo usuario, **kernel**, **bootkit** (MBR/UEFI), **firmware** (sobrevive a reinstalar). Detectar: comportamiento, anti-rootkit, **FIM**, arrancar desde medio externo. Prevenir: **Secure Boot**. Si aparece → **reinstalar** |
| **Spyware** | Espía oculto (teclas, pantalla, cámara) | HIPS, antimalware, navegación segura |
| **Keylogger** | Registra teclas. **Software** u **hardware** (entre teclado y PC, el antivirus no lo ve) | **MFA**, teclado en pantalla, **revisión física**, sin permisos de instalación |
| **Botnet** | Equipos zombi (IoT) controlados por **C2** | Usada para DDoS |
| **Bomba lógica** | Código latente que se activa por **condición** (fecha, salir de nómina, 30 días sin login); no se replica | Típica de **internos**. Defensa: **revisión de código**, gestión de cambios, auditorías, mínimo privilegio, backups, separación de funciones, vacaciones obligatorias, rotación, baja inmediata |
| **Backdoor** | Acceso oculto | — |
| **Bloatware** | Software innecesario preinstalado | Amplía superficie de ataque |

**Detección:** por **firmas** (no ve lo nuevo/polimórfico) vs. **heurística/comportamiento** (falsos positivos).

**DDoS** (disponibilidad): DoS = 1 origen (bloquear IP) · **DDoS = muchos (botnet)**.

| Tipo DDoS | Cómo |
|---|---|
| Volumétrico | Satura ancho de banda |
| Protocolo | **SYN flood** (conexiones TCP a medias) |
| Aplicación (capa 7) | Peticiones legítimas pero costosas |
| **Amplificación** | Petición pequeña → respuesta enorme (DNS, NTP ×50-100) |
| **Reflexión** | IP de origen falsificada (la de la víctima) → otros responden a la víctima |

Puede ser **cortina de humo** para otro ataque. Mitigar: ancho de banda, **anti-DDoS en la nube/CDN** (Cloudflare, Akamai), IDS/IPS, **rate limiting**, redundancia/balanceo.

| Ataque DNS (DNS = nombre → IP) | Qué hace |
|---|---|
| **Spoofing / cache poisoning** | Respuestas falsas en la caché → web falsa. Defensa: **DNSSEC** (firma respuestas) |
| **DNS hijacking** | Cambia la configuración DNS del equipo/router/registro del dominio |
| **DNS tunneling** | Datos o canal **C2** escondidos en consultas DNS (subdominios largos/aleatorios) |
| **Amplificación DNS** | Servidores DNS abiertos para DDoS |
| **Pharming** | Redirigir vía DNS o archivo `hosts` |

Indicadores DNS: cambios no autorizados, redirecciones, certificados que no coinciden. Defensas: DNSSEC, antimalware endpoint, monitorizar/filtrar DNS, formación.

**Inalámbricas** (mitigar = reducir riesgo, no eliminar):

| Amenaza | Qué es |
|---|---|
| **Evil twin** | AP falso con el **mismo SSID** |
| **Rogue AP** | AP conectado a la red interna **sin permiso** |
| **Desautenticación** | Expulsa usuarios con tramas falsas (captura handshake / empuja al evil twin) |
| **Wardriving** | Mapear redes en coche |
| Sniffing / **Jamming** | Escuchar / interferir la radio |
| Bluejacking / **Bluesnarfing** / clonación RFID-NFC | Mensajes no solicitados / robo de datos Bluetooth / copiar tarjetas |

Defensas: **WPA3 (SAE**, resiste diccionario offline), **WPA3-Enterprise + 802.1X + RADIUS**, firewall Wi-Fi, **VLAN para invitados e IoT**, **WIDS/WIPS** y site surveys, **802.11w** (tramas de gestión protegidas). **No usar WEP, WPA/TKIP, WPS.** Cambiar contraseña del AP, firmware al día. Usuarios: VPN en Wi-Fi pública.

**On-path (antes MITM):** tercero **entre** dos partes que lee/modifica. Técnicas: evil twin, **ARP poisoning** (red local, "yo soy el router"), DNS spoofing, **SSL stripping** (HTTPS → HTTP), **man-in-the-browser** (troyano en navegador cambia la transferencia). Defensa: **TLS/HTTPS, HSTS** (frena SSL stripping), **VPN/IPsec**, no aceptar avisos de certificado, MFA, **DAI + DHCP snooping**, 802.1X. Aviso de certificado inválido en sitio conocido → posible on-path.

**Credential replay:** capturar y **reutilizar** credenciales/hash/token. Variantes: **pass-the-hash** (NTLM, sin la contraseña en claro), **session hijacking** (cookie), **credential stuffing** (por reutilizar contraseñas). Captura vía phishing, sniffers, keyloggers, on-path. Defensa: **MFA** (OTP caducan) + **cifrado en tránsito** (HTTP→HTTPS, FTP→SFTP/FTPS, Telnet→SSH, IPsec), timestamps/**nonces** (Kerberos), contraseñas únicas (gestor), SIEM/UEBA (viaje imposible, sesiones concurrentes), **geofencing**.

**Los 9 indicadores oficiales de 2.4:**

| Indicador | Ejemplo |
|---|---|
| **Account lockout** | Cuenta bloqueada por la mañana → fuerza bruta |
| **Concurrent session usage** | En su puesto y a la vez por VPN |
| **Blocked content** | Proxy bloquea conexiones repetidas a un C2 |
| **Impossible travel** | Madrid 10:00 y Singapur 10:15 |
| **Resource consumption** | CPU/red disparados (criptominería, exfiltración) |
| **Resource inaccessibility** | Archivos cifrados, servicio caído |
| **Out-of-cycle logging** | Actividad a las 3:00 o fuera de ventana |
| **Published/documented** | Tus datos a la venta en la dark web |
| **Missing logs** | Huecos → el atacante borra huellas |

- **Contraseñas:** **fuerza bruta** = 1 cuenta, muchos intentos (bloqueos) · **password spraying** = pocas contraseñas comunes contra **muchas cuentas** (evita bloqueo) · diccionario · con el archivo de hashes → **offline** (sin bloqueos) → *salting*.
- **Físicos:** fuerza bruta física, **clonación RFID**, ataques ambientales (climatización, energía, incendio).
- **Criptográficos:** downgrade, colisión, cumpleaños. **Aplicación:** inyección, buffer overflow, replay, escalada de privilegios, **CSRF/SSRF**, **directory traversal** (`../../etc/passwd`).
- **Análisis de malware** (siempre en **sandbox** aislado): **estático** (sin ejecutar: hash, cadenas, cabeceras; falla con ofuscado) vs. **dinámico** (ejecutar y observar; algunos detectan la VM). Pasos: aislar y conservar evidencia → hash + threat intel → estático → dinámico → extraer **IoC** → buscar otros infectados y bloquear → documentar.
- **IoC** = ya hubo compromiso · **IoA** = ataque en curso.

## 09 · Criptografía (obj. 1.4 y ataques de 2.4)

**Criptografía** (crear) + **criptoanálisis** (romper) = **criptología**. Texto plano → (algoritmo/*cipher* + **clave**) → texto cifrado. Aporta C, I, autenticidad y no repudio. **Kerckhoffs:** algoritmo público, clave secreta. **Claves efímeras** (una por sesión) → **perfect forward secrecy**. Cada bit extra **duplica** combinaciones (256 bits = 2¹²⁸ veces más que 128), pero el diseño del algoritmo importa. **Rotar** claves limita daños.

| Estado de los datos | Protección |
|---|---|
| **En reposo** (disco, BD, backups) | FDE, cifrado de BD/archivo |
| **En tránsito** (web, correo, VPN) | TLS, IPsec, SSH |
| **En uso** (RAM/CPU) | **Enclave seguro**, cifrado homomórfico |

| | **Simétrico** | **Asimétrico** | **Híbrido** |
|---|---|---|---|
| Claves | 1 compartida | Par pública/privada | Ambas |
| Velocidad | Rápido (grandes volúmenes) | Lento | Rápido en datos |
| Problema | Distribución, escalabilidad **n(n−1)/2** (10 usuarios = 45), **sin no repudio** | Custodiar la privada | — |
| Ejemplos | **AES** (128/192/256, estándar), ChaCha20 (flujo, móviles), Twofish; obsoletos: **DES** (56), **3DES**, **RC4**, Blowfish | **RSA** (factorizar, 2048+), **ECC** (curvas, ECC-256 ≈ RSA-3072 → **móviles/IoT**, ECDSA, ECDH), **Diffie-Hellman** (solo **acuerda** clave, no cifra; ECDHE = forward secrecy), ElGamal | **TLS**, VPN, correo cifrado |

- **Confidencialidad** → cifrar con **pública del receptor** (descifra su privada). **Firma** → **privada del emisor** (verifica su pública).
- **Híbrido:** genera clave de sesión simétrica → cifra datos → cifra la clave de sesión con la pública del receptor → receptor la abre con su privada. Nueva clave por sesión.
- **Bloques** (bloques fijos de 128 bits, AES, 3DES) → almacenamiento · **Flujo** (bit a bit, ChaCha20, RC4) → tiempo real. Operaciones base: **sustitución** (César) y **transposición** (reordenar), en muchas rondas.
- **Cuántica** amenaza RSA/ECC → **criptografía poscuántica**.

**Hashing:** entrada cualquiera → salida **fija**, **unidireccional**, **no es cifrado** → **integridad**. Propiedades: determinista, **efecto avalancha**, resistencia a colisiones y a preimagen, rápido.
Algoritmos: **MD5** (128, roto) · **SHA-1** (160, roto 2017) · **SHA-2** (256/512, estándar) · SHA-3 · RIPEMD-160 · **HMAC** (hash con clave → integridad + autenticidad). Usos: verificar descargas, guardar contraseñas, firmas, blockchain, forense.

| Ataque | Defensa |
|---|---|
| **Colisión** (2 entradas, mismo hash) | SHA-256+ |
| **Cumpleaños** (probabilidad: 23 personas → 50 %) | Hashes largos |
| **Pass-the-hash** (Mimikatz, NTLM) | Parches, MFA, Credential Guard, **Kerberos** |
| Diccionario/fuerza bruta **offline** | Salting + key stretching |
| **Rainbow tables** (precalculadas) | **Salting** |
| **Downgrade** | Desactivar versiones antiguas |

- **Sal** = valor aleatorio antes del hash, se guarda junto al hash (**no es secreta**) → misma contraseña, hashes distintos. **Pimienta** = secreta, fuera de la BD.
- **Key stretching** = hash miles de veces: **PBKDF2, bcrypt, scrypt, Argon2**. **Nonce** = valor de un solo uso → contra **replay**. **Bloqueo de cuenta** frena fuerza bruta online (no offline).

**Firma digital** = **autenticidad + integridad + no repudio**, **no confidencialidad**. Crear: hash → cifrar hash con **privada del emisor**. Verificar: recalcular hash, descifrar firma con **pública del emisor**, comparar. Estándar **DSS** (DSA); algoritmos RSA, **ECDSA**, EdDSA. Usos: code signing, contratos, **S/MIME**, certificados, **DNSSEC**.

**PKI** = sistema completo (hardware, software, personas, políticas) para crear, distribuir, validar y revocar certificados (≠ simple criptografía asimétrica).

| Componente | Función |
|---|---|
| **Certificado (X.509)** | Vincula **identidad ↔ clave pública**. Campos: versión, **nº de serie** (revocación), algoritmo, **emisor**, **sujeto** (CN/**SAN**), clave pública, validez, extensiones |
| **CA** | **Emite y firma** |
| **RA** | **Verifica la identidad** del solicitante |
| **VA** | Responde si sigue válido |
| **CSR** | Solicitud con clave pública + datos (organización, dominio, país). La **privada nunca sale** del servidor |
| **CA raíz** | *Root of trust*, **autofirmada**, preinstalada, **offline**. **Intermedias** emiten el día a día. Cadena servidor → intermedia → raíz |

- Tipos: **autofirmado** (interno, sin confianza pública) · terceros (DigiCert, Let's Encrypt) · **DV** (dominio) · **OV** (organización) · **EV** (verificación legal exhaustiva) · **comodín** `*.empresa.com` (subdominios de un nivel) · **SAN** (varios nombres distintos).
- **Revocación:** **CRL** (lista descargable, puede estar desfasada) · **OCSP** (consulta en tiempo real) · **OCSP stapling** (el servidor adjunta la respuesta, más rápido y privado).
- **Key escrow** = copia de claves para recuperarlas (empleado que se va); riesgo si se compromete → acceso restringido, **M of N**.
- **TLS:** SSL 2/3 y TLS 1.0/1.1 → **deshabilitar**; TLS 1.2 aceptable; **TLS 1.3 recomendado**. Aporta C + autenticación (certificado) + I. HTTPS: servidor envía certificado → navegador valida (CA, fechas, dominio, revocación) → acuerdan clave simétrica (ECDHE) → datos con AES/ChaCha20 = **híbrido**.

**Esteganografía** = oculta la **existencia** del mensaje (cifrado oculta el contenido). Métodos: **LSB** en píxeles, audio/vídeo, espacios en blanco. Legítimo: marcas de agua · Malicioso: **exfiltración** saltando la DLP, C2. Detectar: tamaños, hashes, estegoanálisis, controles de salida/DLP.
**Blockchain** = bloques con hash propio + **hash del anterior**, **descentralizado**, **open public ledger** → **integridad/inmutabilidad, no confidencialidad**. Usos: registros inmutables, cadena de custodia, cadena de suministro.

| Nivel de cifrado | Ejemplo |
|---|---|
| **Disco completo (FDE)** | BitLocker, FileVault, LUKS |
| Partición / Volumen | Partición de datos / volumen lógico |
| **Archivo** | EFS, ZIP cifrado |
| **Base de datos** | TDE |
| **Registro** (*record*) | Solo la columna "nº de tarjeta" |

- **SED** (Opal) = disco que se cifra por hardware. **FDE protege en reposo** (portátil perdido/robado), **no** con el equipo encendido y desbloqueado ni frente a malware en sesión. La contraseña de Windows no protege el disco.
- **TPM** = chip en la placa: guarda claves (no salen), genera aleatorios, **measured boot** (si detecta bootkit no libera la clave), **atestación**. BitLocker + TPM (+ PIN). Clave de recuperación **fuera del equipo**.
- **HSM** = dispositivo dedicado (PCIe, appliance, nube: CloudHSM; USB/smartcard) que genera, usa y destruye claves que **nunca salen**; **tamper-resistant** (borra claves). Usos: clave de la **CA raíz**, pagos (**PCI DSS**), code signing, aceleración TLS, claves maestras de BD. **FIPS 140-2/140-3** (NIST, 4 niveles: 1 algoritmos aprobados · 2 **evidencia** de manipulación + roles · 3 **resistencia** (borra claves) + identidad · 4 resiste ataques ambientales).
- **KMS** = ciclo de vida de claves a escala (AWS KMS, Azure Key Vault), a menudo sobre HSM.
- **Enclave seguro** (Apple Secure Enclave, Intel SGX, ARM TrustZone, AMD SEV) = zona aislada del procesador, memoria cifrada; **ni el SO ni el admin** ven dentro → **datos en uso** (huella: la plantilla nunca sale, solo responde sí/no).

| | TPM | HSM | Enclave |
|---|---|---|---|
| Qué | Chip en la placa | Dispositivo dedicado | Zona del procesador |
| Alcance | Un equipo | Toda la organización | Un proceso |
| Uso | FDE, arranque medido | PKI, pagos, firma de código | Biometría, datos en uso |

| Ofuscación | Qué hace | ¿Reversible? | Uso |
|---|---|---|---|
| Cifrado | Ilegible con clave | Sí, con clave | Reposo y tránsito |
| Hashing | Huella fija | **No** | Integridad, contraseñas |
| **Tokenización** | Sustituye por token aleatorio; relación en **bóveda** (no es cifrado) | Solo vía bóveda | **Pagos, PCI DSS** (saca sistemas del alcance) |
| **Enmascaramiento** | Versión falsa con mismo formato (`****1234`) | Normalmente no | **Desarrollo, QA, formación** |
| **Esteganografía** | Esconde dentro de otro archivo | Sí, si se conoce el método | Marcas de agua / exfiltración |

**Ofuscación de código** = código difícil de leer (protege PI; también la usa el malware para evadir).

## 10 · Ingeniería social (obj. 2.2 y 5.6)

**Ingeniería social** = engañar **a las personas**, no al sistema (confianza, prisa, miedo, ganas de ayudar). Físicas: **tailgating/piggybacking** (colarse detrás), **shoulder surfing**, **dumpster diving**, USB cebo.

| Desencadenante | Ejemplo |
|---|---|
| **Autoridad** | "Soy el jefe de TI, auditoría urgente, dame tu contraseña" |
| **Urgencia** | "Ábreme, llego tarde a la reunión" |
| **Prueba social / consenso** | "Todos tus compañeros ya lo han rellenado", reseñas falsas |
| **Escasez** | "Solo quedan 5 con descuento" |
| **Simpatía** (*liking*) | "Empleado nuevo" que charla de fútbol y pide acceso |
| **Miedo / intimidación** | Correo "del FBI" con amenazas |
| **Familiaridad** | "Soy de la oficina de Sevilla, ¿te acuerdas?" |

Combinación clásica: **autoridad + urgencia**. Defensa: formación, **verificar por otro canal**, políticas, cultura de decir "no", vestíbulos de control contra tailgating.

| Técnica | Canal | Objetivo / pista |
|---|---|---|
| **Phishing** | Correo | **Masivo**, entidad de confianza |
| **Spear phishing** | Correo u otros | Persona/grupo concreto con **datos personales** (OSINT) |
| **Whaling** | Correo u otros | **Altos directivos** (CEO, CFO) |
| **Vishing** | Voz | Caller ID spoofing, voces clonadas con IA; colgar y llamar al oficial |
| **Smishing** | SMS / mensajería | Enlace acortado a web falsa |
| **Quishing** | Códigos QR | — |
| **BEC** | Correo corporativo | Finanzas y RR. HH., transferencias, **a menudo sin malware** |

- Indicadores de correo sospechoso: urgencia, peticiones inusuales (tarjetas regalo), **URL que no coincide** al pasar el ratón, errores, remitente dudoso, adjuntos inesperados, saludo genérico.
- Contramedidas: formación + simulaciones, verificación, **filtros de correo, SPF/DKIM/DMARC**, **MFA** (mejor **FIDO2**, resistente al phishing), Zero Trust.

**Misinformation** = falsa **sin intención** (lo cree cierto) · **Disinformation** = falsa **deliberada** ("**dis**eñada"; campañas orquestadas). La desinformación se vuelve mala información al compartirla quien la cree. Riesgos: falsas alarmas, "parche urgente" malicioso, daño reputacional. Mitigar: formación, fact-checking, alfabetización mediática, higiene digital, **comunicación oficial rápida**, monitorizar la marca.

**Impersonation** = **adoptar la identidad** de alguien (persona, marca) · **Pretexting** = **inventar una historia** creíble con datos reales parciales (el "proveedor de tóner" que pregunta el modelo de impresora). Suelen ir juntas. Defensa: colgar y llamar al oficial, limitar información, canal de reporte.

| BEC | **Spoofing** | **Hijacking** |
|---|---|---|
| ¿Acceso a la cuenta? | **No**: falsifica remitente o dominio parecido | **Sí**: credenciales robadas, envía desde la cuenta real |
| Detección | SPF/DKIM/DMARC, revisar dominio | Más difícil → MFA, anomalías |

- **SPF** = registro DNS de **qué servidores pueden enviar** · **DKIM** = **firma** criptográfica del correo · **DMARC** = **política** si fallan (nada/cuarentena/rechazar) + informes.
- BEC típico: "hemos cambiado de banco", pedir a RR. HH. datos de nómina. Defensa: **verificar por otro canal + doble aprobación de pagos**.

**Watering hole** = comprometer una **web que el grupo visita habitualmente** (abrevadero); suele ir con **drive-by download** (infección sin interacción) y redirecciones, a veces solo para las IPs objetivo. Típico de APT. Diferencia con phishing: **la víctima va sola** al sitio. Defensa: parches de navegador/complementos, **EDR**, IDS/IPS, **filtrado web/DNS**, browser isolation, segmentación, auditorías web.

**Brand impersonation** = imitar una **marca** de forma **masiva** (webs clonadas, perfiles y anuncios falsos). Defensa: SPF/DKIM/DMARC, formación, **monitorización de marca + takedown**, MFA.
**Typosquatting** (*URL hijacking*) = dominios con errores: letra cambiada (`gogle.com`), otro TLD (`.co`), caracteres parecidos (`paypa1`, `rn`/`m`), **homógrafos** (cirílico), palabras añadidas (`empresa-login.com`). **El candado HTTPS no garantiza legitimidad.** Usuarios: marcadores, revisar URL. Empresa: **registrar variantes y redirigirlas**, vigilar dominios nuevos, filtrado DNS.

**Concienciación (5.6):** formación **continua y por rol** + **simulaciones de phishing** (medir clics, datos introducidos y **reportes**; formación correctiva **sin castigo**). Métricas: **baja la tasa de clics, sube la de reportes**. Comportamientos anómalos: **arriesgado** (dispositivos no autorizados), **inesperado** (horarios raros), **involuntario** (archivo al destinatario equivocado). Respuesta a phishing: **reportar (botón) → bloquear → revisar cuentas comprometidas → educar**. Temas: phishing, políticas/AUP, contraseñas y MFA, extraíbles, seguridad física (tailgating, bloqueo de pantalla, mesas limpias), teletrabajo (VPN), amenazas internas, viajes. Ciclo: **evaluación → desarrollo → ejecución → monitorización/reporte → mejora**. Capas: **personas** (formación) · **procesos** (doble aprobación) · **tecnología** (filtros, DMARC, MFA, EDR).

## 11 · Técnicas de mitigación (obj. 2.5)

| Técnica | Idea clave | Detalles |
|---|---|---|
| **Segmentación** | Dividir la red en zonas con **comunicación controlada** (router/firewall entre ellas) | Limita **movimiento lateral** y alcance, control de acceso, menos broadcast, **PCI DSS** (reduce alcance) |
| **VLAN** | Redes **lógicas** en el mismo switch; entre VLANs hace falta **capa 3** | Hospital: médicos / administración / invitados separados. **Invitados e IoT siempre en VLAN aparte**. Más: **microsegmentación** (por carga, Zero Trust), **DMZ**, subredes cloud con grupos de seguridad |
| **Aislamiento** | **Sin comunicación** (air gap) | Secretos, sistemas industriales/militares. Temporal: **aislar equipo infectado** / VLAN de cuarentena, **sandbox**. No invulnerable (Stuxnet por USB). Elegir según **sensibilidad** |
| **Control de acceso** | Quién (**sujeto**: usuario/proceso) accede a qué (**objeto**: archivo, impresora, BD) | Métodos: ACL, permisos del SO, firewall, cifrado. Protege C (ver), I (modificar), A (autorizados) |
| **Mínimo privilegio** | Solo los permisos necesarios | **Admins con dos cuentas** (estándar + privilegiada), apps con lectura si solo leen, evita **privilege creep** → revisar accesos. **Need to know** = solo la info de la tarea |
| **ACL** | Reglas quién/qué/cómo | Red (IP, puerto, protocolo), archivos (usuario/grupo), aplicaciones. **Orden de arriba abajo, gana la primera coincidencia, *implicit deny* al final** → el orden importa |
| **Permisos de archivos** | **r / w / x** para **propietario, grupo, otros** | Linux `-rwxr-x---`; r=4, w=2, x=1 → `chmod 750`; **`777` = error**. NTFS: Control total, Modificar, Lectura y ejecución, Leer, Escribir; share + NTFS → **gana el más restrictivo**. Asignar a **grupos**, documentar, auditar, denegar por defecto |
| **Allow list** | Solo se ejecuta lo **aprobado** (**denegar por defecto**) | Frena malware desconocido/zero-day y software no autorizado. **Deny list** = todo salvo lo bloqueado (antivirus de firmas). Identifica por **hash** (preciso, cambia con updates), **firma/editor** (todas las versiones), **ruta** (débil). Despliegue: **GPO (AppLocker/WDAC)**, MDM, EDR. Ideal en quioscos, TPV, industriales |
| **Parches** | Mitigan vulnerabilidades **conocidas** | Ciclo: **detección (CVE) → evaluación (CVSS) → remediación → validación (reescaneo)**. Empresa: **WSUS/Intune/SCCM**, probar, gestión de cambios, despliegue por fases/piloto, ventana de mantenimiento, **rollback**. **Out-of-band** = urgente fuera del Patch Tuesday. Sin parche posible → **compensatorios** (aislar, segmentar) |
| **Supervisión** | Monitorización **continua** sobre una **baseline** de lo normal | **SIEM** (centraliza y **correlaciona** logs), **DLP** (bloquea fuga de datos), **IDS** (pasivo, alerta), **IPS** (**inline**, bloquea; falsos positivos), firewall de red/host, **EDR/XDR** (aísla, mata procesos) |
| **Configuration enforcement** | Imponer **y mantener** la configuración segura; detectar **configuration drift** | Baselines (**CIS Benchmarks**), **GPO**, MDM, IaC (Ansible, Puppet), escáneres de cumplimiento. Riesgo típico: abrir **RDP 3389** sin autorización |
| **Gestión del cambio** | Ningún cambio sin planificar, evaluar y aprobar | **Justificación, análisis de impacto, plan (ventana), backout/rollback, pruebas, aprobación (CAB), documentación**. Frena cambios no autorizados e internos maliciosos |
| **Desmantelamiento** | **Retirar formalmente y sanear**, no solo apagar | Hardware: sobrescritura, **degaussing (solo magnéticos)**, destrucción física, reset de fábrica, **certificado de destrucción**. **SSD**: secure erase del fabricante, **borrado criptográfico** o destrucción. Sistemas: quitar credenciales, cuentas de servicio, certificados, DNS, reglas de firewall, monitorización, **actualizar inventario**. Datos: migrar/archivar/destruir según **retención legal** |
| **Hardening** | **Reducir la superficie de ataque** | **Cifrado** (HTTPS/SSH/SFTP; fuera HTTP/Telnet/FTP; FDE), **cerrar puertos/protocolos** (firewall de red y host), **protección del endpoint** (antimalware, firewall de host, **HIPS**, EDR), **cambiar contraseñas por defecto**, **quitar software innecesario/bloatware**. Además: parches/firmware, deshabilitar cuentas (invitado), quitar admin a usuarios, **Secure Boot** + contraseña BIOS, logs al SIEM, baseline, deshabilitar USB/arranque externo |

## Trampas del dominio 2

- Virus **necesita usuario** · gusano **solo** · troyano **engaña y no se replica** · rootkit **se oculta** (Secure Boot, reinstalar).
- Zero-day = **sin parche**; parche sin aplicar = **falta de parcheo**.
- SQLi → **consultas parametrizadas** · XSS → **codificación de salida/CSP** · buffer overflow → **validación, DEP, ASLR** · TOC/TOU → **atómico/locks**.
- Spraying = **muchas cuentas, pocas contraseñas** · fuerza bruta = **una cuenta**.
- Amplificación = respuesta **mayor** · reflexión = **IP falsificada**. Cache poisoning → **DNSSEC**.
- Evil twin = **mismo SSID** · rogue AP = **conectado sin permiso** · desconexiones repetidas = **deauth**.
- Mis- = **sin intención** · dis- = **deliberada**. Pretexting = **historia** · impersonation = **identidad**.
- SPF = **servidores** · DKIM = **firma** · DMARC = **política**. Tokenización → **pagos/PCI** · enmascaramiento → **pruebas**.
- Portátil robado → **FDE** · clave de la CA → **HSM** · datos en uso → **enclave**. Responsabilidad compartida: **datos y accesos siempre del cliente**.
