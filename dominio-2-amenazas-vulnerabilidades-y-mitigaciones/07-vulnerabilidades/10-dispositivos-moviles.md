# Dispositivos móviles

> **Objetivo SY0-701 2.3**: vulnerabilidades de dispositivos móviles (*side loading*, *jailbreaking*). Relacionado con **2.2**, **4.1**, **4.6** y **5.6**.

## Por qué son un objetivo atractivo

- Guardan **datos sensibles**: correo, banca, contraseñas, fotos.
- Se usan **constantemente**, más que el ordenador.
- Se conectan **tanto a redes seguras como públicas**, lo que multiplica los vectores de ataque.
- Se pierden y se roban con facilidad.

## Principales vulnerabilidades

### Falta de actualizaciones

Versiones antiguas de Android o iOS con fallos conocidos y sin corregir. Afecta a móviles, tablets y otros dispositivos. En Android, además, muchos fabricantes dejan de dar actualizaciones pronto.

### Redes no cifradas (Wi-Fi públicas)

Riesgo de **interceptación del tráfico**. Es como enviar una carta sin sobre: cualquiera puede leerla.

### Acceso físico sin control

- PIN débil (`1234`, fechas de cumpleaños).
- Sin bloqueo biométrico.
- Contraseñas simples.

Con el móvil en la mano, un atacante puede **extraer información o instalar malware**.

### Jailbreaking y rooting

Proceso para obtener **control total del sistema operativo**: **jailbreak** en iOS, **root** en Android.

- **Elimina las restricciones de seguridad** del fabricante.
- Permite instalar apps no autorizadas.
- **Rompe las defensas nativas** (aislamiento de apps, firmas, actualizaciones).

> 💡 Quitar las cerraduras de una caja fuerte para abrirla más cómodamente… y dejarla abierta para todo el mundo.

### Sideloading

**Instalar apps fuera de las tiendas oficiales** (un APK descargado de una web, por ejemplo).

- Esas apps **no pasan los controles** de seguridad de la tienda.
- Pueden ser **malware disfrazado**. Ejemplo real: "juegos gratis" fuera de Google Play que roban credenciales bancarias.

### Comportamiento del usuario

- Compartir contraseñas.
- Pulsar enlaces desconocidos (**smishing**, phishing).

> 💡 Dar las llaves de casa a un desconocido porque "parecía de fiar".

### Fallos del SO o del hardware

- Errores de fábrica.
- Vulnerabilidades heredadas de sistemas antiguos.
- Problemas de diseño en componentes.

## Buenas prácticas

- **Actualizar** el SO y las apps con frecuencia.
- **Evitar Wi-Fi públicas sin VPN**.
- **Contraseñas robustas o biometría**.
- **No hacer jailbreak/root**.
- **No instalar apps fuera de las tiendas oficiales**.
- **Desactivar Bluetooth y Wi-Fi** cuando no se usan (menos superficie de ataque).
- **Activar el borrado remoto** por si se pierde o lo roban.
- En empresas: gestionar los dispositivos con **MDM** (*Mobile Device Management*), que puede imponer estas políticas, detectar dispositivos con jailbreak y bloquear el sideloading.

## Relación con otros objetivos

| Objetivo | Relación |
|---|---|
| 2.2 | Superficies de ataque y vectores móviles: Wi-Fi insegura, Bluetooth, apps maliciosas |
| 4.1 | Endurecimiento de móviles: MDM, modelos COPE/BYOD, redes inalámbricas seguras |
| 4.6 | Identidad y acceso: MFA, políticas de contraseñas |
| 5.6 | Concienciación: ingeniería social, phishing, uso seguro del dispositivo |

## 🎯 Claves para el examen

- **Jailbreaking** (iOS) / **rooting** (Android) = saltarse las protecciones del SO.
- **Sideloading** = instalar apps desde fuera de la tienda oficial.
- La mitigación empresarial casi siempre es **MDM**: detecta jailbreak/root, bloquea sideloading, obliga a cifrar y permite el borrado remoto.
- Los dos subtipos que aparecen literalmente en 2.3 son **side loading** y **jailbreaking**.

## ✅ Autoevaluación

1. Un empleado instala un APK de una web para tener una app "premium" gratis. ¿Qué vulnerabilidad es?
2. ¿Por qué el jailbreak aumenta el riesgo aunque el usuario no instale nada malicioso?
3. ¿Qué herramienta usaría una empresa para impedir que los móviles corporativos tengan root?

<details>
<summary>Respuestas</summary>

1. Sideloading.
2. Porque elimina protecciones nativas (aislamiento entre apps, verificación de firmas) y a menudo impide recibir actualizaciones.
3. Un MDM (Mobile Device Management).
</details>
