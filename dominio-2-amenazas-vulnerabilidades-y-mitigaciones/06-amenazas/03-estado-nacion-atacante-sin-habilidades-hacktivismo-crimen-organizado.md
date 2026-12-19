# Estado-nación, atacante sin habilidades, hacktivismo y crimen organizado

> **Objetivo SY0-701 2.1** — Comparar y contrastar los actores de amenazas y sus motivaciones habituales.

El temario enumera seis actores: **nation-state, unskilled attacker, hacktivist, insider threat, organized crime** y **shadow IT**. Aquí van los cinco "humanos"; Shadow IT tiene su [propio tema](04-shadow-it.md).

## 1. Estado-nación (*nation-state*)

Actor **patrocinado directa o indirectamente por un gobierno** para hacer ciberespionaje, sabotaje o guerra cibernética.

> 💡 Espías secretos, pero digitales.

**Atributos:** externo, financiación prácticamente ilimitada, sofisticación muy alta (malware propio, zero-days), operaciones largas y coordinadas → **APT**.

**Motivaciones:**

- Ventaja política o militar.
- Espionaje económico y robo de propiedad intelectual.
- Sabotaje de infraestructura crítica (agua, electricidad, telecomunicaciones).
- Propaganda y desinformación, p. ej. para influir en elecciones.
- Generar ingresos, sobre todo en estados aislados (Corea del Norte roba criptomonedas para financiarse).

**Técnicas típicas:**

- **Falsa bandera** (*false flag*): dejar pistas para que el ataque parezca obra de otro. Ej.: *Olympic Destroyer* (JJ. OO. de invierno de 2018) contenía rastros que apuntaban a Corea del Norte, pero se atribuyó a Rusia.
- **Malware muy sofisticado**: ej. *Stuxnet*, un gusano que se propagaba por USB para alcanzar redes aisladas (*air-gapped*) y sabotear centrifugadoras nucleares.
- Ingeniería social muy dirigida y empresas pantalla para reclutar expertos sin que lo sepan.

## 2. Atacante sin habilidades (*unskilled attacker* / *script kiddie*)

Persona con **bajo nivel técnico** que usa herramientas y scripts creados por otros **sin entender cómo funcionan**.

> 💡 Un niño que, en vez de aprender cerrajería, descarga una app que dice "pulsa aquí y escucha el clic". Si la cerradura es vieja o está rota, la abre.

| Atributo | Valor |
|---|---|
| Sofisticación | Muy baja: sabe ejecutar un exploit, no modificarlo |
| Recursos | Escasos: foros, repositorios públicos, tutoriales |
| Motivación | Fama, diversión, reto, curiosidad, venganza personal o aburrimiento |
| Herramientas | LOIC (DDoS), kits de exploits descargados, scripts de foros |

**Por qué siguen siendo peligrosos:** atacan objetivos fáciles (software sin parchear, puertos abiertos, credenciales por defecto). Se frenan con **gestión de parches**, *hardening* y Zero Trust.

## 3. Hacktivista (*hacktivist*)

"Hacker" + "activismo": usa técnicas de ataque para **promover una causa política, social o ideológica**. No busca dinero, sino **atención y cambio**.

> 💡 Un grafitero que pinta un mural político, pero en la web de una empresa.

**Motivaciones:** ideológicas (censura, derechos humanos, medio ambiente), políticas (contra gobiernos, leyes o corporaciones) y sociales (injusticia, corrupción).

**Técnicas comunes:**

| Técnica | Qué es |
|---|---|
| **Defacement** | Cambiar el aspecto de una web para dejar un mensaje |
| **DDoS** | Saturar servidores para tumbarlos y llamar la atención |
| **Doxxing** | Publicar información privada de personas u organizaciones |
| **Filtración de datos** | Robar y publicar documentos para exponer prácticas poco éticas |

**Mitigación:** defensa en profundidad, WAF y protección anti-DDoS, SIEM, parches al día, mínimo privilegio.

## 4. Amenaza interna (*insider threat*)

Personas **dentro de la organización** con acceso legítimo.

> 💡 El traidor dentro del castillo que abre la puerta al enemigo.

- **Maliciosa:** venganza o beneficio personal. Ej.: empleado que roba información antes de irse.
- **No maliciosa:** error humano o negligencia. Ej.: enviar un archivo al destinatario equivocado.
- Defensas: mínimo privilegio, separación de funciones, monitorización (UEBA), procesos de baja inmediata de cuentas.

## 5. Crimen organizado (*organized crime*)

Grupos **estructurados y jerárquicos** que funcionan **como empresas** del delito digital: planificación, división de tareas y herramientas avanzadas.

> 💡 Las mafias del siglo XXI: en vez de pistolas usan malware y en vez de calles atacan redes.

| Aspecto | Detalle |
|---|---|
| Motivación | **Dinero**: extorsión, venta de datos, robo directo, servicios a terceros (mercenarios). Sin fines ideológicos |
| Técnicas | Ransomware, spyware y troyanos; phishing muy dirigido; fraude bancario |
| Cobro | Criptomonedas, difíciles de rastrear |
| Perfil | Profesionales (programadores, analistas) en redes transnacionales; nada del "hacker solitario en un sótano" |
| Ejemplo | Una clínica paga el rescate tras ver cifrados sus historiales médicos |

**Protección:** asumir que van a atacar y estar listo para responder: controles robustos (firewall, IDS/IPS), formación continua, **segmentación de red** y **backups aislados** (offline/inmutables).

## Comparativa rápida

| | Estado-nación | Crimen organizado | Hacktivista | Sin habilidades |
|---|---|---|---|---|
| Busca | Estrategia nacional | Dinero | Atención para su causa | Fama, diversión |
| Sigilo | Máximo | Alto (quiere seguir operando) | Bajo: quiere que se vea | Bajo |
| Recursos | Muy altos | Altos | Variables | Muy bajos |
| Ataque típico | APT, sabotaje | Ransomware | Defacement, DDoS | Herramientas descargadas |

## 🎯 Claves para el examen

- **Sigilo + persistencia + recursos ilimitados** → estado-nación (APT).
- **Rescate en criptomonedas** → crimen organizado.
- **Mensaje político en la web, DDoS de protesta, doxxing** → hacktivista. No se esconde: busca visibilidad.
- **Herramienta descargada que no entiende** → atacante sin habilidades.
- **Exempleado, acceso legítimo** → amenaza interna.
- **Falsa bandera** = técnica típica de estados-nación para confundir la atribución.

## ✅ Autoevaluación

1. Un grupo deja en su malware comentarios en otro idioma para despistar a los analistas. ¿Cómo se llama la técnica y qué actor la usa?
2. ¿Qué diferencia principal hay entre un hacktivista y el crimen organizado respecto al sigilo?
3. Un adolescente tumba la web de su instituto con LOIC. ¿Qué actor es?
4. ¿Qué dos controles son clave para resistir el ransomware del crimen organizado?

<details>
<summary>Respuestas</summary>

1. Falsa bandera (*false flag*); estados-nación.
2. El hacktivista busca visibilidad; el crimen organizado quiere permanecer oculto para seguir ganando dinero.
3. Atacante sin habilidades (*unskilled attacker*).
4. Segmentación de red y backups aislados (además de formación y controles robustos).
</details>
