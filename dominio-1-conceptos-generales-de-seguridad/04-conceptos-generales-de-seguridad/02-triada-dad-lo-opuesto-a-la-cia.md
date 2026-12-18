# Tríada DAD: lo opuesto a la CIA

> **Objetivo SY0-701 1.2** — Resumir los conceptos fundamentales de seguridad.

## Dos formas de mirar el mismo problema

La tríada CIA describe **lo que queremos proteger**. La tríada DAD describe **lo que una amenaza intenta provocar**.

| Objetivo de seguridad (CIA) | Amenaza opuesta (DAD) | Resultado |
|---|---|---|
| **Confidencialidad** | **Disclosure** (divulgación) | Alguien obtiene o publica información sin autorización |
| **Integridad** | **Alteration** (alteración) | Los datos se manipulan, corrompen o sustituyen |
| **Disponibilidad** | **Denial/Destruction** (denegación o destrucción) | Se impide el acceso o se elimina el recurso |

DAD se usa aquí como regla mnemotécnica. Algunas fuentes escriben el último término como **denial** y otras como **destruction**; ambos atacan la disponibilidad.

## D: divulgación

La divulgación ocurre cuando información protegida llega a una persona, sistema o destino no autorizado.

Ejemplos:

- Enviar datos sensibles por correo sin cifrar.
- Configurar por error un repositorio como público.
- Exfiltrar una base de datos de clientes.
- Mirar una pantalla o documento sin permiso (*shoulder surfing*).

Controles: cifrado, clasificación de datos, permisos, prevención de pérdida de datos (DLP), enmascaramiento y seguridad física.

## A: alteración

La alteración rompe la integridad. Puede ser intencionada o accidental.

Ejemplos:

- Cambiar la cuenta bancaria de una factura.
- Modificar un registro médico.
- Corromper un archivo durante una transmisión.
- Instalar una actualización manipulada.

Controles: hashes, firmas digitales, checksums, permisos de escritura, control de versiones, gestión de cambios y registros de auditoría.

## D: denegación o destrucción

La denegación impide usar un servicio; la destrucción elimina o inutiliza el recurso. Ambas afectan a la disponibilidad.

Ejemplos:

- Un ataque DDoS satura una aplicación web.
- Un ransomware cifra los archivos de una empresa.
- Un atacante borra datos o destruye un servidor.
- Un fallo eléctrico detiene un centro de datos.

Controles: redundancia, balanceo de carga, mitigación DDoS, copias de seguridad, UPS, recuperación ante desastres y continuidad de negocio.

## Un incidente puede afectar a los tres pilares

Un ataque de ransomware puede:

1. **Divulgar** los archivos antes de cifrarlos.
2. **Alterarlos** al cifrar su contenido.
3. **Denegar** el acceso a los usuarios legítimos.

Por tanto, no siempre existe una única consecuencia. En una pregunta de examen hay que identificar qué efecto destaca el escenario.

## Mapa rápido de escenarios

| Escenario | Efecto principal | Pilar atacado |
|---|---|---|
| Se filtran contraseñas | Divulgación | Confidencialidad |
| Cambia el hash de una imagen descargada | Alteración | Integridad |
| Un servicio deja de responder por exceso de tráfico | Denegación | Disponibilidad |
| Se elimina la única copia de una base de datos | Destrucción | Disponibilidad |

## 🎯 Claves para el examen

- **CIA = defensa; DAD = impacto adverso.**
- Divulgación no significa necesariamente modificación: puede mantenerse la integridad y aun así perderse la confidencialidad.
- Un DDoS busca principalmente la **denegación de servicio**, no el robo de datos.
- El ransomware moderno puede afectar simultáneamente a confidencialidad, integridad y disponibilidad.

## ✅ Autoevaluación

1. Un empleado publica accidentalmente una hoja salarial. ¿Qué elemento de DAD representa?
2. Un atacante cambia el precio de un producto. ¿Qué elemento representa?
3. Un incendio inutiliza el único servidor. ¿Qué elemento representa?

<details>
<summary>Respuestas</summary>

1. Divulgación; ataca la confidencialidad.
2. Alteración; ataca la integridad.
3. Destrucción/denegación; ataca la disponibilidad.
</details>
