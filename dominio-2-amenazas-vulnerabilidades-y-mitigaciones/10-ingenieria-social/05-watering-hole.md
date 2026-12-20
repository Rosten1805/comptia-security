# Watering hole (ataque de abrevadero)

> **Objetivo SY0-701 2.2**: ingeniería social (*watering hole*).

## Qué es

El atacante **compromete una web legítima que visita con frecuencia un grupo concreto** (técnicos de un sector, desarrolladores, periodistas, empleados de una empresa) para **infectar a sus visitantes** con malware y llegar a sus redes.

> 💡 Un oasis en el desierto donde todos los animales van a beber. Un depredador se esconde allí y espera. El atacante es el depredador, los usuarios son los animales y la web comprometida es el oasis.

En lugar de ir a por las víctimas (que pueden estar bien protegidas), el atacante **espera en un sitio en el que confían**.

## Cómo ocurre

1. **Estudio del comportamiento**: el atacante averigua qué webs visita el grupo objetivo.
2. **Busca una vulnerabilidad** en una de esas webs (normalmente menos protegida que la empresa objetivo) y la infecta.
3. **Descarga silenciosa** (*drive-by download*): cuando los usuarios visitan la web, se descarga malware **sin que hagan nada**, aprovechando fallos del navegador o de sus complementos.
4. **Instalación del malware**: spyware, ransomware, un keylogger o una puerta trasera.

Ejemplo: el foro técnico que usan los empleados de una empresa es comprometido. Al entrar, descargan sin saberlo un keylogger.

## Técnicas relacionadas

- **Drive-by download**: infección solo por visitar la página.
- **Redirección**: la web legítima envía al usuario a una maliciosa sin que lo note.
- Muchas veces el código malicioso **solo se activa para las IPs de la empresa objetivo**, para no llamar la atención.

## Por qué es peligroso

- **Aprovecha la confianza** en sitios legítimos.
- **Difícil de detectar**: el usuario cree estar en un sitio seguro y no hace nada raro.
- **Puerta de entrada** a toda la red de la empresa si el malware se propaga.
- Típico de grupos sofisticados (APT, estados-nación).

## Mitigación

| Medida | Para quién |
|---|---|
| **Auditorías de seguridad web** periódicas | Los dueños de las webs |
| **Parches** de navegador, SO y complementos; antivirus actualizado | Todos: un sistema sin parchear es un blanco fácil |
| **Segmentación de red** | Limita el daño si un equipo cae |
| **Formación** sobre riesgos al navegar | Usuarios |
| **IDS/IPS y EDR** | Detectar actividad sospechosa |
| **Filtrado web / DNS** y aislamiento del navegador (*browser isolation*) | Bloquear destinos maliciosos conocidos |

## 🎯 Claves para el examen

- "Se compromete una **web que visita habitualmente** el grupo objetivo" → **watering hole**.
- Suele ir con **drive-by download** (infección sin interacción).
- Diferencia con el phishing: aquí **la víctima va al sitio** por costumbre; no se le envía nada.
- Defensas: **parches**, **EDR**, **filtrado web**, **segmentación**.

## ✅ Autoevaluación

1. Unos atacantes quieren entrar en varias empresas de energía y comprometen la web de una asociación del sector. ¿Qué ataque es?
2. ¿Qué es un drive-by download?
3. ¿Por qué la formación sobre phishing ayuda poco contra un watering hole?

<details>
<summary>Respuestas</summary>

1. Watering hole.
2. La descarga e instalación de malware solo por visitar una web, sin que el usuario haga clic en nada.
3. Porque la víctima no recibe ningún mensaje sospechoso: visita una web legítima de confianza que ha sido comprometida.
</details>
