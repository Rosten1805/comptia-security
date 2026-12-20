# Bombas lógicas y amenazas internas

> **Objetivo SY0-701 2.4**: indicadores de actividad maliciosa (*logic bomb*). Relacionado con **2.1** (amenaza interna).

## Qué es una bomba lógica

Un fragmento de **código malicioso oculto** en un sistema que permanece **inactivo hasta que se cumple una condición** concreta.

> 💡 Una caja fuerte con una bomba dentro: no pasa nada… hasta que alguien la abre el día equivocado. Esa apertura es el **disparador**.

### Características

| Rasgo | Detalle |
|---|---|
| **Latencia** | Puede pasar días, meses o años dormida |
| **Condición** | Se activa por una fecha, una acción del usuario o un evento del sistema |
| **No se replica** | A diferencia de virus y gusanos |
| **Objetivo destructivo** | Borra datos, daña sistemas o abre la puerta al espionaje |

Ejemplos de disparador: una fecha ("el 1 de enero"), que un nombre **desaparezca de la nómina** o que un usuario no inicie sesión durante 30 días.

Las bombas lógicas son difíciles de detectar porque **no hacen nada** hasta el momento de activarse, y a menudo están dentro de código legítimo.

## Amenaza interna (*insider threat*)

Alguien **de dentro** (empleado, contratista, exempleado) con **acceso legítimo** que actúa con intención maliciosa (o por negligencia).

Las bombas lógicas son un arma típica de los internos, porque hace falta acceso para colocarlas:

> Un desarrollador molesto por su despido deja una "sorpresa" que borra datos meses después de irse.

## Prevención y mitigación

1. **Antimalware actualizado**: no siempre detecta la bomba lógica, pero puede impedir su instalación.
2. **Revisión de código** (*code review*): que otra persona revise cada cambio antes de pasar a producción. Esencial con varios desarrolladores.
3. **Auditorías regulares**: calendario, revisar los cambios en los sistemas, comprobar **quién** los hizo y documentar.
4. **Mínimo privilegio**: nadie con más permisos de los necesarios (administradores con acceso completo pero limitado, desarrolladores solo a su código, usuarios solo a sus funciones).
5. **Gestión de cambios**: documentar, aprobar, revisar y monitorizar cada cambio.
6. **Copias de seguridad** frecuentes, separadas y seguras: si la bomba borra datos, se recuperan.
7. **Formación**: saber que existen, detectar señales de manipulación y tener un canal para informar.

Otras medidas contra amenazas internas: **separación de funciones** (nadie controla un proceso de principio a fin), **vacaciones obligatorias** y **rotación de puestos** (ayudan a descubrir actividades ocultas) y **baja inmediata de accesos** cuando alguien deja la empresa.

## Relación con otros conceptos

- **AAA**: autenticación, autorización y registro de quién hizo qué.
- **Control de accesos** y gestión de privilegios.
- **Seguridad del software** y gestión de cambios.
- **Amenazas internas** (2.1) y tipos de malware.

## 🎯 Claves para el examen

- "Código que se ejecuta en una fecha o cuando ocurre un evento" → **bomba lógica**.
- Si el autor es un empleado o exempleado → además es **amenaza interna**.
- Controles clave: **revisión de código**, **gestión de cambios**, **mínimo privilegio**, **separación de funciones**, **auditorías** y **copias de seguridad**.

## ✅ Autoevaluación

1. ¿En qué se diferencia una bomba lógica de un virus?
2. Un administrador escribe un script que borra la base de datos si su usuario se desactiva. ¿Qué dos conceptos describe?
3. ¿Qué proceso del desarrollo habría detectado ese script antes de llegar a producción?

<details>
<summary>Respuestas</summary>

1. La bomba lógica no se replica y espera a una condición; el virus se replica infectando archivos.
2. Bomba lógica y amenaza interna.
3. La revisión de código dentro de un proceso de gestión de cambios.
</details>
