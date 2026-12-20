# Desmantelamiento seguro

> **Objetivo SY0-701 2.5**: técnicas de mitigación (*decommissioning*). La eliminación segura de activos se amplía en el objetivo **4.2**.

## Qué es

El proceso por el que una organización **retira formalmente** de uso sus activos de TI: **hardware, software y sistemas**.

No es solo **apagar** un equipo: hay que asegurarse de que **no quede ninguna brecha** que comprometa la seguridad.

Ejemplo: un router que lleva 10 años funcionando. Todavía enciende, pero ya no recibe actualizaciones del fabricante: es una puerta abierta.

## Por qué es importante

| Motivo | Explicación |
|---|---|
| **Fin de vida (EOL)** | El fabricante deja de dar soporte y actualizaciones |
| **Riesgos de seguridad** | Los equipos obsoletos sin parches tienen vulnerabilidades conocidas |
| **Pérdida de datos** | Sin un proceso adecuado, la información acaba en manos no autorizadas |

> 💡 Dejar una casa antigua sin llave: parece cerrada, pero cualquiera puede entrar y llevarse lo que quiera.

## Proceso seguro

### Hardware

- **Sanear los discos**: borrado seguro (sobrescritura), **desmagnetización** (*degaussing*, solo para discos magnéticos) o **destrucción física** (triturar, perforar, incinerar) si la sensibilidad lo exige.
- **Restablecer de fábrica** los dispositivos de red cuando sea apropiado (y comprobar que no quedan configuraciones).
- Pedir un **certificado de destrucción** si lo hace un tercero.

Ojo: en los **SSD** la desmagnetización no funciona y la sobrescritura no es fiable; se usa el **borrado seguro del fabricante** (*secure erase*), el **borrado criptográfico** (destruir la clave de un disco cifrado) o la destrucción física.

### Software y sistemas

- **Borrado seguro** de los sistemas.
- **Eliminar credenciales, cuentas de servicio, certificados y configuraciones**.
- Quitar el sistema de la **monitorización, el DNS, las reglas de firewall** y las licencias.
- Actualizar el **inventario** de activos.

### Datos

- **Clasificar**: ¿se migran, se archivan o se destruyen?
- **Normativa**: algunos sectores obligan a **conservar** la información durante años o décadas.

Ejemplo: una empresa sanitaria debe conservar los historiales de pacientes durante muchos años. Antes de desmantelar un sistema, tiene que **migrar** esos datos a otra plataforma cumpliendo la normativa.

## Riesgos de hacerlo mal

- **Acceso no autorizado** a configuraciones o datos.
- **Filtraciones** de información sensible.
- **Incumplimiento normativo** (RGPD, HIPAA…).

Ejemplo: un delincuente revisa la basura de una empresa (*dumpster diving*), encuentra un firewall viejo sin borrar y extrae la configuración de la red interna.

## Buenas prácticas

- **Procedimiento estandarizado** según el tipo de activo.
- **Documentar** cada baja (qué, cuándo, quién, método de borrado).
- **Formar** al personal encargado.
- Incluir la eliminación segura en el **ciclo de vida** del activo desde la compra.
- **Alinearse con la normativa** del sector.

## 🎯 Claves para el examen

- Desmantelar = **retirar formalmente** y **sanear**, no solo apagar.
- Métodos: **sobrescritura**, **desmagnetización** (solo magnéticos), **destrucción física**, **borrado criptográfico**.
- Hay que equilibrar destruir con **conservar** lo que exige la normativa.
- Actualizar el **inventario** y retirar credenciales y reglas asociadas.

## ✅ Autoevaluación

1. ¿Por qué no basta con formatear un disco antes de venderlo?
2. ¿Sirve la desmagnetización para un SSD?
3. Antes de apagar un servidor antiguo de una aseguradora, ¿qué hay que comprobar sobre sus datos?
4. ¿Qué documento conviene pedir a la empresa que destruye los discos?

<details>
<summary>Respuestas</summary>

1. Porque un formateo rápido no borra los datos; se pueden recuperar con herramientas forenses.
2. No; en SSD se usa el borrado seguro del fabricante, el borrado criptográfico o la destrucción física.
3. Si la normativa obliga a conservarlos y, en ese caso, migrarlos o archivarlos antes de destruir el resto.
4. Un certificado de destrucción.
</details>
