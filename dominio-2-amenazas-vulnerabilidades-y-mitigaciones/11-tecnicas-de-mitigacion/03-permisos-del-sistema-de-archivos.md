# Permisos del sistema de archivos

> **Objetivo SY0-701 2.5**: técnicas de mitigación (*access control: permissions*).

## Qué son

Reglas que determinan **quién puede leer, escribir o ejecutar** un archivo o una carpeta.

| Permiso | Qué permite |
|---|---|
| **Lectura** (*read*, r) | Abrir y ver el contenido |
| **Escritura** (*write*, w) | Modificar el contenido |
| **Ejecución** (*execute*, x) | Ejecutar archivos (programas, scripts) |

## Propietario, grupo y otros

| Rol | Quién es |
|---|---|
| **Propietario** | Quien creó el archivo o carpeta; suele tener control total |
| **Grupo** | Conjunto de usuarios que comparten los mismos permisos |
| **Otros** | Todos los demás |

Ejemplo: creas una carpeta de informes financieros, así que eres el **propietario**. Das acceso de **lectura** a todo el equipo financiero a través del grupo "Finanzas".

### En Linux

Los permisos se ven así: `-rwxr-x---`

| Posición | Significado |
|---|---|
| `rwx` | Propietario: leer, escribir, ejecutar |
| `r-x` | Grupo: leer y ejecutar |
| `---` | Otros: nada |

En número (`chmod`): r = 4, w = 2, x = 1. Así `chmod 750` = propietario 7 (rwx), grupo 5 (r-x), otros 0. Un **`chmod 777`** da todos los permisos a todo el mundo: casi siempre es un **error de seguridad**.

### En Windows (NTFS)

El panel **Seguridad** de las propiedades de una carpeta permite ver y editar quién tiene acceso: **Control total**, **Modificar**, **Lectura y ejecución**, **Leer**, **Escribir**. Ejemplo:

- El usuario Ana puede **leer** documentos.
- El usuario Luis puede **modificar** documentos.
- El grupo Ventas puede **leer y escribir, pero no borrar**.

Consejo: **no dar "Control total"** a quien no sea administrador.

Los permisos de las carpetas compartidas (*share*) se combinan con los NTFS, y se aplica el **más restrictivo**.

## Usuarios y grupos: por qué agrupar

- **Usuarios individuales**: cuentas únicas con su contraseña.
- **Grupos**: administrar permisos de forma **centralizada y escalable**.

> 💡 Una empresa es una casa con muchas habitaciones (archivos). En vez de dar llaves a cada persona, das llaves a cada departamento (grupo) según lo que necesita. Si alguien cambia de departamento, solo lo cambias de grupo.

## Buenas prácticas

1. **Asignar permisos a grupos**, no a usuarios individuales.
2. Aplicar el **mínimo privilegio**.
3. **Documentar** quién tiene acceso a qué.
4. **Auditar** los permisos regularmente (y retirar los que sobran).
5. **Denegar por defecto** y conceder solo lo necesario.

**Error común**: dar acceso completo "por comodidad" sin pensar en los riesgos. Así un ransomware que infecta a un usuario puede cifrar todo lo que ese usuario puede escribir.

## 🎯 Claves para el examen

- Tres permisos básicos: **lectura, escritura, ejecución**.
- Tres ámbitos: **propietario, grupo, otros**.
- Gestionar por **grupos** + **mínimo privilegio** + **auditorías**.
- `777` o "Control total para Todos" = mala configuración.

## ✅ Autoevaluación

1. ¿Qué significa `chmod 640` sobre un archivo?
2. ¿Por qué se recomienda asignar permisos a grupos y no a usuarios?
3. Un ransomware cifra todas las carpetas compartidas de la empresa desde el equipo de un becario. ¿Qué principio falló?

<details>
<summary>Respuestas</summary>

1. Propietario lectura y escritura (6), grupo solo lectura (4), otros nada (0).
2. Porque es más fácil de gestionar y de auditar: cuando alguien cambia de puesto, basta con cambiarlo de grupo.
3. El mínimo privilegio: el becario tenía permisos de escritura sobre carpetas que no necesitaba.
</details>
