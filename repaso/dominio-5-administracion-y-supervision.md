# Dominio 5 · Administración y supervisión del programa de seguridad (20 %)

## 25 · Gobernanza y cumplimiento (obj. 5.1 y 5.4)

**Gobernanza de la seguridad** = gestión **estratégica**: alinear la seguridad con el negocio (dirigir, definir, apoyar, evaluar). En cascada: gobierno corporativo → gobierno de TI → gobernanza de seguridad. **Sin apoyo de la alta dirección, la política fracasa** (*tone at the top*). Objetivos: cultura, alineación, cumplimiento, amenazas emergentes, liderazgo.

| Documento | Nivel | ¿Obligatorio? | Responde | Ejemplos |
|---|---|---|---|---|
| **Política** | Alto, estratégico, **aprueba la dirección** | Sí | Qué y por qué | **AUP**, seguridad de la información, BC/DR |
| **Estándar** | Técnico, **medible** | Sí | Requisitos concretos | Contraseñas de 14 caracteres, AES-256, control de acceso, seg. física |
| **Directriz** (*guideline*) | Recomendación | **No** | Cómo conviene | Guías NIST, ISO 27001 como referencia |
| **Procedimiento** | Operativo, **paso a paso** | Sí | Cómo exactamente | Configurar la política de contraseñas en Windows |

**Playbook** = procedimientos para un incidente concreto (phishing, DDoS). Otros procedimientos: gestión de cambios, onboarding/offboarding. (Política "se cierra con llave" → estándar "cerradura grado 3" → directriz "mejor echa el cerrojo" → procedimiento "gira dos vueltas".)

| Factor externo | Ejemplos |
|---|---|
| **Regulatorio/legal** | GDPR, HIPAA (sanciones) |
| **Sectorial** | Finanzas (reporting), salud, **NIS2** (infraestructuras críticas UE) |
| **Local/regional** | Ordenanzas, leyes autonómicas, CCTV y accesos |
| **Nacional / global** | HIPAA Security Rule · PCI DSS (mundial, **no es ley**), GDPR (extraterritorial) |
| **Estándares y marcos** | **ISO/IEC 27001** (SGSI/ISMS certificable, mejora continua), **NIST CSF 2.0** (añade la función **Govern**) |
| Tecnología y sociedad | Nube, IA, trabajo híbrido → motivos de revisión |

Global: transferencias UE → EE. UU. (**Data Privacy Framework**), soberanía/localización, cláusulas contractuales tipo, **mapeo multicumplimiento** (un control cubre varios marcos). Factor externo → política → estándar → directriz → procedimiento (con evidencias). **Revisión anual y por evento** (nueva ley, incidente, cambio); checklist: escaneo regulatorio → impacto → gap analysis → evidencias.

| Estructura | Papel |
|---|---|
| **Junta / consejo** (*board*) | **Responsabilidad final** (*accountability*): estrategia, **apetito de riesgo**, inversión, aprueba políticas, recibe informes del CISO. **No ejecuta** |
| **Comités** | Multidisciplinares (TI, legal, RR. HH., finanzas); traducen estrategia a políticas; reportan a la junta |
| **Entidades gubernamentales** | Imponen leyes **obligatorias**, exigen auditorías y evidencias |
| **Centralizada** | Autoridad única: coherencia y control / poca flexibilidad, cuello de botella (franquicia) |
| **Descentralizada** | Cada unidad la suya: agilidad / duplicidad e inconsistencias (multinacionales) |
| **Híbrida** | Base central + adaptación local → la más efectiva |

| Rol | Visión | Función |
|---|---|---|
| **Owner** | Interna | **Qué**: clasifica, decide accesos y requisitos (backups, cifrado, retención). Jefe de negocio, **accountable** |
| **Custodian / steward** | Interna | **Cómo**: implementa permisos, backups, cifrado, parches (TI, **responsible**). Steward = calidad y etiquetado |
| **Controller** (responsable) | GDPR | **Fines y medios**, base legal, **responde ante el regulador** |
| **Processor** (encargado) | GDPR | Trata por cuenta del controller según instrucciones, registra evidencias; contrato **DPA** |

Ejemplo: empresa = controller, gestoría de nóminas / SaaS CRM = processor. El custodio **no decide** accesos.

**Cumplimiento** = adherencia **demostrable** (sin evidencia no existe) y **continua**.

| Reporte | Destinatarios | Contenido |
|---|---|---|
| **Interno** | Dirección, consejo, auditoría interna | Autoevaluaciones, hallazgos, planes, métricas |
| **Externo** | Clientes, reguladores, auditores externos | Cuestionarios, **SOC 2**, ISO 27001; periodicidad contractual o tras incidente |

- **Consecuencias del incumplimiento:** **multas** (RGPD 4 %), **sanciones** (restricciones, responsabilidad penal), **daño reputacional** (el más duradero), **pérdida de licencia** (operar en banca/sanidad), **impactos contractuales** (rescisión, litigios).
- **Due diligence** = investigar **antes** (evaluar un proveedor) · **Due care** = mantener los controles **día a día** (persona razonable). Juntos demuestran que no hubo negligencia.
- **Atestación** = declaración formal de que los controles son eficaces (SOC 2, carta PCI) · **Reconocimiento** (*acknowledgment*) = una persona acepta responsabilidades (firmar la AUP).
- Monitorización **interna** (auditorías propias) vs. **externa** (terceros independientes, más peso). **Automatización:** SIEM/XDR, baselines y escaneos, evidencias y logs inalterables. Métricas KPI/KRI (% controles eficaces, tiempo de remediación). Checklist: mapa de obligaciones → matriz control-evidencia → hallazgos y remediación → paquete de reporte.

**Privacidad** = decide **si debes tener el dato y para qué** (la seguridad lo protege). **PII** (nombre, DNI, email, IP, biometría) · **PHI** (historia clínica, seguro médico; HIPAA). Capas: local (**CCPA**), nacional (HIPAA, **GLBA**, LOPDGDD), global (**RGPD**); se aplica la más exigente. RGPD: base legal, transparencia, derechos, **brecha en 72 h**, **20 M€ o 4 %**.
- Roles: **data subject** (interesado, el cliente; la "propiedad" práctica es suya) · controller (la tienda) · processor (proveedor de email o nube).
- Derechos: acceso, rectificación, oposición, **portabilidad**, **derecho al olvido** (no absoluto: prevalece la obligación legal de conservar; plazo ~1 mes).
- **Inventario de datos** (qué, dónde, quién accede, para qué, flujos, terceros) → base de riesgos y del derecho al olvido.
- **Retención:** lo mínimo necesario según ley/contrato; eliminación segura con **certificado**; guardar de más = más impacto; borrar antes = incumplir (**legal hold**).
- Principios: **minimización**, **limitación de la finalidad**, exactitud, **privacy by design/by default**, **DPIA** (evaluación de impacto si hay alto riesgo). Controles: cifrado, IAM, contratos con terceros, **seudonimización/anonimización**.

## 26 · Gestión del riesgo (obj. 5.2)

**Riesgo** = probabilidad de que una **amenaza** explote una **vulnerabilidad** e impacte en un activo. **Amenaza × vulnerabilidad** (relación lógica; quita una y el riesgo desaparece) · en la práctica **probabilidad × impacto**. **Seguridad basada en riesgo:** recursos limitados → priorizar donde más probabilidad e impacto; nunca gastar más que lo protegido.

| Término | Definición | Ejemplo |
|---|---|---|
| **Activo** | Lo que tiene valor | Servidor, BD, reputación |
| **Amenaza** | Lo que puede causar daño | Ransomware, incendio |
| **Agente de amenaza** | Quien la materializa | Ciberdelincuente, insider |
| **Evento de amenaza** | Ocurrencia concreta | Phishing recibido hoy |
| **Vector** | Camino de entrada | Email, USB, puerto |
| **Vulnerabilidad** | Debilidad o falta de salvaguarda | Sin parchear, contraseña por defecto |
| **Exposición** | Grado en que el activo está al alcance | Servidor en Internet |
| **Impacto / pérdida** | Daño posible / daño real cuantificado | 50 000 € de recuperación |
| **Salvaguarda / control** | Reduce probabilidad o impacto | Firewall, MFA, backups |
| **Ataque** | **Intento** deliberado | Explotar el FTP |
| **Brecha** | **Ataque con éxito** | Robo de datos |
| **Infracción** | Incumplir política/ley | Exponer datos contra el RGPD |

Probabilidad → se reduce con controles **preventivos** (mide **ARO**) · Impacto → con **correctivos/compensatorios** (mide **SLE**). Ciclo: activo → amenaza (vector) → vulnerabilidad → riesgo → control → ataque → brecha.

**Identificación de riesgos** = **primer paso**, multidisciplinar (dirección, gerentes, equipo de riesgos, **personal operativo** que ve el día a día). Ciclo: identificar → evaluar → registrar → responder → monitorizar.

| Evaluación | Disparador | Ejemplo |
|---|---|---|
| **Ad hoc** | Evento inesperado, no planificado | Zero-day publicado hoy, cambio regulatorio |
| **Recurrente** | **Calendario** (a menudo exigido: PCI DSS anual) | Trimestral (operacional), semestral (financiero), anual (estratégico) |
| **Puntual** (*one-time*) | Proyecto o cambio concreto | **Fusión/adquisición**, migración a la nube |
| **Continua** | Siempre activa, **automatizada** | SIEM, escáneres, **KRI** |

**Cuantitativa** (objetiva, datos, resultado en **€**, cara/lenta; presupuestos) vs. **cualitativa** (juicio experto, **alto/medio/bajo**, barata/rápida, sin datos; **matriz de calor** probabilidad × impacto). Mejor: **mixta/semicuantitativa**.

| Fórmula | Significado |
|---|---|
| **AV** | Valor del activo |
| **EF** | % del activo perdido en un evento |
| **SLE = AV × EF** | Pérdida de **un** incidente |
| **ARO** | Ocurrencias al año (cada 4 años = **0,25**; cada 10 = 0,1) |
| **ALE = SLE × ARO** | Pérdida esperada **al año** |
| **ROSI = (pérdida evitada − coste control) / coste control** | Pérdida evitada = ALE antes − ALE después |

- Ejemplo: servidor 20 000 €, EF 0,4, ARO 0,5 → SLE 8000 €, **ALE 4000 €/año** → un control de más de 4000 €/año no se justifica.
- Ejemplo ROSI: ALE de 50 M → 2 M con control de 10 M → (48 − 10)/10 = **380 %**.
- Trampas: ARO inexacto, ignorar impactos indirectos (reputación, multas), olvidar costes de operación del control, **confundir SLE (evento) con ALE (año)**. Validar AV con finanzas, ARO con históricos e inteligencia de amenazas.

**Registro de riesgos** (*risk register*): documento central y vivo (versionado): **ID, descripción, activo, probabilidad, impacto, nivel, mitigación, propietario, estado**. Representado en mapa de calor.
- **KRI** = métrica de **alerta temprana** (10 logins fallidos en 5 min, 3 caídas en una semana) ≠ **KPI** (rendimiento).
- **Umbral** (*risk threshold*) = punto de **decisión** fijado de antemano (disco al 80 % aviso, al 90 % actuar). KRI = aguja de gasolina; umbral = piloto de reserva.
- **Risk owner** = responde de un riesgo concreto con autoridad y recursos; **puede delegar tareas, no la responsabilidad**.

**Apetito de riesgo** = nivel **general** que se quiere asumir para lograr objetivos (estratégico, lo fija la dirección) · **Tolerancia** = desviación/umbral **concreto y medible** antes de actuar · fuera de la tolerancia = inaceptable. (Límite 100 km/h = apetito; la policía tolera 110 = tolerancia; 120 = multa.)
- Tipos: **expansivo** (alto riesgo por alta recompensa: **startups**) · **conservador** (estabilidad: **banca, sanidad, sector público**) · **neutral** (equilibrio: empresas maduras).
- Influyen: cultura, industria y regulación, mercado, **incidentes previos** (tras una brecha baja), accionistas. El **residual** debe quedar dentro del apetito.

| Respuesta | Acción | Ejemplo |
|---|---|---|
| **Evitar** | **Dejar la actividad** | Retirar sistema vulnerable, no lanzar el servicio |
| **Mitigar** | Reducir probabilidad/impacto (la más habitual) | Parches, EDR, MFA, backups, formación |
| **Transferir** | Pasar el **coste** a un tercero | **Ciberseguro**, outsourcing, SLA. **No transfiere la responsabilidad** ni la reputación |
| **Aceptar** | Asumir **documentado y aprobado** (risk owner) | Control más caro que el impacto, activo de poco valor |

- **Exención** = control **no aplicado permanentemente** con justificación (equipo aislado sin antivirus) · **Excepción** = **temporal**, con fecha, compensatorios y revisión (aplazar parches).
- Riesgo **positivo** → **explotar** la oportunidad.
- **Inherente** (antes de controles) − controles = **residual** (después; nunca es cero, **se acepta**). **Riesgo de control** = que los controles fallen.
- Ejemplo: ALE inherente 20 000 € → con EDR + backups inmutables (6000 €/año) baja a 1000 € → ahorro 19 000 € > 6000 € → mitigar. Si el control cuesta más que el ALE → **aceptar o transferir**.

**BIA** (*Business Impact Analysis*): impacto de una interrupción **ya ocurrida** (sea cual sea la causa; el registro mira probabilidad). Responde: qué procesos son **críticos**, **cuánto tiempo** pueden pararse, qué **recursos** hacen falta. Base del **BCP**, alimenta **DRP** (restaurar TI) y **COOP** (funciones esenciales).

| Métrica | Pregunta | Detalle |
|---|---|---|
| **MTD** | ¿Cuánto aguanta el negocio? | Máximo antes de daño irreparable; lo fija **el negocio** |
| **RTO** | ¿Cuánto tardo en recuperar? (**hacia delante**) | **RTO < MTD** (MTD 1 h → RTO 30 min) |
| **RPO** | ¿Cuántos datos puedo perder? (**hacia atrás**) | Frecuencia de copias (RPO 15 min → copias cada 15 min; ~0 → replicación síncrona) |
| **MTBF** | Tiempo medio **entre fallos** (fiabilidad) | **Mejor alto**. MTTF para lo que se sustituye |
| **MTTR** | Tiempo medio de **reparación** | **Mejor bajo**; **MTTR < RTO** |

`última copia —RPO— DESASTRE —RTO— restaurado` (todo dentro del MTD). **Disponibilidad = MTBF / (MTBF + MTTR)**: 1000/(1000+10) ≈ 99 %; con MTTR 1 h ≈ 99,9 %.

## 27 · Riesgo de terceros (obj. 5.3)

**TPRM** (*Third-Party Risk Management*) = evaluar la postura de seguridad de proveedores para cumplir, mitigar y garantizar continuidad. **Proceso continuo** durante todo el ciclo: **selección → evaluación → contratación → supervisión**. "La seguridad de tu proveedor es tu seguridad."

- **Selección:** **due diligence** (capacidades, solidez financiera, antecedentes, incidentes, reputación, certificaciones) + detectar **conflictos de interés** (compite contigo, participaciones en tu sector, relación personal con un empleado).

| Evaluación | Qué aporta |
|---|---|
| **Pentest** | Ataques simulados periódicos a sus sistemas |
| **Right-to-audit clause** | **Derecho contractual a auditar** al proveedor (tú o un tercero) |
| **Evidencias de auditoría interna** | Informes del propio proveedor (**menos independientes**) |
| **Auditoría independiente** | Tercero imparcial (**más fiable**) |
| Certificaciones | ISO 27001, SOC 2 |
| **Análisis de la cadena de suministro** | Revisar a los **proveedores de tus proveedores** (librerías, hardware, subcontratas; SolarWinds) |
| **Cuestionarios** | Estandarizados (**SIG**) para comparar; **autodeclarados → exigir evidencia** |
| **Rules of engagement (ROE)** | Límites de pruebas/auditorías: qué, cuándo, cómo, contactos, comunicación de hallazgos (sin ROE un pentest puede ser ilegal) |

- **Monitorización del proveedor:** auditorías periódicas, cumplimiento del SLA, incidentes, noticias (brechas, cambios de propiedad, problemas financieros). Verificar antes de confiar, documentar todo.

| Acuerdo | Responde | ¿Vinculante? |
|---|---|---|
| **SLA** | Nivel mínimo de servicio: **uptime 99,9 %**, respuesta, resolución, **penalizaciones/créditos** | Sí |
| **MSA** | **Condiciones generales** a largo plazo (seguridad, confidencialidad, litigios) | Sí |
| **SOW / WO** | **Trabajo concreto** bajo el MSA: tareas, entregables, plazos, aceptación | Sí |
| **MOU** | **Declaración de intenciones**, informal | **No** |
| **MOA** | Cooperación **formal** con responsabilidades concretas | Más que el MOU |
| **NDA** | **Qué no se puede revelar** (secretos, PI); unilateral o mutuo; antes de negociar | Sí |
| **BPA** | **Alianza entre socios**: recursos, decisiones y **beneficios compartidos** | Sí |

Buenas prácticas: nunca sin contrato, alinearlo con las políticas, incluir **right-to-audit** y **plazos de notificación de incidentes**, verificar periódicamente.

## Trampas del dominio 5

- Política = **qué/por qué** (dirección) · estándar = **medible obligatorio** · directriz = **no obligatoria** · procedimiento = **paso a paso** · playbook = incidente concreto.
- Junta = **responsabilidad final, no ejecuta**. Owner = **qué** · custodian = **cómo**. Controller **responde ante el regulador** · processor sigue instrucciones.
- Due diligence = **investigar antes** · due care = **mantener día a día**. Atestación = **controles eficaces** · reconocimiento = **persona firma**.
- Ataque = intento · **brecha = éxito** · infracción = incumplir ley.
- **SLE = AV × EF** (evento) · **ALE = SLE × ARO** (año) · ARO cada 5 años = **0,2**.
- Ad hoc = **imprevisto** · recurrente = **calendario** · puntual = **proyecto/fusión** · continua = **automatizada**.
- KRI = **señal** · umbral = **decisión** · KPI = rendimiento. Owner **no delega la responsabilidad**.
- Apetito = **general** · tolerancia = **umbral concreto**. Startup = expansivo · banco/hospital = conservador.
- Seguro = **transferir** (no la responsabilidad) · exención = **permanente** · excepción = **temporal**. Residual **nunca es cero**.
- **RPO = datos (atrás)** · **RTO = tiempo (adelante)** · **RTO < MTD** · MTBF **alto** · MTTR **bajo**.
- MOU **no vinculante** · NDA = confidencialidad · BPA = socios · SLA = uptime · MSA marco + SOW concreto.
