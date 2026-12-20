# Repetición de credenciales (*credential replay*)

> **Objetivo SY0-701 2.4**: indicadores de actividad maliciosa (*network attacks: credential replay*).

## Qué es

Un **ataque de repetición de credenciales** ocurre cuando el atacante **intercepta u obtiene las credenciales** (usuario y contraseña, un hash, un token o una cookie de sesión) de un usuario legítimo y **las vuelve a usar** para entrar en sistemas como si fuera él.

> 💡 Alguien graba la clave de una puerta mientras la tecleas y después entra con ella sin que lo notes.

No necesita "romper" la contraseña: basta con **repetir** lo que capturó. Variantes:

- **Pass-the-hash**: reutilizar el hash de la contraseña en lugar de la contraseña (típico en Windows/NTLM).
- **Secuestro de sesión** (*session hijacking*): reutilizar la cookie o el token de sesión ya autenticado.
- **Credential stuffing**: probar credenciales robadas de una web en muchas otras, aprovechando que la gente **reutiliza contraseñas**.

## Fases del ataque

**1. Captura de credenciales**, mediante:

- **Phishing** (correos o mensajes engañosos).
- **Sniffers** en redes no cifradas.
- **Keyloggers** físicos o de software.
- **Ataques en ruta** ([on-path / MITM](05-ataques-en-ruta-mitm.md)).

**2. Reutilización (*replay*)** en:

- Cuentas de correo, servidores, bases de datos, aplicaciones web.

Si el usuario **reutiliza contraseñas**, el atacante entra en **muchos sistemas** con una sola captura.

## Prevención

### Cifrar las credenciales en tránsito

Protocolos seguros en lugar de los inseguros:

| Inseguro | Seguro |
|---|---|
| HTTP | **HTTPS** |
| FTP | **SFTP / FTPS** |
| Telnet | **SSH** |
| Tráfico sin proteger en redes privadas | **IPsec** |

Además, **TLS** para cifrado punto a punto. A nivel de protocolo, los **sellos de tiempo y nonces** (números de un solo uso, como hace Kerberos) hacen que un mensaje capturado no sirva si se repite más tarde.

### Autenticación multifactor (MFA)

| Factor | Ejemplos |
|---|---|
| Algo que **sabes** | Contraseña, PIN |
| Algo que **tienes** | Token, app autenticadora, tarjeta |
| Algo que **eres** | Huella, rostro |

Aunque roben la contraseña, **no pueden entrar sin el otro factor**. Los códigos de un solo uso (OTP) caducan, así que tampoco sirven repetidos.

### Contraseñas

- **Largas, aleatorias y únicas** para cada sistema (con un gestor de contraseñas).
- **No reutilizarlas** nunca.
- Cambiarlas si hay sospecha de compromiso.

### Monitorización y detección de anomalías

Con un **SIEM** o **UEBA**:

- Patrones de acceso inusuales.
- **Anomalías geográficas**: inicios de sesión desde ubicaciones raras, o **viaje imposible** (Madrid y Tokio con 10 minutos de diferencia).
- Cambios en el comportamiento del usuario.
- **Sesiones concurrentes** del mismo usuario.

### Geovallado (*geofencing*)

Limitar el acceso a ciertos sistemas según la **ubicación física**. Por ejemplo, bloquear los intentos de acceso desde países donde la empresa no opera.

## Caso práctico

1. **Escenario**: Lucas trabaja en finanzas y usa **la misma contraseña** en varias plataformas.
2. **Phishing**: recibe un correo de alguien que se hace pasar por soporte técnico.
3. **Compromiso**: Lucas cae y entrega su contraseña.
4. **Acceso**: el atacante entra en su correo **y** en el portal interno de la empresa y expone información confidencial.

**¿Qué falló?** No había **MFA**, la contraseña se **reutilizaba** y la comunicación **no estaba cifrada**.

## 🎯 Claves para el examen

- Capturar y **reutilizar** credenciales, hashes o tokens → **replay**.
- Mejor defensa: **MFA** + **cifrado en tránsito** (TLS, SSH, IPsec).
- Indicadores: **viaje imposible**, **sesiones concurrentes**, accesos a horas o desde lugares inusuales.
- **Credential stuffing** existe porque la gente **reutiliza contraseñas**.
- **Pass-the-hash** no necesita conocer la contraseña en claro.

## ✅ Autoevaluación

1. El SIEM muestra que el usuario "mgarcia" inició sesión desde Valencia y, 5 minutos después, desde Brasil. ¿Qué indicador es?
2. ¿Por qué el MFA basado en códigos temporales frena la repetición de credenciales?
3. Un atacante usa contraseñas filtradas de una red social para entrar en cuentas bancarias. ¿Cómo se llama esta técnica?
4. ¿Qué protocolo seguro sustituye a Telnet?

<details>
<summary>Respuestas</summary>

1. Viaje imposible (anomalía geográfica): las credenciales están probablemente comprometidas.
2. Porque el código caduca en segundos y solo vale una vez; aunque se capture, no se puede reutilizar.
3. Credential stuffing.
4. SSH.
</details>
