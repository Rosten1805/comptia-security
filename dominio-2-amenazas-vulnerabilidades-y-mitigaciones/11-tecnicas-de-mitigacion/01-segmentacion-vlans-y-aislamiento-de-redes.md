# Segmentación, VLANs y aislamiento de redes

> **Objetivo SY0-701 2.5**: explicar el propósito de las técnicas de mitigación usadas para proteger la empresa (*segmentation*, *isolation*).

## Segmentación de red

**Dividir una red en partes más pequeñas** (segmentos o subredes), cada una funcionando como una red independiente dentro de la general. El tráfico entre segmentos pasa por un punto de control (router, firewall) con reglas.

### Para qué sirve

| Beneficio | Explicación |
|---|---|
| **Limita el movimiento lateral** | Si un malware infecta un equipo de un segmento, no salta fácilmente a otro |
| **Reduce el alcance de un incidente** | El daño se queda en un segmento |
| **Control de acceso** | Cada segmento solo llega a los recursos que necesita |
| **Rendimiento** | Menos tráfico de difusión (*broadcast*) innecesario |
| **Cumplimiento** | Por ejemplo, PCI DSS: aislar los sistemas de tarjetas reduce el alcance de la auditoría |

## VLAN (*Virtual LAN*)

Tecnología que crea **redes lógicas independientes dentro del mismo switch físico**. Cada VLAN puede tener su propio propósito (ventas, contabilidad, gestión, invitados, IoT) aunque compartan cables y switches.

Para que dos VLANs se comuniquen hace falta un **router o firewall** (capa 3), y ahí se aplican las reglas.

### Ejemplos

- **Hospital**: dispositivos médicos, administración y red de invitados en VLANs separadas. Un virus en los ordenadores de administración no llega a los equipos médicos, que siguen funcionando.
- **Oficina**: tres VLANs (RR. HH., Ventas, TI). Cada una solo accede a sus recursos, así que Ventas no puede ver la información confidencial de RR. HH.
- **Invitados e IoT**: siempre en su propia VLAN, sin acceso a la red interna.

Más allá de las VLANs: **microsegmentación** (reglas por cada carga de trabajo o aplicación, típica del Zero Trust y la nube), **DMZ** (segmento para servidores expuestos a Internet) y **subredes en la nube** con grupos de seguridad.

## Aislamiento

**Separar por completo** un sistema o red: sin conexión con otras redes. Nadie entra ni sale salvo que esté **físicamente** delante.

> 💡 Una caja fuerte sin electricidad ni Internet: solo puedes abrirla si estás delante y sabes la combinación.

Ejemplo: un ordenador que gestiona secretos industriales está desconectado de toda red, sin Wi-Fi ni cables. Esto es un **air gap** (entrehierro).

### Por qué usarlo

- **Contiene cualquier amenaza**: si algo va mal, no se propaga.
- Protege **datos extremadamente sensibles** (secretos de Estado, fórmulas de medicamentos).
- Para **entornos críticos** donde ningún riesgo de conexión es aceptable (sistemas industriales, militares).

El aislamiento también se usa **de forma temporal** en la respuesta a incidentes: **aislar un equipo infectado** (desconectarlo o moverlo a una VLAN de cuarentena) para que no contagie al resto. Y en el **sandboxing**, para ejecutar algo sospechoso sin que afecte a nada.

Ojo: el air gap no es invulnerable. Stuxnet llegó a sistemas aislados a través de **USB**.

## Segmentación frente a aislamiento

| | Segmentación | Aislamiento |
|---|---|---|
| Idea | Dividir la red en zonas **con comunicación controlada** | **Sin comunicación** con otras redes |
| Metáfora | Departamentos con puertas que solo abren con ciertas llaves | Una habitación sin puertas ni ventanas |
| Ejemplo | Finanzas no debe ver lo que hace Desarrollo | Red del equipo de seguridad nacional |
| Cuándo | Hace falta separar pero seguir comunicándose | La protección debe ser absoluta |

Regla práctica: **evalúa la sensibilidad de los datos** para elegir.

## 🎯 Claves para el examen

- **Segmentación/VLAN** → limita el **movimiento lateral** y el alcance de un incidente.
- **Invitados e IoT** → siempre en **VLAN separada**.
- **Aislamiento / air gap** → sin conexión; para sistemas críticos. También **aislar un equipo infectado** en un incidente.
- VLAN = separación **lógica** en el mismo switch; para comunicarse entre VLANs hace falta un dispositivo de capa 3.

## ✅ Autoevaluación

1. Un ransomware cifra todos los equipos de la red porque estaba "plana". ¿Qué técnica habría limitado el daño?
2. ¿Qué diferencia hay entre segmentación y aislamiento?
3. Se detecta malware en un portátil. ¿Qué técnica de mitigación se aplica de inmediato?
4. ¿Qué hace falta para que dos VLANs puedan comunicarse?

<details>
<summary>Respuestas</summary>

1. La segmentación de red (VLANs con reglas entre ellas).
2. La segmentación separa zonas pero permite comunicación controlada; el aislamiento elimina toda comunicación.
3. Aislarlo (desconectarlo o moverlo a una VLAN de cuarentena).
4. Un router o firewall (capa 3) que enrute entre ellas y aplique reglas.
</details>
