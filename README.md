# CompTIA Security+ (SY0-701) — Apuntes

Apuntes personales de estudio para la certificación CompTIA Security+ SY0-701.

## PDFs por sección

En [pdfs/](pdfs/) hay un PDF por sección con los apuntes ya completados, para estudiar o imprimir.
Para regenerarlos: `python scripts/build_pdfs.py` (requiere pandoc y Chrome/Edge).

## Hojas de repaso por dominio

En [repaso/](repaso/) hay un resumen condensado de cada dominio (tablas y frases cortas, con todos los temas y una lista de trampas de examen al final), en `.md` y en PDF listo para imprimir.
Para regenerar los PDFs: `python scripts/build_repaso.py`.

## Índice

### Sección 1: Sobre el curso

- [Cómo funciona el curso y recomendaciones](01-sobre-el-curso/01-como-funciona-el-curso-y-recomendaciones.md)
- [Orientación pedagógica y asesoría](01-sobre-el-curso/02-orientacion-pedagogica-y-asesoria.md)
- [Prácticas de role play con IA](01-sobre-el-curso/03-practicas-de-role-play-con-ia.md)

### Dominio 1: Conceptos generales de seguridad

**Sección 3: Tipos y categorías de controles**

- [Categorías de control de seguridad](dominio-1-conceptos-generales-de-seguridad/03-tipos-y-categorias-de-controles/01-categorias-de-control-de-seguridad.md)
- [Tipos de control de seguridad](dominio-1-conceptos-generales-de-seguridad/03-tipos-y-categorias-de-controles/02-tipos-de-control-de-seguridad.md)

**Sección 4: Conceptos generales de seguridad**

- [Tríada CIA: confidencialidad, integridad, disponibilidad](dominio-1-conceptos-generales-de-seguridad/04-conceptos-generales-de-seguridad/01-triada-cia-confidencialidad-integridad-disponibilidad.md)
- [Tríada DAD (lo opuesto a la CIA)](dominio-1-conceptos-generales-de-seguridad/04-conceptos-generales-de-seguridad/02-triada-dad-lo-opuesto-a-la-cia.md)
- [No repudio](dominio-1-conceptos-generales-de-seguridad/04-conceptos-generales-de-seguridad/03-no-repudio.md)
- [Autenticación, autorización y contabilidad (AAA)](dominio-1-conceptos-generales-de-seguridad/04-conceptos-generales-de-seguridad/04-autenticacion-autorizacion-y-contabilidad-aaa.md)
- [Zero Trust (confianza cero)](dominio-1-conceptos-generales-de-seguridad/04-conceptos-generales-de-seguridad/05-zero-trust-confianza-cero.md)
- [Análisis de brecha](dominio-1-conceptos-generales-de-seguridad/04-conceptos-generales-de-seguridad/06-analisis-de-brecha.md)

### Dominio 2: Amenazas, vulnerabilidades y mitigaciones

**Sección 6: Amenazas**

- [Amenazas y motivaciones](dominio-2-amenazas-vulnerabilidades-y-mitigaciones/06-amenazas/01-amenazas-y-motivaciones.md)
- [Atributos de los actores de amenazas](dominio-2-amenazas-vulnerabilidades-y-mitigaciones/06-amenazas/02-atributos-de-los-actores-de-amenazas.md)
- [Estado-nación, atacante sin habilidades, hacktivismo, crimen organizado](dominio-2-amenazas-vulnerabilidades-y-mitigaciones/06-amenazas/03-estado-nacion-atacante-sin-habilidades-hacktivismo-crimen-organizado.md)
- [Shadow IT](dominio-2-amenazas-vulnerabilidades-y-mitigaciones/06-amenazas/04-shadow-it.md)
- [Vectores de amenaza y superficies de ataque](dominio-2-amenazas-vulnerabilidades-y-mitigaciones/06-amenazas/05-vectores-de-amenaza-y-superficies-de-ataque.md)

**Sección 7: Vulnerabilidades**

- [Tipos de vulnerabilidades](dominio-2-amenazas-vulnerabilidades-y-mitigaciones/07-vulnerabilidades/01-tipos-de-vulnerabilidades.md)
- [Inyección de memoria y desbordamiento de búfer](dominio-2-amenazas-vulnerabilidades-y-mitigaciones/07-vulnerabilidades/02-inyeccion-de-memoria-y-desbordamiento-de-bufer.md)
- [Condiciones de carrera](dominio-2-amenazas-vulnerabilidades-y-mitigaciones/07-vulnerabilidades/03-condiciones-de-carrera.md)
- [Actualización maliciosa](dominio-2-amenazas-vulnerabilidades-y-mitigaciones/07-vulnerabilidades/04-actualizacion-maliciosa.md)
- [Vulnerabilidades de SO, SQLi y XSS](dominio-2-amenazas-vulnerabilidades-y-mitigaciones/07-vulnerabilidades/05-vulnerabilidades-de-so-sqli-y-xss.md)
- [Hardware, máquinas virtuales y cloud](dominio-2-amenazas-vulnerabilidades-y-mitigaciones/07-vulnerabilidades/06-hardware-maquinas-virtuales-y-cloud.md)
- [Cadena de suministro: vulnerabilidades y ataques](dominio-2-amenazas-vulnerabilidades-y-mitigaciones/07-vulnerabilidades/07-cadena-de-suministro-vulnerabilidades-y-ataques.md)
- [Criptografía débil](dominio-2-amenazas-vulnerabilidades-y-mitigaciones/07-vulnerabilidades/08-criptografia-debil.md)
- [Mala configuración](dominio-2-amenazas-vulnerabilidades-y-mitigaciones/07-vulnerabilidades/09-mala-configuracion.md)
- [Dispositivos móviles](dominio-2-amenazas-vulnerabilidades-y-mitigaciones/07-vulnerabilidades/10-dispositivos-moviles.md)
- [Zero day](dominio-2-amenazas-vulnerabilidades-y-mitigaciones/07-vulnerabilidades/11-zero-day.md)
- [Ransomware y seguridad cloud](dominio-2-amenazas-vulnerabilidades-y-mitigaciones/07-vulnerabilidades/12-ransomware-y-seguridad-cloud.md)

**Sección 8: Indicadores de actividad maliciosa**

- [Tipos de malware: virus, gusanos, troyanos, ransomware, rootkits, spyware, keyloggers](dominio-2-amenazas-vulnerabilidades-y-mitigaciones/08-indicadores-de-actividad-maliciosa/01-tipos-de-malware-virus-gusanos-troyanos-ransomware-rootkits-spyware-keyloggers.md)
- [Bombas lógicas y amenazas internas](dominio-2-amenazas-vulnerabilidades-y-mitigaciones/08-indicadores-de-actividad-maliciosa/02-bombas-logicas-y-amenazas-internas.md)
- [DDoS y ataques DNS](dominio-2-amenazas-vulnerabilidades-y-mitigaciones/08-indicadores-de-actividad-maliciosa/03-ddos-y-ataques-dns.md)
- [Mitigación en redes inalámbricas](dominio-2-amenazas-vulnerabilidades-y-mitigaciones/08-indicadores-de-actividad-maliciosa/04-mitigacion-en-redes-inalambricas.md)
- [Ataques en ruta (MITM)](dominio-2-amenazas-vulnerabilidades-y-mitigaciones/08-indicadores-de-actividad-maliciosa/05-ataques-en-ruta-mitm.md)
- [Repetición de credenciales](dominio-2-amenazas-vulnerabilidades-y-mitigaciones/08-indicadores-de-actividad-maliciosa/06-repeticion-de-credenciales.md)
- [Cómo analizar malware](dominio-2-amenazas-vulnerabilidades-y-mitigaciones/08-indicadores-de-actividad-maliciosa/07-como-analizar-malware.md)

**Sección 9: Criptografía**

- [Soluciones criptográficas, terminología, claves y algoritmos](dominio-2-amenazas-vulnerabilidades-y-mitigaciones/09-criptografia/01-soluciones-criptograficas-terminologia-claves-y-algoritmos.md)
- [Cifrado simétrico, asimétrico e híbrido](dominio-2-amenazas-vulnerabilidades-y-mitigaciones/09-criptografia/02-cifrado-simetrico-asimetrico-e-hibrido.md)
- [Hashing, ataques al hash y salting](dominio-2-amenazas-vulnerabilidades-y-mitigaciones/09-criptografia/03-hashing-ataques-al-hash-y-salting.md)
- [Firmas digitales](dominio-2-amenazas-vulnerabilidades-y-mitigaciones/09-criptografia/04-firmas-digitales.md)
- [PKI, TLS/SSL y certificados digitales](dominio-2-amenazas-vulnerabilidades-y-mitigaciones/09-criptografia/05-pki-tls-ssl-y-certificados-digitales.md)
- [Esteganografía y blockchain](dominio-2-amenazas-vulnerabilidades-y-mitigaciones/09-criptografia/06-esteganografia-y-blockchain.md)
- [Cifrado de disco completo y TPM](dominio-2-amenazas-vulnerabilidades-y-mitigaciones/09-criptografia/07-cifrado-de-disco-completo-y-tpm.md)
- [HSM](dominio-2-amenazas-vulnerabilidades-y-mitigaciones/09-criptografia/08-hsm.md)
- [Enclaves seguros](dominio-2-amenazas-vulnerabilidades-y-mitigaciones/09-criptografia/09-enclaves-seguros.md)
- [Ofuscación](dominio-2-amenazas-vulnerabilidades-y-mitigaciones/09-criptografia/10-ofuscacion.md)

**Sección 10: Ingeniería social**

- [Factor humano y psicología: desencadenantes motivacionales](dominio-2-amenazas-vulnerabilidades-y-mitigaciones/10-ingenieria-social/01-factor-humano-y-psicologia-desencadenantes-motivacionales.md)
- [Phishing, vishing, smishing, spear phishing y whaling](dominio-2-amenazas-vulnerabilidades-y-mitigaciones/10-ingenieria-social/02-phishing-vishing-smishing-spear-phishing-y-whaling.md)
- [Desinformación y mala información](dominio-2-amenazas-vulnerabilidades-y-mitigaciones/10-ingenieria-social/03-desinformacion-y-mala-informacion.md)
- [Suplantación de identidad, BEC y pretexting](dominio-2-amenazas-vulnerabilidades-y-mitigaciones/10-ingenieria-social/04-suplantacion-de-identidad-bec-y-pretexting.md)
- [Watering hole](dominio-2-amenazas-vulnerabilidades-y-mitigaciones/10-ingenieria-social/05-watering-hole.md)
- [Suplantación de marca y typosquatting](dominio-2-amenazas-vulnerabilidades-y-mitigaciones/10-ingenieria-social/06-suplantacion-de-marca-y-typosquatting.md)
- [Prevención y formación en concienciación](dominio-2-amenazas-vulnerabilidades-y-mitigaciones/10-ingenieria-social/07-prevencion-y-formacion-en-concienciacion.md)

**Sección 11: Técnicas de mitigación**

- [Segmentación, VLANs y aislamiento de redes](dominio-2-amenazas-vulnerabilidades-y-mitigaciones/11-tecnicas-de-mitigacion/01-segmentacion-vlans-y-aislamiento-de-redes.md)
- [Control de acceso (sujeto/objeto), mínimo privilegio y ACL](dominio-2-amenazas-vulnerabilidades-y-mitigaciones/11-tecnicas-de-mitigacion/02-control-de-acceso-sujeto-objeto-minimo-privilegio-y-acl.md)
- [Permisos del sistema de archivos](dominio-2-amenazas-vulnerabilidades-y-mitigaciones/11-tecnicas-de-mitigacion/03-permisos-del-sistema-de-archivos.md)
- [Listas permitidas de aplicaciones](dominio-2-amenazas-vulnerabilidades-y-mitigaciones/11-tecnicas-de-mitigacion/04-listas-permitidas-de-aplicaciones.md)
- [Parches](dominio-2-amenazas-vulnerabilidades-y-mitigaciones/11-tecnicas-de-mitigacion/05-parches.md)
- [Supervisión activa](dominio-2-amenazas-vulnerabilidades-y-mitigaciones/11-tecnicas-de-mitigacion/06-supervision-activa.md)
- [Gestión de la configuración y del cambio](dominio-2-amenazas-vulnerabilidades-y-mitigaciones/11-tecnicas-de-mitigacion/07-gestion-de-la-configuracion-y-del-cambio.md)
- [Desmantelamiento seguro](dominio-2-amenazas-vulnerabilidades-y-mitigaciones/11-tecnicas-de-mitigacion/08-desmantelamiento-seguro.md)
- [Hardening (endurecimiento)](dominio-2-amenazas-vulnerabilidades-y-mitigaciones/11-tecnicas-de-mitigacion/09-hardening-endurecimiento.md)

### Dominio 3: Arquitectura de seguridad

**Sección 13: Arquitectura de seguridad**

- [Seguridad en la nube; on-premises vs. nube vs. híbrida](dominio-3-arquitectura-de-seguridad/13-arquitectura-de-seguridad/01-seguridad-en-la-nube-on-premises-vs-nube-vs-hibrida.md)
- [Serverless y microservicios](dominio-3-arquitectura-de-seguridad/13-arquitectura-de-seguridad/02-serverless-y-microservicios.md)
- [Air gap (máquinas con entrehierro)](dominio-3-arquitectura-de-seguridad/13-arquitectura-de-seguridad/03-air-gap-maquinas-con-entrehierro.md)
- [SDN](dominio-3-arquitectura-de-seguridad/13-arquitectura-de-seguridad/04-sdn.md)
- [Arquitecturas centralizadas vs. descentralizadas](dominio-3-arquitectura-de-seguridad/13-arquitectura-de-seguridad/05-arquitecturas-centralizadas-vs-descentralizadas.md)
- [Virtualización y contenedores](dominio-3-arquitectura-de-seguridad/13-arquitectura-de-seguridad/06-virtualizacion-y-contenedores.md)
- [IoT, ICS/SCADA, sistemas embebidos y RTOS](dominio-3-arquitectura-de-seguridad/13-arquitectura-de-seguridad/07-iot-ics-scada-sistemas-embebidos-y-rtos.md)
- [Alta disponibilidad](dominio-3-arquitectura-de-seguridad/13-arquitectura-de-seguridad/08-alta-disponibilidad.md)

**Sección 14: Seguridad de la infraestructura**

- [Ubicación de los dispositivos de red](dominio-3-arquitectura-de-seguridad/14-seguridad-de-la-infraestructura/01-ubicacion-de-los-dispositivos-de-red.md)
- [Zonas de seguridad y DMZ](dominio-3-arquitectura-de-seguridad/14-seguridad-de-la-infraestructura/02-zonas-de-seguridad-y-dmz.md)
- [Reducción de la superficie de ataque](dominio-3-arquitectura-de-seguridad/14-seguridad-de-la-infraestructura/03-reduccion-de-la-superficie-de-ataque.md)
- [Fail open / fail close](dominio-3-arquitectura-de-seguridad/14-seguridad-de-la-infraestructura/04-fail-open-fail-close.md)
- [Dispositivos activos, pasivos, inline y TAP](dominio-3-arquitectura-de-seguridad/14-seguridad-de-la-infraestructura/05-dispositivos-activos-pasivos-inline-y-tap.md)
- [Jump server y proxy](dominio-3-arquitectura-de-seguridad/14-seguridad-de-la-infraestructura/06-jump-server-y-proxy.md)
- [IDS/IPS](dominio-3-arquitectura-de-seguridad/14-seguridad-de-la-infraestructura/07-ids-ips.md)
- [Balanceadores de carga](dominio-3-arquitectura-de-seguridad/14-seguridad-de-la-infraestructura/08-balanceadores-de-carga.md)
- [802.1X + EAP](dominio-3-arquitectura-de-seguridad/14-seguridad-de-la-infraestructura/09-8021x-plus-eap.md)
- [Firewalls y capas OSI](dominio-3-arquitectura-de-seguridad/14-seguridad-de-la-infraestructura/10-firewalls-y-capas-osi.md)
- [VPN](dominio-3-arquitectura-de-seguridad/14-seguridad-de-la-infraestructura/11-vpn.md)
- [SD-WAN y SASE](dominio-3-arquitectura-de-seguridad/14-seguridad-de-la-infraestructura/12-sd-wan-y-sase.md)
- [Cómo elegir controles](dominio-3-arquitectura-de-seguridad/14-seguridad-de-la-infraestructura/13-como-elegir-controles.md)

**Sección 15: Protección de datos**

- [Datos regulados y cumplimiento normativo](dominio-3-arquitectura-de-seguridad/15-proteccion-de-datos/01-datos-regulados-y-cumplimiento-normativo.md)
- [Propiedad intelectual y propiedad de los datos](dominio-3-arquitectura-de-seguridad/15-proteccion-de-datos/02-propiedad-intelectual-y-propiedad-de-los-datos.md)
- [Tipos de información](dominio-3-arquitectura-de-seguridad/15-proteccion-de-datos/03-tipos-de-informacion.md)
- [Clasificación de datos](dominio-3-arquitectura-de-seguridad/15-proteccion-de-datos/04-clasificacion-de-datos.md)
- [Soberanía de los datos](dominio-3-arquitectura-de-seguridad/15-proteccion-de-datos/05-soberania-de-los-datos.md)
- [Estrategias de protección](dominio-3-arquitectura-de-seguridad/15-proteccion-de-datos/06-estrategias-de-proteccion.md)

### Dominio 4: Operaciones de seguridad

**Sección 17: Seguridad de activos**

- [Baselines de seguridad](dominio-4-operaciones-de-seguridad/17-seguridad-de-activos/01-baselines-de-seguridad.md)
- [Hardening de móviles, endpoints, red, nube e IoT](dominio-4-operaciones-de-seguridad/17-seguridad-de-activos/02-hardening-de-moviles-endpoints-red-nube-e-iot.md)
- [MDM y modelos de despliegue](dominio-4-operaciones-de-seguridad/17-seguridad-de-activos/03-mdm-y-modelos-de-despliegue.md)
- [Conexiones celulares, Wi-Fi y Bluetooth](dominio-4-operaciones-de-seguridad/17-seguridad-de-activos/04-conexiones-celulares-wi-fi-y-bluetooth.md)
- [WPA3, AAA/RADIUS y EAP](dominio-4-operaciones-de-seguridad/17-seguridad-de-activos/05-wpa3-aaa-radius-y-eap.md)
- [Seguridad de aplicaciones](dominio-4-operaciones-de-seguridad/17-seguridad-de-activos/06-seguridad-de-aplicaciones.md)

**Sección 18: Ciclo de vida de los activos**

- [Adquisición](dominio-4-operaciones-de-seguridad/18-ciclo-de-vida-de-los-activos/01-adquisicion.md)
- [Propiedad y clasificación](dominio-4-operaciones-de-seguridad/18-ciclo-de-vida-de-los-activos/02-propiedad-y-clasificacion.md)
- [Inventario](dominio-4-operaciones-de-seguridad/18-ciclo-de-vida-de-los-activos/03-inventario.md)
- [Eliminación segura](dominio-4-operaciones-de-seguridad/18-ciclo-de-vida-de-los-activos/04-eliminacion-segura.md)

**Sección 19: Gestión de vulnerabilidades**

- [Escaneo de vulnerabilidades](dominio-4-operaciones-de-seguridad/19-gestion-de-vulnerabilidades/01-escaneo-de-vulnerabilidades.md)
- [Análisis estático y dinámico (SAST/DAST), monitoreo de paquetes](dominio-4-operaciones-de-seguridad/19-gestion-de-vulnerabilidades/02-analisis-estatico-y-dinamico-sast-dast-monitoreo-de-paquetes.md)
- [Threat feeds y OSINT](dominio-4-operaciones-de-seguridad/19-gestion-de-vulnerabilidades/03-threat-feeds-y-osint.md)
- [Pentesting](dominio-4-operaciones-de-seguridad/19-gestion-de-vulnerabilidades/04-pentesting.md)
- [Bug bounty](dominio-4-operaciones-de-seguridad/19-gestion-de-vulnerabilidades/05-bug-bounty.md)
- [Falsos positivos y falsos negativos](dominio-4-operaciones-de-seguridad/19-gestion-de-vulnerabilidades/06-falsos-positivos-y-falsos-negativos.md)
- [CVE/CVSS](dominio-4-operaciones-de-seguridad/19-gestion-de-vulnerabilidades/07-cve-cvss.md)
- [Remediación y reporte](dominio-4-operaciones-de-seguridad/19-gestion-de-vulnerabilidades/08-remediacion-y-reporte.md)
- [Auditorías](dominio-4-operaciones-de-seguridad/19-gestion-de-vulnerabilidades/09-auditorias.md)

**Sección 20: Monitoreo y alertas**

- [Monitoreo de seguridad](dominio-4-operaciones-de-seguridad/20-monitoreo-y-alertas/01-monitoreo-de-seguridad.md)
- [Actividades esenciales](dominio-4-operaciones-de-seguridad/20-monitoreo-y-alertas/02-actividades-esenciales.md)
- [Herramientas](dominio-4-operaciones-de-seguridad/20-monitoreo-y-alertas/03-herramientas.md)

**Sección 21: Capacidades organizacionales**

- [Firewall y DMZ](dominio-4-operaciones-de-seguridad/21-capacidades-organizacionales/01-firewall-y-dmz.md)
- [Filtrado web y proxy](dominio-4-operaciones-de-seguridad/21-capacidades-organizacionales/02-filtrado-web-y-proxy.md)
- [GPO y SELinux](dominio-4-operaciones-de-seguridad/21-capacidades-organizacionales/03-gpo-y-selinux.md)
- [Protocolos seguros](dominio-4-operaciones-de-seguridad/21-capacidades-organizacionales/04-protocolos-seguros.md)
- [Filtrado DNS](dominio-4-operaciones-de-seguridad/21-capacidades-organizacionales/05-filtrado-dns.md)
- [SPF, DKIM y DMARC](dominio-4-operaciones-de-seguridad/21-capacidades-organizacionales/06-spf-dkim-y-dmarc.md)
- [FIM y NAC](dominio-4-operaciones-de-seguridad/21-capacidades-organizacionales/07-fim-y-nac.md)
- [EDR/XDR](dominio-4-operaciones-de-seguridad/21-capacidades-organizacionales/08-edr-xdr.md)
- [UEBA](dominio-4-operaciones-de-seguridad/21-capacidades-organizacionales/09-ueba.md)
- [Honeypots](dominio-4-operaciones-de-seguridad/21-capacidades-organizacionales/10-honeypots.md)
- [Automatización y scripting](dominio-4-operaciones-de-seguridad/21-capacidades-organizacionales/11-automatizacion-y-scripting.md)

**Sección 22: Gestión de identidad y acceso (IAM)**

- [Alta y baja de cuentas](dominio-4-operaciones-de-seguridad/22-gestion-de-identidad-y-acceso-iam/01-alta-y-baja-de-cuentas.md)
- [SSO y LDAP](dominio-4-operaciones-de-seguridad/22-gestion-de-identidad-y-acceso-iam/02-sso-y-ldap.md)
- [SAML, OAuth 2.0 y OIDC](dominio-4-operaciones-de-seguridad/22-gestion-de-identidad-y-acceso-iam/03-saml-oauth-20-y-oidc.md)
- [MAC, DAC, RBAC, basado en reglas y en atributos](dominio-4-operaciones-de-seguridad/22-gestion-de-identidad-y-acceso-iam/04-mac-dac-rbac-basado-en-reglas-y-en-atributos.md)
- [MFA y tokens](dominio-4-operaciones-de-seguridad/22-gestion-de-identidad-y-acceso-iam/05-mfa-y-tokens.md)
- [Biometría](dominio-4-operaciones-de-seguridad/22-gestion-de-identidad-y-acceso-iam/06-biometria.md)
- [Contraseñas, passwordless y PAM](dominio-4-operaciones-de-seguridad/22-gestion-de-identidad-y-acceso-iam/07-contrasenas-passwordless-y-pam.md)

**Sección 23: Respuesta a incidentes**

- [Gestión y actividades de respuesta](dominio-4-operaciones-de-seguridad/23-respuesta-a-incidentes/01-gestion-y-actividades-de-respuesta.md)
- [Forense digital y evidencias](dominio-4-operaciones-de-seguridad/23-respuesta-a-incidentes/02-forense-digital-y-evidencias.md)
- [Fuentes de datos y logs](dominio-4-operaciones-de-seguridad/23-respuesta-a-incidentes/03-fuentes-de-datos-y-logs.md)

### Dominio 5: Administración y supervisión del programa de seguridad

**Sección 25: Gobernanza**

- [Gobernanza y factores externos](dominio-5-administracion-y-supervision-del-programa-de-seguridad/25-gobernanza/01-gobernanza-y-factores-externos.md)
- [Estructuras de gobernanza](dominio-5-administracion-y-supervision-del-programa-de-seguridad/25-gobernanza/02-estructuras-de-gobernanza.md)
- [Roles: propietarios, custodios, controladores](dominio-5-administracion-y-supervision-del-programa-de-seguridad/25-gobernanza/03-roles-propietarios-custodios-controladores.md)
- [Cumplimiento y reporte](dominio-5-administracion-y-supervision-del-programa-de-seguridad/25-gobernanza/04-cumplimiento-y-reporte.md)
- [Privacidad: PII/PHI](dominio-5-administracion-y-supervision-del-programa-de-seguridad/25-gobernanza/05-privacidad-pii-phi.md)

**Sección 26: Gestión del riesgo**

- [Concepto de riesgo](dominio-5-administracion-y-supervision-del-programa-de-seguridad/26-gestion-del-riesgo/01-concepto-de-riesgo.md)
- [Identificación de riesgos](dominio-5-administracion-y-supervision-del-programa-de-seguridad/26-gestion-del-riesgo/02-identificacion-de-riesgos.md)
- [Evaluación cuantitativa vs. cualitativa](dominio-5-administracion-y-supervision-del-programa-de-seguridad/26-gestion-del-riesgo/03-evaluacion-cuantitativa-vs-cualitativa.md)
- [Registro de riesgos](dominio-5-administracion-y-supervision-del-programa-de-seguridad/26-gestion-del-riesgo/04-registro-de-riesgos.md)
- [Apetito y tolerancia al riesgo](dominio-5-administracion-y-supervision-del-programa-de-seguridad/26-gestion-del-riesgo/05-apetito-y-tolerancia-al-riesgo.md)
- [Respuestas: evitar, mitigar, transferir, aceptar](dominio-5-administracion-y-supervision-del-programa-de-seguridad/26-gestion-del-riesgo/06-respuestas-evitar-mitigar-transferir-aceptar.md)
- [BIA](dominio-5-administracion-y-supervision-del-programa-de-seguridad/26-gestion-del-riesgo/07-bia.md)

**Sección 27: Riesgo de terceros**

- [TPRM](dominio-5-administracion-y-supervision-del-programa-de-seguridad/27-riesgo-de-terceros/01-tprm.md)
- [Contratos y acuerdos con proveedores](dominio-5-administracion-y-supervision-del-programa-de-seguridad/27-riesgo-de-terceros/02-contratos-y-acuerdos-con-proveedores.md)

**Sección 28: Temas avanzados de dominios anteriores**

- [Seguridad física](dominio-5-administracion-y-supervision-del-programa-de-seguridad/28-temas-avanzados-de-dominios-anteriores/01-seguridad-fisica.md)
- [Impacto técnico de los cambios](dominio-5-administracion-y-supervision-del-programa-de-seguridad/28-temas-avanzados-de-dominios-anteriores/02-impacto-tecnico-de-los-cambios.md)
- [Alta disponibilidad](dominio-5-administracion-y-supervision-del-programa-de-seguridad/28-temas-avanzados-de-dominios-anteriores/03-alta-disponibilidad.md)
- [Continuidad y sitios alternativos](dominio-5-administracion-y-supervision-del-programa-de-seguridad/28-temas-avanzados-de-dominios-anteriores/04-continuidad-y-sitios-alternativos.md)
- [Planificación de la capacidad](dominio-5-administracion-y-supervision-del-programa-de-seguridad/28-temas-avanzados-de-dominios-anteriores/05-planificacion-de-la-capacidad.md)
- [Pruebas de BCP/DRP](dominio-5-administracion-y-supervision-del-programa-de-seguridad/28-temas-avanzados-de-dominios-anteriores/06-pruebas-de-bcp-drp.md)
- [Backups](dominio-5-administracion-y-supervision-del-programa-de-seguridad/28-temas-avanzados-de-dominios-anteriores/07-backups.md)
- [Energía redundante](dominio-5-administracion-y-supervision-del-programa-de-seguridad/28-temas-avanzados-de-dominios-anteriores/08-energia-redundante.md)

### Sección 29: Prepara tu examen

- [Consejos para el examen](29-prepara-tu-examen/01-consejos-para-el-examen.md)
- [Herramienta de IA para repasar](29-prepara-tu-examen/02-herramienta-de-ia-para-repasar.md)
- [Simulacro de examen](29-prepara-tu-examen/03-simulacro-de-examen.md)
