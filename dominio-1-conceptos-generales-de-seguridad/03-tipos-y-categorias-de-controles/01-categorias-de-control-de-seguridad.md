# Categorías de control de seguridad

> **Objetivo SY0-701 1.1** — Comparar y contrastar los distintos tipos de controles de seguridad.

## Punto de partida: autenticación vs. autorización

| Concepto | Pregunta que responde | Ejemplo |
|---|---|---|
| **Autenticación** | ¿Quién eres? | Juan entra en la oficina con su credencial |
| **Autorización** | ¿Qué puedes hacer? | El sistema le deja entrar a los datos de RR. HH., pero no a la BD de ingeniería |

La autorización **siempre va después** de la autenticación: primero se verifica la identidad y luego se deciden los permisos (acceder, modificar, usar).

## Defensa en profundidad

No se confía en una sola barrera, sino en **varias capas** de protección. Si una falla, la siguiente sigue protegiendo.

Metáfora del castillo 🏰 (el castillo = nuestra red/sistema):

| Elemento del castillo | Categoría de control |
|---|---|
| Muros | Técnico |
| Torres de vigilancia | Físico |
| Guardias que siguen un manual | Operativo |
| Estrategia del comandante | Gestión |

## Las 4 categorías

La **categoría** responde a **cómo / quién** implementa el control.

### 1. Técnicos (lógicos)
Los aplica la **tecnología**, de forma automática (hardware/software).
- Firewalls que bloquean accesos no autorizados
- Cifrado de archivos sensibles
- Antivirus / antimalware
- Reglas RBAC en un sistema

> 💡 Una cerradura electrónica que solo abre con tu huella.

### 2. De gestión (administrativos / *managerial*)
Decisiones **estratégicas** y de supervisión: definen cómo se gestiona la seguridad.
- Políticas de acceso (quién accede a qué)
- Evaluaciones de riesgo / análisis de vulnerabilidades
- Planes de formación en seguridad

> 💡 Decidir quién tiene llaves y cuándo debe devolverlas.

### 3. Operativos
Procedimientos del **día a día** que ejecutan **personas**.
- Rotación periódica de credenciales
- Revisiones periódicas de accesos y permisos
- Procedimientos de copias de seguridad

> 💡 Revisar cada noche que todas las puertas estén cerradas.

### 4. Físicos
Protegen las instalaciones y el hardware de forma **tangible**.
- Cámaras de vigilancia (CCTV)
- Cerraduras, vallas, sensores, bolardos
- Guardias de seguridad

> 💡 El guardia en la puerta del castillo que decide quién entra.

## Cómo se relacionan con la autorización

La autorización no es solo una decisión digital; se apoya en las 4 capas. Ejemplo: para que Marta acceda a datos confidenciales:

1. **Gestión** → la política dice que su rol tiene permiso.
2. **Técnico** → el sistema aplica ese permiso.
3. **Operativo** → TI la ha dado de alta con ese rol.
4. **Físico** → el servidor está en una sala con acceso restringido.

## 🎯 Claves para el examen

- **Gestión vs. operativo** es la confusión típica:
  - *Gestión* = **decide/planifica** (políticas, evaluación de riesgos, planificación).
  - *Operativo* = **personas ejecutando** tareas (formación impartida, revisiones, guardias siguiendo procedimientos).
- **Técnico** = lo hace un sistema sin intervención humana.
- **Físico** = se puede tocar.
- Las **categorías** (cómo) se combinan con los **tipos** (para qué): ver [Tipos de control](02-tipos-de-control-de-seguridad.md). Ej.: un firewall es *técnico* + *preventivo*.

## ✅ Autoevaluación

1. Una política que exige revisar los riesgos cada año, ¿qué categoría es?
2. Un administrador que revisa los permisos de los usuarios cada mes, ¿qué categoría es?
3. Un sistema de cifrado de disco, ¿qué categoría es?

<details>
<summary>Respuestas</summary>

1. Gestión 2. Operativo 3. Técnico
</details>
