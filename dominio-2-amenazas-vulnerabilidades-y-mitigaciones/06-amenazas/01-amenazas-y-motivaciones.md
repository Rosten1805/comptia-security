# Amenazas y motivaciones

> **Objetivo SY0-701 2.1** — Comparar y contrastar los actores de amenazas y sus motivaciones habituales.

## Conocer al enemigo

No basta con saber **cómo** protegerse: hay que saber **de quién**. No se protege igual una casa frente a niños traviesos del barrio que frente a ladrones profesionales o espías.

Un **actor de amenaza** (*threat actor*) es cualquier persona o grupo con **intención, medios y oportunidad** de causar daño a través de la tecnología. Puede ser interno o externo, y cada uno varía en motivación, capacidad y recursos.

## Motivación vs. intención

| Concepto | Pregunta | Ejemplo |
|---|---|---|
| **Intención** | ¿**Qué** quiere conseguir? | Robar una base de datos, tumbar un servicio |
| **Motivación** | ¿**Por qué** lo hace? | Dinero, ideología, venganza |

Entender la motivación sirve para:

- **Identificar posibles blancos** dentro de la organización.
- **Adaptar los controles** a quien realmente puede atacarnos.
- **Anticipar los vectores** que usará (ver [vectores de amenaza](05-vectores-de-amenaza-y-superficies-de-ataque.md)).
- **Evaluar el riesgo**: la motivación influye en la probabilidad e impacto (Dominio 5).

## Las 10 motivaciones del temario

El examen usa estos nombres en inglés; conviene reconocerlos.

| Motivación | Qué busca | Ejemplo | Actor típico |
|---|---|---|---|
| **Data exfiltration** (exfiltración de datos) | Sacar información sensible | Robar la BD de clientes para venderla en la dark web | Crimen organizado, APT |
| **Espionage** (espionaje) | Observar sin modificar para obtener ventaja | Software espía para conocer la estrategia de un rival | Estado-nación, competidores |
| **Service disruption** (interrupción del servicio) | Dejar fuera de línea un servicio | DDoS contra una tienda online en Black Friday | Hacktivistas, crimen organizado |
| **Blackmail** (extorsión/chantaje) | Amenazar con publicar o destruir datos si no se paga | Ransomware con doble extorsión | Crimen organizado |
| **Financial gain** (beneficio económico) | Dinero directo | Troyano bancario que vacía cuentas | Crimen organizado |
| **Philosophical/political beliefs** (creencias políticas o filosóficas) | Promover una causa | Desfigurar la web de una petrolera por motivos ecológicos | Hacktivistas |
| **Ethical** (ética, denuncia) | Algo que consideran moralmente justo aunque sea ilegal | Un empleado filtra pruebas de malas prácticas sanitarias (*whistleblowing*) | Interno, hacktivista |
| **Revenge** (venganza) | Desquitarse | Un despedido usa su cuenta antigua para borrar registros | Amenaza interna |
| **Disruption/chaos** (caos) | Destruir o molestar sin un fin claro | Un *script kiddie* lanza un virus "a ver qué pasa" | Atacante sin habilidades |
| **War** (guerra) | Objetivos militares o geopolíticos | Ciberataque que corta la electricidad de una ciudad en un conflicto | Estado-nación |

## Motivación y tríada CIA

Cada motivación ataca uno o varios pilares:

- Exfiltración, espionaje → **confidencialidad**.
- Sabotaje, desfiguración web → **integridad**.
- Interrupción del servicio, caos, guerra → **disponibilidad**.
- Ransomware/extorsión → puede afectar a **los tres** (ver [tríada DAD](../../dominio-1-conceptos-generales-de-seguridad/04-conceptos-generales-de-seguridad/02-triada-dad-lo-opuesto-a-la-cia.md)).

## 🎯 Claves para el examen

- **Espionaje** = observar en silencio y durante mucho tiempo → asócialo a **APT** y **estado-nación**.
- **Financial gain** y **blackmail** → **crimen organizado**.
- **Ideología/política** → **hacktivistas**.
- **Revenge** → casi siempre **amenaza interna** (exempleado).
- **Chaos** → **atacante sin habilidades**.
- **War** → **estado-nación**.
- *Ethical* y *whistleblowing* también son una motivación válida aunque la acción sea ilegal.

## ✅ Autoevaluación

1. Un exadministrador borra copias de seguridad tras ser despedido. ¿Motivación?
2. Un grupo permanece meses oculto en la red de un laboratorio copiando investigaciones. ¿Motivación?
3. ¿Cuál es la diferencia entre intención y motivación?
4. Un grupo pide un rescate amenazando con publicar datos de pacientes. ¿Motivación?

<details>
<summary>Respuestas</summary>

1. Venganza (*revenge*).
2. Espionaje.
3. La intención es *qué* quiere lograr; la motivación es *por qué* lo hace.
4. Extorsión (*blackmail*), con un fin económico.
</details>
