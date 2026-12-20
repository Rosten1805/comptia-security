# Suplantación de marca y typosquatting

> **Objetivo SY0-701 2.2**: ingeniería social (*brand impersonation*, *typosquatting*).

## Parte 1: suplantación de marca (*brand impersonation*)

Los atacantes **copian la apariencia de una empresa conocida** (logo, colores, diseño, tono) para ganarse la confianza del usuario y robarle información.

> 💡 Alguien disfrazado de repartidor de tu restaurante favorito llama a tu puerta: uniforme, logo, hasta el mismo tipo de bolsa. Si le das tu tarjeta, se la das a un impostor.

### Tácticas comunes

- **Correos falsos** con apariencia oficial.
- **Webs idénticas** a la original (clonadas).
- **Logos, colores y dominios parecidos** (typosquatting).
- **Perfiles falsos** en redes sociales (falso "soporte" de la marca).
- **Anuncios falsos** en buscadores que llevan a webs clonadas.

Herramientas que usan: clonadores de webs, servicios de envío masivo, bots que simulan interacciones reales.

### Diferencias con otros ataques

| Ataque | Diferencia |
|---|---|
| **Suplantación de marca** | Dirigida a un **público masivo**; explota la confianza previa en marcas populares |
| **Spear phishing** | Dirigido a **una persona o grupo** con información personalizada |
| **Malware tradicional** | Explota fallos **técnicos**, no la psicología |

### Qué buscan

Credenciales, datos bancarios y de tarjetas, instalar malware, acceso a cuentas corporativas.

Ejemplo: una tienda online falsa con "precios de liquidación" si introduces tu tarjeta ya. Después desaparece… y tu dinero también.

### Cómo detectarlo

- **Revisar la URL** con cuidado: `amaz0n.com` (cero en lugar de "o").
- Desconfiar de mensajes **urgentes** que piden datos.
- **Errores** gramaticales o de diseño sutiles.
- **Verificar con la empresa** por sus canales oficiales.

### Mitigación (para la empresa suplantada y para los usuarios)

- **SPF, DKIM y DMARC** para que nadie pueda enviar correo como tu dominio.
- **Formación** de usuarios.
- **Monitorización de marca**: rastrear el uso indebido de tu imagen y dominios parecidos, y pedir su retirada (*takedown*).
- **Plan de respuesta a incidentes** para este tipo de ataques.
- **MFA**, por si se filtran credenciales.

## Parte 2: typosquatting

Los atacantes **registran dominios con errores tipográficos** de webs populares para captar a quien se equivoca al escribir y llevarle a una web maliciosa. También se llama **secuestro de URL** (*URL hijacking*).

Ejemplo: quieres entrar en `bancoejemplo.com` pero escribes `bancoenjemplo.com`. Si el atacante registró ese dominio, te muestra una copia para robar tus datos o instalar malware.

Otro: escribes `tiendafavotira.com` en vez de `tiendafavorita.com`. La web es casi igual, con carrito de compra y todo. Introduces tu tarjeta… y se la das a un delincuente.

### Variantes

| Variante | Ejemplo |
|---|---|
| Letra cambiada o que falta | `gogle.com`, `goolge.com` |
| Otro dominio de nivel superior | `empresa.co` en vez de `empresa.com` |
| Caracteres parecidos | `paypa1.com` (uno por ele), `rn` en lugar de `m` |
| Caracteres de otros alfabetos (homógrafos) | Una "а" cirílica idéntica a la latina |
| Palabras añadidas | `empresa-login.com`, `empresa-seguro.com` |

### Cómo funciona

1. El atacante estudia los **errores frecuentes** al escribir un dominio.
2. Registra esos dominios y **crea una web que imita** a la legítima.
3. **Captura información** o instala malware.

### Mitigación

**Usuarios**:

- Usar **marcadores** en vez de teclear las URL.
- **Revisar la URL** antes de pulsar Intro.
- El **candado HTTPS no basta**: los atacantes también obtienen certificados para sus dominios falsos.

**Empresas**:

- **Registrar las variaciones** más comunes de su dominio.
- **Redirigirlas** automáticamente a la web correcta.
- **Vigilar** dominios sospechosos o recién registrados.
- **Filtrado DNS / web** que bloquee dominios nuevos o de mala reputación.

## 🎯 Claves para el examen

- **Brand impersonation** = imitar una **marca** (logo, diseño) a nivel **masivo**.
- **Typosquatting** = dominio con **errores tipográficos** (también *URL hijacking*).
- El candado **HTTPS no garantiza** que la web sea legítima.
- Defensa de la empresa: **registrar variantes del dominio**, **monitorizar** la marca, **DMARC**.

## ✅ Autoevaluación

1. Un usuario entra en `micr0soft-support.com`, que tiene un certificado válido. ¿Es segura la web?
2. ¿Qué puede hacer una empresa para que nadie use `suempresa.co` contra sus clientes?
3. ¿En qué se diferencia la suplantación de marca del spear phishing?

<details>
<summary>Respuestas</summary>

1. No: el certificado solo cifra la conexión con ese dominio, que es falso (typosquatting / suplantación de marca).
2. Registrar ese dominio y otras variantes, y redirigirlas a su web legítima.
3. La suplantación de marca se dirige a un público masivo aprovechando una marca conocida; el spear phishing se dirige a una persona o grupo concreto con información personalizada.
</details>
