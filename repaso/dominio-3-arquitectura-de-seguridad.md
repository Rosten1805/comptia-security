# Dominio 3 · Arquitectura de seguridad (18 %)

## 13 · Modelos de arquitectura (obj. 3.1)

Arquitectura de seguridad = cómo se protegen los recursos combinando componentes **físicos** (servidores, CPD), **virtuales** (redes, VMs, contenedores) y **humanos** (usuarios, procesos).

| Infraestructura | Ventajas | Desventajas |
|---|---|---|
| **On-premises** (tu casa en propiedad) | **Control total** (físico, configuración, parches) | Costes altos (energía, espacio, personal, CapEx) |
| **Nube** (alquiler) | Escalabilidad, pago por uso (OpEx), alta disponibilidad | Menos control; dependes del proveedor |
| **Híbrida** (casa + trastero) | Cada dato donde convenga (seguridad, cumplimiento) | **Complejidad** e interoperabilidad, más superficie |

| Servicio | Cliente gestiona | Analogía | Ejemplos |
|---|---|---|---|
| **IaaS** | **SO**, middleware, apps, datos | Cocina vacía | AWS EC2, Azure VMs |
| **PaaS** | Solo **su aplicación** y datos | Cocina equipada | Heroku, Azure App Service |
| **SaaS** | Solo **usuarios/permisos** y datos | Comida hecha | Microsoft 365, Gmail, Salesforce |

**Responsabilidad compartida** (*responsibility matrix*): físico y virtualización = proveedor siempre · SO = cliente solo en IaaS · aplicación = cliente en IaaS y PaaS · **datos, configuraciones y accesos = cliente siempre**. Proveedor = *security **OF** the cloud*; cliente = *security **IN** the cloud*. Bucket público, contraseñas débiles → **culpa del cliente**.

| Despliegue | Quién | Nota |
|---|---|---|
| **Pública** | Muchas organizaciones | **Multi-tenancy**: el aislamiento es clave |
| **Privada** | Una organización | Más control, más coste |
| **Híbrida** | Local/privada + pública | Flexible pero compleja |
| **Comunitaria** | Varias orgs. con intereses comunes (hospitales) | Comparten costes y cumplimiento |

**Riesgos cloud:** multi-tenancy (aislamiento), movimiento lateral entre VMs, entornos virtuales inseguros, accesos mal gestionados, falta de parches, **SPOF** (un solo CPD → varias regiones/zonas), autenticación/cifrado débiles (→ MFA, cifrado), políticas poco claras, **data remnants** (borrar solo quita la referencia → **sobrescritura o crypto-shredding** + verificación).

**IaC** (Terraform, Ansible, CloudFormation): configuraciones seguras **idénticas y repetibles**, evita **configuration drift**. Riesgo: un error o secreto en la plantilla **se replica masivamente** → revisar, versionar y escanear plantillas.

| Consideración | On-premises | Nube |
|---|---|---|
| Disponibilidad/resiliencia | Depende de tu redundancia | Alta (regiones y zonas) |
| Coste | Gran inversión inicial (**CapEx**) | Pago por uso (**OpEx**) |
| Escalabilidad | Lenta | Inmediata, elástica |
| Despliegue/recuperación | Manual | Rápida, con IaC |
| Parches | Tú todos | El proveedor su parte |
| Transferencia de riesgo | Ninguna | Parte al proveedor (contratos, SLA) |
| Control | Total | Limitado |

**Serverless / FaaS** (AWS Lambda, Azure Functions): el proveedor gestiona servidores, SO, escalado y parches ("sin servidor" ≠ no hay servidor). Funciones pequeñas **disparadas por eventos** (API gateway, subida de fichero, cola), **efímeras y sin estado**. ✅ escalado automático, pago por ejecución, rapidez · ❌ **vendor lock-in**, menos visibilidad, forense difícil. Seguridad: **mínimo privilegio por función**, validar entradas de eventos, proteger el API gateway (autenticación, rate limit), **gestor de secretos**, **logs centralizados al SIEM**.

| | **Monolito** | **Microservicios** |
|---|---|---|
| Estructura | Única, todo junto | Servicios pequeños independientes por **APIs**, a menudo en contenedores |
| Fallos | **Uno tumba todo** (SPOF) | Aislados (resiliencia) |
| Escalabilidad | Limitada | Modular |
| Tecnología | Homogénea | Diversa |
| Superficie de ataque | Menor, pero compromiso total | **Mayor** (muchas APIs y conexiones) |

Seguridad en microservicios: **TLS/mTLS** entre servicios, **OAuth + JWT**, **microsegmentación**, Zero Trust, **API gateway** como entrada única, monitorización. Retos: tráfico interno por red, datos distribuidos, más superficie.

**Air gap** = aislamiento **físico** total (sin cable, Wi-Fi ni Bluetooth); elimina ataques remotos. Usos: militar/clasificado, PI (fórmula farmacéutica), ICS/SCADA, **CA raíz offline**, carteras frías. Punto débil: **medios extraíbles e insiders** (Stuxnet) → escanear USB en estación de limpieza/quiosco, medios autorizados y cifrados, acceso físico controlado (dos personas). ❌ parches manuales y lentos, caro, no escala ni sirve para colaborar. **Segmentación lógica** (VLAN, firewall, DMZ) = conectada pero filtrada.

**SDN** = separa el **plano de control** (controlador central decide rutas) del **plano de datos** (switches reenvían). Planos: **aplicación** (apps que piden, p. ej. bloquear IP) · **control** · **datos** · **gestión** (configurar, SNMP, SSH). **Northbound** = controlador ↔ apps (APIs REST) · **Southbound** = controlador ↔ dispositivos (**OpenFlow**). ✅ control centralizado, automatización, hardware white-box, microsegmentación, **aislar host al instante**, visibilidad global. ❌ **controlador = SPOF y objetivo de alto valor** (→ controladores redundantes/clúster, hardening, MFA), APIs inseguras (→ autenticación + TLS), MitM en OpenFlow (→ mTLS, red de gestión fuera de banda), DoS al controlador (→ rate limiting), errores que se propagan (→ control de cambios).

| | **Centralizada** | **Descentralizada** |
|---|---|---|
| Control | Políticas coherentes, unificadas | Difícil uniformar |
| Disponibilidad | **SPOF** | Alta resiliencia |
| Superficie | Menor, pero centro muy atractivo | Mayor, impacto contenido |
| Coste/gestión | Menor (economía de escala) | Mayor, configuraciones dispares |
| Mitigar | Redundancia, clustering, proteger el núcleo | **Baselines**, gestión centralizada de configuración, **SIEM**, automatización |

En la práctica se combinan (datos distribuidos, identidad y monitorización centralizadas). Descentralizados: nube multirregión, microservicios, blockchain. Centralizado: plano de control SDN.

**Virtualización:** el **hipervisor** reparte el hardware entre VMs (cada una con su SO). **Tipo 1 / bare-metal** (sobre el hardware: ESXi, Hyper-V, Xen, KVM; empresas/nube; **menor superficie**) vs. **Tipo 2 / hosted** (sobre un SO: VirtualBox, VMware Workstation; laboratorios; comprometer el SO anfitrión = todas las VMs).
**Contenedores** = app + dependencias **compartiendo el kernel** del anfitrión; ligeros (MB, segundos), portables. **Docker** (crear/ejecutar), **Kubernetes** (orquestar), OpenShift. **Aislamiento: VM > contenedor · Ligereza: contenedor > VM.**

| Riesgo | Qué ocurre / defensa |
|---|---|
| **VM escape** | Salir al hipervisor → todas las VMs. **Parchear hipervisor** |
| Elevación de privilegios | Admin del hipervisor |
| **Live migration insegura** | VM en marcha interceptada al moverse → cifrar, red dedicada |
| **Resource reuse** | Memoria/disco sin limpiar |
| **VM sprawl** | VMs olvidadas sin parchear → **inventario**, aprobación, retirada |
| DoS por recursos | Una VM acapara CPU/RAM → monitorizar |
| **Container escape / kernel compartido** | Cae el kernel → caen todos. Imágenes oficiales firmadas, escaneo, **no ejecutar como root**, kernel parcheado |

Más buenas prácticas: segmentar VMs por sensibilidad, cifrar discos virtuales y snapshots, EDR y firewall en cada VM.

**IoT, ICS, embebidos:** pensados para funcionar, no para defenderse; pocos recursos, mal actualizados, larga vida y **daño físico** posible.
- **IoT** (hub, smart devices, wearables, sensores): **credenciales por defecto (Mirai)**, acceso remoto, sin parches, impacto físico (cerraduras, marcapasos). → cambiar credenciales, actualizar firmware, **VLAN separada**.
- **ICS** (infraestructura crítica): **PLC** (automatiza línea de montaje) · **DCS** (procesos complejos **dentro de una planta**) · **SCADA** (supervisa a distancia **zonas geográficas grandes**: agua, oleoductos, red eléctrica; es un tipo de ICS). Riesgos: acceso no autorizado, malware (Stuxnet), sin parches (parar la planta es caro), sabotaje. **Prioridad: disponibilidad y seguridad de las personas.** → MFA y roles, **air gap/segmentación con firewalls**, parches planificados, **IDS/IPS**, formación.
- **Embebido** = computadora especializada dentro de otro sistema (cafetera). **RTOS** = respuesta **determinista** a tiempo (frenos **ABS**). Vulnerabilidades: entornos extremos, bugs, sin cifrado/autenticación, obsolescencia. Protección: **segmentación**, **wrappers** (IPsec cifra por el dispositivo), **firmware firmado / Secure Boot**, parches **OTA**, ventanas programadas, **sistemas redundantes**. Si no se puede parchear → segmentar + compensatorios.

**Alta disponibilidad (HA)** = funcionar con mínimo downtime (**planificado**: parches en ventana · **no planificado**: fallo, DDoS, más caro).

| Estrategia | Qué hace |
|---|---|
| **Redundancia** | Duplicar (fuentes, NICs, servidores) → elimina **SPOF** |
| **RAID** | **1** espejo · **5** paridad (tolera 1 disco) · **6** (tolera 2) · **10** espejo + striping · **0 = sin redundancia**. **RAID no es backup** |
| **Clustering** | Varios servidores actúan como uno |
| **Failover** | Cambio **automático** al respaldo |
| **Load balancing** | Reparte peticiones; deja de enviar a nodos caídos |

- **Activo-activo** (todos atienden, más rendimiento; si cae uno, los demás absorben) vs. **activo-pasivo** (uno en reserva, capacidad garantizada tras failover).
- **Fiabilidad** (sin fallos) + **estabilidad** (rendimiento constante) → base de la HA.
- Nueves: **99 % ≈ 3,65 días · 99,9 % ≈ 8,76 h · 99,99 % ≈ 52,6 min · 99,999 % ≈ 5,26 min**, pactados en **SLA**. **MTBF** (entre fallos), **MTTR** (reparar), **RTO** (cuánto caído), **RPO** (cuántos datos perder).
- Cada nueve cuesta mucho más: decide el **coste del downtime** (**BIA**).

## 14 · Seguridad de la infraestructura (obj. 3.2)

**Colocación de dispositivos** (*device placement*): dimensión **lógica** (zona, tráfico) y **física** (sala, rack). Factores: **seguridad física** (racks con llave, biometría, CCTV), **topología**, **ambientales** (HVAC, detección de incendios) y **eléctricos** (SAI/UPS, generador, doble fuente) → los dos últimos afectan a la **disponibilidad**. Cuanto más sensible, **más adentro y con más capas** (cebolla).

| Dispositivo | Dónde |
|---|---|
| Firewall | Perímetro y entre zonas (Internet ↔ DMZ ↔ LAN) |
| IPS / IDS | IPS **inline** tras el firewall · IDS en **TAP/SPAN** |
| Servidores públicos (web, correo, DNS) | **DMZ** |
| Balanceador | Delante de la granja de servidores |
| Proxy / jump server | Entre usuarios/admins y recursos |
| Bases de datos / datos sensibles | Zona interna restringida, **nunca en la DMZ** |

**Zonas de seguridad** = segmentos con nivel de confianza y controles propios, separados física (hardware, air gap) o lógicamente (VLANs, subredes, ACL, microsegmentación). **Externa** (mínima confianza, Internet) < **DMZ / screened subnet** (servicios públicos: web, DNS, relay de correo, proxy inverso) < **interna** (BD, AD, puestos). Otras: invitados, **gestión fuera de banda**, OT/IoT, PCI.
- **DMZ con dos firewalls:** externo (Internet ↔ DMZ, solo puertos públicos como 443) + interno (DMZ ↔ LAN, **muy restrictivo**). **Fabricantes distintos** = defensa en profundidad. Alternativa barata: **firewall de tres patas** (SPOF). Sin DMZ: servidor web comprometido = atacante dentro.

**Superficie de ataque:** física (edificios, USB, cableado), digital (redes, apps, APIs), humana (ingeniería social). Reducir: **1) inventario** (no se protege lo que no se conoce) · 2) segmentación · 3) control de acceso físico/lógico + mínimo privilegio · 4) cerrar puertos/servicios, **RDP/VPN solo vía VPN/jump server + MFA** · 5) monitorizar (SIEM, IDS/IPS; detecta tanteos, no reduce). Complementos: hardening/baselines, parches, retirar legacy, port security/802.1X.

| Modo de fallo | Al fallar | Prioriza | Riesgo | Ejemplos |
|---|---|---|---|---|
| **Fail-open** | **Deja pasar** | **Disponibilidad** | Tráfico sin inspeccionar | Firewall de invitados, IPS en enlace crítico, **salidas de emergencia** |
| **Fail-closed** (fail-secure) | **Bloquea todo** | **Confidencialidad/integridad** | DoS autoinfligido | Firewall corporativo, IPS ante datos sensibles, **cámara acorazada, CPD** |

**Fail-safe** = seguridad de **personas** (suele abrir) ≠ **fail-secure** = protege **activos** (cerrado). Elegir: **¿vidas? → open**; activo crítico → closed; disponibilidad clave → open + monitorización; siempre + redundancia. Solo importa en dispositivos **inline** (un pasivo que falla solo pierde visibilidad). Software que concede acceso ante una excepción = fallo abierto inseguro.

| Atributo | Opción A | Opción B |
|---|---|---|
| Qué hace con el tráfico | **Activo**: bloquea/redirige/modifica (IPS, firewall, WAF); riesgo falsos positivos | **Pasivo**: observa y alerta (IDS); no frena |
| Conexión | **Inline**: todo pasa por él, latencia, **SPOF** → definir fail mode | **Tap/monitor**: copia del tráfico, sin impacto |

Copia del tráfico: **TAP** (hardware en el cable, copia todo, fiable) vs. **port mirroring/SPAN** (función del switch, barato, **puede perder paquetes** con carga). Activo ⇔ inline, pasivo ⇔ tap. Un IPS en modo monitor actúa como IDS. **Sensores** alimentan IDS/IPS y SIEM.

**Jump server** (*jump box / bastion host*): punto **único y endurecido** desde el que los admins "saltan" por **SSH/RDP** a sistemas de otras zonas (los servidores solo aceptan desde él). Centraliza, reduce superficie, audita/graba sesiones, apoya segmentación. Blindarlo: hardening máximo (sin navegar ni correo), **MFA**, mínimo privilegio, **PAM**, logs al SIEM, red de gestión/DMZ. **Objetivo de alto valor.**

**Proxy** = intermediario que reenvía en nombre del cliente: filtrado de contenido por categorías, AUP, anonimato, **caché**, logs, **inspección TLS**.

| Proxy | Dónde / protege | Uso |
|---|---|---|
| **Forward** (directo) | Usuarios ↔ Internet / clientes | Filtrar tráfico **saliente**, URL filtering, caché |
| **Reverse** (inverso) | Delante de servidores / servidores | Tráfico **entrante**, balanceo, **SSL offloading**, WAF, ocultar topología |
| **Transparente** | En el camino, sin configurar el cliente | El usuario no sabe que existe |
| **Explícito** | Cliente configurado (PAC, GPO) | Proxy corporativo con autenticación |
| **Abierto** | Público en Internet | Anonimato; **el operador puede espiar/modificar**, lo usan atacantes |

| | **IDS** | **IPS** |
|---|---|---|
| Acción | Detecta y **alerta** | Detecta y **bloquea** |
| Modo / control | Pasivo (SPAN/TAP) · **detectivo** | **Inline** · **preventivo** |
| Pro / contra | Sin latencia / no detiene | Proactivo / falso positivo bloquea legítimo; si falla corta la red |

- Detección: **firmas** (pocos falsos positivos; **no ve zero-day**, actualizar) · **anomalías/comportamiento** (baseline; ve desconocidos; **más falsos positivos**) · **heurística** (reglas, IA/ML; variantes).
- **NIDS/NIPS** (sensor de red, visión global, **no ve TLS**) vs. **HIDS/HIPS** (agente en el host: logs, procesos, registro, **integridad de ficheros**; ve lo descifrado; solo ese host). IPS suele ir integrado en el **NGFW**.
- **Verdadero positivo** · **falso positivo** (alerta sin ataque, ruido) · **falso negativo** (ataque sin alerta, **el peor**) · verdadero negativo. **Tuning** reduce falsos positivos pero puede subir falsos negativos. Alertas al SIEM.

**Balanceador de carga:** reparte tráfico entre un **pool** detrás de una **IP virtual (VIP)**; **health checks**. Aporta rendimiento, **disponibilidad** (sin SPOF en servidores), escalado horizontal, absorbe picos (no sustituye anti-DDoS). Hardware (robusto, caro) o software (flexible, nube). **Activo-pasivo** (failover) vs. **activo-activo** (todos comparten). Reparto: **round robin** (secuencial), **ponderado** (más a los potentes), **least connections** (al menos ocupado), **geolocalización** (al más cercano). **Afinidad / sticky sessions** (mismo servidor por IP o cookie). **SSL offloading** (descifra y libera servidores; tramo interno puede ir en claro si no se recifra), oculta servidores (proxy inverso), WAF integrado, en DMZ, en pareja redundante.

**Switch abierto** = cualquiera que enchufe entra (salta el perímetro).

| Port security | Qué hace | Limitación |
|---|---|---|
| Filtrado MAC / sticky MAC | Solo MAC aprendidas | **MAC spoofing** |
| Límite de MAC por puerto | Bloquea al superar N | Mitiga **MAC flooding**, no autentica |
| Deshabilitar puertos libres | Apaga o VLAN aislada | Manual |
| **802.1X** | Autenticación antes de pasar tráfico | Requiere suplicante y RADIUS |

- **802.1X** = **PNAC** (control de acceso basado en puerto, IEEE), cable y Wi-Fi (WPA2/3-Enterprise). **Suplicante** (cliente) → EAPoL → **autenticador** (switch/AP, no decide) → EAP en RADIUS → **servidor de autenticación** (RADIUS) → abre puerto y puede asignar VLAN.
- **EAP** = **marco** que transporta métodos: **EAP-TLS** (certificados en **ambos**, mutua, **el más seguro**, requiere PKI) · **PEAP** (usuario/contraseña en túnel TLS, certificado solo servidor, MSCHAPv2) · **EAP-TTLS** (similar, más flexible) · **EAP-FAST** (Cisco, **PAC**, sin certificados).
- **NAC** = 802.1X + **evaluación de postura** (antivirus, parches, cifrado) → **VLAN de cuarentena/remediación**. Agente persistente, **disoluble** (temporal) o agentless.

**Firewalls:** reglas de arriba abajo, **primera coincidencia, deny implícito**. **Host** (Defender, iptables; protege ese equipo, también del movimiento lateral) vs. **red** (protege el segmento); coexisten. **Stateless** (cada paquete aislado, reglas en ambos sentidos, ACL de routers) vs. **stateful** (**tabla de estado**, permite el retorno de sesiones legítimas, estándar actual).

| | **Capa 4** | **Capa 7** |
|---|---|---|
| Mira | IP, puertos, TCP/UDP | **Contenido**: URLs, cabeceras HTTP, aplicación |
| Ejemplo | Permitir TCP 443 | Bloquear subidas a Dropbox o `' OR 1=1` |
| Contra | No ve SQLi por el 443 | Más carga; necesita **descifrar TLS** |
| Equipos | Tradicional/stateful | **NGFW, WAF, proxy** |

- **WAF** = capa 7 para HTTP/HTTPS: **SQLi, XSS**, secuestro de sesión (OWASP Top 10); delante del servidor web (DMZ o nube); sirve de **parche virtual**.
- **NGFW** (grandes empresas): **DPI**, **application awareness**, IPS integrado, control por usuario/app, descifrado TLS; caro y complejo. **UTM** (pymes, navaja suiza): firewall + antivirus + filtrado URL + IDS/IPS + antispam + VPN; **SPOF y cuello de botella**.

**VPN** = **túnel cifrado** (tunelización + cifrado) sobre Internet → C + I + autenticación de extremos. Extremo corporativo: **concentrador VPN** en perímetro/DMZ. **Acceso remoto** (usuario ↔ red, teletrabajo) vs. **sitio a sitio** (red ↔ red, routers, transparente, **always-on**).

| | **TLS/SSL VPN** | **L2TP/IPsec** |
|---|---|---|
| Capa | Transporte/aplicación | **Red (capa 3)** |
| Cliente | **Navegador (clientless)** o ligero | Cliente dedicado |
| Puertos | **TCP 443** (atraviesa firewalls) | **IKE UDP 500, NAT-T 4500, ESP (protocolo 50)** |
| Ideal | Remotos, **BYOD** | Equipos corporativos, **sitio a sitio** |

- **L2TP** solo crea el túnel (**no cifra**) → con IPsec. **IKE** negocia claves y asociaciones de seguridad.
- **AH** = integridad + autenticación de origen + anti-replay, **no cifra** · **ESP** = **cifra** la carga + integridad + autenticación.
- **Modo túnel** = cifra **todo el paquete** con cabecera IP original (oculta destino) → sitio a sitio · **modo transporte** = solo la carga → host a host.
- **Full tunnel** = todo por la empresa (inspeccionado, más latencia) · **split tunnel** = solo lo corporativo; Internet sale directo (**menos seguro**, mejor rendimiento). Exigir **MFA**; evoluciona a ZTNA/SASE.

**SD-WAN** = SDN aplicada a la WAN: controlador central, **varios enlaces (MPLS, banda ancha, LTE/5G)**, **elige la mejor ruta** por aplicación, políticas centralizadas, acceso directo a la nube sin *backhauling* a la sede; más barato que MPLS y conmuta si cae un enlace. **No es seguridad completa.**
**SASE** = arquitectura **nativa de nube** que une **SD-WAN + seguridad como servicio** en el borde, para sedes y usuarios móviles: **SWG** (filtrado web/malware), **CASB** (control de apps SaaS), **ZTNA** (acceso por aplicación según identidad y contexto, en lugar de VPN de red completa), **FWaaS**. SD-WAN es un componente de SASE.

**Elegir controles eficaces:** reducen un riesgo concreto, alineados con activos y amenazas reales (no "one size fits all"). Parte de la **evaluación de riesgos** (activos → amenazas/vulnerabilidades → impacto y probabilidad → priorizar). Factores: **coste** (no gastar 10 € en proteger 5 €), **normativa** (RGPD, PCI DSS, HIPAA; **puede obligar aunque no compense**), **viabilidad técnica** (legacy/ICS sin EDR → **compensatorio**), **escalabilidad**. Además: ubicación, modo de fallo, activo/pasivo, inline/tap. Ciclo continuo: **revisar → actualizar → reemplazar**.

## 15 · Protección de datos (obj. 3.3)

**Datos regulados** = su protección la **exige la ley** (multas, demandas). Aplica la ley de donde opera la empresa **y** de donde vienen los usuarios.

| Tipo | Ejemplos | Normativa |
|---|---|---|
| **PHI** (salud) | Diagnósticos, historial | **HIPAA** (EE. UU.), RGPD categoría especial |
| **PII** (personal) | Nombre, DNI, dirección, nº SS | **RGPD/GDPR**, LOPDGDD (España), CCPA (California) |
| **Financieros** | Tarjetas, cuentas | **PCI DSS**, SOX/GLBA |
| Navegación | IP, cookies | RGPD, ePrivacy |

- **GDPR:** protege a residentes de la UE **se traten donde se traten** (**sigue a la persona, no al servidor**, extraterritorial); multas hasta **4 % de la facturación global o 20 M€ (la mayor)**; derecho al olvido; **notificar brechas en 72 h**. Transferencias fuera de la UE: **cláusulas contractuales tipo (SCC)**, decisiones de adecuación, certificaciones.
- **HIPAA:** hospitales, aseguradoras y sus proveedores. **PCI DSS: no es ley**, es estándar contractual de las marcas de tarjetas → multas y **perder la capacidad de procesar pagos**.
- Incumplimiento: multas, acciones legales, daño reputacional, pérdida de licencias. Cumplir: conocer leyes, controles técnicos (cifrado, DLP, acceso) y administrativos, proteger también datos "simples" (combinados identifican), formación.

| Propiedad intelectual | Protege | Nace | Duración |
|---|---|---|---|
| **Copyright** | Obras: texto, música, **software** | **Automático** al crear (registrar ayuda en pleitos) | Vida del autor + 70 años |
| **Marca** (*trademark*) | Nombre, logo, eslogan | Registro | Renovable sin límite |
| **Patente** | Invención nueva, útil, no obvia (**se hace pública**) | Registro | **~20 años** → dominio público |
| **Secreto comercial** | Fórmulas, procesos, listas de clientes | **No se registra** | Indefinida mientras sea secreto |

PI ≠ datos. Secretos comerciales dependen solo de la confidencialidad → cifrado, mínimo privilegio, DLP + **NDA** y cláusulas de confidencialidad.

| Rol de datos | Quién | Responsabilidad |
|---|---|---|
| **Data owner** (propietario) | **Ejecutivo de negocio** | **Clasifica**, decide valor, políticas y accesos; responsable último |
| **Controller** (responsable) | Entidad que decide **fines y medios** | Cumplimiento de privacidad ante reguladores |
| **Processor** (encargado) | Trata datos **por encargo** (nube, nóminas) | Sigue instrucciones, notifica incidentes |
| **Data steward** | Perfil de negocio/calidad | **Calidad, metadatos, etiquetado** |
| **Custodian** (custodio) | **Normalmente TI** | Opera: accesos, **backups, cifrado** (no decide) |
| **Privacy officer / DPO** | Cumplimiento | Supervisa PII/PHI y brechas |

Error típico: asignar la propiedad de los datos a TI (TI **custodia**).

**Tipos de información:** **regulada**, **secretos comerciales**, **PI**, **legal** (expedientes, correspondencia con abogados; filtrarla puede perder el **privilegio abogado-cliente** e invalidar pruebas → integridad, cadena de custodia, *legal hold*, cifrado E2E), **financiera** (objetivo nº 1 de delincuentes; PCI DSS, aislar el **CDE**), **legible por humanos** (texto, correos; fácil de exfiltrar, DLP lo inspecciona) vs. **no legible** (binarios, cifrados, BD, QR; **falsa sensación de seguridad**, la ilegibilidad no es un control = *security through obscurity*).

**Estados:** **reposo** (FDE, TDE, permisos) · **tránsito** (TLS, VPN/IPsec, SSH) · **uso** (enclaves, cifrado homomórfico/de memoria). Enfoque holístico: cifrado multicapa, firewalls/IDS, RBAC, cumplimiento; responsabilidad de todos.

**Clasificación de datos:** etiqueta según sensibilidad e impacto → decide controles (optimiza recursos, prioriza, gestiona ciclo de vida). **La asigna el data owner** (también acceso, desclasificación, retención); el custodio la aplica.
- **Gobierno/militar** (mayor → menor): **Alto secreto** (daño excepcionalmente grave) > **Secreto** (grave) > **Confidencial** (daño) > **No clasificado**.
- Empresa (ejemplo del curso, menor → mayor): pública < sensible < privada < confidencial.

| Etiqueta SY0-701 | Idea |
|---|---|
| **Pública** | Divulgable sin daño |
| **Privada** | Uso interno / datos de personas; no debe salir |
| **Sensible** | Su divulgación perjudica (PII, PHI, finanzas) |
| **Confidencial** | Muy sensible, **need to know** (secretos comerciales, PI) |
| **Restringida** | Grupo muy reducido, por exigencia **legal/contractual** |
| **Crítica** | **Imprescindible para operar** → mira **A e I**, no C |

Cada nivel define acceso (mínimo privilegio, MFA), cifrado, **etiquetado** (para que la DLP aplique la política), retención y destrucción. Exceso de controles → pierdes productividad/disponibilidad.

**Soberanía de los datos** = sujetos a las leyes del país donde **se recopilan o procesan** (también influye su origen). **Residencia** = la empresa **elige** dónde (coste, rendimiento) · **Localización** = **la ley obliga** a mantenerlos en el país. Fijar región también para **backups y réplicas**. **Geolocalización** (GPS, IP, Wi-Fi): restringir por país (**geofencing**), detectar **viaje imposible**; se evade con VPN/proxy. Multinacionales: normas simultáneas y contradictorias → coordinación legal, región cloud, claves en la jurisdicción adecuada.

| Estrategia | Protege | ¿Reversible? | Pista |
|---|---|---|---|
| **Restricción geográfica** | Cumplimiento | — | Los datos no pueden salir del país (GDPR, LGPD Brasil) |
| **Cifrado** | Confidencialidad | Sí, con clave | Reposo/tránsito; depende de la **gestión de claves** |
| **Hashing** | Integridad | No | Contraseñas (+ sal), descargas; SHA-256 (MD5/SHA-1 obsoletos) |
| **Enmascaramiento** | Exposición | No | `****1234`, datos de prueba |
| **Tokenización** | Confidencialidad | Sí, vía **bóveda** | Pagos (PAN); ficha del guardarropa |
| **Ofuscación** | Dificulta comprensión | Depende | Ingeniería inversa; oscuridad, **nunca sola** |
| **Segmentación** | Aislamiento | — | Limita alcance de brecha, PCI (CDE) |
| **Permisos** | Control de acceso | — | Lectura / modificación / eliminación, mínimo privilegio |

## Trampas del dominio 3

- IaaS = cliente parchea **el SO** · **datos y accesos siempre del cliente** · varias orgs del mismo sector = **comunitaria**.
- Air gap = físico (vector: **USB/insider**) · VLAN = lógico. SDN: **controlador = SPOF**; northbound = apps, **southbound = OpenFlow**.
- Tipo 1 = bare-metal (más seguro). Contenedor comparte **kernel**. Muchas VMs olvidadas = **VM sprawl**.
- SCADA = **zonas geográficas grandes** · DCS = dentro de una planta · PLC = línea de montaje · RTOS = **determinista**. En ICS prima la **disponibilidad**.
- RAID 0 **no** es redundante · **RAID no es backup**. Cinco nueves ≈ **5 min/año**.
- Fail-open = **disponibilidad/vidas** · fail-closed = **activos**. IDS = pasivo/detectivo · IPS = inline/preventivo. **Falso negativo = el peor**.
- Forward proxy = **saliente** · reverse = **entrante**. EAP-TLS = **certificados en ambos lados**. NAC = **postura**.
- AH **no cifra**, ESP **cifra** · túnel = paquete entero · split tunnel = **menos seguro**. SASE = SD-WAN + SWG, CASB, ZTNA, FWaaS.
- **Owner clasifica**, custodian aplica · PCI DSS **no es ley** · GDPR **sigue a la persona** · residencia = voluntaria, localización = obligatoria.
