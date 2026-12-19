# Vectores de amenaza y superficies de ataque

> **Objetivo SY0-701 2.2** — Explicar los vectores de amenaza y las superficies de ataque habituales.

## Conceptos clave

| Concepto | Definición | Ejemplo |
|---|---|---|
| **Vector de amenaza** (*threat vector*) | El **camino o método** que usa el atacante para entrar | Un correo de phishing con un enlace falso |
| **Superficie de ataque** (*attack surface*) | **Todos los puntos** por los que se podría entrar o sacar datos | Cada servidor, puerto abierto, Wi-Fi sin proteger o usuario con acceso |

> 💡 **Castillo medieval:** la superficie de ataque es todo el castillo (puertas, ventanas, muros, el pozo). Los vectores son los caminos que usa el enemigo: un túnel, la puerta principal o el cielo con cuervos entrenados.

## Vectores del temario

### Basados en mensajes (*message-based*)

| Canal | Ataque |
|---|---|
| Correo electrónico | **Phishing**: enlaces o adjuntos maliciosos |
| SMS | **Smishing**: enlaces disfrazados en mensajes de texto |
| Mensajería instantánea (IM) | Enlaces maliciosos en chats (WhatsApp, Teams, Telegram…) |

Se basan en la **ingeniería social** (sección 10).

### Basados en imágenes (*image-based*)

- Imágenes con código malicioso incrustado, a veces explotables con solo abrirlas (ej.: campaña *Stegano*, que escondía código en los píxeles de anuncios).
- Usan **esteganografía** y **ofuscación** (sección 9, criptografía).

### Basados en archivos (*file-based*)

- Archivos infectados disfrazados de legítimos: `.zip`, `.docx` con macros, `.pdf`, `.exe`.
- Llegan por correo, descargas de webs comprometidas o USB.
- Defensa: antimalware, bloqueo de macros, sandbox.

### Llamadas de voz (*voice call* / **vishing**)

- El atacante se hace pasar por el banco, soporte técnico o un organismo público.
- Busca contraseñas, números de tarjeta o datos personales.
- Usa **presión y urgencia** para que la víctima no verifique.

### Dispositivos extraíbles (*removable device*)

- USB infectados que alguien conecta sin pensar.
- **Cebo** (*baiting*): dejar USB en el aparcamiento o la recepción.
- Muchos ejecutan código automáticamente al conectarse.
- Defensa: bloquear dispositivos no autorizados (políticas de grupo, DLP) y desactivar la reproducción automática.

### Software vulnerable (*vulnerable software*)

- Aplicaciones con fallos sin parchear.
- **Client-based** (basado en cliente: hay un agente o programa instalado en el equipo, que también puede ser vulnerable) vs. **agentless** (sin agente: se accede, por ejemplo, desde el navegador; la vulnerabilidad está en el servidor).

### Sistemas y aplicaciones sin soporte (*unsupported systems and applications*)

- Software al final de su vida útil (**EOL**): el fabricante ya no publica parches. Ej.: Windows 7, versiones antiguas de PHP.
- Si no se pueden retirar → aislarlos y aplicar **controles compensatorios**.

### Redes inseguras (*unsecure networks*)

| Tipo | Riesgo |
|---|---|
| **Inalámbricas** | Wi-Fi abiertas o con cifrado débil: interceptación, **evil twin** (punto de acceso falso que imita al legítimo) |
| **Cableadas** | Puertos de red libres sin 802.1X, sin monitorización |
| **Bluetooth** | Emparejamientos sin protección (*bluejacking*, *bluesnarfing*) |

### Puertos de servicio abiertos (*open service ports*)

Cada puerto abierto es una puerta. Un servicio innecesario (Telnet, FTP, RDP expuesto) amplía la superficie sin aportar nada.

### Credenciales por defecto (*default credentials*)

Dispositivos que se instalan con `admin/admin`: routers, cámaras IP, impresoras, IoT. Es uno de los vectores favoritos de los atacantes sin habilidades y de botnets como **Mirai**. Siempre se cambian al instalar.

### Cadena de suministro (*supply chain*)

Entrar a través de un tercero de confianza:

- **MSP** (*Managed Service Provider*): si comprometen a tu proveedor de TI, llegan a todos sus clientes.
- **Proveedores de software** (*vendors*): actualizaciones manipuladas (ej.: *SolarWinds*, 2020).
- **Suministradores de hardware** (*suppliers*): componentes alterados o falsificados.

*(Se amplía en la sección 7 → cadena de suministro.)*

### Vectores humanos / ingeniería social

El temario también incluye aquí phishing, vishing, smishing, desinformación, suplantación, BEC, pretexting, watering hole, suplantación de marca y typosquatting. Se estudian a fondo en la **sección 10**.

## Cómo reducir la superficie de ataque

| Medida | Por qué |
|---|---|
| **Eliminar software innecesario** | Cada aplicación puede traer vulnerabilidades |
| **Cerrar puertos y desactivar protocolos sin uso** | Menos puntos de entrada |
| **Mínimo privilegio** | Menos cuentas con acceso a lo crítico |
| **Mantener todo actualizado** | Se corrigen vulnerabilidades conocidas |
| **Cambiar credenciales por defecto** | Elimina el vector más fácil |
| **Retirar o aislar sistemas EOL** | No se pueden parchear |
| **Inventario de activos** | No se protege lo que no se conoce (Shadow IT) |

## Estrategia: defensa en capas

No depender de una única solución:

| Capa | Ejemplos |
|---|---|
| Técnica | Firewalls, antimalware, IDS/IPS |
| Física | Guardias, cámaras, control de acceso a salas |
| Humana | Formación, políticas, concienciación |

## 🎯 Claves para el examen

- **Vector = el camino**; **superficie = el conjunto de puntos expuestos**.
- Memoriza la lista: *message, image, file, voice call, removable device, vulnerable software (client-based vs. agentless), unsupported systems, unsecure networks (wireless, wired, Bluetooth), open service ports, default credentials, supply chain (MSP, vendors, suppliers), human vectors*.
- USB abandonado en el aparcamiento → **removable device** + **baiting**.
- "El fabricante ya no publica parches" → **unsupported / EOL** → aislar + control compensatorio.
- Comprometer al proveedor para llegar al cliente → **supply chain**.
- Reducir superficie = **quitar lo que no se usa** (software, puertos, cuentas) + **parchear**.

## ✅ Autoevaluación

1. ¿Qué diferencia hay entre vector de amenaza y superficie de ataque?
2. Un atacante accede a una cámara IP con `admin/admin`. ¿Qué vector usó?
3. ¿Por qué un servidor con Windows Server 2008 es un vector aunque esté bien configurado?
4. Los atacantes comprometen al proveedor de TI gestionada de una empresa para entrar en ella. ¿Qué vector es?
5. Nombra tres medidas para reducir la superficie de ataque.

<details>
<summary>Respuestas</summary>

1. El vector es el camino concreto de entrada; la superficie es el conjunto de todos los posibles puntos de entrada.
2. Credenciales por defecto (*default credentials*).
3. Es un sistema sin soporte (EOL): ya no recibe parches.
4. Cadena de suministro (MSP).
5. Por ejemplo: eliminar software innecesario, cerrar puertos sin uso, aplicar mínimo privilegio, parchear y cambiar credenciales por defecto.
</details>
