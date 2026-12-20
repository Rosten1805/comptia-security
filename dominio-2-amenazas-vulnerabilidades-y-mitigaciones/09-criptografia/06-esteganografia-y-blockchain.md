# Esteganografía y blockchain

> **Objetivo SY0-701 1.4**: ofuscación (*steganography*) y *blockchain* / *open public ledger*.

## Parte 1: esteganografía

Técnica de ocultación que **esconde información dentro de otros archivos** (imágenes, audio, vídeo, texto). Su objetivo no es hacer ilegible el contenido, sino **ocultar que el mensaje existe**.

### Esteganografía frente a cifrado

| Cifrado | Esteganografía |
|---|---|
| El contenido se vuelve **ilegible**, pero **se nota** que hay algo cifrado | El contenido se **esconde** dentro de algo que parece inocente (una foto normal) |
| Protege el **contenido** | Oculta la **existencia** |

Se pueden **combinar**: cifrar el mensaje y luego esconderlo. Su punto débil: si se descubre el método, el mensaje se extrae fácilmente.

### Métodos comunes

- **LSB** (*Least Significant Bit*): modificar el **bit menos significativo** de cada píxel de una imagen. El cambio de color es imperceptible.
- Ocultar datos en archivos de **audio** o **vídeo**.
- **Espacios en blanco** o caracteres invisibles en documentos de texto.

### Usos

| Legítimos | Maliciosos |
|---|---|
| **Marcas de agua digitales** | **Exfiltrar datos** sin que lo detecte la DLP |
| Proteger la propiedad intelectual | Esconder comandos de malware (canal C2) |

Ejemplo: un empleado esconde datos confidenciales dentro de una foto de grupo y la envía a su correo personal. Nadie sospecha.

### Detección y prevención

- Comparar **tamaños** de archivo (imágenes sospechosamente grandes).
- Comparar **hashes** de archivos que deberían ser idénticos.
- **Herramientas forenses** de estegoanálisis.
- **Restringir el envío** de archivos multimedia fuera de la organización y **monitorizar** las transferencias (controles de salida, DLP).
- **Concienciación**: lo que parece inofensivo puede no serlo.

## Parte 2: blockchain

Estructura digital donde la información se agrupa en **bloques encadenados** mediante criptografía.

> 💡 Una caja fuerte con documentos (transacciones) que se cierra con una combinación única (su hash). La siguiente caja necesita esa combinación para cerrarse. Si alguien altera un documento, la combinación ya no funciona y toda la cadena lo delata.

Se hizo famosa por las criptomonedas, pero su valor en seguridad es **garantizar la integridad**.

### Cómo funciona

| Elemento | Papel |
|---|---|
| **Hashing** | Cada bloque contiene el **hash de su contenido y el hash del bloque anterior**. Cambiar un dato cambia ese hash y rompe todos los bloques siguientes |
| **Descentralización** | No está en un servidor: hay **copias en miles de nodos**. Si alguien altera la suya, se ignora porque no coincide con las demás |
| **Libro de registro público** (*open public ledger*) | Cualquiera puede verificar las transacciones sin confiar en una autoridad central. Hay transparencia sin revelar la identidad (se ve una dirección, no un nombre) |

### Por qué importa en ciberseguridad

- Blockchain **no da confidencialidad** (los datos son públicos); da **integridad** e inmutabilidad.
- Casos de uso: **registros inmutables**, **cadena de custodia** de evidencias digitales, auditorías, seguimiento de la cadena de suministro.

## 🎯 Claves para el examen

- **Esteganografía** = ocultar la **existencia** del mensaje (dentro de una imagen, audio…). Se usa para **exfiltrar** datos.
- **LSB** = método típico en imágenes.
- **Blockchain** = bloques encadenados por **hashes** + copia **distribuida** → **integridad**, no confidencialidad.
- **Open public ledger** = registro público verificable por cualquiera.

## ✅ Autoevaluación

1. ¿Qué diferencia fundamental hay entre cifrado y esteganografía?
2. La DLP no detecta nada, pero un empleado está sacando datos dentro de fotos de producto. ¿Qué técnica usa?
3. ¿Por qué es casi imposible modificar un bloque antiguo de una blockchain?
4. ¿Qué pilar de la tríada CIA protege principalmente blockchain?

<details>
<summary>Respuestas</summary>

1. El cifrado hace ilegible el contenido pero se nota que existe; la esteganografía oculta que el mensaje existe.
2. Esteganografía.
3. Porque cambiaría su hash y el de todos los bloques siguientes, y además no coincidiría con las copias de miles de nodos.
4. La integridad.
</details>
