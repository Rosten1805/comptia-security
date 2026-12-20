# Vulnerabilidades de SO, SQLi y XSS

> **Objetivo SY0-701 2.3**: vulnerabilidades basadas en el sistema operativo (*OS-based*) y web (*SQL injection*, *cross-site scripting*).

## Parte 1: vulnerabilidades del sistema operativo

El **sistema operativo** es el "cerebro administrativo" del dispositivo: decide qué aplicaciones se ejecutan y cómo se comunican con el hardware (Windows, Linux, macOS, Unix, Android). **Todos** tienen fallos explotables, por modernos que sean.

### Tipos comunes

| Tipo | Qué consigue el atacante |
|---|---|
| **Escalada de privilegios** | Más permisos de los que debería tener (de usuario a administrador/root) |
| **Instalación de malware** | Virus, troyanos o spyware aprovechando el SO |
| **Robo o manipulación de datos** | Quien controla el SO controla documentos, fotos, historial… |
| **Rastreo de actividad** | Vigilar lo que haces sin que lo sepas |

### Las actualizaciones

Actualizar es "poner cerrojos nuevos a la puerta". Microsoft, Apple y las distribuciones Linux publican parches con frecuencia. Problemas habituales:

- **Miedo al cambio**: que el parche rompa algo (por ejemplo, un driver de hardware especializado; en una escuela, una actualización dejó inservible una tarjeta gráfica concreta).
- **Retrasos en el parcheo**: el sistema queda expuesto mientras tanto.

La solución es **probar los parches** antes de desplegarlos, no dejar de aplicarlos (gestión de vulnerabilidades, objetivo 4.3).

### Sistemas operativos EOL (*end of life*)

El fabricante **ya no da soporte ni parches** (Windows XP, Windows 7). Si aparece un fallo, nadie lo va a corregir. Aún se ven en cajeros automáticos y en algunas administraciones públicas.

Se relaciona con el **software sin soporte** como vector de amenaza (2.2). Si no se puede retirar, hay que **aislarlo** (segmentación) y aplicar **controles compensatorios**.

## Parte 2: inyección SQL (SQLi)

### Conceptos previos

- **Base de datos**: donde las aplicaciones guardan usuarios, contraseñas, productos… Es un activo crítico.
- **Front-end**: lo que ve el usuario (web, app). **Back-end**: donde está la lógica y la base de datos.
- **SQL**: lenguaje para consultar bases de datos. Ejemplo: `SELECT * FROM usuarios WHERE nombre='Juan'`.

### Qué es

El atacante **inserta código SQL en un campo de entrada** (formulario, URL) y la aplicación lo ejecuta como parte de su consulta.

> 💡 Como entregarle al cajero del banco una nota que dice "dame todo el dinero" en lugar de tu número de cuenta, y que el cajero la obedezca.

Ejemplo clásico en un login: escribir `' OR '1'='1` en el campo usuario convierte la consulta en "devuelve el usuario si… 1 es igual a 1", que siempre es cierto, y el atacante entra sin contraseña.

### Consecuencias

- Acceso no autorizado.
- Robo de datos personales (contraseñas, tarjetas).
- Modificación o destrucción de la base de datos.

### Prevención

- **Validación de entradas**: solo permitir los caracteres esperados.
- **Consultas parametrizadas** (*prepared statements*): la entrada se trata siempre como dato, nunca como comando SQL. Es la defensa principal.
- **Mínimo privilegio**: la cuenta con la que la aplicación accede a la base de datos solo tiene los permisos imprescindibles.
- **WAF** como capa adicional.

## Parte 3: Cross-Site Scripting (XSS)

### Qué es

El atacante **inyecta scripts maliciosos (normalmente JavaScript) en una web** que verán otros usuarios. El script se ejecuta **en el navegador de la víctima**, no en el servidor. Sirve para robar cookies de sesión, redirigir a webs falsas o suplantar acciones del usuario.

> 💡 Alguien escribe en una pizarra pública un mensaje que parece inocente, pero tu ordenador lo lee como una orden y la ejecuta.

### Tipos

| Tipo | Cómo funciona |
|---|---|
| **Reflejado** (*reflected*) | El script va en la petición (típicamente un enlace con la URL manipulada) y se ejecuta al momento. Requiere que la víctima haga clic |
| **Almacenado** (*stored/persistent*) | El script se guarda en la base de datos (un comentario, un perfil) y se ejecuta **cada vez** que alguien ve la página. El más peligroso |
| **Basado en DOM** | Ocurre en el propio navegador, por cómo el JavaScript de la página procesa el contenido; no llega a pasar por el servidor |

### Prevención

- **Validar y sanear las entradas** (evitar `<script>`, comillas, etc.).
- **Codificar la salida** (*output encoding*): mostrar lo que escribió el usuario como texto, nunca como código.
- **Frameworks seguros** que escapan caracteres peligrosos automáticamente.
- **Content Security Policy (CSP)**: cabecera que limita qué scripts puede ejecutar la página.
- **WAF** (objetivo 3.2) como capa adicional.

## SQLi frente a XSS

| | SQLi | XSS |
|---|---|---|
| A quién ataca | Al **servidor** (base de datos) | Al **usuario** (navegador del cliente) |
| Qué se inyecta | Código SQL | Scripts (JavaScript) |
| Defensa estrella | Consultas parametrizadas | Codificación de salida y CSP |
| Causa común | **Falta de validación de entradas** | **Falta de validación de entradas** |

## 🎯 Claves para el examen

- Si ves `' OR 1=1 --` en un log o en un campo → **SQLi**. Si ves `<script>` → **XSS**.
- Validación de entradas sirve para ambas, pero la respuesta "más correcta" suele ser **consultas parametrizadas** (SQLi) y **codificación de salida / CSP** (XSS).
- XSS **almacenado** afecta a todos los que visitan la página; **reflejado** necesita que la víctima abra un enlace.
- SO EOL = **sin parches**: aislarlo o sustituirlo.
- **Escalada de privilegios** es el resultado típico de un fallo del SO.

## ✅ Autoevaluación

1. En un foro, un usuario publica un comentario con un script que roba las cookies de quien lo lee. ¿Qué tipo de XSS es?
2. ¿Por qué las consultas parametrizadas evitan la inyección SQL?
3. Un hospital no puede retirar un equipo con Windows XP porque controla una máquina médica. ¿Qué harías?
4. ¿Quién ejecuta el código malicioso en un XSS: el servidor o el navegador?

<details>
<summary>Respuestas</summary>

1. XSS almacenado (persistente).
2. Porque la entrada del usuario se trata siempre como un dato y nunca se interpreta como parte del comando SQL.
3. Aislarlo en un segmento de red propio (sin Internet), restringir el acceso y aplicar controles compensatorios mientras se planifica su sustitución.
4. El navegador de la víctima.
</details>
