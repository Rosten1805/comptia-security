# Mitigación en redes inalámbricas

> **Objetivo SY0-701 2.4**: indicadores de actividad maliciosa (*network attacks: wireless*). La configuración segura de Wi-Fi se amplía en el objetivo **4.1**.

## Mitigar no es eliminar

**Mitigar** es **reducir el riesgo**. Como los frenos de un coche: no garantizan que no tengas un accidente, pero reducen la probabilidad y el impacto.

La seguridad al 100 % no existe; lo realista es **minimizar riesgos**. En Wi-Fi esto pesa todavía más: la señal sale de tu edificio y cualquiera cerca puede intentar conectarse o escuchar.

## Principales amenazas inalámbricas

| Amenaza | Qué es |
|---|---|
| **Evil twin** (gemelo malvado) | Punto de acceso falso **con el mismo nombre (SSID)** que el legítimo; las víctimas se conectan a él y el atacante ve su tráfico |
| **AP no autorizado** (*rogue access point*) | Punto de acceso conectado a la red corporativa sin permiso (a veces un empleado, a veces un atacante) |
| **Desautenticación** (*deauthentication*) | El atacante **expulsa** a los usuarios con tramas falsas para que se reconecten y capturar el *handshake* o empujarlos a su evil twin |
| **Wardriving** | Recorrer una zona (en coche) **mapeando redes** abiertas o débiles |
| **Sniffing** | **Escuchar** el tráfico de redes abiertas o con cifrado débil |
| **Interferencia** (*jamming*) | Saturar la frecuencia de radio para dejar la red sin servicio |

Las tecnologías de corto alcance también tienen ataques: **bluejacking** (enviar mensajes no solicitados por Bluetooth), **bluesnarfing** (robar datos por Bluetooth) y **clonación de RFID/NFC**.

## Soluciones técnicas

| Medida | Para qué sirve |
|---|---|
| **WPA3** | Estándar actual. Usa **SAE**, que resiste los ataques de diccionario offline que afectaban a WPA2 |
| **802.1X + RADIUS** | Autenticación **centralizada** con credenciales individuales en lugar de una contraseña compartida (WPA3-Enterprise) |
| **Firewalls inalámbricos** | Controlar qué entra y sale de la red Wi-Fi |
| **Segmentación (VLANs)** | **Aislar la red de invitados** y la de IoT del resto (servidores, impresoras) |
| **WIDS/WIPS** | Detectar y bloquear APs no autorizados, evil twins y desautenticaciones |
| **Tramas de gestión protegidas (802.11w)** | Impiden falsificar las tramas de desautenticación (obligatorio en WPA3) |

Lo que **ya no** se debe usar: **WEP** (roto en minutos), **WPA/TKIP**, y **WPS** (el PIN se adivina por fuerza bruta).

## Checklist del administrador

- ¿Has cambiado la **contraseña por defecto** del router o AP?
- ¿Tu Wi-Fi usa **WPA3** (o como mínimo WPA2 con AES)?
- ¿Están **separados** los invitados y los dispositivos **IoT** en su propia red?
- ¿**Monitorizas** quién se conecta y buscas APs no autorizados?
- ¿Está **WPS desactivado** y el firmware del AP actualizado?

Para los usuarios: no conectarse a Wi-Fi públicas sin **VPN**, comprobar que la red es la legítima y olvidar las redes abiertas guardadas.

## 🎯 Claves para el examen

- "Red con el mismo SSID que la oficial" → **evil twin**. "AP conectado a la red interna sin permiso" → **rogue AP**.
- "Los usuarios se desconectan una y otra vez de la Wi-Fi" → **ataque de desautenticación** (a menudo previo a un evil twin).
- Wi-Fi empresarial: **WPA3-Enterprise + 802.1X + RADIUS**. Doméstico/pequeño: **WPA3-Personal (SAE)**.
- Invitados e IoT → **VLAN separada**.
- Detectar APs falsos → **WIDS/WIPS** y estudios de sitio (*site surveys*).

## ✅ Autoevaluación

1. En una cafetería aparecen dos redes "Cafe_WiFi" con distinta intensidad de señal. ¿Qué puede ser?
2. ¿Qué ventaja tiene 802.1X con RADIUS frente a una contraseña Wi-Fi compartida?
3. ¿Por qué se pone la red de invitados en una VLAN aparte?
4. ¿Qué característica de WPA3 dificulta los ataques de diccionario offline?

<details>
<summary>Respuestas</summary>

1. Un evil twin: un punto de acceso falso que imita al legítimo.
2. Cada usuario se autentica con sus propias credenciales, se puede revocar a uno sin cambiar la clave de todos y queda registrado quién se conecta.
3. Para que los dispositivos de invitados no puedan llegar a los recursos internos.
4. SAE (Simultaneous Authentication of Equals).
</details>
