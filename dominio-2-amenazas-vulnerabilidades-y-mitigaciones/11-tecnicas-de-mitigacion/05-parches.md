# Parches

> **Objetivo SY0-701 2.5**: técnicas de mitigación (*patching*). La gestión de vulnerabilidades completa es del objetivo **4.3**.

## Qué es un parche

Una **actualización** que corrige fallos y **vulnerabilidades** o añade mejoras a un sistema o programa.

**Por qué importa**: cada parche cierra una brecha que un atacante podría explotar, así que **reduce la superficie de ataque**. Los parches son la mitigación **directa** de las vulnerabilidades **conocidas**.

## Ciclo de gestión de vulnerabilidades

1. **Detección**: identificar vulnerabilidades (escáneres, avisos del fabricante, CVE).
2. **Evaluación**: analizar el riesgo y **priorizar** (CVSS, criticidad del activo, si se está explotando).
3. **Remediación**: aplicar el parche (o un control compensatorio si no hay parche).
4. **Validación**: comprobar que el parche se aplicó y que la vulnerabilidad desapareció (reescanear).

## Cómo se distribuyen

| Entorno | Método |
|---|---|
| **Hogar** | Actualización automática (Windows Update, actualizaciones del móvil) |
| **Empresa** | **Servidores de actualización centralizados** (WSUS, Intune, SCCM, herramientas de gestión de parches) + **pruebas antes** del despliegue masivo |

### Proceso típico en una empresa

1. Recibir y **evaluar** el parche.
2. **Probarlo** en un entorno de pruebas.
3. Pasarlo por la **gestión de cambios**.
4. Desplegarlo **por fases** (primero un grupo piloto) en una **ventana de mantenimiento**.
5. Tener un **plan de vuelta atrás** (*rollback*).
6. **Verificar** y documentar.

Los parches **fuera de ciclo** (*out-of-band*) son los urgentes que se publican fuera del calendario normal (como el "Patch Tuesday" mensual de Microsoft), normalmente porque la vulnerabilidad ya se está explotando.

## Riesgos de no actualizar

- Un atacante encuentra una "puerta trasera" abierta porque **no se aplicó el parche disponible**.
- Impacto: desde robo de datos hasta la caída de servicios esenciales.
- Ejemplo real: **WannaCry** (2017) se propagó por equipos Windows que no habían aplicado un parche publicado **dos meses antes**.

## El dilema: seguridad frente a disponibilidad

Las organizaciones deben equilibrar mantener los sistemas seguros con **no interrumpir la operación**. Una actualización sin probar puede causar:

- **Incompatibilidades**.
- **Errores** y caídas.
- **Pérdida de funcionalidades**.

La solución no es no parchear, sino **probar** y **desplegar de forma controlada**.

Si un sistema **no se puede parchear** (heredado, sin soporte, crítico), se aplican **controles compensatorios**: aislarlo, segmentarlo, restringir el acceso, monitorizarlo más.

## 🎯 Claves para el examen

- Parchear = **mitigar vulnerabilidades conocidas**.
- Ciclo: **detección → evaluación → remediación → validación**.
- En empresa: **centralizado** (WSUS) + **pruebas** + **gestión de cambios** + **rollback**.
- Sin parche posible → **controles compensatorios** (aislamiento, segmentación).

## ✅ Autoevaluación

1. ¿Por qué una empresa no instala los parches en todos los servidores en cuanto salen?
2. Después de aplicar un parche, ¿cómo se comprueba que funcionó?
3. Un equipo de control industrial no admite parches del fabricante. ¿Qué haces?

<details>
<summary>Respuestas</summary>

1. Porque podrían causar incompatibilidades o caídas; primero se prueban y se despliegan de forma controlada.
2. Validando: volviendo a escanear para confirmar que la vulnerabilidad ya no aparece.
3. Aplicar controles compensatorios: aislarlo o segmentarlo, restringir el acceso y monitorizarlo.
</details>
