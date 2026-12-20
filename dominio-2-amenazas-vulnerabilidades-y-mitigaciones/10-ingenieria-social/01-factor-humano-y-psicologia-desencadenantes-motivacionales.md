# Factor humano y psicología: desencadenantes motivacionales

> **Objetivo SY0-701 2.2**: vectores de amenaza y superficies de ataque (*human vectors / social engineering*).

## La seguridad es humana

**El eslabón más débil no es el firewall: son las personas.** Puedes tener la tecnología mejor protegida, pero ¿de qué sirve un sistema invulnerable si un empleado entrega sus credenciales en una llamada?

## Qué es la ingeniería social

Técnica que usa el **engaño para manipular a personas** y conseguir acceso o información confidencial.

- A diferencia del hacking técnico, **no ataca el sistema, ataca a quien lo usa**.
- No necesita ninguna vulnerabilidad técnica: aprovecha la **confianza**, la **prisa**, el **miedo** o las **ganas de ayudar**.

Ejemplo: un atacante llama haciéndose pasar por soporte técnico y convence a un empleado de que le dé su contraseña.

## Tipos (se ven en los siguientes temas)

| Técnica | Canal / idea |
|---|---|
| Phishing, spear phishing, whaling | Correo electrónico |
| Vishing | Llamadas de voz |
| Smishing | SMS y mensajería |
| Pretexting | Historia inventada |
| Suplantación (*impersonation*) | Hacerse pasar por otra persona |
| BEC | Correo corporativo comprometido o falsificado |
| Watering hole | Infectar una web que visitan las víctimas |
| Suplantación de marca y typosquatting | Imitar marcas y dominios |
| Desinformación y mala información | Información falsa |

Otras técnicas físicas que conviene conocer: **tailgating/piggybacking** (colarse detrás de alguien por una puerta con control de acceso), **shoulder surfing** (mirar por encima del hombro), **dumpster diving** (buscar información en la basura) y **dejar USB infectados** para que alguien los conecte.

## Los desencadenantes psicológicos

Son los "botones" que el atacante pulsa para que la víctima actúe sin pensar:

| Desencadenante | Cómo lo usa el atacante | Ejemplo |
|---|---|---|
| **Autoridad** | Se hace pasar por alguien con poder (directivo, policía, Hacienda) y la gente tiende a obedecer | Un "jefe de TI" exige con tono autoritario una contraseña porque "hay una auditoría urgente" |
| **Urgencia** | Presión de tiempo para que la víctima se salte los protocolos | Alguien "con mucha prisa" te pide que le abras la puerta porque llega tarde a una reunión |
| **Prueba social / consenso** | "Si todos lo hacen, será seguro" | Una web falsa con miles de reseñas positivas; "todos tus compañeros ya lo han rellenado" |
| **Escasez** | Oportunidad limitada que provoca decisiones impulsivas | "Solo quedan 5 unidades con descuento: haz clic aquí" |
| **Simpatía** (*liking*) | Ser amable y buscar puntos en común para que la víctima baje la guardia | Un "empleado nuevo" charla de fútbol contigo y luego te pide acceso porque "aún no le han activado la cuenta" |
| **Miedo / intimidación** | Amenazas de multas, despido o consecuencias legales | Un correo "del FBI" que dice que estás implicado en un delito y debes pagar |
| **Familiaridad** | Fingir que te conoce o que es de la organización | "Hola, soy de la oficina de Sevilla, ¿te acuerdas de mí?" |

Muchos ataques **combinan varios**: autoridad + urgencia ("soy el director y necesito esto ya") es la combinación más clásica.

## Cómo defenderse

- **Formación y concienciación** continua para reconocer estos desencadenantes.
- **Procedimientos de verificación**: ante cualquier petición inusual, comprobar por **otro canal** (llamar al número oficial, preguntar al jefe en persona).
- **Políticas claras**: qué información nunca se da por teléfono, quién puede autorizar qué.
- Cultura en la que esté **bien visto decir "no" y verificar**, aunque quien pide sea "el director".
- **Controles físicos** contra el tailgating (tornos, vestíbulos de control, *access control vestibule*).

## 🎯 Claves para el examen

- La ingeniería social **ataca a las personas, no a los sistemas**.
- Memoriza los desencadenantes: **autoridad, urgencia, prueba social, escasez, simpatía, miedo/intimidación, familiaridad**.
- En una pregunta de escenario, busca **qué emoción** se está explotando: "el CEO lo necesita ya" = autoridad + urgencia.
- La mejor defensa: **formación** + **verificación por otro canal**.

## ✅ Autoevaluación

1. Un correo dice: "Oferta exclusiva para los 10 primeros empleados que se registren". ¿Qué desencadenante usa?
2. ¿Qué dos desencadenantes combina "Soy el director financiero y necesito la transferencia antes de las 12"?
3. ¿Por qué la ingeniería social puede funcionar aunque la empresa tenga la mejor tecnología de seguridad?
4. Alguien te sigue de cerca y entra por la puerta de seguridad que acabas de abrir. ¿Cómo se llama?

<details>
<summary>Respuestas</summary>

1. Escasez.
2. Autoridad y urgencia.
3. Porque no ataca a los sistemas sino a las personas, que pueden ser engañadas para entregar acceso voluntariamente.
4. Tailgating (o piggybacking si tú lo permites conscientemente).
</details>
