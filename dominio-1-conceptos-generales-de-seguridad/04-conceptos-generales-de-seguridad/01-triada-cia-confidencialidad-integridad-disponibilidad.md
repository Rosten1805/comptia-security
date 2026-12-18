# Tríada CIA: confidencialidad, integridad y disponibilidad

> **Objetivo SY0-701 1.2** — Resumir los conceptos fundamentales de seguridad.

## Seguridad de la información vs. seguridad de los sistemas

Aunque se relacionan, no son exactamente lo mismo:

| Concepto | Qué protege | Ejemplo |
|---|---|---|
| **Seguridad de la información** | Los datos, sin importar si están en formato digital, impreso o verbal | Cifrar un informe, guardar documentos en una caja fuerte |
| **Seguridad de los sistemas** | Los equipos, aplicaciones, redes y servicios que almacenan o procesan los datos | Endurecer un servidor, parchear un sistema operativo |

Metáfora: la información son las **joyas** y el sistema es la **caja fuerte**. Hay que proteger ambos.

## Por qué es tan difícil protegerse

- No solo hay atacantes externos: también hay **amenazas internas**, como usuarios descuidados o que se saltan las normas.
- **Seguridad vs. comodidad:** un control demasiado incómodo provoca que la gente lo esquive. Ejemplo: obligar a cambiar la contraseña cada mes lleva a usar `ContraseñaEnero`, `ContraseñaFebrero`… y el resultado es menos seguridad.

## La tríada CIA

CIA resume los tres objetivos principales de la seguridad de la información. Sus siglas proceden del inglés: *Confidentiality, Integrity, Availability*.

| Pilar | Pregunta clave | Qué garantiza | Ejemplo de control |
|---|---|---|---|
| **Confidencialidad** | ¿Quién puede verlo? | Solo acceden las personas autorizadas | Cifrado y permisos |
| **Integridad** | ¿Los datos son correctos? | No se modifican sin autorización y los cambios son válidos | Hashes y firmas digitales |
| **Disponibilidad** | ¿Está accesible cuando se necesita? | Los usuarios autorizados pueden utilizar datos y servicios a tiempo | Redundancia y copias de seguridad |

## Confidencialidad: mantener el secreto

La confidencialidad evita la **divulgación no autorizada**. No significa ocultarlo todo, sino permitir que cada dato sea visto solo por quien lo necesita.

> 💡 "Solo quienes deben saber, deben saber." Como una carta: si la abre alguien que no es el destinatario, se rompe la confidencialidad.

Por qué importa:

- **Privacidad personal:** historiales médicos, datos financieros, conversaciones privadas.
- **Ventaja competitiva:** secretos comerciales, estrategia, datos de clientes.
- **Cumplimiento normativo:** leyes como GDPR o HIPAA imponen sanciones si se exponen datos sensibles.

Las 5 defensas clave:

- **Cifrado:** vuelve ilegible la información para quien no posea la clave.
- **Control de acceso:** define qué sujeto puede acceder a cada objeto.
- **Enmascaramiento:** muestra solo una parte del dato, por ejemplo `**** **** **** 1234`.
- **Seguridad física:** protege salas, dispositivos y documentos impresos.
- **Concienciación y formación:** que los usuarios no sean el eslabón más débil (conocimiento → habilidades → hábito). Ej.: dejar la sesión abierta en un bar.

> **Sujeto** es quien solicita acceso; **objeto** es el recurso al que quiere acceder.

La privacidad está relacionada con la confidencialidad, pero no es idéntica: la privacidad trata del uso adecuado de los datos personales; la confidencialidad evita que los vea quien no debe.

**Confidencialidad ≠ seguridad total.** Los datos pueden estar disponibles e intactos y, aun así, si se filtran, el daño ya está hecho.

## Integridad: la verdad de los datos

La integridad mantiene los datos **completos, correctos y sin alteraciones no autorizadas** durante su ciclo de vida. Puede romperse por un ataque, un error humano o un fallo técnico.

> 💡 "La integridad es la verdad de los datos."

Por qué importa: decisiones basadas en datos alterados son erróneas (un médico recetando con un historial manipulado), los usuarios pierden la confianza y los datos corruptos pueden tumbar aplicaciones y procesos.

| Mecanismo | Función |
|---|---|
| **Hash criptográfico** | Genera una huella del contenido; si este cambia, cambia el hash |
| **Firma digital** | Permite comprobar origen e integridad mediante criptografía asimétrica |
| **Checksum** | Detecta errores accidentales de transmisión; no siempre resiste manipulación maliciosa |
| **Permisos de escritura** | Restringen quién puede modificar datos |
| **Control de versiones y auditoría** | Conservan el historial y permiten investigar cambios |

> Un hash **detecta** cambios, pero por sí solo no impide que alguien modifique el archivo.

Las auditorías completan la protección: automatizadas (diarias, detectan anomalías al momento), internas (periódicas, revisan cambios rutinarios) y externas (anuales, evaluación independiente).

### Confidencialidad vs. integridad

| | Confidencialidad | Integridad |
|---|---|---|
| Protege | Quién puede **ver** los datos | Que los datos no **cambien** sin permiso |
| Riesgo típico | Espionaje, fuga de datos | Alteración, corrupción |
| Herramientas | Cifrado, control de acceso | Hashing, firmas digitales |
| Permiso relacionado | Lectura (Juan solo puede leer) | Escritura (solo María puede editar) |

## Disponibilidad: acceso cuando hace falta

La disponibilidad garantiza que los datos, sistemas y servicios estén accesibles para los usuarios autorizados cuando los necesitan.

> 💡 "La seguridad no sirve de nada si no puedes acceder a lo que necesitas cuando lo necesitas."

Consecuencias de perderla: pérdidas económicas (tienda online caída), riesgo para vidas (hospital sin sistemas) y daño reputacional.

Amenazas frecuentes: ataques DDoS, fallos de hardware, errores de configuración, cortes eléctricos, desastres y ransomware.

La principal estrategia es eliminar puntos únicos de fallo mediante **redundancia**:

- Servidores adicionales y balanceo de carga.
- Datos replicados, RAID y copias de seguridad recuperables.
- Varios enlaces de red o proveedores.
- UPS, baterías y generadores.
- Planes de continuidad de negocio y recuperación ante desastres.

### Los “nueves” de disponibilidad

| Objetivo anual | Inactividad aproximada máxima |
|---|---:|
| 99,9 % | 8 h 46 min |
| 99,99 % | 52 min 34 s |
| 99,999 % | 5 min 15 s |

Cuantos más nueves se exigen, mayor suele ser el coste y la complejidad.

## Caso integrado: la oficina del caos

Una historia que repasa **toda la sección**: Tomás, administrador de sistemas, recibe por correo un informe financiero confidencial.

| Lo que pasa | Concepto que falla |
|---|---|
| El informe llega por correo **sin cifrar** y Tomás lo sube a una **carpeta pública** con lectura/escritura para todos | **Confidencialidad** |
| Mariela y Pablo lo editan sin control de versiones ni registros | **Integridad** |
| El archivo desaparece; no hay backup y la única copia estaba en un PC que se reinicia | **Disponibilidad** |
| Todos usan la cuenta compartida `usuario1` / `123456`; nadie firma nada | **Autenticación** y **no repudio**: imposible probar quién cambió qué |

El plan de mejora posterior aplica el resto de conceptos:

- **MFA** para todos → autenticación.
- **RBAC**: contabilidad no ve los archivos de legal → autorización.
- **Zero Trust**: nadie es de confianza por estar dentro de la red.
- **Backups con versiones** → disponibilidad e integridad.
- **Registro de cada modificación** → contabilidad.
- Todo nace de comparar "cómo estamos" con "cómo deberíamos estar" → **análisis de brecha**.

## 🎯 Claves para el examen

- **Cifrado → confidencialidad.**
- **Hashing → integridad.**
- **Redundancia → disponibilidad.**
- Un control puede apoyar más de un pilar, pero en el examen se elige el objetivo principal.
- Seguridad de la información protege los **datos**; seguridad de los sistemas protege la **infraestructura que los procesa**.

## ✅ Autoevaluación

1. ¿Qué pilar se rompe si alguien lee un expediente médico sin permiso?
2. ¿Qué mecanismo usarías para detectar si una descarga fue alterada?
3. ¿Qué pilar mejora al añadir un segundo servidor y un generador?
4. ¿Por qué una copia de seguridad no basta si nunca se prueba su restauración?

<details>
<summary>Respuestas</summary>

1. Confidencialidad.
2. Un hash criptográfico publicado por una fuente fiable.
3. Disponibilidad.
4. Porque una copia que no puede recuperarse no garantiza la disponibilidad de los datos.
</details>
