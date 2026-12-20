# Ataques en ruta (*on-path*, MITM)

> **Objetivo SY0-701 2.4**: indicadores de actividad maliciosa (*network attacks: on-path*).

## Qué es

Un **ataque en ruta** (*on-path*) es aquel en el que un tercero **se sitúa entre dos partes que se comunican**, intercepta el tráfico y puede **leerlo o modificarlo** sin que ninguna de las dos lo sepa.

Su nombre antiguo es **Man-in-the-Middle (MITM)**; el examen SY0-701 usa **on-path attack**.

## Cómo funciona

```
Usuario  ──►  ATACANTE  ──►  Destino
 (envía datos)  (intercepta,    (recibe datos
                 lee, altera)     quizá manipulados)
```

> 💡 Estás en una cafetería y entras en tu banco por la Wi-Fi gratuita. Sin saberlo, alguien ha creado un punto de acceso falso: tu usuario, tu contraseña y tu saldo pasan primero por su portátil.

### Cómo se coloca el atacante "en medio"

| Técnica | Cómo funciona |
|---|---|
| **Evil twin / AP falso** | La víctima se conecta a su Wi-Fi |
| **ARP poisoning** (envenenamiento ARP) | En la red local, el atacante dice "yo soy el router"; el tráfico de los demás pasa por él |
| **DNS spoofing** | Redirige los nombres de dominio a su servidor |
| **SSL stripping** | Fuerza que la conexión baje de HTTPS a HTTP para verla en claro |
| **Man-in-the-browser** | Un troyano en el navegador modifica lo que el usuario ve y envía (por ejemplo, cambia la cuenta de destino de una transferencia) |

## Qué puede hacer el atacante

- **Interceptar** contraseñas, mensajes, correos.
- **Manipular** el contenido, por ejemplo, cambiar el número de cuenta en una orden de pago.
- **Suplantar** al usuario, reutilizando sus credenciales o su cookie de sesión ([repetición de credenciales](06-repeticion-de-credenciales.md)).

## Protección

**A. Conexiones cifradas**

- **HTTPS** en lugar de HTTP. **TLS** protege las sesiones web; si alguien intercepta, ve datos cifrados.
- **HSTS**: obliga al navegador a usar siempre HTTPS con ese sitio (frena el SSL stripping).

**B. Redes seguras**

- Evitar Wi-Fi públicas abiertas; mejor el **punto de acceso del propio móvil** o una red con contraseña.

**C. VPN**

- Crea un **túnel cifrado** para todo el tráfico, de modo que en la red local nadie puede leerlo. Tecnologías como **IPsec** o TLS.

**D. Formación y autenticación**

- Saber reconocer **páginas falsas** y **avisos de certificado no válido** (¡no aceptarlos!).
- No conectarse a redes sospechosas.
- **MFA**, para que una contraseña interceptada no baste.

En la red local, además: **inspección dinámica de ARP (DAI)** y **DHCP snooping** en los switches, y **802.1X** para que solo se conecten dispositivos autorizados.

## Relación con otros objetivos

| Objetivo | Relación |
|---|---|
| 1.4 | Cifrado: TLS, VPN, IPsec |
| 2.2 | Vectores: redes inseguras, Wi-Fi públicas |
| 2.4 | Repetición de credenciales, suplantación |
| 1.2 | AAA |

## 🎯 Claves para el examen

- **On-path** = nombre actual del MITM. El atacante está **entre** las dos partes.
- Defensa principal: **cifrado de extremo a extremo** (TLS/HTTPS, VPN/IPsec).
- **Aviso de certificado no válido** en un sitio conocido → posible ataque en ruta.
- **ARP poisoning** = on-path en la red local; **SSL stripping** = degradar HTTPS a HTTP.

## ✅ Autoevaluación

1. ¿Por qué una VPN protege contra un ataque en ruta en una Wi-Fi pública?
2. Un usuario ve un aviso de "certificado no válido" al entrar en la web de su banco desde un hotel. ¿Qué debe hacer y qué puede estar pasando?
3. ¿Qué técnica permite colocarse en medio dentro de una LAN cableada?

<details>
<summary>Respuestas</summary>

1. Porque cifra todo el tráfico hasta el servidor VPN; el atacante solo ve datos cifrados.
2. No continuar; puede ser un ataque en ruta que presenta un certificado falso.
3. ARP poisoning (envenenamiento de ARP).
</details>
