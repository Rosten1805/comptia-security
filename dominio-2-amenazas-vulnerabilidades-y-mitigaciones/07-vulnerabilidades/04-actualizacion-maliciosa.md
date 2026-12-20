# Actualización maliciosa (*malicious update*)

> **Objetivo SY0-701 2.3**: vulnerabilidades de aplicación (*malicious update*).

## Qué es

El atacante **suplanta o contamina una actualización legítima** (de software, sistema operativo, firmware o aplicación) para introducir código malicioso. Aprovecha que confiamos en las actualizaciones: las instalamos precisamente porque "mejoran la seguridad".

> 💡 Trabajas en TI y te llega un correo, aparentemente del fabricante, con un archivo para actualizar el firewall. Lo instalas pensando que es una mejora y en realidad estás instalando una puerta trasera.

Hay dos formas:

- **Actualización falsa**: el archivo no viene del fabricante (correo, web clonada, enlace de terceros).
- **Actualización legítima comprometida**: el atacante entra en el proveedor y mete el malware en su canal oficial, así que llega firmada y por la vía normal. Es un **ataque a la cadena de suministro** (caso SolarWinds, ver [cadena de suministro](07-cadena-de-suministro-vulnerabilidades-y-ataques.md)).

## Por qué es peligrosa

- **Robo de datos** confidenciales.
- **Instalación de ransomware**.
- **Corrupción del sistema operativo**, dejándolo inservible.
- **Control remoto** completo del dispositivo.

## Ámbitos afectados

| Ámbito | Ejemplos |
|---|---|
| Sistemas operativos | Windows, Linux, macOS |
| Aplicaciones | Navegadores, ofimática, antivirus |
| Firmware | Routers, impresoras, cámaras de seguridad |

## Buenas prácticas de prevención

- **Descargar solo de fuentes oficiales**: nunca desde correos, enlaces desconocidos o webs de terceros.
- **Verificar la firma digital** (*code signing*): el fabricante firma la actualización; si alguien la altera, la firma deja de ser válida. Se apoya en la **PKI** (sección de criptografía).
- **Comprobar el hash** publicado por el fabricante cuando no hay firma.
- **Automatizar las actualizaciones desde el canal oficial** (por ejemplo, Windows Update o un servidor WSUS interno).
- **Probar antes de desplegar** en un entorno de pruebas (gestión de cambios).
- **Monitorizar** con SIEM o EDR para detectar comportamiento anómalo después de actualizar.

## 🎯 Claves para el examen

- La defensa principal es la **firma de código** (*code signing*) y la **verificación de integridad** (hash).
- Si la actualización maliciosa llega por el canal oficial del proveedor → también es **ataque a la cadena de suministro (software provider)**.
- Es una vulnerabilidad de **aplicación** en 2.3.

## ✅ Autoevaluación

1. ¿Qué garantiza la firma digital de una actualización?
2. Una empresa instala un parche oficial, firmado, que resulta contener malware insertado en el servidor del fabricante. ¿Qué dos categorías del temario aplican?
3. ¿Por qué no basta con "estar siempre actualizado" para protegerse de este ataque?

<details>
<summary>Respuestas</summary>

1. Que viene del fabricante (autenticidad) y que no ha sido modificada (integridad).
2. Actualización maliciosa y ataque a la cadena de suministro (proveedor de software).
3. Porque el ataque usa justo el proceso de actualización; hay que verificar el origen y la integridad y monitorizar el comportamiento posterior.
</details>
