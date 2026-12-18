# Tipos de control de seguridad

> **Objetivo SY0-701 1.1** — Comparar y contrastar los distintos tipos de controles de seguridad.

## Autorización y controles de acceso

La autorización se implementa con **mecanismos de control de acceso**:

| Mecanismo | Idea |
|---|---|
| **RBAC** (*Role-Based Access Control*) | Permisos según el **rol** (p. ej. "contabilidad") |
| **ABAC** (*Attribute-Based Access Control*) | Permisos según **atributos** (departamento, hora, ubicación, dispositivo…) |
| **ACL** (*Access Control List*) | Lista que indica quién puede hacer qué sobre un recurso |

*(Se ven a fondo en el Dominio 4 → IAM.)*

## Los 6 tipos de control

El **tipo** responde a **qué hace el control / en qué momento actúa** respecto a un incidente.

| Tipo | Qué hace | Ejemplo (autorización) |
|---|---|---|
| **Preventivo** | **Evita** que ocurra el incidente | ACL que bloquea a usuarios no autorizados |
| **Disuasorio** (*deterrent*) | **Desanima** al atacante | Carteles que avisan de que el sistema está monitorizado |
| **Detectivo** | **Identifica** incidentes en curso o ya ocurridos | SIEM que detecta intentos de acceso no autorizados |
| **Correctivo** | **Restaura / reduce el daño** tras el incidente | Restablecer permisos a valores seguros tras un ataque |
| **Compensatorio** | **Sustituye** a un control principal que no es viable | Sin RBAC disponible → VPN + filtrado por IP |
| **Directivo** | **Indica** qué hay que hacer (reglas, políticas) | Política de uso aceptable que dice quién accede a qué |

### Línea temporal

```
ANTES del incidente      DURANTE / DESPUÉS        DESPUÉS
Directivo  → dice la norma
Disuasorio → desanima
Preventivo → bloquea     Detectivo → avisa        Correctivo → arregla
                 Compensatorio → sustituye a otro control en cualquier fase
```

## Metáfora: el edificio corporativo 🏢

| Medida | Tipo |
|---|---|
| Puerta con tarjeta magnética | Preventivo |
| Carteles de "zona vigilada" | Disuasorio |
| Cámaras de seguridad | Detectivo |
| Plan de evacuación y control de daños | Correctivo |
| PIN alternativo si falla la tarjeta | Compensatorio |
| Normas internas de acceso por departamento | Directivo |
| Guardia en la entrada | Preventivo **+** disuasorio **+** detectivo |

> Un mismo control puede ser de **varios tipos** a la vez (el guardia es el ejemplo clásico).

## 🎯 Claves para el examen

- **Disuasorio vs. preventivo**: el disuasorio **no impide** físicamente nada, solo desanima (un cartel). El preventivo **bloquea** (una cerradura).
- **Detectivo** no impide ni arregla: **solo avisa o registra** (logs, IDS, SIEM, cámaras).
- **Correctivo** actúa **después**: restaurar backups, aplicar parches tras el incidente, reimagen de un equipo.
- **Compensatorio** = "plan B" cuando el control ideal no se puede aplicar (coste, sistema heredado…). Palabras clave en la pregunta: *no es posible*, *alternativa*, *sistema legacy*.
- **Directivo** = documentos y normas que **ordenan** un comportamiento (políticas, procedimientos, AUP).
- Combina siempre **tipo + categoría**:
  - Cámara CCTV → *físico* + *detectivo*
  - Política de contraseñas → *gestión* + *directivo*
  - IPS → *técnico* + *preventivo*
  - Restaurar un backup → *operativo* + *correctivo*

Las 4 categorías están en [Categorías de control](01-categorias-de-control-de-seguridad.md).

## ✅ Autoevaluación

1. Un sistema antiguo no admite MFA, así que se aísla en una VLAN con acceso limitado. ¿Tipo de control?
2. Un IDS genera una alerta por tráfico sospechoso. ¿Tipo?
3. Un banner de inicio de sesión que advierte de acciones legales. ¿Tipo?
4. Restaurar un servidor desde backup tras un ransomware. ¿Tipo?

<details>
<summary>Respuestas</summary>

1. Compensatorio 2. Detectivo 3. Disuasorio 4. Correctivo
</details>
