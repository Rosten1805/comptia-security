# DDoS y ataques DNS

> **Objetivo SY0-701 2.4**: indicadores de actividad maliciosa (*network attacks*: DDoS amplificado y reflejado, ataques DNS).

## Parte 1: DDoS

### Qué es

Un **ataque de denegación de servicio distribuido** (DDoS) es un ataque coordinado en el que **muchos dispositivos** envían tráfico masivo a un servicio, servidor o red para **dejarlo fuera de servicio**. Ataca la **disponibilidad** de la tríada CIA.

> 💡 Una cafetería con sitio para 10 personas. Llegan 200 que ocupan las mesas sin pedir nada: los clientes de verdad no pueden entrar.

| | DoS | DDoS |
|---|---|---|
| Origen | **Un solo** equipo | **Muchos** equipos (una botnet) |
| Bloquearlo | Fácil: bloqueas una IP | Difícil: miles de IPs, muchas legítimas |

### Botnet

Red de dispositivos comprometidos (PCs, servidores, **cámaras IP, routers, IoT**) controlados a distancia por un atacante a través de un **servidor de mando y control (C2)**. Se infectan con malware (por ejemplo, troyanos) y sus dueños no lo notan.

### Tipos de DDoS

| Tipo | Cómo funciona | Ejemplo |
|---|---|---|
| **Volumétrico / inundación** | Saturar el ancho de banda con tráfico masivo | Miles de peticiones HTTP por segundo, a menudo desde IoT |
| **De protocolo** | Explotar cómo funcionan los protocolos para agotar recursos del servidor | **SYN flood**: abrir miles de conexiones TCP sin terminarlas |
| **De aplicación (capa 7)** | Peticiones aparentemente legítimas pero costosas | Búsquedas pesadas repetidas en una web |
| **Amplificación** | Enviar una petición **pequeña** que genera una respuesta **mucho mayor** | Consultas DNS o NTP que responden 50-100 veces más datos |
| **Reflexión** | Falsificar la IP de origen (la de la víctima) para que **otros servidores respondan a la víctima** | Oculta el origen real del atacante |

En la práctica, amplificación y reflexión van juntas: el atacante envía consultas pequeñas con la IP de la víctima a muchos servidores, y todos responden a la víctima con respuestas enormes.

### Impacto

- Caída de servicios (web, correo, pagos).
- Pérdida de ingresos y daño reputacional.
- **Distracción**: un DDoS no suele robar datos, pero puede servir de **cortina de humo** para otro ataque.

### Mitigación

- Más **ancho de banda** (capacidad de absorber).
- **Servicios anti-DDoS** en la nube (Cloudflare, Akamai) que filtran el tráfico antes de que llegue.
- **Firewalls avanzados e IDS/IPS** que detectan patrones anómalos.
- **Filtros y límites de tasa** (*rate limiting*) en routers.
- **Redundancia**: balanceadores de carga, clústeres, CDN.

## Parte 2: ataques DNS

### Qué es el DNS

El **DNS** (*Domain Name System*) es la guía telefónica de Internet: **traduce nombres de dominio** (google.com) **a direcciones IP**. Es como buscar a un contacto por su nombre en el móvil en vez de recordar su número. Si alguien manipula la guía, te manda a donde quiera.

### Tipos de ataque

| Ataque | Qué hace | Metáfora |
|---|---|---|
| **DNS spoofing / envenenamiento de caché** (*cache poisoning*) | Mete **respuestas falsas en la caché DNS** para redirigir a webs falsas | Alguien cambia la dirección de la panadería en el mapa y acabas en una tienda que roba tus datos |
| **Secuestro DNS** (*DNS hijacking*) | Cambia la **configuración DNS** del equipo, del router o el registro del dominio | Llamas a tu banco y la línea está desviada a un estafador |
| **Tunelización DNS** (*DNS tunneling*) | **Esconde datos dentro de consultas DNS** para sacarlos de la red (o comunicarse con un C2), porque el DNS casi nunca se bloquea | Mensajes secretos escondidos en las etiquetas de los paquetes de Amazon |
| **Amplificación DNS** | Usa servidores DNS abiertos para inundar a la víctima (DDoS) | Pedir a 100 personas que llamen a la vez al mismo número |

Otro relacionado: el **pharming**, redirigir a los usuarios a una web falsa manipulando el DNS o el archivo `hosts` del equipo.

### Indicadores

- Cambios en la configuración DNS **sin autorización**.
- **Redirecciones** a webs falsas o certificados que no coinciden.
- Tráfico DNS anómalo: consultas muy largas o muy frecuentes, subdominios aleatorios (típico de la tunelización).

### Prevención

- **DNSSEC**: añade **firmas digitales** a las respuestas DNS para comprobar que no se han alterado. Es como una carta certificada con firma: sabes quién la envió.
- **Protección del endpoint y antimalware**: impide que el malware cambie la configuración DNS local.
- **Monitorizar el tráfico DNS** para detectar patrones inusuales.
- **Filtrado DNS** y servidores DNS internos controlados.
- **Formación**: reconocer webs falsas y redirecciones extrañas (muchos ataques empiezan con phishing).

## 🎯 Claves para el examen

- **DDoS** = disponibilidad. Muchas fuentes → **botnet**. Mitigación típica: **servicio anti-DDoS/CDN** y redundancia.
- **Amplificación** = respuesta mucho mayor que la petición; **reflexión** = IP de origen falsificada para que otros respondan a la víctima.
- **Envenenamiento de caché DNS** → la defensa es **DNSSEC**.
- **Tunelización DNS** = exfiltración de datos o canal C2 escondido en consultas DNS.
- Un DDoS puede ser una **distracción** para otro ataque.

## ✅ Autoevaluación

1. Miles de cámaras IP inundan la web de una tienda. ¿Qué tipo de ataque es y qué forman las cámaras?
2. Los usuarios escriben la dirección correcta del banco pero llegan a una copia falsa. ¿Qué ataque sospechas y qué tecnología lo previene?
3. El SIEM detecta miles de consultas DNS a subdominios aleatorios muy largos de un dominio desconocido. ¿Qué puede estar pasando?
4. ¿Qué diferencia hay entre amplificación y reflexión?

<details>
<summary>Respuestas</summary>

1. Un DDoS volumétrico; las cámaras forman una botnet.
2. Envenenamiento de caché DNS (o secuestro DNS); DNSSEC.
3. Tunelización DNS: exfiltración de datos o comunicación con un servidor de mando y control.
4. Amplificación: una petición pequeña provoca una respuesta mucho mayor. Reflexión: se falsifica la IP de origen para que las respuestas vayan a la víctima. Suelen combinarse.
</details>
