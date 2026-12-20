# Ofuscación

> **Objetivo SY0-701 1.4**: ofuscación (*steganography*, *tokenization*, *data masking*). Relacionado con **3.3** (protección de datos).

## Qué es

La **ofuscación** consiste en **disfrazar o alterar información sensible** para que sea difícil de entender o usar por personas no autorizadas, **sin romper su utilidad** para el proceso que la necesita.

- **Finalidad**: reducir el riesgo de exposición accidental o intencionada.
- **Dónde se usa**: desarrollo de software, pruebas, formación interna, pagos, análisis de datos.

Las tres técnicas del examen son **esteganografía**, **tokenización** y **enmascaramiento**.

## Esteganografía

**Ocultar datos dentro de otros archivos** a simple vista. No cifra: oculta que existe la información.

- Ventaja: disimula la existencia misma de la información; se puede combinar con cifrado.
- Riesgo: si se descubre el patrón, el mensaje se extrae fácilmente.
- Ejemplo: una foto de vacaciones normal con un mensaje escondido entre sus píxeles.

Detalle completo en [esteganografía y blockchain](06-esteganografia-y-blockchain.md).

## Tokenización

**Sustituye un dato sensible por un identificador aleatorio sin valor (token)**. La correspondencia entre token y dato real se guarda en una **base segura aparte** (la "bóveda de tokens").

Ejemplo: al pagar con tarjeta, el sistema cambia el número real por un código aleatorio. Si un atacante roba el token, no le sirve: no tiene el valor real ni forma de calcularlo.

- **No es cifrado**: no hay algoritmo ni clave que permita revertir el token; solo la bóveda conoce la relación.
- Común en **pagos** (Apple Pay, Google Pay), servicios financieros y nube.
- Ayuda a cumplir **PCI DSS**: los sistemas que solo manejan tokens quedan fuera del alcance de la auditoría.

## Enmascaramiento de datos (*data masking*)

**Altera los datos reales** para crear una versión **falsa pero funcionalmente equivalente** (mismo formato y longitud).

Ejemplo: en una base de datos de pacientes, "Juan Pérez" pasa a ser "Carlos Gómez" en la copia de pruebas.

Otro ejemplo habitual: mostrar solo los últimos dígitos, `**** **** **** 1234`.

- Uso típico: entornos de **desarrollo, pruebas (QA)** y **formación**.
- Ventaja: se trabaja con datos realistas sin exponer los reales.

## Comparativa

| Técnica | Qué hace | ¿Reversible? | Uso típico |
|---|---|---|---|
| **Cifrado** | Vuelve ilegible el dato con una clave | Sí, con la clave | Proteger datos en reposo y tránsito |
| **Hashing** | Huella de longitud fija | **No** | Integridad, contraseñas |
| **Tokenización** | Sustituye por un token aleatorio | Solo a través de la bóveda | Pagos, datos personales |
| **Enmascaramiento** | Sustituye u oculta parte del dato | Normalmente no | Pruebas, desarrollo, pantallas |
| **Esteganografía** | Esconde datos dentro de otros | Sí, si se conoce el método | Marcas de agua (y exfiltración) |

La **ofuscación de código** es otra variante: hacer el código fuente difícil de leer para proteger la propiedad intelectual (y también la usa el malware para evadir el análisis).

## 🎯 Claves para el examen

- **Tokenización** → **pagos con tarjeta** y **PCI DSS**; el token no tiene valor fuera del sistema.
- **Enmascaramiento** → **entornos de prueba/desarrollo** con datos realistas pero falsos, o mostrar solo los últimos dígitos.
- **Esteganografía** → ocultar la **existencia** del dato.
- Tokenizar **no es cifrar**: no hay clave que revierta el token.

## ✅ Autoevaluación

1. Los desarrolladores necesitan una copia de la base de datos de clientes para probar una aplicación. ¿Qué técnica aplicarías?
2. Una tienda online no quiere guardar números de tarjeta reales en sus servidores. ¿Qué técnica usa?
3. ¿Por qué robar un token de pago no sirve al atacante?
4. En la pantalla del centro de atención al cliente solo se ven los 4 últimos dígitos del DNI. ¿Qué técnica es?

<details>
<summary>Respuestas</summary>

1. Enmascaramiento de datos.
2. Tokenización.
3. Porque es un valor aleatorio sin relación matemática con el número real; solo la bóveda de tokens conoce la correspondencia.
4. Enmascaramiento de datos.
</details>
