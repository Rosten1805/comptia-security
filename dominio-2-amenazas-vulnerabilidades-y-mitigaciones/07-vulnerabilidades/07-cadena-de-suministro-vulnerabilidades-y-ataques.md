# Cadena de suministro: vulnerabilidades y ataques

> **Objetivo SY0-701 2.3**: vulnerabilidades de la cadena de suministro (*service provider*, *hardware provider*, *software provider*). Relacionado con **2.2** (vectores de amenaza) y **5.3** (gestión de riesgo de terceros).

## Qué es la cadena de suministro

Es el recorrido completo de un producto **desde la materia prima hasta el usuario final**: proveedores de materiales, fabricantes, ensambladores, desarrolladores de software, proveedores de servicios…

> 💡 Un pastel: cultivar el trigo, recoger los huevos, hornear, decorar. Si un ingrediente está estropeado o alterado, el pastel final también lo estará, aunque el pastelero lo haga todo bien.

## Los tres proveedores del examen

| Proveedor | Qué aporta | Vulnerabilidad típica |
|---|---|---|
| **Hardware** | Dispositivos físicos: routers, chips, switches | Chips con malware o puertas traseras desde fábrica, componentes falsificados |
| **Software** | SO, aplicaciones, firmware, librerías | Versiones manipuladas o sin verificar, actualizaciones maliciosas, librerías de código abierto comprometidas |
| **Servicios** | Nube, almacenamiento, redes, soporte (AWS, Azure, un MSP) | Una brecha en el proveedor **afecta a todos sus clientes** a la vez |

Un **MSP** (*Managed Service Provider*) gestiona la TI de muchas empresas y suele tener acceso privilegiado a todas ellas: es un objetivo muy rentable.

## Riesgos ocultos de las cadenas extendidas

- Componentes de **fuentes secundarias** (reventa, mercado de segunda mano, compras posventa).
- Productos **manipulados o falsificados**.
- **Falta de visibilidad** sobre todos los eslabones: no sabes quién fabricó cada pieza ni qué librerías usa cada programa.

## Ataque a la cadena de suministro

Es un **ataque indirecto**: en lugar de ir a por el objetivo, el atacante compromete a un **proveedor de confianza** y llega al objetivo a través de él.

> 💡 Envenenar los ingredientes antes de que lleguen al restaurante: la cocina puede ser impecable, pero la comida sale contaminada.

Puede ser **intencionado** (insertar malware) o **accidental** (un proveedor con errores o vulnerabilidades sin corregir).

| Tipo | Ejemplos |
|---|---|
| Hardware comprometido | Chips falsificados, rootkits embebidos (routers falsificados) |
| Software comprometido | Actualizaciones maliciosas, código fuente alterado (SolarWinds) |
| Servicios comprometidos | Proveedores externos inseguros, MSPs |

### Caso real: SolarWinds (descubierto a finales de 2020)

- Los atacantes introdujeron malware en las **actualizaciones oficiales del software Orion**, una herramienta de monitorización de redes.
- Unas **18 000 organizaciones** instalaron la actualización troyanizada, entre ellas agencias del gobierno de EE. UU.
- Estrategia: **comprometer un eslabón de confianza y aprovechar su alcance**. La actualización estaba firmada y llegaba por el canal oficial.

### Factores de riesgo

- **Alta dependencia** de proveedores, a menudo internacionales.
- **Poca visibilidad** sobre sus prácticas de seguridad.
- **Complejidad** de las cadenas modernas.

## Mitigación

- **Diligencia debida** (*due diligence*) del proveedor antes de contratar: auditorías, historial de seguridad, certificaciones.
- **Cláusulas de seguridad en los contratos**: derecho a auditar, notificación de brechas, requisitos mínimos.
- **Supervisión continua**: logs, detección de anomalías, también sobre el software del proveedor.
- **Verificar integridad**: firmas, hashes y un inventario de componentes de software (**SBOM**, *Software Bill of Materials*).
- **Comprar a distribuidores autorizados**, no en el mercado gris.
- **Compartir inteligencia de amenazas** y formar al personal.

## Relación con otros conceptos

- **CIA**: un fallo en la cadena puede afectar a los tres pilares.
- **Zero Trust**: no confiar ciegamente ni siquiera en el software y los servicios de proveedores.
- **Gestión de terceros y cumplimiento** (dominio 5): evaluaciones y auditorías a proveedores.

## 🎯 Claves para el examen

- Si el atacante entra **a través de un proveedor** → **supply chain**. Identifica el tipo: hardware, software o servicio (MSP).
- **SolarWinds** = el ejemplo de manual de ataque a la cadena de suministro de **software**.
- Mitigaciones de examen: **due diligence**, **contratos con cláusulas de seguridad / derecho a auditar**, **SBOM**, compras a fuentes autorizadas.

## ✅ Autoevaluación

1. Un atacante compromete al MSP que gestiona la red de 200 clientes. ¿Qué tipo de vulnerabilidad de la cadena de suministro es?
2. ¿Por qué SolarWinds fue tan efectivo aunque las víctimas actualizaban correctamente?
3. ¿Qué es un SBOM y para qué sirve?
4. Una empresa compra switches baratos en un mercado de segunda mano. ¿Qué riesgo asume?

<details>
<summary>Respuestas</summary>

1. Proveedor de servicios (service provider).
2. Porque la actualización maliciosa venía firmada por el fabricante y llegaba por el canal oficial: las víctimas confiaban en ella.
3. Un inventario de todos los componentes y librerías de un software; permite saber si te afecta una vulnerabilidad en alguno de ellos.
4. Hardware manipulado o falsificado (proveedor de hardware), con posibles puertas traseras.
</details>
