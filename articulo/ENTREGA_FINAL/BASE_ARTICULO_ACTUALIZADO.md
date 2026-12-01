# BASE DE INFORMACIÓN PARA LA ACTUALIZACIÓN DEL ARTÍCULO CIENTÍFICO

## Control del documento

- Proyecto: Arduino-Proyecto
- Documento original: ARTICULO_FASE3.docx
- Propósito: Actualización del artículo científico
- Fase actual: 08
- Estado: Auditoría final y preparación del paquete documental
- Estado de recopilación: Finalizada (Listo para actualización del artículo con observaciones; limitaciones y decisiones pendientes detalladas en 8.14 y 8.17)

## FASE 01 — Comprensión y diagnóstico del artículo original

> **Nota metodológica de trazabilidad:** Toda la información registrada en esta fase proviene exclusivamente del análisis íntegro del archivo `ARTICULO_FASE3.docx` (incluyendo cuerpo XML, tablas, ecuaciones OMML, imágenes embebidas y metadatos del documento). Se indica la ubicación mediante el identificador de párrafo (`P#`, índice secuencial en `word/document.xml`), tabla (`Tabla #`) o figura (`Figura #`) correspondiente. Se diferencia explícitamente entre información **explícita**, **inferida** y **no disponible**.

---

### 1.1. Identificación general

| Atributo | Registro en `ARTICULO_FASE3.docx` | Estado / Observación | Ubicación |
| :--- | :--- | :--- | :--- |
| **Título original (español)** | *Sistema IoT de bajo costo con Machine Learning en el borde para la predicción del tiempo de secado de café en la región La Libertad, Perú* | Explícito. En los metadatos internos (`core.xml` / `app.xml`) figura una variante anterior: *«...de café y cacao en La Libertad, Perú»*. | `P0` / `core.xml` |
| **Título en inglés** | *Low-cost IoT system with edge Machine Learning for predicting the drying time of coffee in the La Libertad region, Peru* | Explícito. | `P1` |
| **Autores y filiación** | Dejerbakers Luis Josmell Cruz Esquivel (autor de correspondencia), Jean Marko Flores Pacheco, Stiven Adrian Lopez Malca, Álvaro Joseph Paz Romero, Anthony Rafael Sanchez Vasquez, Harry Sly Sandoval Rodríguez. Todos adscritos a la Universidad Nacional de Trujillo, Departamento de Ingeniería de Sistemas, Trujillo, Perú. | Explícito. Los identificadores ORCID figuran con marcador de posición (`https://orcid.org/xxxx-xxxx-xxxx-xxxx`). | `P3`–`P12` |
| **Resumen (español)** | Presenta la problemática del secado postcosecha del café en La Libertad y el diseño, implementación preliminar y evaluación inicial de un sistema IoT de tres capas (nodo Arduino Nano, gateway local con Random Forest y app web en Streamlit) de bajo costo (S/ 111,70, software libre). Reporta entrenamiento/prueba con 800 registros (80 % / 20 %) con fuente pendiente (`[INDICAR FUENTE DEL DATASET]`), $R^2 = 0,90$ (IC 95 %: `[0,86; 0,93]`) y $\text{MAE} = 2,02\text{ h}$ (supera meta $R^2 > 0,85$, no alcanza meta $\text{MAE} \le 45\text{ min}$). Deja pendiente la validación en campo y mermas. | Explícito. Contiene etiquetas de revisión pendientes (`[INDICAR FUENTE DEL DATASET]`, `[VERIFICAR DATO]`). | `P14`–`P15` |
| **Abstract (inglés)** | Traducción fiel al inglés del resumen en español, conservando los mismos valores métricos y las mismas etiquetas de verificación pendiente. | Explícito. | `P18`–`P19` |
| **Palabras clave** | Agricultura de precisión, computación en el borde, Random Forest, déficit de presión de vapor, ocratoxina A. | Explícito (5 términos). | `P16` |
| **Keywords** | Precision agriculture, edge computing, Random Forest, vapor pressure deficit, ochratoxin A. | Explícito (5 términos). | `P20` |
| **Temática principal** | Monitoreo IoT de bajo costo con procesamiento en el borde (*edge computing*) y aprendizaje automático (Random Forest) aplicado al control térmico y predicción del tiempo restante de secado postcosecha de café (*Coffea arabica* L.). | Explícito / Inferido de título, resumen e introducción. | `P0`, `P15`, `P26`–`P30`, `P78` |
| **Área de investigación** | Ingeniería de Sistemas / Internet de las Cosas (IoT) y Aprendizaje Automático aplicados a la Agricultura de Precisión y Agroindustria Postcosecha. | Inferido a partir de la filiación (Departamento de Ingeniería de Sistemas) y las palabras clave. | `P10`, `P16` |
| **Propósito científico** | Diseñar, implementar preliminarmente y evaluar inicialmente un sistema IoT con computación en el borde y regresión Random Forest para predecir el tiempo restante de secado de café, así como establecer el protocolo experimental para su futura validación en campo. | Explícito. | `P15`, `P30`, `P31` |
| **Tipo de investigación** | **Aplicada** (resuelve problema postcosecha mediante prototipo), **enfoque cuantitativo**, **alcance explicativo**, con **diseño experimental pre-experimental** de preprueba y posprueba de un solo grupo ($O_1 - X - O_2$) para la fase de campo (pendiente de ejecución) y **validación retrospectiva** (división 80/20 y validación cruzada de 5 pliegues) para el módulo predictivo. | Explícito. | `P56` |

---

### 1.2. Fundamentos de la investigación

| Elemento | Contenido identificado | Carácter (Explícito / Inferido / No disponible) | Ubicación |
| :--- | :--- | :--- | :--- |
| **Problemática abordada** | En Latinoamérica y en la región La Libertad (Perú, p. ej. Otuzco, Pataz y Bolívar), pequeños y medianos productores secan el café al sol (patios/marquesinas) y determinan el punto final de forma empírica. La alta humedad ambiental, lluvias, neblina, limitaciones de infraestructura y cambio climático impiden lograr humedad uniforme (10 %–12 %). El secado insuficiente favorece hongos y ocratoxina A (con riesgo de rechazo en mercados internacionales); el secado excesivo o con secadores mecánicos sobrecalentados deteriora el grano y cuesta de 2 a 5 veces más que el secado al sol. | Explícito (con dos datos marcados para verificación: `[VERIFICAR ANTECEDENTE]` en `P27` y `[VERIFICAR DATO]` en `P29`). | `P26`–`P29` |
| **Justificación** | Relevancia económica y social del café en Perú (~US$ 1103 millones en exportaciones en 2024; >220 000 familias productoras). Necesidad de alternativas de bajo costo (S/ 111,70 en hardware y software de código abierto) adaptadas a pequeños productores, capaces de operar en el borde sin conectividad en la nube y apoyar decisiones de secado para reducir mermas, daño térmico y contaminación fúngica. | Explícito. | `P26`, `P29`, `P30`, `P35`, `P41` |
| **Objetivo general** | Desarrollar un sistema de monitoreo IoT integrado con un modelo de regresión de Machine Learning para predecir el tiempo de secado del café en la región La Libertad, Perú. | Explícito. | `P30` |
| **Objetivos específicos** | **OE1:** Implementar el nodo IoT y la aplicación de monitoreo de las variables ambientales y de la temperatura del grano de café.<br>**OE2:** Seleccionar, revisar y transformar mediante ETL los registros y campos compatibles con las mediciones del sistema físico, documentando su procedencia.<br>**OE3:** Evaluar la capacidad del modelo Random Forest para predecir el tiempo restante de secado del café mediante $R^2$ y MAE, y establecer los requisitos de validación en campo. | Explícito. | `P31`, `P85`, `P92`, `P99` |
| **Preguntas de investigación** | No formuladas de manera expresa en el documento. | No disponible. | — |
| **Hipótesis** | Formuladas explícitamente en *Análisis estadístico* ($\alpha = 0,05$):<br>- **Hipótesis 1 (predicción):** $H_0: R^2 \le 0,85$ vs. $H_1: R^2 > 0,85$.<br>- **Hipótesis 2 (humedad final):** $H_0$: la desviación media de la humedad con el sistema es $\ge$ que con el método empírico; $H_1$: es menor.<br>- **Hipótesis 3 (mermas):** $H_0$: la merma media con el sistema es $\ge$ que con el método empírico; $H_1$: es menor. | Explícito (en *Materiales y Métodos — Análisis estadístico*; no aparecen en la *Introducción*). | `P82` |
| **Alcance de la investigación** | **Alcance metodológico declarado:** Explicativo (`P56`).<br>**Alcance real ejecutado en el artículo:** Diseño de arquitectura de 3 capas, ensamblaje del prototipo físico en laboratorio (S/ 111,70), implementación de firmware y módulos Python (`serial_manager.py`, `model_manager.py`, app Streamlit), pruebas unitarias internas (14/14 en `pytest`) y evaluación retrospectiva del modelo predictivo sobre 800 registros (640 entrenamiento / 160 prueba). **Queda fuera del alcance ejecutado:** validación en campo con lotes reales (6 lotes previstos), medición de humedad final ($I7$), mermas ($I8, I9$) e incorporación del perfil térmico de La Libertad. | Explícito. | `P15`, `P30`, `P56`, `P87`, `P124`, `P132` |
| **Contribución científica o tecnológica** | Prototipo IoT de bajo costo (S/ 111,70) con software de código abierto y arquitectura desacoplada (*Clean Architecture*) con inferencia local en el borde (sin nube), orientada a pequeños productores cafetaleros, junto con una línea base predictiva (Random Forest frente a regresión lineal múltiple) y un protocolo pre-experimental $O_1 - X - O_2$ listo para validación en campo. | Explícito / Parcialmente inferido del resumen, diseño y conclusiones. | `P15`, `P35`, `P135`–`P138` |

---

### 1.3. Estructura original del artículo

El documento se organiza en **5 secciones principales** (nivel 1, estilo `Ttulo1`) y **10 subsecciones** (nivel 2, estilo `Ttulo2`), precedidas por el bloque de metadatos iniciales (título, autores, filiación, resumen, abstract, fechas de recepción/aceptación):

| Orden | Sección / Subsección | Propósito | Resumen de contenido | Principales afirmaciones | Información técnica presentada | Relación con el software | Dependencia respecto a otras secciones |
| :---: | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| 0 | **Bloque inicial (Título, Autores, Resumen, Abstract)** (`P0`–`P23`) | Identificar el trabajo y sintetizar problema, método, resultados y limitaciones. | Presenta título ES/EN, 6 autores UNT, filiación, Resumen/Abstract y 5 palabras clave/keywords. | Sistema de 3 capas cuesta S/ 111,70; $R^2=0,90$, $\text{MAE}=2,02\text{ h}$; validación en campo pendiente. | Arduino Nano, gateway local, Random Forest, Streamlit, 800 registros (80/20). | Resume la arquitectura completa del software y sus métricas clave. | Sintetiza todas las secciones posteriores. |
| 1 | **INTRODUCCIÓN** (`P25`–`P31`) | Contextualizar la problemática del secado de café, revisar antecedentes y definir objetivos. | Expone importancia del café en Perú, riesgos de secado deficiente (ocratoxina A), estado del arte (IoT, ML, CFD, secadores solares) y formula OG y OE1–OE3. | Secadores mecánicos cuestan 2–5× más que el sol; faltan sistemas de bajo costo para pequeños productores; dataset de 800 registros requiere verificar procedencia. | Referencias a sensores ambientales, regresión no lineal, ResNet, CFD y Random Forest en agricultura. | Justifica la necesidad del sistema IoT + ML y delimita OE1–OE3 que guían la implementación. | Fundamenta *Materiales y Métodos* y estructura la evaluación de *Resultados*. |
| 2 | **MATERIALES Y MÉTODOS** (`P33`–`P83`) | Detallar la arquitectura, hardware, software, control térmico y diseño metodológico-estadístico. | Se subdivide en 7 subsecciones (`P34`–`P83`). | Arquitectura desacoplada funciona sin nube; prototipo calibrado a escala de demostración (−15 °C). | Pines, sensores, protocolos, módulos Python, hiperparámetros RF, ecuaciones (1)–(4), diseño $O_1-X-O_2$ y pruebas estadísticas. | Describe la arquitectura, módulos, parámetros y lógica implementada en el sistema. | Depende de OE1–OE3 de *Introducción*; condiciona el análisis de *Resultados*. |
| 2.1 | *Arquitectura del sistema* (`P34`–`P38`) | Definir las capas tecnológicas y el flujo de datos. | Describe las 3 capas (*Clean Architecture*): percepción/actuación, enlace/procesamiento (gateway) y presentación (Streamlit). Incluye `Figura 1`. | La computación en el borde permite operar ante pérdidas de conectividad. | Arduino Nano, DHT22, DS18B20, LCD I2C, 3 LEDs, ventilador PWM/MOSFET, gateway, Streamlit (`:8501`). | Define la estructura de capas del software y su desacoplamiento. | Base para *Hardware* (2.2) y *Software y modelo predictivo* (2.3). |
| 2.2 | *Hardware* (`P39`–`P44`) | Especificar componentes físicos, conexiones y costos. | Detalla placa, sensores, mapeo de pines y `Tabla 1` con alternativas evaluadas y costos en Trujillo. | El hardware suma S/ 111,70 y opera a 5 V lógicos por compatibilidad y disponibilidad local. | Arduboard Nano CH340G, DHT22 (`D2`), DS18B20 (`D3`, pull-up 4,7 kΩ), ventilador (`D9` PWM), LCD 1602 I2C (`A4`/`A5`), LEDs (`D4`–`D6`). | Define los pines y dispositivos con los que interactúa el firmware. | Concreta la capa 1 de *Arquitectura del sistema* (2.1). |
| 2.3 | *Software y modelo predictivo* (`P45`–`P47`) | Documentar firmware, gateway, modelo ML y app web. | Detalla firmware C++ (`millis()`), recepción serial (`serial_manager.py`), modelo RF (`model_manager.py`) y app Streamlit. | Todo el software es de código abierto y opera localmente sin nube. | C++ (9600 baudios, CSV cada 2 s), Python 3.11, `pySerial`, Scikit-learn RF (100 árboles, max_depth=12, `modelo_secado.pkl`), Streamlit en `localhost:8501`. | Es la descripción directa del software y el pipeline de inferencia. | Depende de (2.1) y (2.2); alimenta (2.4) y *Resultados*. |
| 2.4 | *Control térmico y señalización* (`P49`–`P54`) | Explicar la lógica de actuación del ventilador y alertas. | Describe umbrales (35 °C diseño, 40 °C crítico, 38 °C alerta), calibración de laboratorio (−15 °C) y `Tabla 2`. | El sistema regula ventilación en 3 niveles según desviación respecto a la consigna. | PWM (0, 60 % ≈ 153, 100 % = 255), umbrales `≤ 0,8 °C`, `0,8–2,2 °C`, `> 2,2 °C`, LEDs verde/amarillo/rojo, referencia a `config.py`. | Documenta parámetros de control provenientes de `config.py` y firmware. | Depende de (2.2) y (2.3). |
| 2.5 | *Diseño de la investigación* (`P55`–`P56`) | Clasificar el estudio y su diseño experimental. | Define tipo, enfoque, alcance, diseño $O_1 - X - O_2$ y validación retrospectiva del modelo. | La falta de grupo control y asignación aleatoria exige registrar clima (T, HR, DPV) para mitigar sesgo. | Diseño pre-experimental $O_1 - X - O_2$, validación cruzada. | Vincula el sistema como variable de intervención ($X$). | Sienta las bases de (2.6), (2.7) y (2.8). |
| 2.6 | *Población, muestra y muestreo* (`P58`–`P61`) | Delimitar población, muestras (datos y lotes) y criterios. | Define población (La Libertad), muestra 1 (800 registros de `dataset_secado_cafe.csv`, 640/160, semilla 42) y muestra 2 (6 lotes reales planificados). | Procedencia de `dataset_secado_cafe.csv` y detalle ETL requieren acreditación; muestreo en campo será por conveniencia. | Humedad inicial 50 %–60 %, comercial 10 %–12 %, semilla aleatoria 42, criterios de inclusión/exclusión. | Referencia el archivo `dataset_secado_cafe.csv` del prototipo. | Depende de (2.5); define datos usados en *Resultados*. |
| 2.7 | *Variables e indicadores* (`P63`–`P74`) | Operacionalizar variables e indicadores I1–I9 y ecuaciones. | Define VI, VD, variables intervinientes, `Tabla 3` (I1–I9) y ecuaciones (1)–(4) de DPV y merma. | I1–I4 miden funcionamiento del sistema; I5–I9 miden mejora del secado. | Ecuaciones OMML de $e^\circ(T)$, $\text{DPV}$, $M_c$ y $R_M$. | Relaciona salidas de sensores/modelo con indicadores I1–I6. | Depende de (2.5) y (2.6); guía *Resultados*. |
| 2.8 | *Procedimiento de implementación y toma de datos* (`P76`–`P79`) | Describir fases constructivas y protocolo de campo. | Resume 4 fases de implementación del prototipo y protocolo futuro en fincas de Otuzco y Gran Chimú (fases A, X, B). | El protocolo de campo está definido pero aún no ejecutado; requiere calibración de higrómetro (ref. ISO 6673:2025). | Muestras de 500 g, *Coffea arabica* L., higrómetro calibrado, balanza, lectura cada 2 s. | Resume el orden de construcción de firmware, gateway y Streamlit. | Integra (2.2)–(2.7). |
| 2.9 | *Análisis estadístico* (`P81`–`P83`) | Especificar hipótesis y pruebas estadísticas. | Plantea 3 hipótesis ($\alpha = 0,05$) y pruebas para modelo (bootstrap, Shapiro-Wilk, Wilcoxon) y campo (t-Student o Wilcoxon, $d$ de Cohen/$r$). | El tamaño reducido de muestra en campo exigirá priorizar magnitud del efecto. | Bootstrap percentil (2000 remuestreos), Shapiro-Wilk, Wilcoxon pareado, t pareada. | Define cómo se valida estadísticamente `model_manager.py`. | Depende de (2.5)–(2.7); se aplica en *Resultados*. |
| 3 | **RESULTADOS Y DISCUSIÓN** (`P84`–`P132`) | Reportar hallazgos por objetivo (OE1–OE3), contrastar con literatura y exponer limitaciones. | Incluye 5 subsecciones (`P86`–`P132`) precedidas por párrafos puente por cada OE (`P85`, `P92`, `P99`). | Cumple OE1 a nivel de laboratorio (14/14 pruebas `pytest`) y parcialmente OE3 ($R^2=0,90$, pero $\text{MAE}=2,02\text{ h}$); OE2 no confirmado documentalmente. | Tablas 4–7, Figuras 2–5, métricas RF vs. regresión lineal, importancia de variables, errores por fase. | Evidencia la ejecución de `pytest`, `model_manager.py` y estado de `regional_drying.py`. | Responde a OE1–OE3 (`P31`) y aplica el plan de *Materiales y Métodos*. |
| 3.1 | *Estado del prototipo* (`P86`–`P90`) | Mostrar el avance físico y de software del prototipo (OE1). | Presenta nodo ensamblado (`Figura 2`), módulos implementados y 14/14 pruebas `pytest`. | Falta incorporar perfil de La Libertad en `regional_drying.py` y validar I1–I4 e I7–I9 en campo. | Arduino Nano, DHT22, DS18B20, ventilador, LCD, `serial_manager.py`, `model_manager.py`, `regional_drying.py`, `pytest`. | Reporta cobertura y aprobación de pruebas del software. | Responde a OE1 y a secciones (2.1)–(2.4). |
| 3.2 | *Conjunto de datos y estadísticos descriptivos* (`P93`–`P97`) | Describir estadísticamente los 800 registros (OE2). | Presenta `Tabla 4` con media, DE, mínimo y máximo de I1–I4 y variable objetivo. | Procedencia del dataset, 14 columnas y 3 campos de prueba siguen sin acreditarse; no prueba precisión en campo. | $n=800$; I1 ($30,93 \pm 6,46\text{ °C}$), I2 ($60,01 \pm 14,64\text{ \%}$), I3 ($32,43 \pm 6,80\text{ °C}$), I4 ($1,90 \pm 1,02\text{ kPa}$), objetivo ($37,28 \pm 7,94\text{ h}$). | Refleja los datos de `dataset_secado_cafe.csv` consumidos por el modelo. | Responde a OE2 y a (2.6)–(2.7). |
| 3.3 | *Desempeño del modelo predictivo* (`P100`–`P115`) | Evaluar RF frente a metas y regresión lineal (OE3). | Presenta `Tabla 5`, `Figura 3`, `Figura 4` y `Tabla 6` (error por fase de secado). | RF supera meta $R^2$ ($0,90 > 0,85$), incumple $\text{MAE} \le 45\text{ min}$ ($2,02\text{ h}$); sin datos de prueba en etapa final ($\le 10\text{ h}$). | RF vs. regresión lineal (prueba $n=160$), CV 5 pliegues, importancia por impureza (I2: 56,8 %, I3: 28,9 %, I1: 14,4 %), MAE por fase. | Evalúa el comportamiento de `model_manager.py` y sus umbrales de fase. | Depende de (2.3), (2.6) y (3.2). |
| 3.4 | *Pruebas estadísticas* (`P116`–`P124`) | Reportar contrastes de hipótesis sobre el modelo. | Presenta distribución de residuos (`Figura 5`) y `Tabla 7` (bootstrap, Shapiro-Wilk, Wilcoxon). | Rechaza $H_0$ de $R^2 \le 0,85$ en prueba (condicionado al dataset); RF supera significativamente a regresión lineal ($p=0,012$). | IC 95 % `[0,86; 0,93]`, Shapiro-Wilk $W=0,994$ ($p=0,795$), Wilcoxon $W=4972$ ($p=0,012$). | Valida estadísticamente la superioridad del modelo del software frente a lineal. | Aplica (2.9) sobre resultados de (3.3). |
| 3.5 | *Discusión* (`P126`–`P129`) | Contrastar resultados con literatura por cada OE. | Compara OE1–OE3 con Jakkaew et al. (9), Nofriyanti et al. (30), Barzola-Cárdenas et al. (10) y Guevara-Sánchez et al. (15). | La comparación directa es limitada por diferencias en variable objetivo, ausencia de datos finales y falta de trazabilidad del dataset. | Contraste técnico (ejecución local vs. web/nube, variables ambientales vs. químicas). | Sitúa el aporte del software respecto al estado del arte. | Depende de *Introducción* y (3.1)–(3.4). |
| 3.6 | *Limitaciones y trabajo pendiente* (`P131`–`P132`) | Sintetizar vacíos actuales del estudio. | Enumera falta de acreditación del dataset/ETL, ausencia de datos $\le 10\text{ h}$, I7–I9 sin medir, consigna de demostración y falta de perfil La Libertad. | No puede generalizarse la predicción ni confirmarse impacto en campo sin resolver estas brechas. | Umbral $\le 10\text{ h}$, consigna térmica, perfil regional. | Señala mejoras pendientes en datos, configuración regional y validación. | Prepara las *Conclusiones*. |
| 4 | **CONCLUSIONES** (`P134`–`P138`) | Cerrar el artículo respondiendo al objetivo y definiendo próximos pasos. | Resume logro de arquitectura/prototipo (S/ 111,70), desempeño RF ($R^2=0,90$, $\text{MAE}=2,02\text{ h}$) y trabajo futuro (6 lotes reales con $O_1-X-O_2$). | El sistema demuestra viabilidad técnica de entrenamiento/evaluación en borde, pero no rendimiento en lotes reales ni reducción de mermas. | Arquitectura 3 capas, $R^2$, IC 95 %, MAE, Wilcoxon $p=0,012$, diseño $O_1-X-O_2$. | Resume el estado de madurez del software y su hoja de ruta. | Sintetiza *Resultados y Discusión* y objetivos de *Introducción*. |
| 5 | **REFERENCIAS** (`P140`–`P170`) | Listar las fuentes bibliográficas citadas. | Enumera 30 referencias `[1]`–`[30]` en formato numérico. | — | Incluye artículos, tesis, normativa (UE, ISO 6673:2025), hojas de datos y bibliografía estadística/ML. | Respalda algoritmos (Breiman, Scikit-learn), sensores (DHT22, DS18B20) y método. | Referenciada desde todo el cuerpo del artículo (con desajustes de numeración detectados). |

---

### 1.4. Descripción original del software

A continuación se consolidan únicamente los elementos de software y hardware descritos de forma explícita en `ARTICULO_FASE3.docx`:

- **Arquitectura (`P35`, `Figura 1`):**
  - Enfoque declarado: arquitectura desacoplada (*Clean Architecture*) con computación en el borde (*edge computing*), diseñada para operar localmente sin conexión a servidores en la nube (`P35`, `P47`).
  - Organización en tres capas:
    1. *Capa de percepción y actuación:* nodo físico con microcontrolador Arduino Nano, sensores, indicadores visuales, pantalla local y actuador de ventilación.
    2. *Capa de enlace y procesamiento (gateway):* ordenador portátil (o Raspberry Pi según `P35`; en `P47` se especifica ordenador portátil con Python 3.11) encargado de recibir tramas seriales, validarlas/descartar datos corruptos y ejecutar el modelo predictivo.
    3. *Capa de presentación:* aplicación web local en Streamlit (`localhost:8501`) para visualizar métricas en tiempo real, emitir alertas térmicas y comandar actuadores.
- **Componentes de hardware (`P40`–`P44`, `Tabla 1`, `P244`):**
  - Microcontrolador: **Arduboard Nano CH340G** con puerto USB-C, lógica de 5 V, consumo declarado de 19 mA (S/ 30,00).
  - Sensor ambiental: **DHT22 (AM2301)** en pin **D2**; rango de temperatura −40 °C a +80 °C (±0,5 °C) y humedad relativa 0 % a 100 % (±2 % a ±5 %) (S/ 35,00).
  - Sonda de grano: **DS18B20** de acero inoxidable (IP67/IP68, bus 1-Wire) en pin **D3** con resistencia *pull-up* de 4,7 kΩ, insertada a 10–15 cm en la masa del grano (S/ 10,00).
  - Driver de potencia: **Driver MOSFET 15 A dual-MOS** (PWM hasta 20 kHz, $R_{DS(on)} < 10\text{ m}\Omega$) (S/ 4,00).
  - Actuador: **Ventilador axial 50×50 mm, 5 VDC** en pin **D9 (PWM)** (S/ 10,00).
  - Display local: **LCD 1602 con módulo I2C** conectado en **SDA (A4)** y **SCL (A5)** (S/ 18,00).
  - Señalización visual: **3 LEDs de 5 mm** — verde (**D4**), rojo (**D5**) y amarillo (**D6**) — con resistencias de 220 Ω y cables *jumper* (S/ 4,70).
  - Costo total cotizado en Trujillo: **S/ 111,70**.
  - *Nota sobre `Figura 2` (`P89`):* La fotografía muestra además un módulo relé azul y una bombilla incandescente no mencionados en el texto ni en la `Tabla 1`.
- **Componentes de software y archivos nombrados (`P46`–`P47`, `P54`, `P60`, `P87`, `P115`):**
  - **Firmware Arduino (C++):** programado en Arduino IDE con temporización no bloqueante (`millis()`). Muestreo cada **2 s**, transmisión serial a **9600 baudios** en formato CSV (ejemplo citado: `28.5,65.0,26.2`). Bibliotecas: `DHT.h`, `OneWire.h`, `DallasTemperature.h`, `LiquidCrystal_I2C.h`.
  - **`serial_manager.py`:** módulo en Python basado en `pySerial`; descarta líneas truncadas o valores corruptos mediante manejo de excepciones y recupera la conexión ante desconexión física del cable USB.
  - **`model_manager.py`:** módulo en Python que ejecuta el modelo predictivo, realiza el desglose de fases de secado según umbrales internos (`P115`) y genera las salidas de predicción.
  - **`modelo_secado.pkl`:** archivo serializado del modelo entrenado.
  - **`config.py`:** archivo de configuración del cual se toman los parámetros de control térmico (`Tabla 2`, `P54`).
  - **`regional_drying.py`:** módulo que calcula la temperatura de consigna según la región productora y las condiciones de humedad; contiene perfiles para **7 regiones del Perú**, quedando pendiente el perfil de **La Libertad** (`P87`).
  - **`dataset_secado_cafe.csv`:** conjunto de datos del prototipo con 800 registros (`P60`, `P97`).
  - **Aplicación web Streamlit:** ejecutada localmente en `localhost:8501` (`P47`).
  - **Suite de pruebas (`pytest`):** cubre tramas, ruido, modelo y control térmico (`P87`).
- **Tecnologías y lenguajes utilizados (`P46`–`P47`, `P87`):**
  - Lenguajes: **C++** (Arduino IDE) y **Python 3.11**.
  - Bibliotecas/Frameworks: `DHT.h`, `OneWire.h`, `DallasTemperature.h`, `LiquidCrystal_I2C.h`, `pySerial`, `Scikit-learn`, `Streamlit`, `pytest`. Todo declarado como software de código abierto.
- **Algoritmos y modelos computacionales (`P47`, `P101`, `P127`):**
  - Modelo principal: **Random Forest Regressor** (Scikit-learn) con **100 árboles** y **profundidad máxima de 12**, entrenado con semilla aleatoria fija **42** (`P60`).
  - Modelo de comparación (línea base): **Regresión lineal múltiple** (`P83`, `P101`).
  - Cálculo físico-ambiental: **Déficit de Presión de Vapor (DPV)** mediante las ecuaciones (1) y (2) a partir de temperatura ambiente y humedad relativa (`P68`–`P71`).
- **Procesamiento de datos y flujo de funcionamiento (`P47`, `P60`, `P71`):**
  - **Flujo de inferencia (4 pasos, `P47`):** (1) captura de tramas seriales validadas, (2) escalado de las variables (humedad relativa ambiente, temperatura de la masa del grano y temperatura ambiente), (3) estimación del tiempo restante hasta alcanzar el rango comercial de humedad (10 %–12 %), y (4) envío de consignas a la aplicación Streamlit y a los actuadores.
  - **Flujo de control térmico (`P50`–`P53`, `Tabla 2`):** compara la temperatura de la masa del grano (DS18B20) con la consigna regional/humedad y regula el ventilador PWM en 3 estados: *Temperatura ideal* (desviación $\le 0,8\text{ °C}$ $\rightarrow$ LED verde, PWM 0), *En aproximación* ($> 0,8\text{ °C}$ y $\le 2,2\text{ °C}$ $\rightarrow$ LED amarillo, PWM 60 % $\approx 153$) y *Desviación alta* ($> 2,2\text{ °C}$ $\rightarrow$ LED rojo, PWM 100 % = 255). En el prototipo de laboratorio la consigna se calibró **15 °C por debajo** de la escala agroindustrial real (p. ej., 38 °C representado como 23 °C).
  - **ETL del conjunto de entrenamiento (`P15`, `P30`, `P60`):** se menciona una base original de 14 columnas de la cual se seleccionaron variables compatibles con los sensores y tres campos específicos para la prueba, aunque el detalle de columnas, testigos y controles ETL no está documentado en el artículo.
- **Funcionalidades e interfaces (`P35`, `P47`, `P50`, `P77`):**
  - Lectura continua de 3 variables físicas cada 2 s y visualización local en LCD 1602 + semáforo de 3 LEDs.
  - Visualización en tiempo real en Streamlit de mediciones actuales, cambios de temperatura/humedad y tiempo restante estimado de secado.
  - Emisión de alertas en la app cuando la temperatura interna del grano supera 38 °C (`P50`, `P77`).
  - Control/comando de actuadores (ventilador PWM) desde la interfaz web y mediante lazo térmico automático (`P35`, `P47`).
- **Integraciones y requerimientos técnicos (`P35`, `P40`, `P47`):**
  - Comunicación bidireccional nodo–gateway por **USB serial** a **9600 baudios** (`Figura 1`, `P46`).
  - Comunicación gateway–interfaz mediante servidor web local Streamlit en puerto **8501** (`Figura 1`, `P47`).
  - Requerimientos explícitos: alimentación lógica de 5 V para el nodo, sonda DS18B20 insertada a 10–15 cm, ordenador portátil (o Raspberry Pi) con Python 3.11 para el gateway, operación sin dependencia de internet/nube.

---

### 1.5. Metodología de investigación

| Elemento metodológico | Registro en `ARTICULO_FASE3.docx` | Estado | Ubicación |
| :--- | :--- | :--- | :--- |
| **Enfoque metodológico** | Cuantitativo (evaluación de hipótesis mediante mediciones de sensores y pruebas estadísticas). Investigación aplicada de alcance explicativo. | Explícito. | `P56` |
| **Diseño de investigación** | **Fase de campo (planificada, no ejecutada):** Diseño pre-experimental de preprueba y posprueba de un solo grupo ($O_1 - X - O_2$), con muestreo no probabilístico por conveniencia sobre 6 lotes de café en fincas de Otuzco y Gran Chimú.<br>**Fase de modelado (ejecutada):** Validación retrospectiva mediante partición 80 % entrenamiento ($n=640$) / 20 % prueba ($n=160$) con semilla 42 y validación cruzada de 5 pliegues. | Explícito. | `P56`, `P60`–`P61`, `P78`–`P79` |
| **Metodología de desarrollo del software** | Desarrollo incremental/modular en 4 fases secuenciales con pruebas por componente antes de la integración: (1) ensamblaje y configuración de hardware, (2) firmware C++, (3) procesamiento local y predicción en gateway (`serial_manager.py`, `model_manager.py`), y (4) aplicación web Streamlit. No se declara un marco ágil o formal específico (p. ej. Scrum o Cascada). | Explícito (en fases constructivas) / No disponible (nombre de metodología formal de ingeniería de software). | `P77` |
| **Procedimientos experimentales** | **Ejecutado:** Evaluación en laboratorio del prototipo y pruebas unitarias `pytest` (14/14); entrenamiento/evaluación retrospectiva del modelo en `dataset_secado_cafe.csv`.<br>**Planificado (no ejecutado):** Protocolo en 3 etapas: Fase A ($O_1$, línea base empírica en marquesinas/patios), Fase X (capacitación a agricultores) y Fase B ($O_2$, operación asistida por IoT/ML y ventilación PWM). | Explícito. | `P77`–`P79`, `P87` |
| **Técnicas de recolección de datos** | **Prototipo:** Adquisición automática cada 2 s por sensores DHT22 y DS18B20 vía puerto serial (tramas CSV).<br>**Campo (planificado):** Registro de tiempo de secado, muestreo de 500 g para humedad final, pesaje antes/después del ensacado y conteo de lotes rechazados. | Explícito. | `P46`, `P78`–`P79` |
| **Variables e indicadores** | **VI:** Sistema IoT + ML (cualitativa nominal: criterio empírico vs. sistema).<br>**VD:** Mejora del proceso de secado (cuantitativa, 3 dimensiones).<br>**Intervinientes:** Variedad de café, masa inicial, espesor de capa, humedad inicial, clima (T, HR, DPV).<br>**Indicadores:** $I1$ (T ambiente, °C), $I2$ (HR ambiente, %), $I3$ (T grano, °C), $I4$ (DPV, kPa), $I5$ ($R^2$), $I6$ (MAE, h), $I7$ (desviación de humedad final respecto a 10 %–12 %, pp), $I8$ (merma comercial, %), $I9$ (reducción relativa de merma, %). | Explícito (`Tabla 3` y ecuaciones 1–4). | `P64`–`P74` |
| **Instrumentos utilizados** | **Hardware/Software:** Arduino Nano, DHT22, DS18B20, gateway Python (`model_manager.py`), suite `pytest`.<br>**Campo (planificados):** Higrómetro de granos calibrado (referencia ISO 6673:2025 por verificar) y balanza. | Explícito (los de campo no han sido utilizados aún). | `P40`, `P66`, `P78`–`P79`, `P87` |
| **Evaluación y validación** | **Modelo ($\alpha = 0,05$):** IC 95 % de $R^2$ y MAE por bootstrap percentil (2000 remuestreos), normalidad de residuos con Shapiro-Wilk y comparación de error absoluto pareado RF vs. regresión lineal mediante Wilcoxon.<br>**Campo (planificada):** Shapiro-Wilk sobre diferencias por lote y prueba $t$ de Student pareada unilateral o Wilcoxon, reportando valor $p$, IC y tamaño del efecto ($d$ de Cohen o $r$). | Explícito. | `P82`–`P83`, `P104` |

---

### 1.6. Resultados y afirmaciones científicas

#### A. Métricas cuantitativas y resultados reportados (con valores y unidades originales)

1. **Costo del prototipo (`P15`, `P41`, `Tabla 1`, `P135`):**
   - Costo total de hardware cotizado en Trujillo: **S/ 111,70**.
2. **Pruebas internas del software (`P87`, `P127`):**
   - Suite `pytest` (tramas, ruido, modelo y control térmico): **14 de 14 pruebas aprobadas** (100 %).
   - Perfiles regionales implementados en `regional_drying.py`: **7 regiones del Perú** (perfil de La Libertad pendiente).
3. **Estadísticos descriptivos del conjunto de datos (`Tabla 4`, $n = 800$ registros, `P94`–`P97`):**
   - $I1$ Temperatura ambiente (°C): $M = 30,93$, $\text{DE} = 6,46$, Mín $= 20,10$, Máx $= 42,00$.
   - $I2$ Humedad relativa ambiente (%): $M = 60,01$, $\text{DE} = 14,64$, Mín $= 35,20$, Máx $= 85,00$.
   - $I3$ Temperatura del grano (°C): $M = 32,43$, $\text{DE} = 6,80$, Mín $= 19,30$, Máx $= 46,50$.
   - $I4$ DPV (kPa): $M = 1,90$, $\text{DE} = 1,02$, Mín $= 0,38$, Máx $= 5,06$.
   - Tiempo restante de secado (variable objetivo, h): $M = 37,28$, $\text{DE} = 7,94$, Mín $= 8,80$, Máx $= 48,00$.
4. **Desempeño del modelo predictivo (`Tabla 5`, conjunto de prueba $n = 160$, `P101`–`P104`):**
   - **Random Forest (prueba 20 %):** $R^2 = 0,90$ (IC 95 % bootstrap: `[0,86; 0,93]`); $\text{MAE} = 2,02\text{ h}$ ($\approx 121\text{ min}$, equivalente al **5,4 %** del promedio $37,28\text{ h}$; IC 95 % bootstrap: `[1,80; 2,26]\text{ h}`); $\text{RMSE} = 2,54\text{ h}$.
   - **Regresión lineal múltiple (prueba 20 %):** $R^2 = 0,86$; $\text{MAE} = 2,43\text{ h}$; $\text{RMSE} = 2,96\text{ h}$.
   - **Random Forest (validación cruzada, 5 pliegues):** $R^2 = 0,90$ ($\text{DE} = 0,01$); $\text{MAE} = 2,01\text{ h}$ ($\text{DE} = 0,12$).
5. **Importancia relativa de variables en Random Forest (`P108`, `Figura 4`):**
   - Humedad relativa ambiente ($I2$): **56,8 %**.
   - Temperatura de la masa del grano ($I3$): **28,9 %**.
   - Temperatura ambiente ($I1$): **14,4 %**. *(Nota: la suma reportada es 100,1 % por redondeo).*
6. **Error absoluto medio (MAE) por fase de secado en prueba (`Tabla 6`, $n = 160$, `P112`–`P115`):**
   - Fase 1 — alto contenido de humedad ($> 30\text{ h}$): $n = 131$, $\text{MAE} = 2,06\text{ h}$.
   - Fase 2 — deshidratación activa ($10\text{–}30\text{ h}$): $n = 29$, $\text{MAE} = 1,88\text{ h}$.
   - Fase 3 — etapa final ($\le 10\text{ h}$): $n = 0$, **Sin datos**.
7. **Pruebas estadísticas sobre el modelo (`P117`, `Tabla 7`):**
   - Bootstrap percentil (2000 remuestreos): IC 95 % de $R^2 = [0,86; 0,93]$ $\rightarrow$ límite inferior $> 0,85$, se rechaza $H_0$ ($R^2 \le 0,85$) en el conjunto de prueba.
   - Residuos (observado − predicho): media $= -0,05\text{ h}$, $\text{DE} = 2,55\text{ h}$.
   - Shapiro-Wilk sobre residuos: $W = 0,994$, $p = 0,795$ (no se rechaza normalidad).
   - Wilcoxon de rangos con signo (errores absolutos pareados RF vs. regresión lineal): mediana del error $\text{RF} = 1,71\text{ h}$ frente a regresión lineal $= 2,07\text{ h}$; $W = 4972$, $p = 0,012$ (diferencia significativa a favor de RF).
8. **Indicadores sin resultados observados (`P99`, `P124`, `P132`):**
   - $I7$ (desviación de humedad final), $I8$ (merma comercial) e $I9$ (reducción relativa de merma): **Sin datos** (validación en lotes reales pendiente).

#### B. Clasificación de afirmaciones científicas según tipo de evidencia

| Afirmación en el artículo | Tipo de evidencia que la respalda en `ARTICULO_FASE3.docx` | Nivel de sustento observable |
| :--- | :--- | :--- |
| El hardware del nodo cuesta S/ 111,70 y usa software libre. | Evidencia documental: cotización local en Trujillo (`Tabla 1`) y listado de herramientas/bibliotecas de código abierto (`P47`). | Respaldado para el prototipo descrito. |
| El nodo y gateway operan correctamente en laboratorio. | Evidencia de ingeniería/pruebas internas: fotografía de ensamblaje (`Figura 2`) y 14/14 pruebas `pytest` (`P87`). | Respaldado solo a nivel de laboratorio y pruebas internas; sin evidencia de campo. |
| Random Forest alcanza $R^2 = 0,90$ (supera meta $0,85$) y supera a la regresión lineal múltiple. | Evidencia estadística cuantitativa sobre `dataset_secado_cafe.csv` ($n=160$ prueba, CV 5 pliegues, bootstrap y Wilcoxon $p=0,012$, `Tablas 5 y 7`). | Respaldado estadísticamente **condicionado** a un dataset cuya procedencia y ETL aún no están acreditados (`P117`, `P124`). |
| El modelo no alcanza la meta de error ($\text{MAE} \le 45\text{ min}$) y no fue evaluado en la etapa final ($\le 10\text{ h}$). | Evidencia cuantitativa directa: $\text{MAE} = 2,02\text{ h}$ (`Tabla 5`) y $n=0$ en fase $\le 10\text{ h}$ (`Tabla 6`). | Plenamente respaldado (autolimitación explícita). |
| El sistema podría contribuir a reducir mermas, daño térmico y contaminación por ocratoxina A. | Evidencia **hipotética / proyectada** basada en literatura (`P26`, `P30`); sin medición de $I7, I8, I9$ ni ensayos en fincas. | No demostrado experimentalmente en el estudio (`P129`, `P137`). |
| La humedad relativa es la variable más influyente (56,8 %) en el modelo. | Evidencia computacional interna del modelo (reducción media de impureza, `Figura 4`). | Respaldado para el modelo entrenado, pero el artículo aclara que no implica causalidad ni validación en campo (`P108`). |

#### C. Conclusiones del artículo (`P135`–`P138`)

1. Se desarrolló la arquitectura IoT de tres capas en el borde y se ensambló el nodo de percepción/actuación a bajo costo (S/ 111,70) con software libre.
2. El modelo Random Forest obtuvo $R^2 = 0,90$ y $\text{MAE} = 2,02\text{ h}$, superando a la regresión lineal múltiple ($p = 0,012$) y la meta de $R^2 > 0,85$, aunque sin alcanzar la meta de $\text{MAE} \le 45\text{ min}$.
3. Los resultados comprueban el flujo de entrenamiento y evaluación, pero no demuestran rendimiento en lotes reales ni reducción de mermas o humedad final.
4. Queda como trabajo futuro: acreditar la procedencia del dataset y ETL, obtener datos de la etapa final de secado, incorporar el perfil de La Libertad, ajustar la consigna térmica a escala agroindustrial y ejecutar el diseño $O_1 - X - O_2$ en 6 lotes reales.

---

### 1.7. Inventario de tablas, figuras e imágenes

#### A. Figuras e imágenes embebidas

| Numeración | Título / Pie de figura | Archivo interno (`word/media/`) | Sección donde aparece | Propósito | Información representada | Relación con el software | Necesidad de verificación posterior |
| :---: | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Figura 1** | *Arquitectura tecnológica y flujo de procesos propuesto con computación en el borde y Machine Learning.* | `image1.png` | Materiales y Métodos — Arquitectura del sistema (`P37`–`P38`) | Esquematizar las 3 capas y sus canales de comunicación. | Capa percepción/actuación (Arduino Nano, DHT22, DS18B20, LCD 1602 I2C, 3 LEDs, ventilador PWM/MOSFET) $\leftrightarrow$ USB serial $\leftrightarrow$ Gateway (tramas, descarte corruptos, Random Forest) $\leftrightarrow$ Web `:8501` $\leftrightarrow$ Streamlit (métricas, alertas, comando actuadores). | Representa la arquitectura general del sistema software-hardware. | **Alta:** Verificar si la arquitectura actual del repositorio mantiene estas 3 capas, puertos y flujo. |
| **Figura 2** | *Circuito armado del nodo de percepción y actuación: Arduino Nano, DHT22, DS18B20, ventilador y pantalla LCD.* | `image2.jpg` | Resultados y Discusión — Estado del prototipo (`P89`–`P90`) | Evidenciar el montaje físico del prototipo en laboratorio. | Fotografía sobre cartón mostrando Arduino Nano en protoboard, DHT22, sonda DS18B20, LCD 1602, ventilador 5 V, granos de café/cacao, **además de un módulo relé azul y una bombilla incandescente**. | Evidencia física del nodo que ejecuta el firmware C++. | **Alta:** Aclarar discrepancia entre la foto (muestra módulo relé y bombilla) y la `Tabla 1` / texto (declaran driver MOSFET y no mencionan relé ni bombilla). |
| **Figura 3** | *Tiempo restante de secado observado frente al predicho por el modelo Random Forest en el conjunto de prueba (n = 160); la línea discontinua indica la predicción perfecta.* | `image3.jpg` | Resultados y Discusión — Desempeño del modelo predictivo (`P106`–`P107`) | Mostrar visualmente el ajuste del modelo RF. | Gráfico de dispersión observado vs. predicho (ejes ~12 h a 48 h) con línea diagonal discontinua; no hay puntos observados $< 13\text{ h}$. | Visualiza la salida de evaluación de `model_manager.py`. | **Alta:** Regenerar si el dataset, las variables o el modelo cambian en la versión actual del proyecto. |
| **Figura 4** | *Importancia relativa de las variables de entrada en el modelo Random Forest, basada en la reducción media de impureza.* | `image4.jpg` | Resultados y Discusión — Desempeño del modelo predictivo (`P110`–`P111`) | Mostrar el peso relativo de los predictores. | Barras horizontales: *Humedad ambiente* (~56,8 %), *Temp. del grano* (~28,9 %), *Temp. ambiente* (~14,4 %). | Refleja las características de entrada del modelo en `model_manager.py`. | **Alta:** Verificar si la versión actual del modelo usa las mismas 3 variables de entrada o incorporó otras (p. ej. DPV o variables ETL). |
| **Figura 5** | *Distribución de los residuos del modelo Random Forest en el conjunto de prueba (residuo = tiempo restante observado − predicho).* | `image5.jpg` | Resultados y Discusión — Pruebas estadísticas (`P119`–`P120`) | Ilustrar la distribución aproximadamente normal de los residuos. | Histograma de residuos (eje X de −7 a +8 h, eje Y frecuencia hasta ~23). | Corresponde al análisis de errores del modelo RF. | **Alta:** Actualizar si cambia el modelo, los datos o los resultados de prueba. |

#### B. Tablas

| Numeración | Título | Sección donde aparece | Propósito | Información representada | Relación con el software | Necesidad de verificación posterior |
| :---: | :--- | :--- | :--- | :--- | :--- | :--- |
| **Tabla 1** | *Componentes del nodo, alternativas evaluadas y costo.* (`P42`–`P44`, 9 filas) | Materiales y Métodos — Hardware | Justificar selección técnica y costo del prototipo. | 7 ítems de hardware, costo en S/ (total S/ 111,70), alternativas descartadas y criterio técnico. | Define los periféricos soportados por el firmware. | **Media:** Contrastar con el firmware y diagrama eléctrico actuales. |
| **Tabla 2** | *Lógica de control térmico y respuesta del ventilador.* (`P52`–`P54`, 4 filas) | Materiales y Métodos — Control térmico y señalización | Especificar reglas de control PWM y LEDs. | 3 estados (*Temperatura ideal*, *En aproximación*, *Desviación alta*), umbrales de desviación (`≤ 0,8 °C`, `0,8–2,2 °C`, `> 2,2 °C`), LED y PWM (0, 60 % ≈ 153, 100 % = 255). Fuente citada: `config.py` y firmware. | Extraída directamente de `config.py` y firmware. | **Alta:** Contrastar valores exactos con `config.py` y el `.ino` actual. |
| **Tabla 3** | *Indicadores de la variable independiente (I1–I4) y de la variable dependiente (I5–I9).* (`P65`–`P67`, 10 filas) | Materiales y Métodos — Variables e indicadores | Operacionalizar las variables del estudio. | Códigos I1–I9, nombre del indicador, escala/unidad y dimensión. | I1–I3 corresponden a lecturas de sensores; I4 a cálculo DPV; I5–I6 a evaluación del modelo. | **Media:** Verificar si se añadieron nuevos indicadores o variables en el software actual. |
| **Tabla 4** | *Estadísticos descriptivos de las variables del conjunto de datos del prototipo (n = 800).* (`P95`–`P97`, 6 filas) | Resultados y Discusión — Conjunto de datos | Resumir distribución de `dataset_secado_cafe.csv`. | $M$, $\text{DE}$, Mín y Máx de I1–I4 y tiempo restante de secado. | Datos usados para entrenar/probar el modelo. | **Alta:** Verificar archivo CSV actual, su origen, columnas y estadísticos. |
| **Tabla 5** | *Desempeño de los modelos predictivos en el conjunto de prueba (n = 160) y en validación cruzada.* (`P102`–`P104`, 4 filas) | Resultados y Discusión — Desempeño del modelo predictivo | Comparar RF (prueba y CV 5 pliegues) vs. regresión lineal múltiple. | $R^2$, MAE (h), RMSE (h) e IC 95 % del $R^2$. Fuente citada: `model_manager.py`. | Resultados directos de `model_manager.py`. | **Alta:** Contrastar con el script/resultados actuales del modelo. |
| **Tabla 6** | *Error absoluto medio del Random Forest según la fase de secado (conjunto de prueba).* (`P113`–`P115`, 4 filas) | Resultados y Discusión — Desempeño del modelo predictivo | Evaluar precisión del modelo por tramo temporal. | Fases $>30\text{ h}$ ($n=131$, MAE 2,06 h), $10\text{–}30\text{ h}$ ($n=29$, MAE 1,88 h) y $\le 10\text{ h}$ ($n=0$, Sin datos). | Usa umbrales de fase de `model_manager.py`. | **Alta:** Verificar umbrales y si la versión actual ya cubre la fase $\le 10\text{ h}$. |
| **Tabla 7** | *Resumen de las pruebas estadísticas aplicadas al modelo predictivo.* (`P121`–`P123`, 4 filas) | Resultados y Discusión — Pruebas estadísticas | Sintetizar contraste de hipótesis y supuestos. | Bootstrap percentil, Shapiro-Wilk y Wilcoxon pareado ($n=160$, $\alpha=0,05$). | Evalúa estadísticamente el modelo del software. | **Alta:** Reejecutar/verificar si el modelo o dataset fueron actualizados. |

---

### 1.8. Referencias bibliográficas

El documento contiene **30 referencias** numeradas del `[1]` al `[30]` en la sección `REFERENCIAS` (`P140`–`P170`). A continuación se listan exactamente como constan en el documento, indicando su temática y uso observado en el texto:

| ID | Datos bibliográficos disponibles | DOI / URL | Temática | Uso en el texto y afirmación respaldada (con anomalías detectadas) |
| :---: | :--- | :--- | :--- | :--- |
| `[1]` | E. Duque-Dussán, P. A. Figueroa-Varela, V. Cruz-Ospina, and J. Banout, “Advances in coffee drying...”, *Foods*, vol. 15, no. 10, art. 1737, 2026. | `doi: 10.3390/foods15101737` | Revisión de métodos de secado de café. | Resumen (`P15`), Abstract (`P19`), Introducción (`P26`–`P29`): impacto del secado en calidad/inocuidad, secado al sol vs. mecánico (2–5× costo) y brecha IoT. |
| `[2]` | Comisión del Codex Alimentarius, “Code of practice for the prevention and reduction of ochratoxin A contamination in coffee (CXC 69-2009)”, FAO/WHO, 2009. | `https://www.fao.org/fao-who-codexalimentarius/codex-texts/codes-of-practice/en/` | Prevención de ocratoxina A en café. | Resumen (`P15`), Abstract (`P19`), Introducción (`P26`): riesgo de hongos y ocratoxina A por secado insuficiente. |
| `[3]` | D. J. M. de Abreu et al., “Influence of Drying Methods on the Post-Harvest Quality of Coffee...”, *Foods*, vol. 14, no. 9, art. 1463, 2025. | `doi: 10.3390/foods14091463` | Calidad fisicoquímica, sensorial y microbiológica según secado. | Resumen (`P15`), Abstract (`P19`), Introducción (`P26`, `P28`): efecto de métodos de secado en composición y calidad. |
| `[4]` | Comisión Europea, “Reglamento (UE) 2022/1370”, *DOUE*, L 206, pp. 11–14, 2022. | `https://eur-lex.europa.eu/eli/reg/2022/1370/oj` | Límites normativos de ocratoxina A en UE. | Introducción (`P26`): posibles restricciones comerciales en mercados internacionales. |
| `[5]` | MIDAGRI, “El café peruano sigue conquistando mercados...”, Gobierno del Perú, 18 jul. 2025. | `https://www.gob.pe/institucion/midagri/noticias/1211096-...` | Estadísticas de café en Perú. | Introducción (`P26`): exportaciones ~US$ 1103 millones en 2024 y >220 000 familias productoras. |
| `[6]` | E. La Torre Santos y L. A. Chinchay Rivera, “Diseño e implementación de un dispositivo electrónico para estimar la cantidad de humedad del café pergamino...”, Tesis pregrado, UNJ, 2021. | `https://newportal.unj.edu.pe/wp-content/uploads/2021/09/LaTorre_SE_Chinchay_RLA.pdf` | Dispositivo electrónico de humedad en café (Jaén). | Introducción (`P27`) y Resultados (`P101`): secado empírico, dificultades climáticas y antecedente con Arduino/DHT22. |
| `[7]` | Y. X. Destre Roldan, “Cambio climático y agricultura...”, Tesis maestría, PUCP, 2023. | `http://hdl.handle.net/20.500.12404/25889` | Impacto climático en rendimiento agrícola peruano. | Introducción (`P27`): dificultad para lograr humedad uniforme por cambio climático (marcada `[VERIFICAR ANTECEDENTE]`). |
| `[8]` | S. A. Vergara-Cobian, “Producto: Café”, Dirección de Estadística Agraria e Informática, informe, 2011. | `https://sinia.minam.gob.pe/documentos/cafe-region-libertad` | Producción de café en La Libertad. | Introducción (`P27`): zonas cafetaleras de La Libertad (Otuzco, Pataz y Bolívar). |
| `[9]` | P. Jakkaew, Y. Yingchutrakul, and N. Aunsri, “A data-driven approach to improve coffee drying...”, *PLOS ONE*, vol. 19, no. 2, art. e0296526, 2024. | `doi: 10.1371/journal.pone.0296526` | Sensores ambientales y análisis químico en secado de café. | Introducción (`P28`) y Discusión (`P127`–`P129`): relación entre variables ambientales y secado del café. |
| `[10]` | L. Quiñones-Huatangari et al., “Estimación de humedad de café pergamino utilizando un secador solar automatizado...”, *TECNIA*, vol. 30, no. 1, pp. 107–113, 2020. | `doi: 10.21754/tecnia.v30i1.824` | Modelado matemático de humedad en secador solar (Jaén). | Introducción (`P28`) y Discusión (`P128`–`P129`): regresión no lineal ($r > 0,95$) en 5 días de secado. |
| `[11]` | G. A. Loja Acuña, “Sistema automático de secado de granos de café accionado con energía solar”, Tesis pregrado, PUCP, 2019. | `http://hdl.handle.net/20.500.12404/14882` | Secador solar automático para café (máx. 35 °C, 8 h). | Introducción (`P28`). *(Nota: en `P133` se cita `(12)` para el umbral de 35 °C de secado solar, cuando corresponde a `[11]`).* |
| `[12]` | D. Yu et al., “Image-based predictive model to optimize drying endpoints in the chili pepper drying process”, *ASSE*, 2024, pp. 1–8. | `https://ksp.etri.re.kr/ksp/article/read?id=70077` | ResNet en secado de ají ($R^2 = 0,985$). | Introducción (`P28`). Citada erróneamente en `P133` para umbral de 35 °C en café. |
| `[13]` | J. D. Bustos-Vanegas et al., “Numerical approach for prediction of airflow behavior in coffee bean monolayers...”, *Engenharia Agrícola*, vol. 42, no. 2, e20210205, 2022. | `doi: 10.1590/1809-4430-eng.agric.v42n2e20210205/2022` | Simulación CFD de flujo de aire en monocapas de café. | Introducción (`P28`). |
| `[14]` | A. J. Chocca-Poma y J. A. Rodríguez-Navarro, “Sistema de control de humedad... cultivo de rabanito utilizando machine learning supervisado”, Tesis pregrado, UTP, 2025. | `https://hdl.handle.net/20.500.12867/13237` | Random Forest en control de humedad agrícola (87 %–91 %). | Introducción (`P28`). |
| `[15]` | M. Guevara-Sánchez et al., “Efecto de la altitud en la calidad del café...”, *Scientia Agropecuaria*, vol. 10, no. 4, pp. 505–510, 2019. | `doi: 10.17268/sci.agropecu.2019.04.07` | Secado mecánico vs. tradicional en Alto Mayo. | Introducción (`P29`) y Discusión (`P129`): impacto del método de secado en calidad física/sensorial. |
| `[16]` | P. R. Prieto Guerrero y L. E. Yamunaque Gamboa, “...sistema IoT... cultivo de arándanos... La Libertad”, Tesis pregrado, UTP, 2023. | `https://hdl.handle.net/20.500.12867/8151` | Prototipo IoT con redes neuronales en Virú, La Libertad. | Introducción (`P29`): antecedente regional de IoT agrícola. |
| `[17]` | Aosong Electronics, “DHT22 (AM2302)”, hoja de datos, 2015. | `https://cdn-shop.adafruit.com/datasheets/Digital+humidity+and+temperature+sensor+AM2302.pdf` | Especificaciones técnicas del sensor DHT22. | **Desfase de cita:** En `P98` se cita `(19)` para DHT22 en lugar de `(17)`. |
| `[18]` | Maxim Integrated, “DS18B20 programmable resolution 1-Wire digital thermometer”, hoja de datos, 2019. | `https://www.analog.com/en/products/ds18b20.html` | Especificaciones técnicas de la sonda DS18B20. | **Desfase de cita:** En `P98` se cita `(20)` para DS18B20 en lugar de `(18)`. |
| `[19]` | L. Breiman, “Random forests”, *Machine Learning*, vol. 45, no. 1, pp. 5–32, 2001. | `doi: 10.1023/A:1010933404324` | Fundamento del algoritmo Random Forest. | **Desfase de cita:** En `P127` se cita `(21)` para Random Forest en lugar de `(19)`. |
| `[20]` | F. Pedregosa et al., “Scikit-learn: Machine learning in Python”, *JMLR*, vol. 12, pp. 2825–2830, 2011. | Sin DOI/URL en la referencia. | Biblioteca Scikit-learn. | Software (`P127`): implementación de Random Forest (citada correctamente como `(20)`, aunque en `P98` `(20)` apunta por error a DS18B20). |
| `[21]` | R. Hernández-Sampieri y C. P. Mendoza, *Metodología de la investigación*, McGraw-Hill, 2018. | Sin DOI/URL. | Metodología de la investigación aplicada/cuantitativa. | **Desfase de cita:** En `P154` y `P166` se cita `⁽²³⁾` en lugar de `⁽²¹⁾`. |
| `[22]` | D. T. Campbell and J. C. Stanley, *Experimental and Quasi-Experimental Designs for Research*, 1966. | Sin DOI/URL. | Diseño pre-experimental $O_1 - X - O_2$. | **Desfase de cita:** En `P154` se cita `⁽²⁴⁾` en lugar de `⁽²²⁾`. |
| `[23]` | R. G. Allen et al., *Crop Evapotranspiration (FAO 56)*, FAO, 1998. | Sin DOI/URL. | Ecuaciones de presión de vapor y DPV. | Variables (`P193`): ecuaciones (1) y (2) de DPV (citada correctamente como `(23)`). |
| `[24]` | B. Efron and R. J. Tibshirani, *An Introduction to the Bootstrap*, 1993. | Sin DOI/URL. | Método bootstrap percentil. | **Desfase de cita:** En `P232` se cita `⁽²⁶⁾` en lugar de `⁽²⁴⁾`. |
| `[25]` | S. S. Shapiro and M. B. Wilk, “An analysis of variance test for normality”, *Biometrika*, 1965. | `doi: 10.1093/biomet/52.3-4.591` | Prueba de normalidad Shapiro-Wilk. | **Desfase de cita:** En `P232` se cita `⁽²⁷⁾` en lugar de `⁽²⁵⁾`. |
| `[26]` | F. Wilcoxon, “Individual comparisons by ranking methods”, *Biometrics Bulletin*, 1945. | `doi: 10.2307/3001968` | Prueba no paramétrica de Wilcoxon. | **Desfase de cita:** En `P232` se cita `⁽²⁸⁾` en lugar de `⁽²⁶⁾`. |
| `[27]` | J. Cohen, *Statistical Power Analysis for the Behavioral Sciences*, 2nd ed., 1988. | Sin DOI/URL. | Tamaño del efecto ($d$ de Cohen). | **Desfase de cita:** En `P232` se cita `⁽²⁹⁾` en lugar de `⁽²⁷⁾`. |
| `[28]` | K. J. Bradford et al., “The dry chain: Reducing postharvest losses...”, *Trends in Food Science & Technology*, vol. 71, pp. 84–93, 2018. | `doi: 10.1016/j.tifs.2017.11.002` | Cadena seca postcosecha e inocuidad. | **Sin cita identificable en el texto:** figura en `REFERENCIAS`, pero no aparece citada por su temática en el cuerpo (el número `(28)` en `P232` corresponde por error a Wilcoxon). |
| `[29]` | ISO, “Green coffee — Determination of loss in mass at 105 °C”, ISO 6673:2025, nov. 2025. | `https://www.iso.org/standard/87697.html` | Método estándar de humedad en café verde. | **Desfase de cita:** En `P220` se cita `⁽³¹⁾` (inexistente en la lista) en lugar de `⁽²⁹⁾`. Marcada `[VERIFICAR REFERENCIA]`. |
| `[30]` | D. Nofriyanti et al., “Web-Based Monitoring System for Automatic Coffee Drying...”, *IJADIS*, vol. 6, no. 2, 2025. | `doi: 10.59395/ijadis.v6i2.1416` | Monitoreo web para secado automático de café. | Discusión (`P369`): comparación técnica del sistema web de monitoreo (marcada `[VERIFICAR ANTECEDENTE]`). |

---

### 1.9. Características del formato original

Verificadas directamente en la estructura XML (`document.xml`, `styles.xml`, `headers_footers.json`, `app.xml`) de `ARTICULO_FASE3.docx`:

- **Extensión y plantilla base:** 18 páginas, 7293 palabras, basado en `Normal.dotm` (Microsoft Office Word 16.0).
- **Tamaño de página y márgenes:** Carta (`12240 × 15840` twips = 21,59 cm × 27,94 cm). Márgenes uniformes de `1440` twips (2,54 cm) en los cuatro lados; encabezado y pie a `708` twips (~1,25 cm); encuadernación `0`.
- **Distribución de columnas:** **1 columna** en todo el documento (no utiliza doble columna).
- **Encabezados y pies de página:** Vacíos (sin texto en `header`/`footer` XML).
- **Tipografía y tamaños de fuente:**
  - Fuente predeterminada (`docDefaults`): **Calibri, 12 pt**, idioma `es-ES`.
  - Título en español (`P0`): **16 pt**, negrita, centrado.
  - Título en inglés (`P1`): **14 pt**, negrita, centrado.
  - Encabezados de sección (`Ttulo1` / Heading 1): **16 pt**, sin numeración, en mayúsculas (`INTRODUCCIÓN`, `MATERIALES Y MÉTODOS`, `RESULTADOS Y DISCUSIÓN`, `CONCLUSIONES`, `REFERENCIAS`).
  - Encabezados de subsección (`Ttulo2` / Heading 2): **14 pt**, sin numeración, en minúsculas tipo oración.
  - Párrafos de cuerpo: alineación justificada (`both`), sin sangría especial declarada en estilo `Normal`.
  - Notas de `Fuente:` bajo tablas y figuras: **10 pt**, negrita, centrado.
- **Ecuaciones:** Objeto matemático nativo de Word (OMML, fuente **Cambria Math**), centradas mediante tabulación y numeradas a la derecha entre paréntesis `(1)`–`(4)`.
- **Tablas y figuras:** Títulos de tabla colocados **encima** de la tabla, centrados y en negrita (`Tabla 1.`, `Tabla 2.`, etc.), con `Fuente:` debajo en 10 pt negrita centrada. Pies de figura colocados **debajo** de la imagen, centrados y en negrita (`Figura 1.`, etc.), aunque la nota `Fuente: Elaboración propia.` aparece **encima** de la imagen en `P36`, `P88`, `P105`, `P109`, `P118`.
- **Estilo de citas y referencias:** Lista final numerada con corchetes `[1]`–`[30]` siguiendo un patrón tipo IEEE. En el texto, el formato de cita es **heterogéneo**: combina paréntesis en línea `(1,2,3)` con superíndices Unicode `⁽²³⁾`, `⁽²⁴⁾`, `⁽³¹⁾`.

---

### 1.10. Diagnóstico preliminar

1. **Etiquetas de verificación explícitas en el manuscrito original:**
   - `[INDICAR FUENTE DEL DATASET]` (`P15`, `P19`, `P30`, `P60`, `P94`, `P97`, `P117`, `P128`, `P132`, `P137`): falta acreditar el origen real de `dataset_secado_cafe.csv`.
   - `[VERIFICAR DATO]` (`P15`, `P19`, `P29`, `P30`, `P60`, `P78`, `P94`, `P97`, `P112`, `P124`, `P128`, `P132`, `P137`, `P138`): afecta principalmente al procedimiento ETL (14 columnas, 3 campos de prueba, testigos), costo 2–5× de secadores mecánicos, 6 lotes reales, calibración de higrómetro y distribución train/test $\le 10\text{ h}$.
   - `[VERIFICAR ANTECEDENTE]` (`P27`, `P127`) y `[VERIFICAR REFERENCIA]` (`P220`): afectan la pertinencia de `[7]`, `[30]` y `[29]` (ISO 6673:2025).
   - Marcadores de edición pendientes: ORCIDs `xxxx-xxxx-xxxx-xxxx` (`P3`–`P8`) y fechas `Recibido/Aceptado día de mes de 20##` (`P22`–`P23`).
2. **Inconsistencias internas detectadas:**
   - **Desfase de citas bibliográficas:** A partir de la referencia `[17]`, las citas del texto están desplazadas (+2 en `[17]`–`[19]` y `[21]`–`[27]`; `(12)` en lugar de `(11)` en `P133`; `⁽³¹⁾` inexistente en lugar de `⁽²⁹⁾` en `P220`), y `[28]` (Bradford et al.) aparece en `REFERENCIAS` sin cita clara en el texto.
   - **Discrepancia hardware texto vs. `Figura 2`:** El texto y la `Tabla 1` describen un driver MOSFET 15 A y un ventilador 5 V, mientras que `Figura 2` muestra un módulo relé azul y una bombilla incandescente.
   - **Metadato de título vs. título visible:** `core.xml` y `app.xml` mencionan *"café y cacao"*, mientras que el cuerpo del artículo trata exclusivamente de *café*.
   - **Posición de `Fuente:` en figuras:** La nota `Fuente: Elaboración propia.` precede a la imagen en todas las figuras (`P36`, `P88`, `P105`, `P109`, `P118`) mientras el título `Figura X.` va debajo.
   - **Formato de citas mixto:** Alterna `(n)` y `⁽ⁿ⁾` en el cuerpo del texto.
3. **Aspectos técnicos del software a contrastar con el código actual:**
   - Vigencia de la arquitectura de 3 capas, módulos nombrados (`serial_manager.py`, `model_manager.py`, `config.py`, `regional_drying.py`, app Streamlit) y existencia/estado del firmware Arduino.
   - Cambios en hardware, pines, lógica de control térmico (`Tabla 2`), escala de calibración (−15 °C) y perfiles regionales (si ya se incorporó La Libertad).
   - Cambios en el algoritmo predictivo, variables de entrada, ETL de `dataset_secado_cafe.csv` (14 columnas / 3 campos), hiperparámetros de Random Forest, métricas ($R^2$, MAE, cobertura $\le 10\text{ h}$) y resultados de `pytest`.
4. **Vacíos metodológicos y dependencias objetivos–resultados–conclusiones:**
   - **OE1:** Cumplido solo a nivel de laboratorio y pruebas internas; falta validación en campo de $I1\text{–}I4$.
   - **OE2:** Declarado como **no confirmado documentalmente** (`P92`) por falta de trazabilidad del dataset y del proceso ETL.
   - **OE3:** Cumplido parcialmente en evaluación retrospectiva ($R^2 = 0,90 > 0,85$, pero $\text{MAE} = 2,02\text{ h} > 45\text{ min}$ y sin datos $\le 10\text{ h}$); las hipótesis 2 y 3 ($I7, I8, I9$) dependen íntegramente de la ejecución del protocolo $O_1 - X - O_2$ en campo.

---

### 1.11. Información pendiente de verificar

Lista consolidada de verificaciones requeridas para las fases posteriores (contraste con el proyecto actual y revisión documental):

1. **Trazabilidad del software actual vs. artículo:** verificar estructura real de `src/`, `firmware/`, `mobile/`, `models/`, `data/`, `tests/` y `app.py` frente a lo descrito en `ARTICULO_FASE3.docx` (incluyendo si el proyecto actual incorpora aplicación móvil, nuevos modelos o cambios en hardware/pines/control).
2. **Origen y ETL del dataset:** identificar la procedencia exacta de `dataset_secado_cafe.csv`, sus 14 columnas originales, criterios de selección de variables y testigos, y si existen datos en la etapa final ($\le 10\text{ h}$).
3. **Configuración térmica y regional:** comprobar en `config.py` y `regional_drying.py` si persiste la calibración de −15 °C y si ya existe el perfil de La Libertad.
4. **Pruebas automatizadas y métricas actuales:** verificar cuántas pruebas existen actualmente en `tests/` y cuáles son las métricas reales vigentes del modelo.
5. **Reconciliación de `Figura 2` y `Tabla 1`:** confirmar si el relé y la bombilla visibles en `Figura 2` forman parte del prototipo o si la figura debe reemplazarse.
6. **Validación en campo ($O_1 - X - O_2$):** confirmar si se ejecutaron ensayos en lotes reales ($I7\text{–}I9$) o si continúan pendientes.
7. **Corrección de citas y formato Ingeniare:** verificar la plantilla oficial de la revista *Ingeniare* (p. ej., formato de 2 columnas, tipografía, estilo de citas/tablas/figuras) y corregir el desfase de referencias `[17]`–`[30]`.

---

### 1.12. Conclusiones de la fase

La Fase 01 permitió realizar un diagnóstico integral y trazable de `ARTICULO_FASE3.docx`. Se estableció que el manuscrito original corresponde a un borrador estructurado bajo una versión preliminar del sistema (nodo Arduino Nano + gateway Python con Random Forest + Streamlit, S/ 111,70), con un enfoque metodológico bien definido (diseño $O_1 - X - O_2$ e indicadores $I1\text{–}I9$), pero en estado de **evaluación inicial de laboratorio y retrospectiva**.

El análisis identificó con precisión tanto los resultados alcanzados ($R^2 = 0,90$, $\text{MAE} = 2,02\text{ h}$, 14/14 pruebas `pytest`) como las brechas explícitamente reconocidas en el propio texto (ausencia de trazabilidad del dataset/ETL, falta de datos $\le 10\text{ h}$, perfil de La Libertad pendiente y no ejecución de ensayos en lotes reales) y las inconsistencias editoriales internas (desfase de citas bibliográficas desde `[17]`, discrepancia visual en `Figura 2` y formato heterogéneo). Este diagnóstico constituye la línea base verificada para contrastar, en la siguiente fase, el estado real del software y de los datos actuales del proyecto `Arduino-Proyecto`.


---

## FASE 02 — Análisis integral del software actual

> **Nota de trazabilidad:** El análisis de esta fase se obtuvo exclusivamente mediante inspección de solo lectura del código fuente, archivos de configuración, modelos serializados, conjuntos de datos, pruebas y documentación del repositorio `Arduino-Proyecto` (hasta el commit `91bbacd` en `main`). No se ejecutaron pruebas automatizadas, entrenamientos, compilaciones ni comandos hacia hardware físico. Se diferencia en todo momento la evidencia **verificada mediante código fuente**, **verificada mediante archivos de configuración**, **verificada mediante inspección directa de datos**, **documentada, pero no comprobada mediante ejecución**, **inferida técnicamente** y **no verificable con los archivos disponibles**.

---

### 2.1. Inventario del repositorio y alcance del análisis

La exploración recursiva del repositorio (excluyendo `.git/`, `__pycache__/`, `.venv/`, `build/` y `.dart_tool/`) identificó los siguientes directorios y artefactos principales:

| Ruta | Contenido principal | Rol en el sistema actual |
| :--- | :--- | :--- |
| `app.py` | Aplicación web Streamlit (851+ líneas) | Interfaz web principal de monitoreo, gestión de experimentos, control de hardware, historial/comparación e IA/diagnóstico. |
| `src/` | Paquete Python del Gateway (`config.py`, `hardware/`, `ml/`, `mqtt/`, `persistence/`, `services/`, `analysis/`, `ui/`) | Núcleo de lógica de negocio, puente Serial↔MQTT, inferencia/entrenamiento ML, persistencia SQLite, análisis estadístico y componentes UI. |
| `firmware/arduino_secado/` | `arduino_secado.ino` (553 líneas) | Firmware C++ para Arduino Nano con muestreo no bloqueante, lazo de control térmico, seguridad y protocolo transaccional `REQ`/`ACK`. |
| `mobile/secado_iot_app/` | Proyecto Flutter (`pubspec.yaml`, `lib/`, `android/`, `web/`, `test/`, `integration_test/`, `tool/verify.sh`) | Aplicación multiplataforma (Android, Web, Desktop) conectada por MQTT/WSS al broker EMQX. |
| `data/` | `dataset_secado_cafe.csv` (3828 filas × 5 columnas) | Dataset activo generado desde datos experimentales de Zenodo para entrenamiento/evaluación del modelo ML. |
| `doc/` | `dataset_secado_cafe.csv` (250 filas × 7 columnas) | Dataset legado de 250 filas con estructura distinta a la usada actualmente por `model_manager.py`. |
| `articulo/` | `Table S1 - for reviewing purpose.xlsx`, `BASE_ARTICULO_ACTUALIZADO.md` | Tabla suplementaria experimental de Zenodo (insumo ETL) y base documental de actualización del artículo. |
| `models/` | `modelo_secado.pkl` | Pipeline Scikit-learn serializado (`OneHotEncoder` + `RandomForestRegressor`). |
| `tests/` | 9 archivos `test_*.py` (63 pruebas Python) y `firmware_stubs/` (`harness.cpp` + stubs Arduino) | Suite de pruebas unitarias, integración y simulación nativa del firmware. |
| `docs/` | `firmware_protocol.md`, `emqx_operador.md`, `lab11_mobile.md`, `fase7_auditoria.md`, `analysis_protocol.md`, `emqx/*.json`, `evidencias/lab11/` | Especificaciones de protocolo, seguridad EMQX, auditorías y resultados históricos de ejecución. |
| Raíz (`.bat`, config) | `README.md`, `requirements.txt`, `.env.example`, `compilar_arduino.bat`, `compilar_movil.bat`, `construir_apk.bat`, `ejecutar_pruebas.bat`, `iniciar_movil_edge.bat`, `iniciar_movil_windows.bat`, `iniciar_web.bat`, `setup_entorno.bat` | Documentación, dependencias y scripts de automatización/despliegue en Windows. |

**Evolución reciente observable en `git log`:** El historial muestra una transición desde un prototipo local serial+Streamlit (`0cc9e7d`–`188849c`) hacia una arquitectura desacoplada con broker MQTT/EMQX, persistencia SQLite experimental `ANTES`/`DESPUÉS` (`6dbe065`–`6992e44`), correlación transaccional firmware-puente (`e33a00d`) y una aplicación móvil/web en Flutter (`ae0dd34`, `91bbacd`).

---

### 2.2. Descripción general del sistema actual

- **Propósito del software:** Monitorear en tiempo real variables ambientales y térmicas de la masa del grano durante el secado postcosecha, controlar la ventilación por PWM en lazo cerrado (con modo de línea base `MONITOREO` y modo automático `CONTROL`), registrar corridas experimentales pareadas (`ANTES`/`DESPUÉS`) en SQLite, predecir el tiempo restante de secado mediante Random Forest y exponer telemetría/control remoto vía MQTT/WSS tanto en una interfaz web (Streamlit) como en una aplicación móvil/web (Flutter). *(Verificado mediante código fuente: `app.py`, `src/mqtt/bridge.py`, `firmware/arduino_secado/arduino_secado.ino`, `mobile/secado_iot_app/lib/main.dart`).*
- **Problema que busca resolver:** Reducir la incertidumbre del secado empírico y el riesgo de deterioro térmico o microbiológico, proporcionando trazabilidad experimental (`ANTES`/`DESPUÉS`), control térmico seguro y estimación predictiva del tiempo restante.
- **Usuarios previstos:** Operadores/productores (monitoreo y control de secadores), investigadores/estudiantes (gestión de corridas experimentales `ANTES`/`DESPUÉS`, cálculo de indicadores y análisis estadístico) y administradores de broker EMQX (gestión de ACL). *(Inferido técnicamente de `app.py`, `docs/emqx_operador.md` y `docs/lab11_mobile.md`).*
- **Orientación de productos agrícolas (café vs. otros):**
  - La **interfaz web**, la **aplicación móvil** y el **esquema de base de datos SQLite** contemplan explícitamente **café y cacao** (`GrainType.CAFE = "cafe"`, `GrainType.CACAO = "cacao"` en `src/persistence/models.py:8-10`; `CHECK (grain_type IN ('cafe', 'cacao'))` en `src/persistence/schema.py:26`; selectores en `app.py:491,687`; título `'Secado IoT · Café y Cacao'` en `mobile/secado_iot_app/lib/main.dart:39` y `README.md:1`).
  - Sin embargo, el **modelo de Machine Learning** (`data/dataset_secado_cafe.csv`, Zenodo DOI `10.5281/zenodo.16729583`) y las **constantes térmicas agronómicas** (`AGRONOMIC_MIN_SAFE_TEMP = 35.0`, `AGRONOMIC_MAX_SAFE_TEMP = 40.0`, `CRITICAL_GRAIN_OVERHEAT_THRESHOLD = 45.0` en `src/config.py:77-79` y `src/ml/regional_drying.py`) están definidos exclusivamente para **café**.
- **Nivel de madurez observable y estado de implementación:**
  - **Implementado en código:** Firmware Arduino 1.1 con `REQ`/`ACK`, puente Serial↔MQTT (`SerialMqttBridge`), bloqueo exclusivo de puerto (`SerialPortLease`), persistencia SQLite con WAL e inmutabilidad de fase/origen, análisis estadístico (`indicators.py`, `statistics.py`, `reports.py`), app Streamlit, app Flutter multiplataforma y suite de pruebas automatizadas.
  - **Parcial/Experimental:** El lazo térmico actual solo **enfría** mediante ventilador (`ENABLE_HEATER=0` en `arduino_secado.ino:21`); la consigna por defecto opera a escala de laboratorio (`23.0 °C`, offset `-15 °C`); la app móvil no tiene integración con SQLite/ML; existen nodos simulados (`sim1..sim4`) y modo demostración.
  - **Pendiente de validación física/campo:** Según `docs/evidencias/lab11/resultados.md:18-19` y `docs/fase7_auditoria.md:47-56`, no se ha cargado el firmware en hardware con carga protegida ni ejecutado corridas reales `ANTES`/`DESPUÉS` con lotes de café, y las ACL de producción en EMQX están pendientes de verificación administrativa.

---

### 2.3. Arquitectura actual del sistema

El sistema ha evolucionado desde un enlace serial directo hacia una **arquitectura híbrida Borde/Nube (Edge + Cloud)** orientada a eventos mediante MQTT sobre WebSockets seguros (`wss://cafes.duckdns.org:443/mqtt`), manteniendo separación de responsabilidades entre adquisición embebida, puente/gateway local, broker en la nube, persistencia local y clientes de visualización/control.

```mermaid
flowchart LR
    subgraph EDGE_NODE["Nodo Físico (Edge Embebido)"]
        ARD["Arduino Nano\n(DHT22, DS18B20, LCD, 3 LEDs, Ventilador PWM)"]
    end

    subgraph EDGE_GW["Gateway Local (PC / Edge Computing)"]
        BR["SerialMqttBridge\n(src/mqtt/bridge.py)\n+ SerialPortLease"]
        ML["DryingPredictor\n(Random Forest .pkl)"]
        DB[("SQLite WAL\ndata/experimentos.db")]
        REC["MqttTelemetryRecorder\n(src/mqtt/recorder.py)"]
        STR["App Web Streamlit\n(app.py :8501)"]
    end

    subgraph CLOUD["Broker Cloud (EMQX)"]
        EMQX(("EMQX Broker\ncafes.duckdns.org:443\nWSS / TLS"))
    end

    subgraph CLIENTS["Clientes Remotos / Simulación"]
        MOB["App Flutter\n(Android / Web / Desktop)"]
        VNODE["Nodos Virtuales\n(sim1..sim4)"]
    end

    ARD <-->|"USB Serial 9600 bps\n(TEL / REQ / ACK)"| BR
    BR -->|"Persistencia directa\n(si experimento activo)"| DB
    BR <-->|"WSS/TLS QoS 1\ntelemetria, estado, cmd, ack"| EMQX
    EMQX <-->|"WSS/TLS QoS 1"| STR
    EMQX <-->|"WSS/TLS QoS 1"| MOB
    EMQX -->|"telemetria"| REC
    REC -->|"INSERT OR IGNORE"| DB
    VNODE -->|"telemetria (simulado=true)"| EMQX
    STR <-->|"Lectura / Escritura"| DB
    STR -->|"Inferencia local"| ML
```

- **Capas y responsabilidades:**
  1. **Capa de percepción y actuación (`firmware/arduino_secado/arduino_secado.ino`):** Adquisición cada 2 s, control térmico autónomo con histéresis (`0,15 °C`) y alarma de sobretemperatura (`45,0 °C`), sin dependencia de Internet.
  2. **Capa de enlace y mediación (`src/hardware/serial_manager.py`, `src/hardware/port_lock.py`, `src/mqtt/bridge.py`):** Único proceso autorizado a abrir el puerto serial (`SerialPortLease`). Traduce tramas seriales (`TEL` o CSV legado) a JSON MQTT, correlaciona comandos `REQ,<wire_id>,<cmd>` con `request_id` UUID y persiste telemetría en SQLite.
  3. **Capa de mensajería y sincronización (`src/mqtt/` + EMQX):** Broker EMQX en `cafes.duckdns.org:443` (`wss://.../mqtt`, TLS con verificación de certificado). Desacopla productores de telemetría (puente físico y nodos virtuales `sim1..sim4`) de consumidores (Streamlit, Flutter, `recorder_cli`).
  4. **Capa de datos, analítica e inferencia (`src/persistence/`, `src/ml/`, `src/analysis/`):** Persistencia local transaccional en SQLite (`data/experimentos.db`), inferencia/reentrenamiento local del modelo Random Forest (`models/modelo_secado.pkl`) y cálculo de indicadores/estadística.
  5. **Capa de presentación multiplataforma (`app.py`, `src/ui/`, `mobile/secado_iot_app/`):** Interfaz web local en Streamlit (`:8501`) con gestión experimental completa e inferencia ML, y aplicación Flutter (Android/Web/Desktop) enfocada en telemetría en vivo, alertas y control remoto seguro.
- **Evaluación del término *Edge Computing*:** El término **sigue siendo técnicamente apropiado parcialmente, pero el sistema actual es más exactamente una arquitectura híbrida Edge–Cloud**. El sensado, el lazo cerrado de control térmico, el watchdog de seguridad, el parseo serial, la persistencia en SQLite y la inferencia del modelo Random Forest se ejecutan **localmente en el borde** (Arduino + PC Gateway) sin requerir la nube para inferir ni proteger el grano; sin embargo, la comunicación hacia las interfaces de usuario (Streamlit cuando `MQTT_STREAMLIT_ENABLED=true` y Flutter) depende actualmente de un **broker EMQX remoto en la nube** (`cafes.duckdns.org:443`), por lo que la operación remota y la telemetría distribuida sí dependen de conectividad a Internet. *(Verificado en `src/mqtt/config.py`, `src/services/monitoring.py`, `app.py` y `mobile/secado_iot_app/lib/core/config/app_config.dart`).*

---

### 2.4. Hardware y firmware

Análisis de `firmware/arduino_secado/arduino_secado.ino` (553 líneas) y `docs/firmware_protocol.md` (112 líneas):

- **Microcontrolador:** Arduino Nano (compilación verificada en docs para `arduino:avr:nano:cpu=atmega328old`, ATmega328P Old Bootloader; 17 462 bytes de flash [56 %] y 1318 bytes de RAM estática [64 %], `docs/firmware_protocol.md:98-108`).
- **Sensores, actuadores, pantalla, indicadores y pines (`arduino_secado.ino:20-43`):**

| Dispositivo | Pin / Bus | Configuración en firmware | Estado físico en el repositorio |
| :--- | :--- | :--- | :--- |
| Sensor ambiental `DHT22` (`#define DHT_SENSOR_TYPE DHT22`) | `D2` (`PIN_DHT = 2`) | Temperatura (`-10..80 °C`), humedad (`0..100 %`). | Requerido por firmware; comentario L4 señala verificar físicamente si es `DHT22` o `DHT21`. |
| Sonda de grano `DS18B20` (1-Wire) | `D3` (`PIN_ONEWIRE = 3`) | Resolución 10 bits (`setResolution(10)`), conversión asíncrona (`DS_CONVERSION_MS = 350 ms`), rango `-10..85 °C`. | Requerido por firmware; `docs/firmware_protocol.md:50` indica verificación pendiente de pull-up. |
| LED verde / rojo / amarillo | `D4` / `D5` / `D6` | Salidas digitales (`OUTPUT`). | Requerido por firmware; polaridad pendiente de verificación física. |
| Ventilador PWM | `D9` (`PIN_VENTILADOR = 9`) | `analogWrite(9, pwm)` (`0..255`). | Requerido por firmware; etapa de potencia pendiente de verificación física. |
| Relé de calefactor (`PIN_FOCO_RELE`) | `D8` (`PIN_FOCO_RELE = 8`) | **Deshabilitado por compilación:** `#define ENABLE_HEATER 0` (L21). `setHeater()` es no-op y reporta `foco=NA`. | Reservado en código; explícitamente desactivado hasta confirmar hardware y carga protegida (`L10-11`). |
| Display LCD 1602 I2C | `A4` (SDA), `A5` (SCL), dir. `0x27` | `LiquidCrystal_I2C(0x27, 16, 2)`, `Wire.setWireTimeout(3000UL, true)`. | Requerido por firmware; dirección I2C pendiente de confirmación física. |

- **Bibliotecas C++ (`arduino_secado.ino:13-18`):** `Arduino.h`, `Wire.h`, `DHT.h` (v1.4.7 en resultados), `OneWire.h` (v2.3.8), `DallasTemperature.h` (v4.0.6), `LiquidCrystal_I2C.h` (v1.1.2).
- **Adquisición, comunicación y formato de tramas (`arduino_secado.ino:31-32,245-268,518`):**
  - **Frecuencia de muestreo:** cada `2000 ms` (`SAMPLE_INTERVAL_MS = 2000UL`), no bloqueante mediante `millis()`.
  - **Velocidad serial:** `9600` baudios.
  - **Trama de telemetría actual (`emitTelemetry`, L245-268):**
    `TEL,<seq>,<tempAmbiente>,<humedadAmbiente>,<tempGrano>,<setpoint>,<modo>,<foco>,<vent>`
    (Ejemplo con `ENABLE_HEATER=0`: `foco` = `NA`). El puente Python también mantiene compatibilidad con el CSV legado de 3 campos (`t_amb,hum,t_grano`).
  - **Mensaje de arranque (`setup`, L534):** `SISTEMA,READY,MONITOREO,ACTUADORES_OFF` (arranca con telemetría apagada y salidas en estado seguro).
- **Comandos seriales y protocolo transaccional 1.1 (`arduino_secado.ino:313-507`):**
  - Buffer de entrada: `96` bytes (`commandBuffer[96]`); desbordamiento descarta la línea completa hasta `\n`/`\r` y emite `ERR:COMANDO_DEMASIADO_LARGO`.
  - Soporte de envoltura transaccional `REQ,<wire_id>,<comando>` (`wire_id` hasta 36 caracteres alfanuméricos/`_`/`-`), respondiendo `ACK:<msg>|request_id=<wire_id>` o `ERR:<msg>|request_id=<wire_id>`. Los errores espontáneos de sensores (`SENSOR_DHT`, `SENSOR_DS18B20`) o watchdog nunca heredan `request_id`.
  - Comandos soportados: `ESTADO`, `PARAR`/`P`, `MODO:MONITOREO`/`MODO:ANTES`, `MODO:CONTROL`/`MODO:DESPUES`/`MODO:DESPUÉS`/`I`, `SP:<10..50>`/`T:<10..50>`, `VENT:<0..255>` (solo en `MONITOREO`), `LED:VERDE|AMARILLO|ROJO|OFF` (solo en `MONITOREO`), `LCD:ON|OFF`, `D:<texto>` (muestra 16 caracteres por 10 s), y alias legados `V`, `A`, `R`, `1`, `2`, `0`.
- **Modos, control térmico y protecciones (`arduino_secado.ino:33-38,207-243,270-311`):**
  - **`MODE_MONITOREO`:** Mantiene `pwmVentiladorFijo` (por defecto `0`) y `SP` no altera actuadores.
  - **`MODE_CONTROL`:** Control con histéresis `HYSTERESIS_C = 0.15 °C` respecto a `setpoint` (inicial `30.0 °C`): si `tempGrano > setpoint + 0.15` $\rightarrow$ ventilador `255` (100 %); si `tempGrano < setpoint - 0.15` $\rightarrow$ ventilador `0` y LED verde; en banda muerta $\rightarrow$ LED amarillo. (El código de control afirma explícitamente en L227: *"El equipo actual solo tiene ventilador. No se afirma que pueda calentar."*).
  - **Seguridad:** Alarma crítica si `tempGrano >= 45.0 °C` (`MAX_SAFE_GRAIN_C = 45.0`) $\rightarrow$ apaga calefactor, fuerza ventilador a `255` y enciende LED rojo (`alarmOutputs`). Si `DHT22` o `DS18B20` fallan 3 veces consecutivas (o en lectura inicial), invalida sensores y apaga salidas (`safeOutputs`). Incluye `CONTROL_WATCHDOG_MS = 15000UL` y `HEATER_MIN_SWITCH_MS = 5000UL` (activos solo cuando `ENABLE_HEATER=1`).
- **Costo actual de componentes:** No existe documentación, tabla ni referencia de costos actualizada en el código fuente ni en `docs/` o `README.md` (búsqueda exhaustiva retornó 0 coincidencias). **Costo actual: pendiente de actualización.**

---

### 2.5. Procesamiento de datos y comunicación

Recorrido completo de los datos desde el sensor hasta las interfaces y la persistencia:

1. **Adquisición y emisión (`firmware/arduino_secado/arduino_secado.ino:245-311`):** Lectura de `DHT22` y conversión asíncrona de `DS18B20` cada 2 s; validación de `isnan` y rangos (`-10..80 °C`, `0..100 %`, `-10..85 °C`); emisión por USB serial a 9600 bps como `TEL,seq,t_amb,hum,t_grano,sp,modo,foco,vent`.
2. **Bloqueo y captura serial (`src/hardware/port_lock.py:15-57`, `src/hardware/serial_manager.py:164-254`):** `SerialPortLease` garantiza acceso exclusivo al puerto mediante bloqueo OS (`msvcrt.locking` en Windows, `fcntl.flock` en Linux/macOS) con archivo `.serial-<hash>.lock` en `data/`. `SerialManager.read_line()` decodifica UTF-8 ignorando bytes corruptos.
3. **Parseo y validación (`src/hardware/serial_manager.py:67-135`):** `parse_telemetry_frame()` soporta `TEL,...` (9 campos) y delega CSV legado de 3 campos a `parse_telemetry_line()`. Descarta tramas truncadas, no numéricas o fuera de rango físico lanzando `ValueError`.
4. **Puente Serial ↔ MQTT (`src/mqtt/bridge.py:40-316`):**
   - `SerialMqttBridge.run_once()` lee líneas, gestiona `SISTEMA`/`ESTADO`/`ACK`/`ERR` y, para telemetría válida, construye `TelemetryPayload` con timestamp UTC ISO-8601.
   - **Persistencia directa (`_persist`, L145):** si hay un experimento real activo asociado al puente, guarda la medición en SQLite *antes* de publicar en MQTT.
   - **Publicación MQTT (`_publish_telemetry`, L152):** publica en `secado/{node_id}/telemetria` (QoS 1, `retain=False`).
   - **Reconexión (`run_forever`, L155-177):** ante `SerialException`, `OSError` o `MqttConnectionError`, cierra el puerto, espera `reconnect_delay = 5.0 s` y reintenta.
5. **Distribución EMQX y contratos (`src/mqtt/topics.py`, `src/mqtt/messages.py`, `src/mqtt/client.py`):**
   - `MqttClient` opera sobre `wss://cafes.duckdns.org:443/mqtt` con TLS estricto (`ssl.CERT_REQUIRED`), keepalive `60 s` y reconexión automática con backoff (`1..60 s`) restaurando suscripciones en `_on_connect`.
   - `parse_telemetry_payload()` (`messages.py:85-133`) valida esquema JSON, tipos, `sequence >= 0`, formato ISO-8601 y rangos físicos.
6. **Almacenamiento e idempotencia (`src/mqtt/recorder.py`, `src/persistence/measurements.py`):**
   - `MqttTelemetryRecorder` suscribe `secado/+/telemetria`, valida origen y graba vía `MeasurementRepository.record()`, que genera `dedup_key` (`message:<id>`, `sequence:<seq>` o `timestamp:<ts>`) e inserta con `INSERT OR IGNORE` sobre `UNIQUE(experiment_id, dedup_key)`.
7. **Procesamiento en servicios e inferencia (`src/services/monitoring.py:28-64`):** `TelemetryProcessor.process()` ejecuta `DryingPredictor.predict()`, clasifica la etapa (`get_drying_stage_info`) y evalúa estado térmico (`evaluate_thermal_state`).
8. **Consumo en interfaces (`app.py`, `src/mqtt/streamlit_adapter.py`, `mobile/secado_iot_app/`):**
   - **Streamlit:** `@st.fragment(run_every=2)` sondea `StreamlitMqttSubscriber.poll()` cada 2 s, manteniendo buffer en memoria (`HISTORY_MAX_ROWS = 60`).
   - **Flutter:** `SecadoRepository` recibe mensajes por stream WSS, valida frescura (`15 s` para control, rechazo de mensajes retenidos o adelantados $> 5\text{ s}$) y mantiene buffers circulares en memoria (`300` lecturas por nodo, `200` eventos, `100` comandos).
9. **Cálculo de indicadores y variables derivadas (`src/analysis/indicators.py:85-138`):**
   - A partir de series en SQLite calcula duración (h), pérdida de masa (`(m_i - m_f) / m_i * 100`), MAE térmico ponderado por tiempo (`_weighted_mean`), % de tiempo en rango (`±0,15 °C`), promedios ponderados de humedad ambiental y temperatura de grano, energía estimada (kWh) y error predictivo (MAE y RMSE en horas). *Nota:* No implementa el cálculo de Déficit de Presión de Vapor (DPV).

---

### 2.6. Machine Learning y modelo predictivo

Análisis de `src/ml/model_manager.py` (331 líneas), `src/config.py:48-60` e inspección directa de `models/modelo_secado.pkl`:

- **Algoritmo y pipeline implementado (`_build_pipeline`, `model_manager.py:81-97`):**
  - `Pipeline` de Scikit-learn con dos pasos:
    1. `preprocessor`: `ColumnTransformer` que aplica `OneHotEncoder(categories=[DRYING_METHODS], handle_unknown='ignore')` sobre `'Metodo_Secado'` y `'passthrough'` (sin escalado/normalización) sobre `'Temp_Grano'`.
    2. `regressor`: `RandomForestRegressor(n_estimators=100, max_depth=12, random_state=42, n_jobs=1)`.
- **Variables predictoras y objetivo (`src/config.py:48-59`):**
  - **Predictoras (`FEATURE_COLUMNS`):** `['Metodo_Secado', 'Temp_Grano']` (2 variables: 1 categórica nominal con categorías `["Oven", "MW with Mixing", "MW without Mixing"]` y 1 numérica física).
  - **Variable objetivo (`TARGET_COLUMN`):** `'Tiempo_Restante_Horas'`.
  - *Nota de compatibilidad en `predict()` (`model_manager.py:248-295`):* Aunque acepta la firma heredada `predict(temp_amb, hum_amb, temp_grano)`, **ignora `temp_amb` y `hum_amb`**, tomando únicamente `temp_grano` y `metodo_secado` (por defecto `DEFAULT_DRYING_METHOD = "Oven"`).
- **División de datos, evaluación y persistencia (`model_manager.py:137-235`):**
  - **Estrategia principal (`train()` / `_evaluation()`):** Si existe columna `'Trial'` con `'Trial 3'`, separa por réplica: entrenamiento con `Trial 1` y `Trial 2`, validación/prueba con `Trial 3`. En ausencia de `'Trial'`, usa `train_test_split` aleatorio 80/20 con `random_state=42`. No ejecuta validación cruzada en el código actual.
  - **Entrenamiento futuro por lote (`train_from_labeled_runs()`, L200-234):** Preparado para datos reales etiquetados con `run_id`, usando `GroupShuffleSplit(n_splits=1, test_size=0.2, random_state=42)` por corrida para evitar fuga temporal.
  - **Métricas calculadas:** $R^2$ (`r2_score`) y $\text{MAE}$ en horas (`mean_absolute_error`).
  - **Persistencia y fallback (`load_or_train_predictor()`, L113-135, L314-331):** Carga `models/modelo_secado.pkl` con `joblib.load`. Si no existe, falla por corrupción o detecta `InconsistentVersionWarning` de Scikit-learn, intenta leer `data/dataset_secado_cafe.csv`; si no existe, intenta generarlo desde el Excel de Zenodo (`process_zenodo_dataset`); y si tampoco existe el Excel, genera datos sintéticos (`create_synthetic_dataset(n_samples=800)`).
- **Inspección directa del artefacto `models/modelo_secado.pkl`:**
  - Tipo: `sklearn.pipeline.Pipeline` (`['preprocessor', 'regressor']`), `RandomForestRegressor(n_estimators=100, max_depth=12, random_state=42)`, `feature_names_in_ = ['Metodo_Secado', 'Temp_Grano']`.
  - **Alerta técnica observada:** Al cargar el `.pkl` con `scikit-learn 1.7.2` (instalado en el sistema) se emite `InconsistentVersionWarning` porque el archivo fue serializado originalmente con `scikit-learn 1.9.1`. En ejecución real de `DryingPredictor.load()` (L120-121), esta advertencia dispara `RuntimeError` y fuerza el reentrenamiento local automático en `load_or_train_predictor()`.
- **Reglas heurísticas / complementarias (`model_manager.py:297-312`):**
  - `get_drying_stage_info(remaining_hours, grain_temp)` aplica reglas deterministas por umbral: alerta crítica si `grain_temp > 45.0 °C`; `Fase 1` si `> 30.0 h`; `Fase 2` si `> 10.0 h`; `Fase 3` si `≤ 10.0 h`.

---

### 2.7. Dataset y proceso ETL

En el repositorio coexisten **dos archivos CSV** con estructuras incompatibles y una tabla Excel fuente:

1. **Dataset activo (`data/dataset_secado_cafe.csv`) y ETL (`src/ml/prepare_zenodo_dataset.py`):**
   - **Procedencia acreditada:** Generado por `process_zenodo_excel()` a partir de `articulo/Table S1 - for reviewing purpose.xlsx`, correspondiente al dataset público experimental de Zenodo **DOI `10.5281/zenodo.16729583`** (Alfaifi & Mohamed, 2025, *"Drying coffee beans with an innovative microwave mixing system: Heat uniformity and drying kinetics"*).
   - **Transformaciones ETL (`prepare_zenodo_dataset.py:43-84`):** Lee el Excel saltando 13 filas (`skiprows=13`), extrae 3 réplicas (`Trial 1`, `Trial 2`, `Trial 3`) para 3 tratamientos (`MW with Mixing` cols 1–3, `MW without Mixing` cols 6–8, `Oven` cols 11–13), aplica submuestreo cada `60 s` (`t_sec % 60 == 0`), calcula `Tiempo_Transcurrido_Min` y deriva `Tiempo_Restante_Horas = max(0, (max_time_sec - t_sec) / 3600)` por tratamiento/réplica, elimina nulos y exporta a CSV.
   - **Inspección directa (`data/dataset_secado_cafe.csv`):**
     - Dimensiones: **3828 registros × 5 columnas**, **0 nulos**, **0 duplicados**.
     - Columnas y tipos: `Metodo_Secado` (`object`), `Trial` (`object`), `Tiempo_Transcurrido_Min` (`float64`), `Temp_Grano` (`float64`), `Tiempo_Restante_Horas` (`float64`).
     - Distribución por método: `Oven` (2523), `MW without Mixing` (918), `MW with Mixing` (387).
     - Distribución por réplica: `Trial 1` (1276), `Trial 2` (1276), `Trial 3` (1276).
     - Rangos: `Temp_Grano` $\in [20,6; 56,8]\text{ °C}$ (media $49,014\text{ °C}$); `Tiempo_Restante_Horas` $\in [0,0; 14,0]\text{ h}$ (media $5,333\text{ h}$).
     - **Cobertura de etapa final:** **3108 registros** con `Tiempo_Restante_Horas <= 10.0 h` (1036 en `Trial 3`) y **543 registros** con `<= 1.0 h`.
   - **Naturaleza:** **Datos procedentes de fuentes externas experimentales** (ensayos de laboratorio de Alfaifi & Mohamed en horno convectivo y microondas, no de patios/marquesinas solares de La Libertad).
2. **Dataset legado (`doc/dataset_secado_cafe.csv`):**
   - **Inspección directa:** **250 registros × 7 columnas** (`Lote`, `Hora_Secado`, `Temp_Ambiente_C`, `Humedad_Ambiente_Perc`, `Temp_Grano_C`, `Humedad_Grano_Perc`, `Tiempo_Restante_Horas`), 0 nulos, 0 duplicados, `Tiempo_Restante_Horas` $\in [0; 49]\text{ h}$ (media $24,5\text{ h}$), 55 filas $\le 10\text{ h}$.
   - **Naturaleza:** **Datos de procedencia no acreditada / sintéticos o de prueba**, no utilizados por `src/config.py` ni por `model_manager.py`.
3. **Riesgos metodológicos identificados en el dataset y modelado actual:**
   - **Desajuste de dominio físico:** El dataset de Zenodo proviene de secado en horno convectivo (`Oven`, máx. ~14 h) y microondas (`MW`, ~2–5 h) con temperaturas de grano hasta `56,8 °C` (media `49,0 °C`), distintas al secado solar/patio en La Libertad y por encima del umbral crítico local (`45,0 °C`).
   - **Dependencia temporal intra-ensayo:** Aunque `train()` separa por `Trial` (mitigando fuga entre réplicas), en `Oven` o `MW` usar únicamente `Temp_Grano` como predictor numérico puede capturar la curva térmica específica del ensayo de laboratorio más que la cinética de secado en campo.
   - **Inconsistencia documental interna:** `docs/fase7_auditoria.md:37` aún describe un *"dataset sintético local, con tres variables de entrada"*, lo cual ya fue superado en `src/ml/prepare_zenodo_dataset.py` y `src/ml/model_manager.py`.

---

### 2.8. Control térmico y perfiles regionales

Análisis de `src/config.py:67-79`, `src/ml/regional_drying.py:1-91` y `firmware/arduino_secado/arduino_secado.ino:33-38,207-243`:

- **Consignas y escalas (`src/config.py:67,77-79`, `regional_drying.py:23-45`):**
  - Escala prototipo (laboratorio, `is_prototype_scale=True`): base `23,0 °C` (`DEFAULT_IDEAL_TEMP`), acotada a `[20,0; 25,0] °C` (offset `-15 °C` respecto a `38,0 °C`).
  - Escala agroindustrial (campo, `is_prototype_scale=False`): base `38,0 °C`, acotada a `[35,0; 40,0] °C` (`AGRONOMIC_MIN_SAFE_TEMP = 35.0`, `AGRONOMIC_MAX_SAFE_TEMP = 40.0`).
  - Ajuste psicrométrico (`calculate_optimal_setpoint`): `+1,0 °C` si `hum_amb > 75 %`, `-1,0 °C` si `hum_amb < 50 %`, `0,0 °C` en rango intermedio.
  - Umbral crítico de sobrecalentamiento: `45,0 °C` (`CRITICAL_GRAIN_OVERHEAT_THRESHOLD` / `MAX_SAFE_GRAIN_C`).
- **Discrepancia entre control del Gateway (`regional_drying.py`) y control del Firmware (`arduino_secado.ino`):**
  - **`regional_drying.py:53-91` (`evaluate_thermal_state`):** Evalúa bandas simétricas de `|error|` alrededor de `ideal_temp`: `≤ 0,8 °C` $\rightarrow$ `VERDE` / PWM `0`; `(0,8; 2,2] °C` $\rightarrow$ `AMARILLO` / PWM `153` (60 %); `> 2,2 °C` $\rightarrow$ `ROJO` / PWM `255` (100 %).
  - **`arduino_secado.ino:228-242` (`applyControl` en `MODE_CONTROL`):** Implementa histéresis de `HYSTERESIS_C = 0.15 °C`: si `tempGrano > setpoint + 0.15` $\rightarrow$ ventilador `255`; si `tempGrano < setpoint - 0.15` $\rightarrow$ ventilador `0` y LED verde; dentro de `[setpoint - 0.15, setpoint + 0.15]` $\rightarrow$ LED amarillo (sin modificar PWM previo). Además `ENABLE_HEATER = 0` desactiva todo control de relé/calefacción.
- **Perfiles regionales:** **No existen perfiles regionales ni un perfil específico para La Libertad en el código actual.** El archivo `src/ml/regional_drying.py` ya no contiene diccionarios o perfiles por región del Perú; únicamente implementa las funciones agronómicas SCA/Cenicafé descritas. *(Verificado mediante lectura completa de `src/ml/regional_drying.py:1-91`).*
- **Cálculo de DPV:** No está implementado en `src/ml/regional_drying.py` ni en `src/analysis/indicators.py`.

---

### 2.9. Aplicación web

Análisis de `app.py`, `src/ui/` y `src/mqtt/streamlit_adapter.py`:

- **Framework y ejecución:** **Streamlit** (`>=1.30.0`), ejecutado localmente (`iniciar_web.bat` / `streamlit run app.py`, puerto por defecto `8501`).
- **Estructura de navegación (`app.py:229-231, 845-853`):**
  - La barra lateral (`st.sidebar.radio`) expone **4 vistas activas**:
    1. *Dashboard general* (`render_dashboard`, L300): métricas en vivo (`@st.fragment(run_every=2)`), estado de conexión MQTT, origen (físico vs. simulado), alerta térmica (`> 45 °C`), gráficos Altair (`build_temperature_chart`, `build_humidity_chart`) y tabla de últimas 10 lecturas.
    2. *Gestión de experimentos* (`render_experiments`, L436): creación de corridas (`cafe`/`cacao`, `antes`/`despues`, `pair_id`, pesos/humedad inicial y final), inicio/pausa/reanudación/finalización con espera de ACK correlacionado del Arduino (corridas reales) y exportación CSV (`registro_experimentos_secado.csv`).
    3. *Control de hardware* (`render_hardware`, L590): selección de modo (`MONITOREO`/`CONTROL`), envío de consigna manual o sugerida por `calculate_optimal_setpoint`, slider/botones de ventilador (`0..255`), control de LCD (`ON`/`OFF`, texto `D:...`), LEDs manuales y parada de emergencia (`PARAR`).
    4. *IA y diagnóstico* (`render_diagnostics`, L792): métricas del modelo (`R²`, `MAE`), origen del dataset, reentrenamiento manual (`predictor.train()`), simulador de inferencia rápida y estado de dependencias/conexión.
  - *Discrepancia interna en `app.py`:* Las funciones `render_history()` (L684-709) y `render_comparison()` (L711-790, con exportación CSV/Excel/PDF/PNG y pruebas estadísticas) están implementadas y referenciadas en el despacho final (L850-851) y en `README.md:119-120`, pero **no aparecen en las opciones del `st.sidebar.radio` (`app.py:229-231`)**, por lo que son inaccesibles desde el menú lateral actual. Asimismo, `src/ui/components.py` conserva funciones heredadas no importadas por `app.py`.
- **Conectividad:** Soporta operación con broker EMQX (`MQTT_STREAMLIT_ENABLED=true`), lanzamiento del proceso puente desde la barra lateral (`BridgeProcessManager`), o **Modo demostración** local (datos simulados marcados como `simulado=True`).

---

### 2.10. Aplicación móvil

Análisis de `mobile/secado_iot_app/` (`pubspec.yaml`, `lib/`, `android/`, `test/`, `docs/lab11_mobile.md`, `docs/evidencias/lab11/resultados.md`):

- **Tecnología y versiones (`pubspec.yaml:1-22`):** **Flutter** (Dart SDK `>=3.5.0 <4.0.0`), `mqtt_client: ^10.14.0`, `flutter_secure_storage: ^9.2.4`, `uuid: ^4.5.1`, `flutter_localizations`, `flutter_lints: ^5.0.0`. Versión de la app: `1.1.0+2` (`pe.edu.unt.secado_iot_app`).
- **Plataformas soportadas:** Android (`minSdk` 24, `targetSdk` 36, Gradle + `MainActivity.kt`), Web (`web/index.html`, `platform_mqtt_client_web.dart`, script `iniciar_movil_edge.bat`) y Desktop Windows/Linux (`platform_mqtt_client_io.dart`, script `iniciar_movil_windows.bat`).
- **Arquitectura interna:** Patrón reactivo con `ChangeNotifier` y `ListenableBuilder` sin dependencias de gestión de estado externas, organizado en `core/` (`app_config.dart`, `command_policy.dart`, `credentials.dart`, `app_theme.dart`), `data/` (`models/`, `mqtt/`, `repositories/secado_repository.dart`), `features/` y `shared/`.
- **Pantallas y navegación (`lib/main.dart:101-116`):** **6 pantallas** accesibles desde la navegación:
  1. `DashboardScreen` (*Vista General*)
  2. `NodesScreen` (*Gestión de Nodos IoT* — lista fija: `secador_01`, `sim1..sim4`, `secador_02..secador_05` en `app_config.dart:15-27`)
  3. `MonitoringScreen` (*Monitoreo en Vivo* — gráficas de temperatura/humedad/consigna con corte ante huecos $> 15\text{ s}$)
  4. `ControlScreen` (*Control de Hardware* — lista blanca `MODO:MONITOREO`, `MODO:CONTROL`, `SP:10..50`, `VENT:0..255`, `ESTADO`, `PARAR`; confirmación humana y timeout de 12 s)
  5. `AlertsScreen` (*Alertas y Registro*)
  6. `SettingsScreen` (*Configuración MQTT* — credenciales en `SecureCredentialStore`, sin exponer secretos)
- **Persistencia y alcance funcional:** Conserva en memoria hasta 300 lecturas por nodo, 200 eventos y 100 comandos (`app_config.dart:28-29`). **No posee persistencia SQLite ni inferencia Random Forest.**
- **Discrepancias documentación vs. código en `mobile/`:**
  1. `docs/lab11_mobile.md:54` menciona *«cinco pantallas»*, pero `lib/main.dart:101-108` implementa **6 pantallas** (incluye `NodesScreen`).
  2. `docs/lab11_mobile.md:96` indica que el control exige compilar con `MQTT_ACL_VERIFIED=true`, pero `lib/main.dart:28` pasa `aclVerified: true` de forma fija al instanciar `SecadoRepository`.
- **Nivel de madurez:** Aplicación funcional e integrada a nivel de protocolo MQTT/WSS y pruebas automatizadas (44 pruebas unitarias/widget/WSS loopback pasan según `resultados.md:6`, APK debug compilado), pero **no validada en dispositivo físico Android ni contra ACL reales de EMQX** (`resultados.md:18-19`).

---

### 2.11. Inventario de funcionalidades

| ID | Funcionalidad | Componente responsable | Archivos / funciones clave | Entradas / Salidas | Estado de implementación | Relevancia científica |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **F01** | Adquisición ambiental y de grano cada 2 s | Firmware Arduino | `arduino_secado.ino` (`startSensorSample`, `finishSensorConversion`) | DHT22, DS18B20 $\rightarrow$ trama `TEL,...` serial | **Implementada en código** (sin prueba física reciente en Nano) | Base instrumental ($I1, I2, I3$). |
| **F02** | Control térmico automático por histéresis (`0,15 °C`) y seguridad (`45 °C`) | Firmware Arduino | `arduino_secado.ino` (`applyControl`, `alarmOutputs`, `safeOutputs`) | `tempGrano`, `setpoint` $\rightarrow$ PWM ventilador, LEDs, `ENABLE_HEATER=0` | **Implementada en código** (solo enfriamiento; relé desactivado) | Intervención experimental $X$ (`MODO:CONTROL`). |
| **F03** | Puente Serial ↔ MQTT con correlación transaccional `REQ`/`ACK` | Gateway Python | `src/mqtt/bridge.py` (`SerialMqttBridge`), `src/hardware/port_lock.py` | Serial USB $\leftrightarrow$ EMQX WSS (`telemetria`, `cmd`, `ack`, `estado`) | **Implementada en código** (probada con `FakeSerial` y harness C++) | Trazabilidad de comandos e integridad de corridas reales. |
| **F04** | Predicción de tiempo restante con Random Forest (Zenodo) | Módulo ML Gateway | `src/ml/model_manager.py` (`DryingPredictor`, `load_or_train_predictor`), `prepare_zenodo_dataset.py` | `Metodo_Secado`, `Temp_Grano` $\rightarrow$ `Tiempo_Restante_Horas` + etapa | **Implementada en código** (alerta de versión `sklearn` en `.pkl`) | Núcleo predictivo; requiere validar validez externa. |
| **F05** | Consigna psicrométrica SCA/Cenicafé | Módulo Control ML | `src/ml/regional_drying.py` (`calculate_optimal_setpoint`, `evaluate_thermal_state`) | `temp_amb`, `hum_amb`, `is_prototype_scale` $\rightarrow$ setpoint °C | **Implementada en código** (sin perfiles regionales) | Ajuste adaptativo de consigna. |
| **F06** | Gestión de corridas `ANTES`/`DESPUÉS` e idempotencia SQLite | Persistencia | `src/persistence/` (`ExperimentManager`, `MeasurementRepository`, `HistoryRepository`) | Metadata corrida + telemetría $\rightarrow$ `data/experimentos.db` | **Implementada en código** (triggers inmutabilidad, WAL) | Soporte del diseño experimental pareado por `pair_id`. |
| **F07** | Cálculo de indicadores y pruebas estadísticas | Análisis | `src/analysis/` (`indicators.py`, `statistics.py`, `reports.py`) | Series SQLite $\rightarrow$ duración, merma, MAE térmico, $t$/Wilcoxon, PDF/Excel | **Implementada en código** (parcialmente inaccesible desde menú lateral de `app.py`) | Automatización del análisis estadístico del artículo. |
| **F08** | Monitoreo, control y diagnóstico web | App Web Streamlit | `app.py` (`render_dashboard`, `render_experiments`, `render_hardware`, `render_diagnostics`) | MQTT/SQLite/ML $\rightarrow$ interfaz `:8501` | **Implementada en código** (2 vistas definidas fuera del menú lateral) | Interfaz de operación e investigación local. |
| **F09** | Monitoreo y control remoto móvil/web | App Flutter | `mobile/secado_iot_app/lib/` (`SecadoRepository`, 6 pantallas) | EMQX WSS $\rightarrow$ UI Android/Web/Desktop | **Implementada en código** (sin validación en teléfono real ni ACL broker) | Extensión multiplataforma IoT. |
| **F10** | Nodos virtuales y modo demostración | Simulación | `src/mqtt/virtual_nodes.py`, `app.py` (`demo_reading`) | Generador sintético $\rightarrow$ telemetría `simulado=true` | **Simulada / experimental** | Pruebas de interfaz sin hardware. |
| **F11** | Control de calefactor / relé en `D8` | Firmware Arduino | `arduino_secado.ino` (`ENABLE_HEATER=0`, `setHeater`) | `PIN_FOCO_RELE = 8` | **Planificada / deshabilitada** | Pendiente para secado activo controlado. |

---

### 2.12. Pruebas y mecanismos de validación existentes

No se ejecutaron pruebas durante esta fase. El inventario estático del código y los resultados históricos documentados muestran:

- **Suite Python (`tests/`, 9 archivos, 63 funciones `def test_` verificadas en código):**
  - `tests/test_hardware.py` (**6** pruebas): parseo CSV/TEL y rechazo de ruido/rangos inválidos.
  - `tests/test_firmware_protocol.py` (**2** pruebas): compilación/ejecución de `tests/firmware_stubs/harness.cpp` con stubs de Arduino (`Arduino.h`, `DHT.h`, `DallasTemperature.h`, `LiquidCrystal_I2C.h`, `OneWire.h`) validando el manejador real del sketch y correlación `REQ`/`ACK`.
  - `tests/test_ml.py` (**5** pruebas): dataset sintético, entrenamiento, inferencia, etapas y consistencia de `DryingPredictor`.
  - `tests/test_temp_control.py` (**6** pruebas): cálculo de consigna psicrométrica y bandas de `evaluate_thermal_state`.
  - `tests/test_mqtt.py` (**27** pruebas): tópicos, contratos JSON, `SerialMqttBridge`, lista blanca de comandos, deduplicación de `request_id`, rechazo de `retain`, correlación con `FakeSerial` y nodos virtuales.
  - `tests/test_persistence.py` (**6** pruebas): ciclo de vida de experimentos SQLite, triggers de inmutabilidad, deduplicación, separación `real`/`simulado` y recuperación.
  - `tests/test_analysis.py` (**5** pruebas): indicadores experimentales, intervalos irregulares, comparaciones pareadas por `pair_id`, pruebas estadísticas y exportadores.
  - `tests/test_ui_charts.py` (**5** pruebas): gráficos Altair y tabla de telemetría.
  - `tests/test_streamlit_confirmation.py` (**1** prueba): `AppTest` de Streamlit verificando que el inicio de corrida real exige ACK correlacionado.
- **Suite Flutter (`mobile/secado_iot_app/test/` y `integration_test/`):**
  - `repository_test.dart` (**18** pruebas), `telemetry_test.dart` (**6** pruebas), `widget_test.dart` (**5** pruebas), `wss_transport_test.dart` (**4** pruebas usando certificados fixture en `test/fixtures/`) $\rightarrow$ **33** bloques `test`/`testWidgets` en archivos raíz de `test/` (en `resultados.md:6` se reportan **44** casos ejecutados incluyendo subcasos/grupos).
  - `integration_test/app_test.dart`: preparado para arranque Android, **no ejecutado** por ausencia de dispositivo/emulador.
- **Resultados históricos documentados (`docs/evidencias/lab11/resultados.md`, `docs/lab11_mobile.md`, `docs/fase7_auditoria.md`):**
  - Documentan ejecución previa exitosa (2026-11-10) de `pytest` (**64 passed** en esa revisión; actualmente se cuentan 63 `def test_` en `tests/test_*.py`), `flutter test` (**44 passed**), `flutter analyze` (0 incidencias en copia ASCII), compilación de APK debug y compilación de firmware con `arduino-cli`.
  - Todos los documentos aclaran explícitamente que **no sustituyen pruebas físicas con sensores/actuadores ni ensayos de campo con lotes de café**.

---

### 2.13. Tecnologías y dependencias

| Tecnología / Biblioteca | Versión declarada / observada | Propósito | Componente | Archivo acreditante | Estado de uso |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Python** | 3.11+ (doc) / 3.13.7 (entorno) | Lenguaje principal del Gateway, ML, análisis y web | Backend / Web | `README.md`, `src/` | Utilizada |
| **Streamlit** | `>=1.30.0` | Interfaz web local (`:8501`) | App Web | `requirements.txt:1`, `app.py` | Utilizada |
| **pySerial** | `>=3.5` | Comunicación USB Serial con Arduino | Gateway Hardware | `requirements.txt:2`, `src/hardware/serial_manager.py` | Utilizada |
| **paho-mqtt** | `>=2.0.0` | Cliente MQTT/WSS hacia EMQX | Mensajería | `requirements.txt:8`, `src/mqtt/client.py` | Utilizada |
| **pandas / numpy** | `>=1.5.0` / `>=1.23.0` | ETL, manipulación tabular y cálculo numérico | ML / Análisis / UI | `requirements.txt:3-4`, `src/ml/`, `src/analysis/` | Utilizada |
| **scikit-learn / joblib** | `>=1.2.0` (`.pkl` en `1.9.1`, entorno `1.7.2`) / `>=1.2.0` | `RandomForestRegressor`, `OneHotEncoder`, serialización | ML | `requirements.txt:5-6`, `src/ml/model_manager.py` | Utilizada (alerta de versión en `.pkl`) |
| **scipy** | `>=1.10.0` | Pruebas Shapiro-Wilk, $t$-Student, Welch, Wilcoxon, Mann-Whitney | Análisis estadístico | `requirements.txt:9`, `src/analysis/statistics.py` | Utilizada |
| **openpyxl / reportlab / matplotlib** | `>=3.1.0` / `>=4.0.0` / `>=3.7.0` | Exportación Excel, PDF y gráficos PNG | Reportes | `requirements.txt:10-12`, `src/analysis/reports.py` | Utilizada en `reports.py` (acceso UI oculto en `app.py`) |
| **pytest** | `>=7.0.0` | Pruebas automatizadas Python | QA | `requirements.txt:7`, `tests/` | Utilizada |
| **SQLite3** | Estándar Python (WAL) | Persistencia experimental local | Persistencia | `src/persistence/database.py` | Utilizada |
| **C++ / Arduino AVR** | AVR core 1.8.8 (`resultados.md`) | Firmware embebido en Arduino Nano | Hardware/Firmware | `firmware/arduino_secado/arduino_secado.ino` | Utilizada |
| **DHT / OneWire / DallasTemperature / LiquidCrystal_I2C** | 1.4.7 / 2.3.8 / 4.0.6 / 1.1.2 (`resultados.md`) | Drivers de sensores y LCD I2C | Firmware | `arduino_secado.ino:15-18` | Utilizada |
| **Flutter / Dart** | 3.47.9 / 3.13.7 (`>=3.5.0 <4.0.0`) | App multiplataforma (Android/Web/Desktop) | App Móvil | `mobile/secado_iot_app/pubspec.yaml` | Utilizada |
| **mqtt_client / flutter_secure_storage / uuid** | `^10.14.0` / `^9.2.4` / `^4.5.1` | Cliente WSS MQTT 3.1.1, almacenamiento seguro y UUID | App Móvil | `mobile/secado_iot_app/pubspec.yaml:12-14` | Utilizada |
| **EMQX (Broker Cloud)** | MQTT 3.1.1 sobre WSS (`:443`) | Broker remoto de telemetría y comandos | Infraestructura | `.env.example`, `src/mqtt/config.py` | Utilizada (ACL pendiente) |

*Nota:* `openpyxl` también es requerido por `pandas.read_excel` en `src/ml/prepare_zenodo_dataset.py:44`.

---

### 2.14. Flujos de funcionamiento

```mermaid
sequenceDiagram
    participant U as Usuario (Streamlit / Flutter)
    participant B as EMQX Broker (WSS :443)
    participant G as SerialMqttBridge (Python)
    participant A as Arduino Nano (Firmware 1.1)
    participant DB as SQLite (experimentos.db)

    Note over A: Arranque: MONITOREO, actuadores OFF
    G->>A: Conecta USB Serial (9600) + MODO:MONITOREO
    loop Cada 2 segundos
        A->>G: TEL,seq,t_amb,hum,t_grano,sp,modo,NA,vent
        G->>DB: Guarda medición (si hay corrida real activa)
        G->>B: Publica secado/secador_01/telemetria (QoS 1)
        B-->>U: Entrega telemetría en vivo
    end
    U->>B: Publica secado/secador_01/cmd {"command":"MODO:CONTROL","request_id":"uuid"}
    B->>G: Reenvía cmd (verifica no-retain y whitelist)
    G-->>B: Publica ack (source="bridge", phase="forwarded")
    G->>A: Envía REQ,<wire_id>,MODO:CONTROL
    A-->>G: ACK:MODO_CONTROL_APLICADO|request_id=<wire_id>
    G-->>B: Publica ack (source="firmware", correlated=true, phase="applied")
    B-->>U: Confirmación correlacionada
```

- **Inicio y configuración:** El usuario configura `.env` (a partir de `.env.example`) y arranca Streamlit (`iniciar_web.bat`) o el puente CLI (`python -m src.mqtt.bridge_cli`). Al iniciar `app.py`, `ExperimentManager.recover_interrupted_runs()` marca como interrumpidas las corridas que quedaron abiertas tras un cierre abrupto.
- **Inferencia predictiva:** En Streamlit (`app.py:379`), cada lectura válida pasa por `DryingPredictor.predict()`, obteniendo horas restantes estimadas y clasificación de etapa (`get_drying_stage_info`) de forma 100 % local.
- **Gestión de errores y desconexiones:** El firmware resiste fallos transitorios de sensores hasta 3 lecturas antes de pasar a `safeOutputs()`, aplica timeout I2C (`3000 ms`) y descarta comandos seriales mayores de 96 bytes. El puente Python reintenta conexión serial/MQTT cada `5 s` y usa `SerialPortLease` para evitar colisión de procesos en el puerto COM/USB. La app móvil se desconecta automáticamente al pasar a segundo plano en Android (no así en Web) y revoca el control de sesión al desconectarse.

---

### 2.15. Limitaciones técnicas y nivel de madurez

1. **Ausencia de validación física y de campo:** Ni el firmware 1.1 ni los actuadores han sido probados físicamente en campo con lotes reales de café; los datos experimentales disponibles en `data/dataset_secado_cafe.csv` provienen de ensayos externos en horno y microondas (Zenodo), no de secado solar en La Libertad.
2. **Solo capacidad de enfriamiento activo:** `ENABLE_HEATER = 0` mantiene deshabilitado el relé de calefacción (`D8`), por lo que el prototipo únicamente enfría mediante ventilador PWM.
3. **Incompatibilidad de versión en `models/modelo_secado.pkl`:** Serializado con `scikit-learn 1.9.1` frente a `1.7.2` en el entorno inspeccionado, lo que provoca reentrenamiento automático en tiempo de ejecución.
4. **Desajuste de escala térmica:** El sistema opera por defecto en escala de demostración (`23,0 °C`, `-15 °C` respecto a `38,0 °C` real) y carece de perfiles regionales específicos (incluyendo La Libertad).
5. **ACL de producción en EMQX no instaladas/verificadas:** Según `docs/lab11_mobile.md:96,124`, el control móvil depende de reglas administrativas pendientes en el broker; además `main.dart:28` fija `aclVerified: true` en código.
6. **Inconsistencias internas entre código y documentación:**
   - `app.py` implementa `render_history` y `render_comparison`, pero las omite en el selector lateral `st.sidebar.radio`.
   - `docs/fase7_auditoria.md` aún refiere a un dataset sintético de 3 entradas, desactualizado respecto a `prepare_zenodo_dataset.py`.
   - `docs/lab11_mobile.md` describe 5 pantallas en Flutter cuando `main.dart` tiene 6, y menciona un flag de compilación que está fijado en `true` en `main.dart`.
   - Coexisten `data/dataset_secado_cafe.csv` (3828 filas, Zenodo) y `doc/dataset_secado_cafe.csv` (250 filas, legado sin trazabilidad).
7. **Falta de información de costos actualizada:** No existe registro en el código ni en la documentación técnica del costo vigente del prototipo.

---

### 2.16. Evidencias de relevancia científica

| Eje científico / tecnológico | Aporte implementado verificable en el código | Requisito pendiente para consolidar contribución científica |
| :--- | :--- | :--- |
| **Arquitectura IoT híbrida Edge–Cloud** | Separación estricta de responsabilidades: puente exclusivo `SerialMqttBridge` con bloqueo OS (`SerialPortLease`), protocolo transaccional `REQ`/`ACK` y broker EMQX WSS/TLS (`cafes.duckdns.org:443`). | Validar latencia, estabilidad y autorización ACL en red real de campo. |
| **Computación en el borde (*Edge Computing*)** | Inferencia ML (`DryingPredictor`), control térmico autónomo con histéresis (`0,15 °C`), alarma crítica (`45 °C`) y persistencia SQLite WAL operan localmente sin depender de la nube. | Medir desempeño y consumo de recursos en hardware de campo (p. ej. Raspberry Pi o portátil rural). |
| **Machine Learning trazable** | Migración a dataset experimental público reproducible (Zenodo DOI `10.5281/zenodo.16729583`, 3828 registros, cobertura de etapa final $\le 10\text{ h}$) y soporte futuro por lotes (`GroupShuffleSplit` por `run_id`). | Reentrenar/evaluar con lotes reales de secado en La Libertad (actualmente el dataset es de horno/microondas y usa solo `Metodo_Secado` y `Temp_Grano`). |
| **Integración multiplataforma** | Coexistencia de app web local (Streamlit) y app móvil/web (Flutter) consumiendo el mismo contrato MQTT/WSS con validación estricta de frescura y correlación de comandos. | Ejecutar `integration_test` en dispositivo Android real y validar usabilidad con productores. |
| **Rigor experimental automatizado** | Modelo de datos SQLite para diseño pareado `ANTES`/`DESPUÉS` (`pair_id`), inmutabilidad de fase/origen por triggers y cálculo reproducible de indicadores y pruebas estadísticas (`t`, Welch, Wilcoxon, Shapiro-Wilk). | Ejecutar ensayos reales en campo (actualmente las mediciones reales de lotes son 0). |

---

### 2.17. Matriz de trazabilidad técnica

| Hallazgo | Archivo y ubicación | Símbolo / Parámetro | Clasificación de evidencia |
| :--- | :--- | :--- | :--- |
| Pines y desactivación de calefactor | `firmware/arduino_secado/arduino_secado.ino:20-38` | `ENABLE_HEATER 0`, `PIN_DHT=2`, `PIN_ONEWIRE=3`, `PIN_VENTILADOR=9`, `MAX_SAFE_GRAIN_C=45.0` | Verificada mediante código fuente |
| Protocolo transaccional `REQ`/`ACK` | `firmware/arduino_secado/arduino_secado.ino:459-485`, `src/mqtt/bridge.py:182-285` | `processSerialCommand`, `_on_command`, `_publish_serial_ack` | Verificada mediante código fuente |
| Bloqueo exclusivo de puerto serial | `src/hardware/port_lock.py:15-57` | `SerialPortLease`, `msvcrt.locking` / `fcntl.flock` | Verificada mediante código fuente |
| Configuración EMQX WSS/TLS | `.env.example:3-12`, `src/mqtt/client.py:148-150`, `mobile/.../app_config.dart:3-6` | `cafes.duckdns.org:443/mqtt`, `ssl.CERT_REQUIRED` | Verificada mediante archivos de configuración y código |
| Esquema SQLite y triggers | `src/persistence/schema.py:16-99` | `experimentos`, `mediciones`, `eventos`, `prevent_started_phase_change` | Verificada mediante código fuente |
| Pipeline ML y features vigentes | `src/config.py:48-60`, `src/ml/model_manager.py:81-97` | `FEATURE_COLUMNS=['Metodo_Secado', 'Temp_Grano']`, `RF_N_ESTIMATORS=100`, `RF_MAX_DEPTH=12` | Verificada mediante código fuente |
| Artefacto `.pkl` y versión sklearn | `models/modelo_secado.pkl` | `Pipeline`, `RandomForestRegressor`, sklearn `1.9.1` vs `1.7.2` | Verificada mediante inspección directa de datos |
| ETL y origen Zenodo del dataset | `src/ml/prepare_zenodo_dataset.py:1-91`, `data/dataset_secado_cafe.csv` | `process_zenodo_excel`, 3828 filas × 5 cols, DOI `10.5281/zenodo.16729583` | Verificada mediante código fuente e inspección directa de datos |
| Dataset legado en `doc/` | `doc/dataset_secado_cafe.csv` | 250 filas × 7 cols (`Lote`, `Hora_Secado`, ...) | Verificada mediante inspección directa de datos |
| Ausencia de perfiles regionales | `src/ml/regional_drying.py:1-91` | `calculate_optimal_setpoint`, `evaluate_thermal_state` | Verificada mediante código fuente |
| Vistas ocultas en Streamlit | `app.py:229-231, 684-790, 845-853` | `render_history`, `render_comparison` ausentes en `st.sidebar.radio` | Verificada mediante código fuente |
| App Flutter (6 pantallas y `aclVerified`) | `mobile/secado_iot_app/lib/main.dart:28, 101-116` | `SecadoApp`, `SecadoHome`, `aclVerified: true` | Verificada mediante código fuente |
| Resultados previos de pruebas | `docs/evidencias/lab11/resultados.md:1-22`, `docs/fase7_auditoria.md` | 64 pytest, 44 flutter test, APK debug, Nano HEX | Documentada, pero no comprobada mediante ejecución |
| Costo actual del hardware | Todo el repositorio | Búsqueda de referencias de costos = 0 resultados | No verificable con los archivos disponibles |

---

### 2.18. Información pendiente de verificar

1. **Ejecución controlada actual de pruebas y métricas reales del modelo:** Ejecutar (cuando se autorice en fases posteriores) `pytest`, `flutter test` y la evaluación exacta ($R^2$, $\text{MAE}$, $\text{RMSE}$, error en $\le 10\text{ h}$) del modelo actual sobre `data/dataset_secado_cafe.csv` con la versión vigente de `scikit-learn`.
2. **Estado físico real del prototipo:** Confirmar en el hardware armado si el sensor es DHT22 o DHT21, dirección I2C del LCD, resistencia pull-up del DS18B20, presencia/uso del relé o MOSFET y carga conectada.
3. **Costo actualizado de materiales:** Cotizar o confirmar si los S/ 111,70 del artículo original siguen vigentes o cambiaron.
4. **Decisión sobre alcance de producto agrícola y vistas UI:** Confirmar si el artículo actualizado se mantendrá enfocado en **café** o incorporará **cacao**, y si `render_history`/`render_comparison` deben reactivarse en el menú de `app.py`.
5. **Estado administrativo de EMQX y validación en Android:** Confirmar instalación real de reglas ACL en `cafes.duckdns.org` y ejecución de la app móvil en un dispositivo Android físico.
6. **Ejecución de corridas reales en campo:** Confirmar si existen datos en `data/experimentos.db` (actualmente no versionada en el repositorio) o si la validación en fincas continúa pendiente.

---

### 2.19. Conclusiones de la fase

El análisis integral de `Arduino-Proyecto` evidencia que el sistema ha evolucionado sustancialmente respecto a un prototipo monolítico serial+Streamlit hacia una **plataforma IoT híbrida Edge–Cloud** compuesta por: (1) un firmware Arduino Nano con protocolo transaccional `REQ`/`ACK`, lazo de enfriamiento por histéresis (`0,15 °C`) y protección térmica (`45,0 °C`, `ENABLE_HEATER=0`); (2) un puente exclusivo Serial↔EMQX (`WSS/TLS`) con bloqueo de puerto a nivel de sistema operativo; (3) una base de datos SQLite en modo WAL diseñada para ensayos pareados `ANTES`/`DESPUÉS` con inmutabilidad garantizada; (4) un módulo de análisis estadístico reproducible; (5) un pipeline Random Forest actualizado sobre **3828 registros experimentales públicos de Zenodo** (DOI `10.5281/zenodo.16729583`) con cobertura de la etapa final ($\le 10\text{ h}$); y (6) una aplicación multiplataforma en **Flutter** (Android/Web/Desktop) junto a la aplicación web en **Streamlit**.

Al mismo tiempo, el diagnóstico técnico acredita que el sistema se encuentra en un **nivel de madurez de prototipo integrado y probado por software**, pero **sin validación física en campo ni con lotes reales de café**: el modelo actual predice únicamente con `Metodo_Secado` y `Temp_Grano` sobre ensayos externos de horno/microondas, el módulo `regional_drying.py` ya no contiene perfiles regionales (tampoco de La Libertad), el control térmico opera a escala de demostración sin calefactor habilitado, y las ACL de producción en EMQX aún requieren verificación administrativa. Estos hallazgos constituyen la base técnica verificable para ejecutar la comparación formal con el artículo original en la Fase 03.

---

## FASE 03 — Análisis comparativo y brechas de actualización

> **Nota metodológica:** Esta fase contrasta sistemáticamente el contenido del manuscrito original (`ARTICULO_FASE3.docx`, diagnosticado en la **Fase 01**) con el estado técnico real del repositorio (`Arduino-Proyecto`, analizado en la **Fase 02**). No se modifica el documento Word ni el código fuente, no se ejecutan pruebas ni entrenamientos, y no se reutilizan métricas históricas cuya vigencia dependa de datos o modelos ya sustituidos. Cada brecha recibe un identificador único (`BRECHA-001` a `BRECHA-025`) trazado en `3.17`.

---

### 3.1. Resumen de cambios significativos

El contraste entre `ARTICULO_FASE3.docx` y el repositorio actual evidencia una transformación profunda en **cinco ejes estructurales**:

1. **Arquitectura Edge-only $\rightarrow$ Arquitectura híbrida Edge–Cloud:** El artículo describe un enlace serial directo Arduino $\rightarrow$ PC Gateway $\rightarrow$ Streamlit local sin servidores remotos (`P35`, `P47`). El sistema actual interpone un puente exclusivo `SerialMqttBridge` con bloqueo de puerto (`SerialPortLease`), protocolo transaccional `REQ`/`ACK` y comunicación **MQTT sobre WebSockets seguros (`wss://cafes.duckdns.org:443/mqtt`)** a través de un broker **EMQX** en la nube, alimentando tanto a Streamlit como a una nueva aplicación **Flutter** multiplataforma. La inferencia ML, el control térmico autónomo y la persistencia SQLite permanecen en el borde.
2. **Dataset anónimo de 800 registros $\rightarrow$ Dataset público Zenodo de 3828 registros:** El manuscrito original reporta 800 registros de procedencia sin acreditar (`[INDICAR FUENTE DEL DATASET]`, `P15`, `P60`). El proyecto actual integra un ETL reproducible (`src/ml/prepare_zenodo_dataset.py`) sobre `articulo/Table S1 - for reviewing purpose.xlsx` (Zenodo **DOI `10.5281/zenodo.16729583`**, Alfaifi & Mohamed, 2025), generando `data/dataset_secado_cafe.csv` (**3828 filas × 5 columnas**, con cobertura de etapa final $\le 10\text{ h}$), aunque proveniente de ensayos de laboratorio en **horno convectivo y microondas**, no de secado solar en La Libertad.
3. **Modelo predictivo de 3 variables ambientales $\rightarrow$ Modelo de 2 variables (`Metodo_Secado`, `Temp_Grano`):** El artículo entrena Random Forest con humedad relativa ambiente ($I2$), temperatura del grano ($I3$) y temperatura ambiente ($I1$), evaluado con split 80/20 y CV de 5 pliegues (`P47`, `P101`). El código actual (`src/config.py:48`, `src/ml/model_manager.py:81-97`) entrena con `OneHotEncoder(Metodo_Secado)` + `Temp_Grano` sin escalado numérico y evalúa separando por réplica (`Trial 1 y 2` vs. `Trial 3`).
4. **Control térmico y perfiles regionales:** El artículo describe bandas de `0,8 °C` y `2,2 °C` (`Tabla 2`), umbral crítico de `40 °C` (`P50`) y 7 perfiles regionales en `regional_drying.py` con La Libertad pendiente (`P87`). Actualmente el firmware (`arduino_secado.ino`) aplica histéresis de `0,15 °C`, protección crítica a `45,0 °C`, `ENABLE_HEATER=0` (solo enfriamiento) y consigna inicial `30,0 °C` (mientras `config.py` mantiene `23,0 °C` demo), y `regional_drying.py` **ya no contiene perfiles regionales** sino reglas psicrométricas SCA/Cenicafé.
5. **Persistencia experimental y plataforma móvil:** El artículo carece de base de datos estructurada para ensayos y solo contempla Streamlit (`:8501`). El sistema actual incorpora **SQLite WAL** (`data/experimentos.db`) para corridas pareadas `ANTES`/`DESPUÉS` (`pair_id`), cálculo estadístico automatizado (`src/analysis/`), nodos virtuales (`sim1..sim4`) y una **aplicación Flutter** (`mobile/secado_iot_app/`) de 6 pantallas, además de 63 pruebas `pytest` (frente a 14 reportadas) y 33 bloques de prueba en Dart.

---

### 3.2. Matriz comparativa general

| ID | Elemento | Descripción original (`ARTICULO_FASE3.docx`) | Estado actual (Repositorio) | Diferencia identificada | Evidencia verificable | Secciones afectadas | Impacto científico | Acción recomendada | Prioridad |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `BRECHA-001` | **Arquitectura del sistema** | 3 capas locales (*Clean Architecture*): Arduino $\rightarrow$ Gateway Python $\rightarrow$ Streamlit `:8501`, sin servidores remotos (`P35`, `P47`, `Fig. 1`). | Arquitectura híbrida Edge–Cloud: Arduino $\leftrightarrow$ `SerialMqttBridge` (`SerialPortLease`) $\leftrightarrow$ EMQX (`WSS :443`) $\leftrightarrow$ Streamlit / Flutter + SQLite local. | Se añade broker EMQX en la nube, protocolo `REQ`/`ACK`, SQLite, nodos virtuales y app móvil. | `src/mqtt/bridge.py`, `src/mqtt/client.py`, `.env.example`, `mobile/` | Resumen, Mat. y Mét., Fig. 1, Conclusiones | Alto (redefine el modelo de despliegue) | **Actualizar** | Crítica |
| `BRECHA-002` | **Computación en el borde y conectividad** | Afirma operación local completa sin nube ni dependencia de conectividad (`P35`, `P47`). | Control térmico, inferencia RF y SQLite son locales (Edge), pero la telemetría/control vía EMQX hacia Streamlit/Flutter requiere Internet. | Ya no es 100 % independiente de Internet en la capa de visualización remota. | `src/mqtt/config.py`, `app.py`, `app_config.dart:3-6` | Resumen, Mat. y Mét., Discusión, Conclusiones | Alto (veracidad técnica) | **Reformular** | Crítica |
| `BRECHA-003` | **Hardware y discrepancia `Fig. 2`** | Arduino Nano, DHT22 (`D2`), DS18B20 (`D3`), LCD I2C (`A4/A5`), 3 LEDs (`D4-D6`), ventilador PWM (`D9`), MOSFET 15 A (`Tabla 1`). `Fig. 2` muestra relé azul y bombilla. | Firmware conserva pines y declara `PIN_FOCO_RELE = 8` con `ENABLE_HEATER = 0`; `docs/firmware_protocol.md:49-52` lista verificaciones físicas pendientes (DHT22 vs DHT21, pull-up, potencia). | Persiste falta de acreditación física del relé/MOSFET y bombilla de `Fig. 2`; calefactor deshabilitado por código. | `arduino_secado.ino:4,20-29`, `docs/firmware_protocol.md:4-6,49-52` | Mat. y Mét. (*Hardware*), `Tabla 1`, `Fig. 2` | Alto (coherencia hardware–texto) | **Validar antes de modificar** | Alta |
| `BRECHA-004` | **Firmware y protocolo serial** | Trama CSV de 3 campos (`28.5,65.0,26.2`) cada 2 s a 9600 bps (`P46`). | Trama `TEL,seq,t_amb,hum,t_grano,sp,modo,foco,vent` (9 campos, `foco=NA`) + compatibilidad CSV legado + envoltura transaccional `REQ,<wire_id>,<cmd>` / `ACK\|request_id=...`. | Evolución a protocolo transaccional bidireccional con correlación y manejo de desbordamiento (`96 B`). | `arduino_secado.ino:245-268,459-507`, `docs/firmware_protocol.md:30-89` | Mat. y Mét. (*Software*) | Medio | **Actualizar** | Alta |
| `BRECHA-005` | **Protocolo MQTT y Broker EMQX** | No existen en el artículo original. | MQTT 3.1.1 sobre WSS/TLS (`cafes.duckdns.org:443/mqtt`), QoS 1, 5 sufijos de tópico (`telemetria`, `estado`, `cmd`, `ack`, `test`), ACL documentadas pero pendientes en broker. | Nuevo subsistema de mensajería segura y desacoplada no contemplado en el manuscrito. | `src/mqtt/topics.py`, `messages.py`, `docs/emqx_operador.md`, `docs/lab11_mobile.md:96` | Mat. y Mét., Limitaciones | Alto | **Incorporar** | Alta |
| `BRECHA-006` | **Servicios en la nube** | Se declara explícitamente «sin servidores en la nube» (`P47`). | Broker EMQX alojado en `cafes.duckdns.org:443` actúa como intermediario cloud para clientes remotos. | Contradicción directa con la afirmación «sin servidores en la nube». | `.env.example:3-7`, `app_config.dart:3-6` | Mat. y Mét., Conclusiones | Alto | **Reformular** | Crítica |
| `BRECHA-007` | **Control térmico y consignas** | Umbral diseño `35 °C`, alerta `38 °C`, crítico `40 °C`; bandas `0,8 °C` y `2,2 °C` (`Tabla 2`); demo `-15 °C` (`23 °C`). | `arduino_secado.ino`: histéresis `0,15 °C`, crítico `45,0 °C`, consigna inicial `30,0 °C`, `ENABLE_HEATER=0` (solo enfría). `config.py`: `23,0 °C` demo, bandas `0,8`/`2,2 °C` (solo en `regional_drying.py`), crítico `45,0 °C`. | Desacople entre lógica de bandas del gateway (`0,8/2,2 °C`) y control real del firmware (`0,15 °C` + solo ventilador); cambio de crítico `40` $\rightarrow$ `45 °C`. | `arduino_secado.ino:36-38,228-242`, `src/config.py:67-79`, `src/ml/regional_drying.py:53-91` | Mat. y Mét. (*Control térmico*), `Tabla 2` | Crítico (parámetros de seguridad y operación) | **Actualizar** | Crítica |
| `BRECHA-008` | **Perfiles regionales** | `regional_drying.py` tiene perfiles para 7 regiones del Perú; falta La Libertad (`P87`, `P132`). | `src/ml/regional_drying.py` ya no contiene perfiles regionales ni La Libertad; solo funciones SCA/Cenicafé. | El módulo cambió completamente de propósito; la afirmación sobre 7 regiones es falsa en el código actual. | `src/ml/regional_drying.py:1-91` | Resultados, Limitaciones, Conclusiones | Alto | **Eliminar** / **Reformular** | Crítica |
| `BRECHA-009` | **Aplicación web (Streamlit)** | Muestra métricas, cambios T/HR, tiempo restante y alerta `> 38 °C` (`P35`, `P47`, `P77`). | 4 vistas activas en menú (`Dashboard`, `Experimentos`, `Control`, `IA y diagnóstico`) + 2 implementadas pero ocultas (`render_history`, `render_comparison`); alerta `> 45 °C`; lanza `BridgeProcessManager`. | Nuevas capacidades experimentales y de diagnóstico; inconsistencia interna por vistas ocultas. | `app.py:229-231,300-853`, `src/services/bridge_process.py` | Mat. y Mét., Resultados | Medio | **Actualizar** | Alta |
| `BRECHA-010` | **Aplicación móvil (Flutter)** | No existe en el artículo original. | App Flutter v1.1.0+2 (6 pantallas, Android/Web/Desktop, MQTT/WSS, confirmación `REQ`/`ACK`), sin SQLite/ML, `aclVerified: true` fijo, sin prueba en teléfono real. | Nuevo cliente multiplataforma no documentado en el artículo. | `mobile/secado_iot_app/pubspec.yaml`, `lib/main.dart`, `docs/lab11_mobile.md` | Mat. y Mét., Resultados, Limitaciones | Alto | **Incorporar** | Alta |
| `BRECHA-011` | **Persistencia de datos y gestión experimental** | No se describe base de datos ni gestor de corridas en software. | SQLite WAL (`data/experimentos.db`) con `experimentos`, `mediciones`, `eventos`, triggers de inmutabilidad, deduplicación y corridas `ANTES`/`DESPUÉS` (`pair_id`). | Soporte software completo para el diseño $O_1-X-O_2$ (aunque sin datos de campo aún). | `src/persistence/schema.py:16-99`, `experiments.py`, `measurements.py` | Mat. y Mét., Resultados | Alto | **Incorporar** | Alta |
| `BRECHA-012` | **Dataset y procedencia** | 800 registros en `dataset_secado_cafe.csv` con `[INDICAR FUENTE DEL DATASET]` (`P15`, `P60`, `Tabla 4`). | `data/dataset_secado_cafe.csv`: **3828 registros × 5 cols** de Zenodo DOI `10.5281/zenodo.16729583` (`Table S1`, horno y microondas). Persiste `doc/dataset_secado_cafe.csv` (250 filas, legado). | Fuente acreditada externamente, pero el dominio físico (horno/MW) difiere del secado solar en La Libertad. | `src/ml/prepare_zenodo_dataset.py`, `data/dataset_secado_cafe.csv`, `doc/dataset_secado_cafe.csv` | Resumen, Intro, Mat. y Mét., Resultados, `Tabla 4` | Crítico (validez externa y trazabilidad) | **Actualizar** | Crítica |
| `BRECHA-013` | **Proceso ETL** | Base de 14 columnas, selección de variables compatibles con sensores y 3 campos de prueba (`[VERIFICAR DATO]`, `P15`, `P60`). | `prepare_zenodo_dataset.py` lee `Table S1` (`skiprows=13`), extrae 3 métodos × 3 `Trials`, submuestrea cada 60 s y calcula `Tiempo_Restante_Horas`. | El ETL actual es completamente distinto, trazable y reproducible en código, pero con 5 columnas resultantes. | `src/ml/prepare_zenodo_dataset.py:23-84` | Resumen, Intro (OE2), Mat. y Mét., Resultados | Crítico (afecta OE2) | **Actualizar** | Crítica |
| `BRECHA-014` | **Variables predictoras y DPV** | Entradas del modelo: HR ambiente ($I2$), T grano ($I3$) y T ambiente ($I1$); cálculo de DPV (`P47`, `P68-71`). | `FEATURE_COLUMNS = ['Metodo_Secado', 'Temp_Grano']`. `predict()` ignora `temp_amb` y `hum_amb`. No existe cálculo de DPV en el código. | Cambio total de predictores; DHT22 ya no alimenta al modelo ML (solo monitoreo y setpoint). | `src/config.py:48`, `src/ml/model_manager.py:248-295`, `src/analysis/indicators.py` | Mat. y Mét., Resultados (`Fig. 4`) | Crítico | **Actualizar** | Crítica |
| `BRECHA-015` | **Variable objetivo y cobertura de etapa final** | `Tiempo_Restante_Horas` (`8,80–48,00 h`), con **0 registros** $\le 10\text{ h}$ en prueba (`Tabla 4`, `Tabla 6`). | `Tiempo_Restante_Horas` (`0,0–14,0 h`), con **3108 registros** $\le 10\text{ h}$ (1036 en `Trial 3`). | Se resuelve la ausencia de datos en etapa final, pero el horizonte máximo cae de 48 h a 14 h (horno/MW). | `data/dataset_secado_cafe.csv` (inspección Fase 02) | Resultados (`Tabla 4`, `Tabla 6`), Limitaciones | Crítico | **Actualizar** | Crítica |
| `BRECHA-016` | **Modelo ML, entrenamiento y evaluación** | RF (100 árboles, prof. 12), split 80/20 (640/160), CV 5 pliegues, comparación con regresión lineal (`P47`, `P101`). | `Pipeline` (`OneHotEncoder` + `RF(100, 12, 42)`), split por réplica (`Trial 1-2` vs `Trial 3`). Sin CV ni regresión lineal en el código; `.pkl` en `sklearn 1.9.1` vs `1.7.2`. | Cambia la estrategia de split; desaparecen CV y regresión lineal del pipeline; hay incompatibilidad de versión en `.pkl`. | `src/ml/model_manager.py:81-198`, `models/modelo_secado.pkl` | Mat. y Mét., Resultados (`Tabla 5`, `Tabla 7`) | Crítico | **Actualizar** / **Validar antes de modificar** | Crítica |
| `BRECHA-017` | **Pruebas automatizadas** | 14 de 14 pruebas `pytest` aprobadas (`P87`, `P127`). | 63 `def test_` en `tests/test_*.py` (incluye stubs C++ `harness.cpp`) + 33 bloques en Flutter (`44` reportados en `resultados.md`). | Crecimiento sustancial de cobertura de pruebas unitarias y de integración simulada. | `tests/test_*.py`, `mobile/.../test/`, `docs/evidencias/lab11/resultados.md` | Resultados (*Estado del prototipo*) | Medio | **Actualizar** / **Validar antes de modificar** | Alta |
| `BRECHA-018` | **Indicadores de investigación (`I1–I9`)** | Define $I1$–$I9$ (`Tabla 3`), incluyendo DPV ($I4$) y campo ($I7$–$I9$). | `indicators.py` calcula duración, pérdida de masa, MAE térmico, % en rango (`0,15 °C` vs `0,8 °C` en `docs/analysis_protocol.md`), energía estimada y MAE/RMSE predictivo. Sin DPV ($I4$) ni higrómetro de granos ($I7$). | Faltan $I4$ (DPV) e $I7$ (humedad final independiente); existen nuevos indicadores de estabilidad térmica y energía en código. | `src/analysis/indicators.py:11-138`, `docs/analysis_protocol.md:12` | Mat. y Mét. (`Tabla 3`), Resultados | Alto | **Actualizar** | Alta |
| `BRECHA-019` | **Resultados experimentales y métricas ML** | $R^2=0,90$, $\text{MAE}=2,02\text{ h}$, $\text{RMSE}=2,54\text{ h}$, importancia 56,8/28,9/14,4 %, Wilcoxon $p=0,012$, Shapiro $p=0,795$. | Métricas antiguas corresponden al dataset/variables anteriores; no hay métricas recalculadas vigentes documentadas sobre Zenodo ni mediciones de lotes reales. | Todas las métricas ML y gráficos (`Fig. 3–5`, `Tablas 4–7`) están **obsoletos** respecto al modelo/dataset actual. | `src/ml/model_manager.py`, `data/dataset_secado_cafe.csv` | Resumen, Resultados, Conclusiones | Crítico (integridad científica) | **Validar antes de modificar** (recalcular en Fase 04) | Crítica |
| `BRECHA-020` | **Limitaciones declaradas** | Dataset sin fuente, 0 datos $\le 10\text{ h}$, sin campo ($I7$–$I9$), consigna demo, falta perfil La Libertad (`P132`). | Resueltos: fuente Zenodo y datos $\le 10\text{ h}$. Persisten: sin campo, consigna demo, sin perfil La Libertad, `ENABLE_HEATER=0`. Nuevos: dominio horno/MW vs solar, `sklearn` mismatch, ACL EMQX pendientes. | El cuadro de limitaciones debe reescribirse para reflejar con honestidad los avances y nuevas brechas. | `docs/fase7_auditoria.md`, `docs/lab11_mobile.md`, `src/ml/` | Resultados (*Limitaciones*), Conclusiones | Alto | **Actualizar** | Alta |
| `BRECHA-021` | **Costos del prototipo** | S/ 111,70 cotizados en Trujillo (`P15`, `Tabla 1`, `P135`). | Sin evidencia de costos en el repositorio actual (búsqueda = 0 coincidencias). | No se puede verificar si el costo sigue siendo S/ 111,70 (especialmente si cambió sensor DHT o relé/MOSFET). | Búsqueda en todo el repo (Fase 02) | Resumen, `Tabla 1`, Conclusiones | Medio | **Validar antes de modificar** (conservar como histórico si no se recotiza) | Media |
| `BRECHA-022` | **Alcance agrícola (café vs. cacao)** | Exclusivamente café (*Coffea arabica* L.), salvo metadato oculto `core.xml` («café y cacao»). | UI (`app.py`), SQLite (`GrainType`) y Flutter (`main.dart`) permiten seleccionar `cafe` y `cacao`; modelo ML y límites térmicos son solo de café. | Riesgo de inconsistencia si no se delimita explícitamente que el experimento y ML se enfocan en café. | `src/persistence/models.py:8-10`, `app.py:491`, `main.dart:39` | Título, Intro, Mat. y Mét. | Medio | **Conservar** enfoque en café (mencionando extensibilidad de BD/UI si aplica) | Media |
| `BRECHA-023` | **Nodos virtuales y simulación** | No mencionados en el artículo. | `VirtualNodePublisher` (`sim1..sim4`), `demo_reading()` y simulador de inferencia en Streamlit. | Herramientas útiles de verificación que deben distinguirse tajantemente de datos experimentales reales. | `src/mqtt/virtual_nodes.py`, `app.py:173-186,831` | Mat. y Mét., Limitaciones | Medio | **Incorporar** (delimitando su rol no experimental) | Media |
| `BRECHA-024` | **Desfase bibliográfico y etiquetas pendientes** | 11+ marcadores `[VERIFICAR ...]` / `[INDICAR ...]` y desfase de citas desde `[17]` hasta `[30]` (incluye `⁽³¹⁾` inexistente). | La fuente Zenodo ya está identificada (`Alfaifi & Mohamed, 2025`, DOI `10.5281/zenodo.16729583`), pero el resto de citas/etiquetas requiere limpieza integral. | Errores editoriales graves en manuscrito original que impiden su publicación sin corrección. | `ARTICULO_FASE3.docx` (`P15`–`P170`), `src/config.py:57` | Todo el artículo y Referencias | Crítico | **Actualizar** | Crítica |
| `BRECHA-025` | **Formato editorial Ingeniare** | `ARTICULO_FASE3.docx` está en 1 columna, Calibri 12 pt, sin encabezados, citas mixtas `(n)` y `⁽ⁿ⁾` (`1.9`). | No aplica al código; requiere adecuación editorial al formato de la revista *Ingeniare*. | Afecta cumplimiento formal de envío a revista (sin alterar la plantilla oficial). | `ARTICULO_FASE3.docx` (XML, Fase 01 §1.9) | Todo el documento | Medio | **Validar antes de modificar** | Media |

---

### 3.3. Evaluación del título y alcance

- **Título original:** *«Sistema IoT de bajo costo con Machine Learning en el borde para la predicción del tiempo de secado de café en la región La Libertad, Perú»* (`P0`).
- **Análisis de vigencia:**
  - *«Sistema IoT de bajo costo»*: Sigue siendo pertinente por el diseño con Arduino Nano y software libre, aunque el costo de S/ 111,70 requiere confirmación o delimitación histórica (`BRECHA-021`).
  - *«con Machine Learning en el borde»*: Válido para el componente de inferencia (Random Forest corre localmente en el Gateway), aunque debe precisarse en el texto que el monitoreo remoto usa una arquitectura híbrida **Edge–Cloud** vía EMQX.
  - *«para la predicción del tiempo de secado de café»*: Sigue siendo el núcleo real del modelo ML. Aunque `app.py`, SQLite y Flutter permiten seleccionar `cacao`, **no existen datos de entrenamiento, validación ni parámetros agronómicos de cacao en el código**. Ampliar el artículo al cacao sin evidencia científica sería metodológicamente inválido.
  - *«en la región La Libertad, Perú»*: **Elemento más frágil del título.** Actualmente no existe ningún perfil regional de La Libertad en `regional_drying.py`, el dataset activo es de laboratorio externo (Zenodo: horno/microondas) y no se han ejecutado corridas de campo en fincas de La Libertad. Si se conserva la mención geográfica, debe enmarcarse claramente en el texto como el **contexto de aplicación y diseño experimental previsto**, no como población ya validada empíricamente.
- **Dictamen:** Es **justificable conservar el título original** (criterio provisional en café) si se precisa en Resumen, Introducción y Metodología que el sistema está diseñado/orientado para La Libertad con evaluación preliminar en laboratorio y datos públicos. Alternativamente, si se busca mayor precisión técnica frente a la arquitectura actual y la ausencia de validación en finca, se proponen hasta 3 alternativas:

| Opción | Título propuesto (ES / EN) | Ventajas | Limitaciones |
| :--- | :--- | :--- | :--- |
| **Alt. 1** *(Recomendada si se enfatiza arquitectura y alcance real)* | **ES:** *Sistema IoT híbrido Edge–Cloud con Machine Learning para la predicción del tiempo de secado de café: diseño e implementación preliminar orientada a La Libertad, Perú*<br>**EN:** *Hybrid Edge–Cloud IoT system with Machine Learning for predicting coffee drying time: design and preliminary implementation oriented to La Libertad, Peru* | Refleja fielmente la arquitectura EMQX + borde y acota honestamente el nivel de madurez («orientada a La Libertad») sin prometer validación en campo inexistente. | Título ligeramente más extenso; cambia «bajo costo» salvo que se reintegre. |
| **Alt. 2** *(Conservadora, ajuste mínimo)* | **ES:** *Sistema IoT de bajo costo con arquitectura Edge–Cloud y Machine Learning para la predicción del tiempo de secado de café en La Libertad, Perú*<br>**EN:** *Low-cost IoT system with Edge–Cloud architecture and Machine Learning for predicting coffee drying time in La Libertad, Peru* | Mantiene casi intacta la identidad original e incorpora la evolución arquitectónica Edge–Cloud. | Mantiene «de bajo costo» (requiere actualizar o datar S/ 111,70) y «en La Libertad» pese a falta de ensayos locales. |
| **Alt. 3** *(Neutra geográficamente)* | **ES:** *Arquitectura IoT Edge–Cloud con Random Forest para el monitoreo térmico y predicción del tiempo de secado de café*<br>**EN:** *Edge–Cloud IoT architecture with Random Forest for thermal monitoring and prediction of coffee drying time* | Elimina el riesgo de sobreprometer validación regional en La Libertad y especifica el algoritmo y doble función (control térmico + predicción). | Pierde el anclaje territorial con La Libertad, relevante para la motivación socioeconómica del artículo. |

---

### 3.4. Evaluación de los objetivos de investigación

| Objetivo original (`P30`–`P31`) | Correspondencia con software actual | Evidencias técnicas disponibles | Evidencias experimentales disponibles | Limitaciones y cambios relevantes | Estado de cumplimiento | Necesidad de reformulación |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **OG:** *Desarrollar un sistema de monitoreo IoT integrado con un modelo de regresión de Machine Learning para predecir el tiempo de secado del café en la región La Libertad, Perú.* | Alta en el plano de ingeniería (sistema IoT completo + ML integrado en gateway). | Arquitectura Edge–Cloud operativa en código, protocolo `REQ`/`ACK`, SQLite, Streamlit, Flutter, `DryingPredictor`. | Ninguna en lotes reales de café en La Libertad; pruebas internas en laboratorio y simuladores. | El hardware solo enfría (`ENABLE_HEATER=0`), no hay perfil de La Libertad y el dataset es de horno/MW. | **Parcialmente sustentado** *(Cumplimiento técnico alto; cumplimiento científico en campo no demostrado)* | Conservar el OG; delimitar en el alcance que la fase actual cubre desarrollo e integración preliminar. |
| **OE1:** *Implementar el nodo IoT y la aplicación de monitoreo de las variables ambientales y de la temperatura del grano de café.* | Muy alta: supera lo original al incorporar protocolo `TEL`/`REQ`/`ACK`, puente EMQX, Streamlit y app Flutter. | `arduino_secado.ino`, `serial_manager.py`, `bridge.py`, `app.py`, `mobile/secado_iot_app/`, 63 tests Python + 33 bloques Dart. | Solo compilación documentada y pruebas sobre stubs/fakes (`harness.cpp`, `FakeSerial`). Sin evidencia física de sensores ni pruebas en finca. | Faltan confirmaciones físicas (`DHT22` vs `DHT21`, LCD, potencia ventilador) y ACL EMQX. | **Parcialmente sustentado** *(Implementado en código, pendiente validación física)* | **Ampliar/Actualizar** para reflejar el ecosistema MQTT + móvil, sin afirmar validación física aún. |
| **OE2:** *Seleccionar, revisar y transformar mediante ETL los registros y campos compatibles con las mediciones del sistema físico, documentando su procedencia.* | Cambió radicalmente: el ETL actual (`prepare_zenodo_dataset.py`) procesa `Table S1` de Zenodo (DOI `10.5281/zenodo.16729583`) en 5 columnas (`Metodo_Secado`, `Temp_Grano`, etc.). | Código ETL reproducible (`prepare_zenodo_dataset.py`), Excel fuente en `articulo/`, CSV resultante de 3828 filas. | El dataset proviene de ensayos experimentales publicados en Zenodo (Alfaifi & Mohamed, 2025). | **Brecha crítica:** El ETL selecciona `Metodo_Secado` y `Temp_Grano` (horno/MW), **descartando** temperatura y humedad ambiente del DHT22; no representa secado solar de La Libertad. | **Parcialmente sustentado** *(Procedencia y ETL documentados, pero dominio físico distinto y sin variables ambientales)* | **Reformular** para reflejar la trazabilidad del dataset Zenodo y explicitar la compatibilidad parcial con el nodo físico (solo `Temp_Grano`). |
| **OE3:** *Evaluar la capacidad del modelo Random Forest para predecir el tiempo restante de secado del café mediante $R^2$ y MAE, y establecer los requisitos de validación en campo.* | El módulo `model_manager.py` implementa entrenamiento, carga y cálculo de $R^2$ y MAE. | `DryingPredictor` (`train`, `_evaluation`, `train_from_labeled_runs`), `data/dataset_secado_cafe.csv` con cobertura $\le 10\text{ h}$. | **No disponible actualmente para la versión vigente:** las métricas del artículo ($R^2=0,90$, $\text{MAE}=2,02\text{ h}$) pertenecen al dataset/modelo anterior. Además `.pkl` presenta desfase de `sklearn` (`1.9.1` vs `1.7.2`). | Falta reevaluar el modelo actual sobre `Trial 3` y diseñar validación en campo acorde a las variables reales disponibles. | **Pendiente de validación** *(Código listo, métricas vigentes aún no ejecutadas en este proceso)* | Conservar enfoque; actualizar métricas tras ejecución controlada en Fase 04. |

---

### 3.5. Cambios en la arquitectura tecnológica

La arquitectura original (`P35`, `Figura 1`) era puramente local en 3 capas lineales. La arquitectura actual es **híbrida Edge–Cloud orientada a eventos**, analizada componente por componente:

- **Componentes que permanecen en el Borde (Edge Local):**
  - **Nodo Arduino Nano (`arduino_secado.ino`):** Adquisición cada 2 s, control térmico autónomo en `MODE_CONTROL` con histéresis `0,15 °C`, protección crítica a `45,0 °C` y watchdog (si `ENABLE_HEATER=1`). **Totalmente independiente de Internet.**
  - **Gateway Python local (`SerialMqttBridge` + `SerialPortLease`):** Bloqueo exclusivo del puerto USB serial (`msvcrt`/`fcntl`) para evitar colisiones con Streamlit; traducción `TEL` $\leftrightarrow$ JSON; correlación transaccional `REQ,<wire_id>,<cmd>` $\leftrightarrow$ `ACK|request_id=...` (hasta 256 entradas, TTL 30 s).
  - **Persistencia local (`SQLite WAL`, `data/experimentos.db`):** Almacenamiento directo desde el puente (si hay corrida activa) o vía `MqttTelemetryRecorder`, con tablas `experimentos`, `mediciones`, `eventos` e idempotencia (`INSERT OR IGNORE`).
  - **Inferencia local (`DryingPredictor`, `TelemetryProcessor`):** El modelo Random Forest (`models/modelo_secado.pkl`) se carga y ejecuta **localmente en el PC Gateway** dentro de `app.py` / `monitoring.py`, sin enviar datos a la nube para inferencia.
  - **Módulos de análisis (`src/analysis/`):** Cálculo local reproducible de indicadores y pruebas estadísticas sobre SQLite.
- **Componentes remotos / dependientes de conectividad (Cloud):**
  - **Broker EMQX (`cafes.duckdns.org:443`, `/mqtt`):** Transporte MQTT 3.1.1 sobre WebSockets seguros (`WSS`) con verificación TLS estricta (`ssl.CERT_REQUIRED`). Enruta `telemetria`, `estado` (retenido), `cmd` (no retenido, QoS 1), `ack` y `test`.
  - **Clientes consumidores:** **Streamlit** (`app.py`, cuando `MQTT_STREAMLIT_ENABLED=true`) y **Flutter** (`mobile/secado_iot_app/`, Android/Web/Desktop) reciben telemetría y envían comandos a través de EMQX.
  - **Nodos virtuales (`VirtualNodePublisher`, `sim1..sim4`):** Publican telemetría sintética (`simulado=true`) directamente a EMQX para demostración y pruebas.
- **Impacto en afirmaciones sobre pérdida de conectividad:**
  - *Se mantiene:* El nodo físico conserva la medición local (LCD/LEDs), el control térmico autónomo y las protecciones de seguridad ante caída de red; el gateway conserva la persistencia en SQLite si el puente está conectado por USB.
  - *Debe reformularse:* Ya **no** es cierto que toda la plataforma opere «sin servidores en la nube» (`P47`), ni que Streamlit/Flutter operen remotamente sin Internet cuando utilizan EMQX (salvo el *Modo demostración* local en Streamlit).
- **Elementos necesarios para la nueva Figura 1:** Debe mostrar dos zonas claramente delimitadas: **(1) Edge Local** (Arduino Nano $\leftrightarrow$ USB Serial `TEL`/`REQ`/`ACK` $\leftrightarrow$ `SerialMqttBridge` + `SerialPortLease` $\rightarrow$ SQLite WAL, junto con `DryingPredictor` y Streamlit `:8501`) y **(2) Cloud / Clientes Remotos** (`EMQX Broker WSS/TLS :443`, `MqttTelemetryRecorder`, `Nodos Virtuales sim1..sim4` y `App Flutter` Android/Web/Desktop).

---

### 3.6. Cambios en hardware y firmware

| Aspecto | Artículo original (`P40`–`P54`, `Tablas 1–2`) | Firmware y configuración actuales | Diagnóstico y acción |
| :--- | :--- | :--- | :--- |
| **Microcontrolador y pines** | Arduboard Nano CH340G; DHT22 (`D2`), DS18B20 (`D3`, pull-up 4,7 kΩ), LEDs V/R/A (`D4/D5/D6`), LCD I2C (`A4/A5`), ventilador PWM (`D9`). | Mismo mapeo en `arduino_secado.ino:23-29`. Añade `PIN_FOCO_RELE = 8` (reservado). `docs/firmware_protocol.md:49-52` señala pendiente verificar físicamente DHT22 vs DHT21, dirección LCD `0x27` y pull-up. | Conservar mapeo, anotando `PIN_FOCO_RELE = 8` reservado y las verificaciones físicas pendientes. |
| **Etapa de potencia y `Fig. 2`** | `Tabla 1` declara **Driver MOSFET 15 A dual-MOS** y ventilador 5 V; `Figura 2` muestra un **relé azul** y una **bombilla incandescente**. | `arduino_secado.ino:21,227` fija **`ENABLE_HEATER 0`** y declara: *«El equipo actual solo tiene ventilador. No se afirma que pueda calentar»*. | **No atribuir capacidad de calefacción activa.** Resolver discrepancia visual de `Fig. 2` (reemplazar foto o explicar explícitamente que el relé/foco está deshabilitado). |
| **Tramas y comandos** | CSV de 3 campos (`28.5,65.0,26.2`) cada 2 s a 9600 bps. Comandos no detallados en `P46`. | `TEL,seq,t_amb,hum,t_grano,sp,modo,foco,vent` cada 2 s a 9600 bps + CSV legado. Comandos `MODO:*`, `SP:10..50`, `VENT:0..255`, `LED:*`, `LCD:*`, `D:*`, `ESTADO`, `PARAR`, envoltura `REQ,<wire_id>,<cmd>`. | Actualizar sección *Software/Firmware* describiendo `TEL` y correlación `REQ`/`ACK`. |
| **Lógica térmica e histéresis** | `Tabla 2` (fuente `config.py`): bandas simétricas `≤ 0,8 °C` (Verde, 0 %), `0,8–2,2 °C` (Amarillo, 60 % / 153), `> 2,2 °C` (Rojo, 100 % / 255). | **Bifurcación código:** `regional_drying.py:53-91` mantiene `0,8`/`2,2 °C` para diagnóstico en gateway, pero el **firmware real (`arduino_secado.ino:38,228-236`)** usa histéresis **`0,15 °C`** (solo enfriamiento `> sp + 0,15` $\rightarrow$ 255, `< sp - 0,15` $\rightarrow$ 0). | **Actualizar `Tabla 2`** para diferenciar la lógica de control del firmware (`±0,15 °C`) de la clasificación diagnóstica del gateway (`0,8`/`2,2 °C`). |
| **Umbrales y consigna** | Diseño `35 °C`, alerta `38 °C`, crítico `40 °C`; demo `23 °C` (`-15 °C`). | Crítico **`45,0 °C`** (`MAX_SAFE_GRAIN_C` y `CRITICAL_GRAIN_OVERHEAT_THRESHOLD`); firmware inicia en `setpoint = 30.0 °C`; `config.py` usa `23.0 °C` (escala demo `-15 °C`) y SCA `35–40 °C` (`38 °C` base campo). | Actualizar umbral crítico a `45,0 °C` y explicitar la diferencia entre `30,0 °C` inicial del firmware y `23,0 °C` de consigna demo enviada por el gateway. |
| **Costo (S/ 111,70)** | Cotizado en Trujillo (`Tabla 1`). | Sin evidencia de costos en el repositorio actual. | Conservar S/ 111,70 **únicamente como costo histórico de referencia** del prototipo base, indicando que su vigencia actual está pendiente de recotización. |

---

### 3.7. Cambios en el dataset y proceso ETL

| Atributo | Artículo original (`P15`, `P60`, `Tabla 4`) | Dataset legado (`doc/dataset_secado_cafe.csv`) | Dataset activo (`data/dataset_secado_cafe.csv`) |
| :--- | :--- | :--- | :--- |
| **Procedencia** | `[INDICAR FUENTE DEL DATASET]` (no acreditada). | Sin documentación de origen en el repo. | **Zenodo DOI `10.5281/zenodo.16729583`** (Alfaifi & Mohamed, 2025), extraído de `articulo/Table S1 - for reviewing purpose.xlsx`. |
| **Registros × Columnas** | 800 registros (de una base de 14 columnas; 3 campos en prueba). | 250 registros × 7 columnas. | **3828 registros × 5 columnas** (0 nulos, 0 duplicados). |
| **Variables** | `Temp_Amb`, `HR_Amb`, `Temp_Grano`, `DPV` (calc.), `Tiempo_Restante`. | `Lote`, `Hora_Secado`, `Temp_Ambiente_C`, `Humedad_Ambiente_Perc`, `Temp_Grano_C`, `Humedad_Grano_Perc`, `Tiempo_Restante_Horas`. | `Metodo_Secado`, `Trial`, `Tiempo_Transcurrido_Min`, `Temp_Grano`, `Tiempo_Restante_Horas`. |
| **Métodos / Naturaleza** | No especificados (se asume compatible con secado solar). | Lotes sintéticos o de prueba (0–49 h). | **Horno convectivo (`Oven`: 2523), `MW without Mixing` (918), `MW with Mixing` (387)** — ensayos de laboratorio. |
| **Cobertura etapa final ($\le 10\text{ h}$)** | **0 registros** en prueba (`Tabla 6`); mín. `8,80 h`. | 55 registros $\le 10\text{ h}$. | **3108 registros** $\le 10\text{ h}$ (1036 en `Trial 3`; rango `0,0–14,0 h`). |

- **Implicaciones científicas críticas:**
  1. **Filas ETL vs. experimentos independientes:** Los **3828 registros no son 3828 experimentos independientes**; corresponden a series temporales submuestreadas cada 60 s provenientes de **9 ensayos experimentales** (3 métodos × 3 réplicas: `Trial 1`, `Trial 2`, `Trial 3`). Esta distinción es indispensable para evitar falacias estadísticas en el artículo actualizado.
  2. **Desajuste dominio–contexto:** Utilizar datos de horno convectivo (`Oven`, máx. 14 h) y microondas (`MW`, 2–5 h) con temperaturas medias de grano de `49,0 °C` (máx. `56,8 °C`) para un sistema orientado al secado solar/patio de café en La Libertad (donde el umbral crítico del nodo es `45,0 °C` y las duraciones típicas de patio superan las 24–48 h) constituye una **limitación metodológica mayor** que debe declararse explícitamente como línea base experimental de transferencia pendiente de recalibración en campo.
  3. **Afirmaciones obsoletas:** Deben eliminarse o sustituirse todas las menciones a «800 registros», «14 columnas», «3 campos de prueba», «falta de observaciones $\le 10\text{ h}$» y «procedencia pendiente de acreditación» (`[INDICAR FUENTE DEL DATASET]`).

---

### 3.8. Cambios en el modelo predictivo

- **Cambio de variables de entrada:**
  - *Original:* `Hum_Ambiente` ($I2$), `Temp_Grano` ($I3$), `Temp_Ambiente` ($I1$).
  - *Actual (`src/config.py:48`, `model_manager.py:81-97`):* **`['Metodo_Secado', 'Temp_Grano']`**. `OneHotEncoder` codifica `Metodo_Secado` (`["Oven", "MW with Mixing", "MW without Mixing"]`) y `Temp_Grano` pasa sin escalado (`passthrough`).
  - **Desconexión sensores vs. modelo:** En el prototipo físico actual, el sensor **DHT22** (`temp_amb`, `hum_amb`) se utiliza únicamente para monitoreo en pantalla/app y para calcular la consigna psicrométrica (`calculate_optimal_setpoint`), **no ingresa al modelo Random Forest** (`predict()` en `model_manager.py:248-295` ignora los dos primeros argumentos posicionales).
  - **Coherencia de categorías en inferencia:** Si no se especifica `metodo_secado`, `DryingPredictor` asume `DEFAULT_DRYING_METHOD = "Oven"` (`src/config.py:56`), que sí coincide con una categoría entrenada; `_normalize_method_name()` mapea variantes a las 3 categorías oficiales. Sin embargo, **ninguna de las 3 categorías representa secado solar al patio o marquesina**, por lo que aplicar `"Oven"` como aproximación a secado ambiental/ventilado conlleva riesgo de sesgo de dominio.
- **Cambio en entrenamiento y validación:**
  - *Original:* Split aleatorio 80/20 (640/160) + validación cruzada de 5 pliegues + comparación con regresión lineal múltiple.
  - *Actual (`model_manager.py:137-198`):* Split por réplica (`Trial 1` y `Trial 2` para entrenamiento; `Trial 3` para prueba), más un método futuro `train_from_labeled_runs()` con `GroupShuffleSplit` por `run_id`. **Ya no ejecuta validación cruzada ni entrena regresión lineal múltiple en el código.**
- **Incompatibilidad de artefacto `.pkl`:** `models/modelo_secado.pkl` fue serializado con `scikit-learn 1.9.1`, mientras que el entorno Python actual tiene `scikit-learn 1.7.2` (generando `InconsistentVersionWarning`, lo que en `DryingPredictor.load()` dispara `RuntimeError` y reentrenamiento automático local).
- **Consecuencia sobre resultados:** **Ninguna métrica ($R^2=0,90$, $\text{MAE}=2,02\text{ h}$, $\text{RMSE}=2,54\text{ h}$), gráfico (`Figuras 3–5`) ni prueba estadística (`Tabla 7`) del artículo original puede reutilizarse.** Deben recalcularse íntegramente en la Fase 04 sobre el modelo/dataset vigente (o sobre un protocolo de evaluación definido).

---

### 3.9. Cambios en las aplicaciones web y móvil

- **Aplicación Web (Streamlit, `app.py`):**
  - *Aportes relevantes a incorporar en el artículo:* Separación automática de telemetría física auténtica vs. simulada (`_is_authentic_physical`), gestión de corridas experimentales `ANTES`/`DESPUÉS` vinculadas a SQLite con inicio condicionado a `ACK` correlacionado del firmware, control remoto seguro vía MQTT, cálculo de indicadores/estadística (`src/analysis/`) y soporte de exportación (CSV/Excel/PDF/PNG).
  - *Brecha interna a señalar/decidir:* `render_history()` (`app.py:684`) y `render_comparison()` (`app.py:711`) están implementadas y citadas en `README.md:119-120`, pero **no son accesibles desde el `st.sidebar.radio` (`app.py:229-231`)**. Deben habilitarse en la UI antes de reportarlas como vistas activas al usuario final, o documentarse con precisión.
- **Aplicación Móvil (Flutter, `mobile/secado_iot_app/`):**
  - *Aportes relevantes a incorporar:* Cliente multiplataforma (Android/Web/Desktop) con conexión directa `WSS/TLS` a EMQX, 6 pantallas (`Dashboard`, `Nodes`, `Monitoring`, `Control`, `Alerts`, `Settings`), validación de frescura de telemetría (`15 s` para habilitar control), bloqueo de nodos simulados (`sim1..sim4`), confirmación explícita humana y seguimiento transaccional `REQ`/`ACK` (timeout `12 s`).
  - *Límites a respetar (no convertir en manual de usuario):* Aclarar que **no incluye SQLite ni inferencia ML**, que `main.dart:28` fija `aclVerified: true` en código (discrepancia con `docs/lab11_mobile.md:96`), y que **no ha sido validada en dispositivo físico Android ni con ACL de producción en EMQX**.

---

### 3.10. Implicaciones metodológicas

- **Comparación entre metodología implementada, ejecutada y planificada:**

| Dimensión | Planificada en el artículo (`P56`–`P83`) | Implementada en el software actual | Efectivamente ejecutada / validada |
| :--- | :--- | :--- | :--- |
| **Diseño experimental** | Pre-experimental $O_1 - X - O_2$ en 6 lotes reales de Otuzco y Gran Chimú. | Flujo `ANTES`/`DESPUÉS` en SQLite con `pair_id`, triggers de inmutabilidad y `experiment_summary()`. | **No ejecutada** en lotes reales de café. |
| **Validación computacional ML** | 80/20 aleatorio + CV 5 pliegues + comparación con regresión lineal. | Split por réplica (`Trial 1–2` vs `Trial 3`) y `GroupShuffleSplit` futuro por `run_id`. | Ejecución previa en `scikit-learn 1.9.1`; pendiente de reevaluación controlada en entorno actual (Fase 04). |
| **Pruebas de software** | Suite básica `pytest` (14 pruebas). | 63 pruebas Python (`tests/`) + 33 bloques Dart (`mobile/`) + harness C++ (`harness.cpp`). | Documentadas como aprobadas el 2026-11-10 (`resultados.md`), pendientes de verificación actual. |
| **Alcance declarado** | **Explicativo** (evaluar influencia del sistema en el secado). | Soporte técnico para comparar `ANTES` vs `DESPUÉS`. | **Inconsistente mantener alcance explicativo pleno** mientras no existan corridas reales en campo. |

- **Recomendación metodológica:** Mientras no se ejecuten los ensayos de campo $O_1 - X - O_2$, resulta más riguroso caracterizar la fase publicada como de **alcance descriptivo–tecnológico y de validación computacional preliminar** (dejando el diseño explicativo $O_1 - X - O_2$ como protocolo implementado y listo para validación en campo), evitando afirmar causalidad sin datos experimentales reales.

---

### 3.11. Evaluación de variables e indicadores

#### A. Matriz de indicadores originales (`I1`–`I9`, `Tabla 3`)

| Código | Definición original | Unidad | Fuente original | Fuente actual en código | Disponibilidad actual | Mecanismo de cálculo | Estado de validación | Acción recomendada |
| :---: | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **I1** | Temperatura ambiente | °C | DHT22 | DHT22 (`arduino_secado.ino`), `ambient_temperature_c` en SQLite | Medible por nodo (no entra al ML) | Lectura directa cada 2 s; promedio ponderado en `indicators.py` | Sin medición en campo | **Conservar** (aclarar que no ingresa al ML) |
| **I2** | Humedad relativa ambiente | % | DHT22 | DHT22 (`arduino_secado.ino`), `ambient_humidity_percent` en SQLite | Medible por nodo (no entra al ML) | Lectura directa cada 2 s; promedio ponderado en `indicators.py` | Sin medición en campo | **Conservar** (aclarar uso en setpoint/monitoreo) |
| **I3** | Temperatura de la masa del grano | °C | DS18B20 | DS18B20 (`arduino_secado.ino`), `grain_temperature_c` en SQLite | Medible por nodo e insumo del ML (`Temp_Grano`) | Lectura directa cada 2 s; promedio ponderado en `indicators.py` | Sin medición en campo | **Conservar** |
| **I4** | Déficit de presión de vapor (DPV) | kPa | Ecuaciones (1) y (2) | **No implementado** en `src/` | Calculable externamente con I1 e I2, pero ausente en código | Ecuaciones (1)–(2) no existen en `indicators.py` ni `regional_drying.py` | No implementado | **Decidir**: implementar en `indicators.py` o eliminar de indicadores del software |
| **I5** | Coeficiente de determinación ($R^2$) | Adimensional | `model_manager.py` (n=160) | `model_manager.py` (`r2_score` sobre `Trial 3`) | Calculable sobre dataset Zenodo | `r2_score(y_test, y_pred)` | Requiere recálculo (Fase 04) | **Actualizar** valor tras recalcular |
| **I6** | Error absoluto medio (MAE) | Horas | `model_manager.py` (n=160) | `model_manager.py` y `indicators.py` (`prediction_mae_hours`) | Calculable sobre Zenodo y corridas finalizadas | `mean_absolute_error` | Requiere recálculo (Fase 04) | **Actualizar** valor tras recalcular |
| **I7** | Desviación de humedad final respecto a 10–12 % | pp | Higrómetro de granos | Campo `final_moisture_percent` en tabla `experimentos` (`schema.py:34`) | **No calculado** en `indicators.py` | Requiere medición externa en campo + fórmula | Sin datos reales | **Conservar** como pendiente de campo |
| **I8** | Merma comercial del lote | % | Balanza | `mass_loss_percent` en `indicators.py:96-98` | Calculable si hay `initial_weight_g` y `final_weight_g` | `(initial - final) / initial * 100` | Sin datos reales | **Conservar** (referenciar fórmula implementada) |
| **I9** | Reducción relativa de merma vs. línea base | % | Ec. (4) | `compare_experiments(..., "mass_loss_percent", paired=True)` en `statistics.py:23-48` | Calculable si hay pares `ANTES`/`DESPUÉS` | `_percent_change(before, after)` | Sin datos reales | **Conservar** (pendiente de campo) |

#### B. Indicadores adicionales propuestos (no reportados como resultados obtenidos)

Dado el cambio arquitectónico hacia MQTT/EMQX y control térmico en SQLite, se proponen como **evaluaciones técnicas complementarias** (a medir en fases posteriores si el investigador lo aprueba):
- **Estabilidad térmica (`thermal_mae_c` y `time_in_range_percent`):** Ya implementados en `src/analysis/indicators.py:103-109` (nota: `indicators.py` usa tolerancia `0,15 °C` por defecto mientras `docs/analysis_protocol.md:12` documenta `0,8 °C`, discrepancia a resolver).
- **Confiabilidad transaccional y comunicación IoT:** Tasa de confirmación correlacionada `REQ`/`ACK` dentro de ventana (`12 s` móvil / `15 s` web) y tasa de descarte de tramas corruptas/fuera de rango en `SerialManager`.
- **Desempeño predictivo complementario:** $\text{RMSE}$ (ya presente en `indicators.py:129`, ausente en `model_manager.py`).

---

### 3.12. Evaluación de resultados e hipótesis

- **Evaluación de las hipótesis originales ($\alpha = 0,05$, `P82`):**
  - **Hipótesis 1 ($H_0: R^2 \le 0,85$ vs. $H_1: R^2 > 0,85$):** Puede evaluarse computacionalmente sobre `Trial 3` del dataset Zenodo (1276 registros, **pendiente de ejecución en Fase 04**). El resultado previo ($R^2 = 0,90$, IC 95 % `[0,86; 0,93]`) **no es reutilizable** porque proviene del dataset de 800 registros y variables anteriores. **La meta original ($R^2 > 0,85$ y $\text{MAE} \le 45\text{ min}$) debe conservarse sin alterarse** para evitar sesgo de confirmación.
  - **Hipótesis 2 (desviación de humedad final) y Hipótesis 3 (reducción de mermas):** Continúan **imposibles de contrastar** con los archivos actuales porque requieren mediciones de lotes reales en campo ($I7$, $I8$, $I9$).
- **Estado de resultados y pruebas estadísticas reportadas en `ARTICULO_FASE3.docx`:**

| Resultado / Prueba original | Estado frente al proyecto actual | Acción en Fase 04 / Actualización |
| :--- | :--- | :--- |
| $R^2 = 0,90$, $\text{MAE} = 2,02\text{ h}$, $\text{RMSE} = 2,54\text{ h}$ (`Tabla 5`) | **Obsoleto** (corresponde a 800 registros y 3 variables ambientales). | **Recalcular** sobre `data/dataset_secado_cafe.csv` (`Trial 1–2` vs `Trial 3`). |
| Validación cruzada 5 pliegues ($R^2 = 0,90 \pm 0,01$) | **Obsoleto** y no implementado en `model_manager.py`. | **Recalcular** (preferiblemente *GroupKFold* por `Trial` o método) o eliminar si se usa solo evaluación por réplica. |
| Comparación con regresión lineal múltiple + Wilcoxon (`W=4972, p=0,012`) | **Obsoleto** y no implementado en `model_manager.py`. | **Recalcular** como línea base si se desea mantener la comparación en el artículo. |
| Bootstrap IC 95 % y Shapiro-Wilk sobre residuos (`Tabla 7`) | **Obsoleto** para el modelo actual. **Riesgo estadístico:** En `data/dataset_secado_cafe.csv`, las 1276 filas de `Trial 3` son series temporales autocorrelacionadas cada 60 s de solo 3 ensayos; aplicar bootstrap simple o Wilcoxon asumiendo independencia i.i.d. entre filas **subestima la varianza** (*pseudoreplicación*). | **Recalcular** reportando métricas por `Metodo_Secado` y advirtiendo la dependencia temporal intra-réplica (o usar bootstrap por bloques). |
| Importancia de variables (`56,8 %` HR, `28,9 %` T grano, `14,4 %` T amb, `Fig. 4`) | **Obsoleto** (el modelo actual solo usa `Metodo_Secado` codificado en 3 dummies y `Temp_Grano`). | **Regenerar** sobre las nuevas características (`OneHotEncoder` + `Temp_Grano`). |
| Error por fases (`Tabla 6`: `n=0` en $\le 10\text{ h}$) | **Obsoleto** (el dataset actual tiene **1036 registros** $\le 10\text{ h}$ en `Trial 3`, rango total `0–14 h`). | **Recalcular** redefiniendo tramos acordes al horizonte de `0–14 h` (o explicando el cambio frente a `>30 h`). |
| 14/14 pruebas `pytest` (`P87`) | **Desactualizado** (hoy existen 63 pruebas Python y 33 bloques en Dart). | **Ejecutar** en entorno controlado en Fase 04 y reportar cifras reales. |
| Indicadores $I7$, $I8$, $I9$ (`P124`) | **Sin cambios** (continúan sin mediciones reales de campo). | Mantener explícitamente como trabajo pendiente. |

---

### 3.13. Análisis comparativo por sección del artículo

| Sección original | Ubicación | Contenido vigente | Contenido desactualizado | Información nueva a incorporar | Información a eliminar / delimitar | Prioridad | Recomendación concreta |
| :--- | :--- | :--- | :--- | :--- | :--- | :---: | :--- |
| **Título (ES/EN)** | `P0`–`P1` | Enfoque en IoT, ML en el borde, secado de café y contexto La Libertad. | Omite naturaleza híbrida Edge–Cloud (o requiere acotar alcance). | Eventual mención a Edge–Cloud (ver opciones en `3.3`). | Metadato oculto `core.xml` («café y cacao»). | Alta | Decidir entre conservar título original acotando alcance o adoptar Alt. 1/2. |
| **Resumen y Abstract** | `P14`–`P20` | Problemática, arquitectura de 3+ capas, costo histórico (opcional), validación en campo pendiente. | 800 registros, 14 columnas, 3 campos prueba, etiquetas `[INDICAR...]`/`[VERIFICAR...]`, $R^2=0,90$, $\text{MAE}=2,02\text{ h}$. | EMQX WSS, app Flutter, SQLite, Zenodo (3828 registros, DOI), nuevas métricas ML recalculadas. | Afirmación implícita de 0 datos finales y etiquetas de borrador. | Crítica | Reescribir tras obtener métricas de Fase 04. |
| **Palabras clave / Keywords** | `P16`, `P20` | Agricultura de precisión, computación en el borde, Random Forest, ocratoxina A. | *Déficit de presión de vapor* (DPV no está en el código actual). | *MQTT* o *Internet de las Cosas* / *Edge–Cloud* (opcional). | Evaluar retirar *DPV* si no se implementa en código. | Media | Ajustar según decisión sobre DPV (`BRECHA-018`). |
| **Introducción** | `P25`–`P31` | Contexto económico/sanitario del café en Perú y La Libertad, antecedentes, OG. | Descripción de OE2 (14 columnas, 3 campos) y mención a 800 registros sin fuente. | Breve mención a trazabilidad experimental y datos abiertos (Zenodo); ajuste de OE1–OE2. | Marcadores `[VERIFICAR ANTECEDENTE]` / `[VERIFICAR DATO]`. | Alta | Actualizar OE1–OE2 y verificar citas `[1]`–`[16]`. |
| **Materiales y Métodos** | `P33`–`P83` | Pines base, Arduino Nano, DS18B20/DHT22, diseño $O_1-X-O_2$, pruebas estadísticas base. | Arquitectura solo local, sin nube, `Tabla 2` (única lógica), crítico `40 °C`, 800 filas, 3 variables ML, DPV si no se implementa. | `SerialMqttBridge`, `SerialPortLease`, `REQ`/`ACK`, EMQX WSS/TLS, SQLite WAL, Flutter, `ENABLE_HEATER=0`, histéresis `0,15 °C`, crítico `45 °C`, ETL Zenodo, `OneHotEncoder(Metodo_Secado) + Temp_Grano`. | Afirmación «sin servidores en la nube»; perfiles regionales en `regional_drying.py`. | Crítica | Reestructurar subsecciones `2.1`–`2.9` con el sistema híbrido real. |
| **Resultados y Discusión** | `P84`–`P132` | Estructura por OE1–OE3, contraste con literatura, discusión honesta de ausencia de campo. | `Fig. 2` (si no se aclara relé/bombilla), 14/14 `pytest`, 7 perfiles regionales, `Tablas 4–7`, `Fig. 3–5`, ausencia de datos $\le 10\text{ h}$. | 63 `pytest` + 44 `flutter test` (tras ejecución), estadísticas Zenodo (3828 filas), nuevas métricas RF y error por fase `0–14 h`, estado real de `regional_drying.py`. | Todas las métricas ML previas hasta recalcular en Fase 04. | Crítica | Regenerar resultados tras ejecución controlada en Fase 04. |
| **Limitaciones** | `P131`–`P132` | Falta de ensayos en campo ($I7$–$I9$), consigna demo `-15 °C`, falta perfil La Libertad. | «Procedencia y ETL no documentados», «sin datos $\le 10\text{ h}$». | Dominio laboratorio (horno/MW) vs. secado solar en La Libertad, `ENABLE_HEATER=0`, ACL EMQX pendientes, falta prueba Android real, mismatch `sklearn`. | Limitaciones ya superadas (fuente Zenodo y etapa final). | Alta | Reescribir cuadro de limitaciones vigente. |
| **Conclusiones** | `P134`–`P138` | Síntesis de prototipo de bajo costo y necesidad de validar en 6 lotes con $O_1-X-O_2$. | Métricas de 800 registros, «3 capas sin nube». | Aporte de arquitectura Edge–Cloud transaccional, SQLite pareado, app Flutter y pipeline Zenodo reproducible. | Métricas obsoletas y etiquetas `[VERIFICAR...]`. | Crítica | Actualizar con hallazgos y métricas finales de Fase 04. |
| **Referencias** | `P140`–`P170` | Base `[1]`–`[16]` y referencias estadísticas `[24]`–`[27]` (reordenando números). | **Desfase severo desde `[17]` a `[30]`**, cita inexistente `⁽³¹⁾`, `[28]` sin cita en texto, formato mixto `(n)` y `⁽ⁿ⁾`. | Referencia formal de **Alfaifi & Mohamed (2025), Zenodo DOI `10.5281/zenodo.16729583`**, documentación MQTT/EMQX/Flutter si aplica. | Corregir numeración cruzada y unificar estilo de cita (formato Ingeniare). | Crítica | Auditar 1 a 1 todas las citas y referencias. |

---

### 3.14. Plan de actualización de tablas, figuras y ecuaciones

#### A. Recursos originales (`ARTICULO_FASE3.docx`)

| Recurso | Decisión recomendada | Justificación y cambios requeridos | Prioridad |
| :--- | :--- | :--- | :---: |
| **Figura 1** *(Arquitectura)* | **Sustituir / Redibujar** | Debe incorporar `SerialMqttBridge` + `SerialPortLease`, SQLite WAL, Broker EMQX (`WSS :443`), Nodos virtuales y App Flutter, diferenciando Edge local vs. Cloud. | Crítica |
| **Figura 2** *(Foto circuito)* | **Sustituir o Aclarar** | La foto actual muestra un relé azul y una bombilla que contradicen `Tabla 1` (MOSFET) y `ENABLE_HEATER=0`. Tomar foto real del montaje vigente o aclarar explícitamente en el pie. | Alta |
| **Figura 3** *(Obs. vs Pred.)* | **Regenerar** | Debe generarse con las predicciones reales del modelo actual sobre `Trial 3` de `data/dataset_secado_cafe.csv` (rango `0–14 h`). | Crítica |
| **Figura 4** *(Importancia)* | **Regenerar** | Las variables actuales son `Metodo_Secado` (One-Hot) y `Temp_Grano`, no las 3 variables ambientales. | Crítica |
| **Figura 5** *(Residuos)* | **Regenerar** | Debe calcularse sobre los residuos reales del modelo actual en `Trial 3`. | Crítica |
| **Tabla 1** *(Hardware y costo)* | **Actualizar / Aclarar** | Añadir columna/nota sobre `PIN_FOCO_RELE = 8` (`ENABLE_HEATER=0`), verificación física pendiente (`DHT22/21`) y precisar si `S/ 111,70` es costo histórico. | Alta |
| **Tabla 2** *(Control térmico)* | **Actualizar** | Diferenciar bandas diagnósticas del gateway (`0,8`/`2,2 °C` en `regional_drying.py`) de la histéresis real del firmware (`±0,15 °C` en `arduino_secado.ino`), consigna demo `23 °C` vs `30 °C` y crítico `45 °C`. | Crítica |
| **Tabla 3** *(Indicadores I1–I9)* | **Actualizar** | Aclarar que `I4` (DPV) no está implementado en código; vincular `I8`/`I9` a `indicators.py`/`statistics.py` y considerar agregar indicadores de estabilidad térmica (`thermal_mae_c`, `time_in_range_percent`). | Alta |
| **Tabla 4** *(Descriptivos dataset)* | **Regenerar** | Reemplazar estadísticos de 800 filas por los estadísticos verificados de `data/dataset_secado_cafe.csv` (3828 filas por `Metodo_Secado` y `Trial`). | Crítica |
| **Tabla 5** *(Desempeño ML)* | **Regenerar** | Reemplazar métricas con evaluación vigente de `DryingPredictor` (`Trial 1–2` vs `Trial 3`) y baseline lineal recalculado si se mantiene. | Crítica |
| **Tabla 6** *(MAE por fase)* | **Regenerar** | Actualizar con la cobertura real de etapas en `Trial 3` (hoy existen 1036 filas $\le 10\text{ h}$; ajustar tramos a `0–14 h`). | Crítica |
| **Tabla 7** *(Pruebas estadísticas)* | **Regenerar / Revisar** | Recalcular sobre el nuevo modelo y revisar pertinencia estadística ante autocorrelación temporal de los 3 `Trials`. | Crítica |
| **Ecuaciones (1) y (2)** *(DPV)* | **Validar / Eliminar o Implementar** | Si `DPV` no se implementa en `src/`, mantener las ecuaciones genera inconsistencia con el software. Decisión del investigador. | Media |
| **Ecuaciones (3) y (4)** *(Merma)* | **Conservar** | Coinciden exactamente con `mass_loss_percent` (`indicators.py:97`) y `_percent_change` (`statistics.py:19-20`). | Baja |

#### B. Nuevos recursos visuales propuestos

| Recurso propuesto | Propósito científico | Sección destino | Archivos fuente | Disponibilidad | Prioridad |
| :--- | :--- | :--- | :--- | :--- | :---: |
| **Nueva Figura: Flujo transaccional `REQ`/`ACK` y puente Edge–Cloud** | Evidenciar confiabilidad en comandos remotos y separación de puerto serial. | Materiales y Métodos | `arduino_secado.ino`, `src/mqtt/bridge.py` | Disponible (diagramable) | Alta |
| **Nueva Figura: Capturas de App Web (Streamlit) y App Móvil (Flutter)** | Documentar integración multiplataforma y trazabilidad de telemetría real vs simulada. | Resultados (*Estado del prototipo*) | `app.py`, `mobile/secado_iot_app/` | Requiere captura en ejecución | Media |
| **Nueva Tabla: Contrato de tópicos MQTT/WSS y políticas de seguridad** | Sintetizar arquitectura de comunicación segura y ACL diseñadas. | Materiales y Métodos | `src/mqtt/topics.py`, `docs/emqx_operador.md` | Disponible en código | Media |
| **Nueva Tabla: Resumen de cobertura de pruebas automatizadas (Python + Flutter)** | Sustentar verificación de ingeniería del software sin hardware en campo. | Resultados (*Estado del prototipo*) | `tests/`, `mobile/.../test/` | Requiere ejecución en Fase 04 | Alta |

---

### 3.15. Aportes científicos y tecnológicos

| Categoría | Aporte identificado en el sistema actual | Sustento verificable |
| :--- | :--- | :--- |
| **Aportes de ingeniería** | - Protocolo transaccional serial-MQTT (`REQ,<wire_id>,<cmd>` ↔ `ACK\|request_id=...`) con correlación acotada (256 entradas, TTL 30 s) y rechazo de mensajes retenidos.<br>- Bloqueo exclusivo inter-proceso del puerto serial (`SerialPortLease`) que evita colisiones entre Streamlit y el puente.<br>- Esquema SQLite en modo WAL con triggers de inmutabilidad (`phase` y `origin`) e idempotencia por `dedup_key`. | `arduino_secado.ino`, `bridge.py`, `port_lock.py`, `schema.py` |
| **Aportes tecnológicos** | - Evolución a arquitectura híbrida **Edge–Cloud** sobre EMQX (`WSS/TLS :443`) manteniendo inferencia ML, persistencia y seguridad térmica en el borde.<br>- Cliente multiplataforma **Flutter** (Android/Web/Desktop) con validación de frescura de telemetría (`15 s`) y bloqueo de nodos simulados.<br>- Pipeline ETL reproducible sobre datos abiertos Zenodo (`prepare_zenodo_dataset.py`). | `app.py`, `mobile/secado_iot_app/`, `prepare_zenodo_dataset.py` |
| **Aportes metodológicos** | - Operacionalización en software del diseño pareado `ANTES`/`DESPUÉS` por `pair_id`, con separación estricta entre corridas reales y simuladas y cálculo ponderado por intervalos temporales (`indicators.py`, `statistics.py`).<br>- Estrategia de partición por réplica (`Trial 1–2` vs `Trial 3`) y `GroupShuffleSplit` por `run_id` para prevenir fuga temporal de datos. | `experiments.py`, `indicators.py`, `statistics.py`, `model_manager.py` |
| **Aportes científicos demostrados** | - Validación computacional previa (pendiente de reejecución en Fase 04) y verificación de ingeniería mediante 63 tests Python + 33 bloques Dart sobre stubs/fakes. *Nota: No se declara novedad frente al estado del arte sin contraste bibliográfico adicional.* | `tests/`, `mobile/.../test/` |
| **Aportes científicos pendientes de validación** | - Eficacia del sistema en lotes reales de café en La Libertad ($O_1 - X - O_2$), reducción efectiva de humedad final ($I7$) y mermas ($I8, I9$), y transferencia del modelo ML de horno/microondas a secado solar/patio. | `docs/fase7_auditoria.md:47-56` |

---

### 3.16. Riesgos científicos y documentales

| Riesgo | Evidencia | Impacto | Probabilidad / Incertidumbre | Mitigación | Fase de resolución |
| :--- | :--- | :---: | :---: | :--- | :---: |
| **1. Generalización injustificada a campo y La Libertad** | Dataset Zenodo es de horno/MW; sin perfil La Libertad ni ensayos en fincas. | Crítico | Alta | Acotar conclusiones al nivel preliminar/laboratorio y declarar explícitamente desajuste de dominio. | Fase 05 (redacción) |
| **2. Diferencia métodos del dataset vs. escenario real** | `Oven`/`MW` (máx. 14 h, media 49 °C) vs. secado al sol en patio (>24–48 h, máx. 45 °C). | Crítico | Alta | Explicar el uso de Zenodo como línea base experimental reproducible y proponer reentrenamiento con `train_from_labeled_runs()`. | Fase 04 y 05 |
| **3. Pseudoreplicación / dependencia entre filas** | 3828 filas derivan de 9 series temporales (3 métodos × 3 `Trials` cada 60 s). | Alto | Alta | Reportar $N=9$ ensayos independientes (3828 observaciones muestreadas) y evitar pruebas que asuman independencia i.i.d. sin advertirlo. | Fase 04 |
| **4. Reutilización de métricas históricas obsoletas** | $R^2=0,90$ y $\text{MAE}=2,02\text{ h}$ pertenecen al dataset/modelo anterior. | Crítico | Alta | Prohibir su reutilización; recalcular todo en Fase 04. | Fase 04 |
| **5. Incompatibilidad `sklearn` en `modelo_secado.pkl`** | `.pkl` guardado en `1.9.1`, entorno actual usa `1.7.2` (dispara reentrenamiento). | Alto | Confirmada | Documentar versión exacta utilizada al reentrenar/evaluar en Fase 04. | Fase 04 |
| **6. Afirmaciones falsas sobre operación sin Internet** | EMQX (`cafes.duckdns.org:443`) es requerido para Streamlit/Flutter remotos. | Alto | Confirmada | Distinguir control/inferencia local (Edge) de mensajería remota (Cloud). | Fase 05 |
| **7. Costo S/ 111,70 sin respaldo actualizado** | Cero menciones de costos en el repositorio actual. | Medio | Alta | Reportar como costo histórico de referencia o recotizar componentes. | Decisión autor / Fase 05 |
| **8. Confusión café vs. cacao** | UI y BD soportan `cafe` y `cacao`; ML y cotas térmicas son solo `cafe`. | Medio | Media | Mantener alcance científico en café y citar soporte multi-grano solo como extensibilidad de BD/UI. | Decisión autor / Fase 05 |
| **9. Presentar simulación o funciones no probadas como reales** | Nodos `sim1..sim4`, `ENABLE_HEATER=0`, app Android sin dispositivo real, ACL pendientes. | Crítico | Media | Separar tajantemente funcionalidades implementadas vs. validadas físicamente. | Fase 05 |
| **10. Discrepancias internas de código/docs** | Vistas ocultas en `app.py`, `aclVerified: true` en `main.dart`, tolerancia `0,15` vs `0,8 °C`, `Fig. 2` relé/bombilla. | Alto | Confirmada | Resolver o documentar explícitamente antes de redactar la versión final. | Fase 04 y 05 |
| **11. Referencias desfasadas y formato Ingeniare** | Desfase `[17]`–`[30]` y 1 columna en Word original. | Crítico | Confirmada | Auditar todas las referencias y aplicar plantilla oficial Ingeniare en Fase 05/06. | Fase 05 / 06 |

---

### 3.17. Matriz consolidada de brechas y trazabilidad

*(Resumen trazable de las 25 brechas identificadas en `3.2` con sus parámetros exactos de origen en código y estado de validación):*

| ID | Elemento / Afirmación original (`ARTICULO_FASE3.docx`) | Estado actual en repositorio (Archivo y línea) | Tipo de evidencia | Acción recomendada | Prioridad | Validación |
| :--- | :--- | :--- | :--- | :--- | :---: | :--- |
| `BRECHA-001` | Arquitectura 3 capas local (`P35`, `Fig. 1`) | Híbrida Edge–Cloud (`src/mqtt/bridge.py:40`, `app.py`, `mobile/`) | Código fuente | Actualizar | Crítica | Verificada en código |
| `BRECHA-002` | Operación 100 % sin Internet (`P35`, `P47`) | Edge local en control/ML/SQLite + Cloud EMQX (`src/mqtt/config.py:48`) | Código y config | Reformular | Crítica | Verificada en código |
| `BRECHA-003` | `Tabla 1` MOSFET vs `Fig. 2` relé/bombilla (`P42`, `P89`) | `PIN_FOCO_RELE=8`, `ENABLE_HEATER=0` (`arduino_secado.ino:21,29`); checks pendientes (`firmware_protocol.md:49-52`) | Código y docs | Validar antes de modificar | Alta | Pendiente físico |
| `BRECHA-004` | Trama CSV 3 campos (`P46`) | `TEL,seq,...` 9 campos + `REQ`/`ACK` (`arduino_secado.ino:245-268,459-485`) | Código fuente | Actualizar | Alta | Verificada en código |
| `BRECHA-005` | Sin MQTT ni EMQX | MQTT/WSS QoS 1 (`src/mqtt/topics.py:6-33`, `docs/emqx_operador.md`) | Código y docs | Incorporar | Alta | ACL pendiente |
| `BRECHA-006` | «Sin servidores en la nube» (`P47`) | Broker `cafes.duckdns.org:443` (`.env.example:3-7`, `app_config.dart:3-6`) | Config | Reformular | Crítica | Verificada en config |
| `BRECHA-007` | Control `0,8/2,2 °C`, crítico `40 °C`, demo `23 °C` (`P50-54`) | Firmware `0,15 °C`, `45,0 °C`, `30,0 °C` (`arduino_secado.ino:37-38,66`); gateway `0,8/2,2 °C`, `23,0 °C`, `45,0 °C` (`config.py:67-79`) | Código fuente | Actualizar | Crítica | Verificada en código |
| `BRECHA-008` | 7 perfiles regionales en `regional_drying.py` (`P87`) | Sin perfiles regionales (`src/ml/regional_drying.py:1-91`) | Código fuente | Eliminar / Reformular | Crítica | Verificada en código |
| `BRECHA-009` | Streamlit básico (`P47`, `P77`) | 4 vistas activas + 2 ocultas (`render_history`, `render_comparison`), alerta `45 °C` (`app.py:229-231,401,684-790`) | Código fuente | Actualizar | Alta | Verificada en código |
| `BRECHA-010` | Sin aplicación móvil | App Flutter v1.1.0+2, 6 pantallas, `aclVerified: true` (`mobile/.../main.dart:28,101-116`) | Código fuente | Incorporar | Alta | Pendiente dispositivo |
| `BRECHA-011` | Sin BD ni gestor experimental | SQLite WAL `experimentos.db`, triggers (`src/persistence/schema.py:16-99`) | Código fuente | Incorporar | Alta | Verificada en código |
| `BRECHA-012` | 800 registros sin fuente (`P15`, `P60`) | 3828 registros Zenodo DOI `10.5281/zenodo.16729583` (`data/dataset_secado_cafe.csv`); 250 legado en `doc/` | Inspección datos | Actualizar | Crítica | Verificada en datos |
| `BRECHA-013` | ETL de 14 columnas / 3 campos (`P15`, `P60`) | ETL reproducible 5 cols cada 60 s (`src/ml/prepare_zenodo_dataset.py:23-84`) | Código fuente | Actualizar | Crítica | Verificada en código |
| `BRECHA-014` | Entradas ML: `I1`, `I2`, `I3` + DPV (`P47`, `P68`) | `['Metodo_Secado', 'Temp_Grano']` (`src/config.py:48`); sin DPV | Código fuente | Actualizar | Crítica | Verificada en código |
| `BRECHA-015` | 0 datos $\le 10\text{ h}$ en prueba (`Tabla 6`) | 3108 filas $\le 10\text{ h}$ (1036 en `Trial 3`, rango `0–14 h`) (`data/dataset_secado_cafe.csv`) | Inspección datos | Actualizar | Crítica | Verificada en datos |
| `BRECHA-016` | RF 80/20 + CV + Reg. Lineal (`P47`, `P101`) | Split `Trial 1–2` vs `Trial 3`, sin CV ni lineal (`model_manager.py:81-198`); `.pkl` `1.9.1` vs `1.7.2` | Código y datos | Actualizar / Validar | Crítica | Requiere Fase 04 |
| `BRECHA-017` | 14/14 pruebas `pytest` (`P87`) | 63 `def test_` Python + 33 bloques Dart (`tests/`, `mobile/.../test/`) | Código fuente | Actualizar / Validar | Alta | Requiere Fase 04 |
| `BRECHA-018` | Indicadores `I1–I9` con DPV (`Tabla 3`) | `indicators.py:11-138` (sin DPV/I7; añade energía y MAE térmico `0,15` vs `0,8 °C` en `docs/analysis_protocol.md:12`) | Código y docs | Actualizar | Alta | Verificada en código |
| `BRECHA-019` | Métricas $R^2=0,90$, $\text{MAE}=2,02\text{ h}$, `Tablas 5–7`, `Fig. 3–5` | Obsoletas para dataset/modelo actual | Código y datos | Validar / Recalcular | Crítica | Pendiente Fase 04 |
| `BRECHA-020` | Limitaciones originales (`P132`) | Cambian limitaciones resueltas y surgen nuevas (`docs/fase7_auditoria.md`, `lab11_mobile.md`) | Código y docs | Actualizar | Alta | Verificada |
| `BRECHA-021` | Costo S/ 111,70 (`Tabla 1`) | Sin documentación de costos en el repositorio actual | Búsqueda repo | Validar / Conservar histórico | Media | No verificable |
| `BRECHA-022` | Enfoque solo café (`P26`, `core.xml` cacao) | UI/BD soportan café y cacao (`models.py:8-10`); ML y SCA solo café | Código fuente | Conservar café | Media | Verificada en código |
| `BRECHA-023` | Sin nodos virtuales | `sim1..sim4` y `demo_reading()` (`virtual_nodes.py`, `app.py:173`) | Código fuente | Incorporar | Media | Verificada en código |
| `BRECHA-024` | Desfase citas `[17]`–`[30]` + `[VERIFICAR...]` | Zenodo ya identificado; desfase editorial persiste en Word | XML Word | Actualizar | Crítica | Verificada en Word |
| `BRECHA-025` | Formato 1 columna, Calibri 12 pt (`1.9`) | Requiere ajuste a plantilla *Ingeniare* | XML Word | Validar | Media | Verificada en Word |

---

### 3.18. Plan de actualización priorizado

| Prioridad | Ítems incluidos | Dependencias previas obligatorias |
| :---: | :--- | :--- |
| **1. Crítica** *(Validez científica y veracidad)* | `BRECHA-001`, `002`, `006`, `007`, `008`, `012`, `013`, `014`, `015`, `016`, `019`, `024` | Ejecutar evaluación controlada del modelo actual sobre Zenodo en **Fase 04**; decidir enfoque de título (`3.3`) y tratamiento de DPV (`BRECHA-018`); auditar referencias `[1]`–`[30]`. |
| **2. Alta** *(Representación fiel del sistema)* | `BRECHA-003`, `004`, `005`, `009`, `010`, `011`, `017`, `018`, `020` | Verificar estado físico del hardware (`Fig. 2`), confirmar habilitación o retiro de `render_history`/`render_comparison`, ejecutar `pytest`/`flutter test` en **Fase 04**. |
| **3. Media** *(Claridad y consistencia)* | `BRECHA-021`, `022`, `023`, `BRECHA-025` | Confirmar si S/ 111,70 queda como histórico, ratificar enfoque en café y confirmar plantilla oficial de *Ingeniare*. |
| **4. Baja** *(Ajustes menores)* | Unificación tipográfica de ecuaciones (3)–(4), limpieza de metadatos ocultos (`core.xml`). | Posterior a la definición de plantilla y estructura final. |

---

### 3.19. Decisiones pendientes del investigador

1. **Título y alcance geográfico (`3.3`):** ¿Se conserva el título original acotando en el texto que la validación en fincas de La Libertad queda pendiente, o se adopta una alternativa *Edge–Cloud* (Alt. 1 o Alt. 2)?
2. **Café vs. cacao (`BRECHA-022`):** Confirmar que el artículo se mantiene enfocado exclusivamente en **café** (mencionando la compatibilidad multi-grano de la BD/UI solo como extensibilidad futura).
3. **Vistas ocultas en Streamlit (`BRECHA-009`):** ¿Se reactivarán `render_history` y `render_comparison` en el menú lateral de `app.py` antes de cerrar la versión del software, o se omiten del artículo?
4. **Cálculo de DPV (`BRECHA-018`):** ¿Se implementará el cálculo de DPV ($I4$) en `src/analysis/indicators.py` o se eliminará del conjunto de indicadores del artículo actualizado?
5. **Comparación con Regresión Lineal y CV (`BRECHA-016`):** En la reevaluación de Fase 04 sobre Zenodo, ¿se calculará también una línea base (p. ej. regresión lineal múltiple) y validación agrupada para sostener la tabla comparativa?
6. **Hardware físico y `Figura 2` (`BRECHA-003`):** Aclarar el estado real de MOSFET vs. relé/bombilla en el prototipo físico y si se tomará una nueva fotografía para `Figura 2`.
7. **Costo del prototipo (`BRECHA-021`):** Confirmar si se conserva **S/ 111,70** como costo histórico de referencia o si se realizará una nueva cotización.

---

### 3.20. Información necesaria para las siguientes fases

Para ejecutar la **Fase 04** (evaluación técnica controlada y generación de evidencias actualizadas) se requerirá:
1. Reentrenar/evaluar en entorno controlado `DryingPredictor` sobre `data/dataset_secado_cafe.csv` (`Trial 1–2` vs `Trial 3`) con la versión de `scikit-learn` vigente, registrando $R^2$, $\text{MAE}$, $\text{RMSE}$, error desglosado por tramos (`0–14 h`), importancia de variables y análisis de residuos.
2. Ejecutar de forma controlada la suite `pytest tests/ -v` y `flutter test` para certificar el conteo real y el estado de aprobación vigente.
3. Inspeccionar en detalle los 9 ensayos originales en `articulo/Table S1 - for reviewing purpose.xlsx` para documentar sus parámetros experimentales exactos (tiempos totales por tratamiento y temperatura).
4. Verificar si existe o no una base `data/experimentos.db` con corridas reales fuera del control de versiones.

---

### 3.21. Conclusiones de la fase

La comparación sistemática de la Fase 03 identificó **25 brechas trazables** (`12` de prioridad **Crítica**, `9` **Alta** y `4` **Media**) entre `ARTICULO_FASE3.docx` y el repositorio actual `Arduino-Proyecto`. Las divergencias más profundas invalidan la reutilización directa de la arquitectura original, las variables de entrada del modelo, el dataset de 800 registros, la sección de perfiles regionales y **la totalidad de las métricas y gráficos ML del manuscrito previo**.

Al mismo tiempo, el software actual aporta avances de ingeniería sustanciales —arquitectura híbrida Edge–Cloud con EMQX WSS/TLS, protocolo transaccional `REQ`/`ACK`, bloqueo de puerto serial, persistencia SQLite WAL para ensayos `ANTES`/`DESPUÉS`, aplicación Flutter multiplataforma y ETL trazable sobre Zenodo (`DOI 10.5281/zenodo.16729583`) con cobertura de la etapa final ($\le 10\text{ h}$)— que fortalecen el artículo siempre que se enmarquen con rigor científico, se recalcule el desempeño predictivo en la Fase 04 y se declaren honestamente el desajuste de dominio (horno/microondas vs. secado solar en La Libertad) y la ausencia de validación experimental en campo.

---

## FASE 04 — Auditoría profunda del dataset y proceso ETL

> **Entorno de auditoría y reproducibilidad:** Python `3.13.7`, `pandas 2.2.3`, `numpy 2.1.3`, `openpyxl 3.1.5`, `scikit-learn 1.7.2`. Todas las operaciones se ejecutaron en **modo de solo lectura** sobre los archivos del proyecto, y la reproducción del ETL se aisló en un directorio temporal externo al repositorio. No se entrenaron ni evaluaron modelos predictivos definitivos.

---

### 4.1. Inventario y clasificación de datasets

| Archivo / Ruta relativa | Formato | Tamaño (bytes) | Filas × Columnas | Hojas | SHA-256 | Procedencia documentada | Clasificación | Uso actual en modelo |
| :--- | :--- | :---: | :---: | :---: | :--- | :--- | :--- | :--- |
| `articulo/Table S1 - for reviewing purpose.xlsx` | XLSX | 3 055 480 | 50 415 × 16 (50 401 filas de datos tras fila 14) | `Sheet1` | `60f8e07c8987ad1f37aa40458dcca9dac5bb4a62d0c247797aac6bd98f53d30b` | Zenodo DOI `10.5281/zenodo.16729583` (Alfaifi & Mohamed, 2025) | **Fuente experimental original** (externa) | Insumo directo del script ETL (`prepare_zenodo_dataset.py`). |
| `data/dataset_secado_cafe.csv` | CSV (LF) | 128 882 | 3828 × 5 | N/A | `7340c724655c70460aea6665acacc79120b4a18ce35c5426cb93a6323c648711` | Generado por `src/ml/prepare_zenodo_dataset.py` desde `Table S1` | **Dataset derivado mediante ETL** / **Dataset activo de entrenamiento** | **Sí:** `DATASET_PATH` en `src/config.py:21` usado por `DryingPredictor`. |
| `doc/dataset_secado_cafe.csv` | CSV | 7916 | 250 × 7 | N/A | `2c4c6e0a3ef47ddc6797674c376a6b91ba605f08247295a5be84fefc509f2842` | Sin documentación de origen en el repositorio | **Dataset legado** / **Datos de procedencia no acreditada** | **No:** archivo residual no referenciado en `src/`. |
| `data/experimentos.db` | SQLite | — *(No existe)* | — | — | — | Definido en `src/config.py:23` (`EXPERIMENTS_DB_PATH`) | **Datos de experimentación propia** (esquema definido, sin archivo en repo) | No existe base versionada con corridas reales. |
| Dataset de 800 registros (`ARTICULO_FASE3.docx`) | — *(No existe en repo)* | — | 800 × (3+1 reportadas) | — | — | Reportado en `ARTICULO_FASE3.docx` con `[INDICAR FUENTE DEL DATASET]` | **Dataset legado** / **Datos de procedencia no acreditada** | No existe en el repositorio actual (solo función sintética `create_synthetic_dataset(..., n_samples=800)` en `model_manager.py:52`). |

*Nota:* No existe relación comprobable entre `doc/dataset_secado_cafe.csv` (250 filas), el dataset histórico de 800 registros descrito en `ARTICULO_FASE3.docx` y `data/dataset_secado_cafe.csv` (3828 filas); corresponden a etapas distintas y no deben combinarse.

---

### 4.2. Procedencia científica y referencias verificadas

La consulta externa al registro de Zenodo (`10.5281/zenodo.16729583`) y a la publicación científica vinculada permitió verificar los siguientes datos:

| Atributo | Información verificada | Nivel de verificación |
| :--- | :--- | :--- |
| **Título del dataset** | *Drying coffee beans with an innovative microwave mixing system: Heat uniformity and drying kinetics* | Verificado en fuente original (Zenodo) y documentación local (`prepare_zenodo_dataset.py:3`) |
| **Autores del dataset** | Bandar Alfaifi, Abdulrahim A. Mohamed | Verificado en fuente original (Zenodo) |
| **Año de publicación** | 2025 | Verificado en fuente original (Zenodo) y `src/config.py:57` |
| **Repositorio / DOI / URL** | Zenodo · DOI: `10.5281/zenodo.16729583` · `https://doi.org/10.5281/zenodo.16729583` (`zenodo.org/records/16729583`) | Verificado en fuente original (Zenodo) |
| **Archivo original en Zenodo** | `Table S1 - for reviewing purpose.xlsx` | Verificado en fuente original (Zenodo) y archivo local `articulo/Table S1 - for reviewing purpose.xlsx` |
| **Publicación científica asociada** | *Drying coffee beans with an innovative microwave mixing system: heat uniformity and drying kinetics*, *Journal of Food Measurement and Characterization* (Springer Nature, 2025). Coautores: Bandar Alfaifi, Abdulrahim A. Mohamed, Saleh Al-Ghamdi, Isam A. Mohamed Ahmed, Ahmad M. Salamatullah, Fahad Al Juhaimi, Mohammed Saeed Alkaltham, Abdullatif Alwshigry, Mansour Ibrahim. | Verificado en fuente científica pública (DOI artículo: `10.1007/s11694-025-03625-8`) |
| **Condición experimental descrita en Zenodo** | Secado de granos de café verde (*green coffee beans*) comparando perfiles de temperatura central y tiempos de secado hasta alcanzar una humedad objetivo de **11–12 % (base húmeda)** bajo 3 métodos: *microwave drying with mixing*, *microwave drying without mixing* y *conventional oven drying*. | Verificado en resumen público de Zenodo |
| **Versión, licencia exacta del dataset e institución** | No impresas en los resúmenes recuperados de Zenodo; el artículo en Springer Nature se encuentra bajo modelo de suscripción estándar. | **Pendiente de confirmar** (requiere descarga directa de metadatos completos de Zenodo/Springer) |
| **Contexto geográfico de los experimentos** | Ensayos de laboratorio de los autores en su centro de investigación (no en La Libertad, Perú). | Inferido / Verificado que no corresponde a Perú |

- **Referencias bibliográficas propuestas para el artículo actualizado (formato IEEE / Ingeniare):**
  - *Dataset:* B. Alfaifi and A. A. Mohamed, “Drying coffee beans with an innovative microwave mixing system: Heat uniformity and drying kinetics”, Zenodo, 2025, doi: `10.5281/zenodo.16729583`.
  - *Artículo asociado:* B. Alfaifi et al., “Drying coffee beans with an innovative microwave mixing system: heat uniformity and drying kinetics”, *Journal of Food Measurement and Characterization*, 2025, doi: `10.1007/s11694-025-03625-8`.

---

### 4.3. Caracterización del conjunto de datos original

Inspección directa de `articulo/Table S1 - for reviewing purpose.xlsx` (`openpyxl` y `pandas.read_excel(..., skiprows=13)`):

- **Estructura general:** 1 hoja (`Sheet1`), dimensiones `50 415` filas × `16` columnas (`A1:P50415`), `0` celdas combinadas, `152 854` fórmulas Excel en las columnas resumen (`Mean` y `SD`).
- **Filas vacías y encabezados:** Las filas `1` a `12` están completamente vacías. La fila `13` contiene los encabezados de grupo (`B13`: `MW with Mixing`, `G13`: `MW withou Mixing` *[error tipográfico en el original]*, `L13`: `Oven`). La fila `14` contiene los 16 encabezados de columna. Las filas `15` a `50 415` contienen `50 401` instantes temporales desde `0` s hasta `50 400` s (`14,000 h`) con paso constante de **`1` segundo** (`diff == 1.0`).

| Índ. col. | Nombre original (fila 14) | Grupo (fila 13) | Tipo | Unidad | Definición e interpretación física | Uso en ETL (`prepare_zenodo_dataset.py`) |
| :---: | :--- | :--- | :---: | :---: | :--- | :--- |
| `0` (`A`) | `Time (sec)` | — | `int64` | s | Tiempo transcurrido desde el inicio del ensayo (`0` a `50 400` s). | Filtro `t_sec % 60 == 0` y conversión a `Tiempo_Transcurrido_Min` y `Tiempo_Restante_Horas`. |
| `1–3` (`B–D`) | `Trial 1 (°C)` .. `Trial 3 (°C)` | `MW with Mixing` | `float64` | °C | Temperatura central del grano durante secado por microondas con mezclado. | Extraídas con etiqueta `Metodo_Secado = "MW with Mixing"`, `Trial 1..3`. |
| `4–5` (`E–F`) | `Mean`, `SD` | `MW with Mixing` | Fórmulas | °C | Media y desviación estándar entre `Trial 1..3`. | **Descartadas** por el ETL. |
| `6–8` (`G–I`) | `Trial 1 (°C)` .. `Trial 3 (°C)` | `MW withou Mixing` | `float64` | °C | Temperatura central del grano durante secado por microondas estático. | Extraídas con etiqueta `Metodo_Secado = "MW without Mixing"`, `Trial 1..3`. |
| `9–10` (`J–K`) | `Mean`, `SD` | `MW withou Mixing` | Fórmulas | °C | Media y desviación estándar entre `Trial 1..3`. | **Descartadas** por el ETL. |
| `11–13` (`L–N`) | `Trial 1 (°C)` .. `Trial 3 (°C)` | `Oven` | `float64` | °C | Temperatura central del grano durante secado en horno convectivo. | Extraídas con etiqueta `Metodo_Secado = "Oven"`, `Trial 1..3`. |
| `14–15` (`O–P`) | `Mean`, `SD` | `Oven` | Fórmulas | °C | Media y desviación estándar entre `Trial 1..3`. | **Descartadas** por el ETL. |

*Precisión física:* Según el registro de Zenodo, las temperaturas registradas corresponden a **perfiles de temperatura central del grano de café** (*central temperature profiles*), no a temperatura ambiental ni del aire de la cámara.

---

### 4.4. Reconstrucción de los experimentos originales

El conjunto original comprende **3 tratamientos (métodos de secado)** × **3 repeticiones (`Trial 1`, `Trial 2`, `Trial 3`)** = **9 unidades experimentales físicas independientes**, con un total de **229 281 mediciones individuales de temperatura** a 1 Hz:

| Tratamiento (`Metodo_Secado`) | Repetición | Col. Excel | Obs. originales (1 Hz) | Tiempo total | Temp. mín (°C) | Temp. máx (°C) | Temp. media (°C) | Filas tras ETL (60 s) |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `MW with Mixing` | `Trial 1` | `B` (1) | 7714 | 7713 s (2,143 h) | 22,50 | 56,20 | 46,65 | 129 |
| `MW with Mixing` | `Trial 2` | `C` (2) | 7714 | 7713 s (2,143 h) | 21,50 | 56,00 | 46,70 | 129 |
| `MW with Mixing` | `Trial 3` | `D` (3) | 7714 | 7713 s (2,143 h) | 21,20 | 56,20 | 46,47 | 129 |
| `MW without Mixing` | `Trial 1` | `G` (6) | 18 312 | 18 311 s (5,086 h) | 22,00 | 56,90 | 47,81 | 306 |
| `MW without Mixing` | `Trial 2` | `H` (7) | 18 312 | 18 311 s (5,086 h) | 20,60 | 56,10 | 47,70 | 306 |
| `MW without Mixing` | `Trial 3` | `I` (8) | 18 312 | 18 311 s (5,086 h) | 21,40 | 55,90 | 47,64 | 306 |
| `Oven` | `Trial 1` | `L` (11) | 50 401 | 50 400 s (14,000 h) | 22,30 | 55,90 | 49,50 | 841 |
| `Oven` | `Trial 2` | `M` (12) | 50 401 | 50 400 s (14,000 h) | 24,10 | 56,00 | 49,99 | 841 |
| `Oven` | `Trial 3` | `N` (13) | 50 401 | 50 400 s (14,000 h) | 24,30 | 56,00 | 50,24 | 841 |
| **Total (9 unidades)** | — | — | **229 281** | — | **20,60** | **56,90** | — | **3828** |

- **Parámetros no disponibles en `Table S1` ni en el resumen de Zenodo:** Temperatura nominal de consigna del horno, potencia exacta del magnetrón de microondas (W), masa inicial del lote (g), humedad inicial exacta (%) y variedad botánica exacta del café verde (solo se acredita humedad final objetivo **11–12 % base húmeda** en Zenodo).
- **Independencia:** Las 9 corridas (`3 tratamientos × 3 repeticiones`) representan 9 unidades experimentales independientes; dentro de cada unidad, las observaciones consecutivas cada 1 s o 60 s son **mediciones repetidas altamente autocorrelacionadas**.

---

### 4.5. Auditoría del proceso ETL

Análisis de `src/ml/prepare_zenodo_dataset.py` (`process_zenodo_excel`, líneas 23–84):

```mermaid
flowchart LR
    A["Table S1 - for reviewing purpose.xlsx\n(50 415 filas × 16 cols)"] -->|"pd.read_excel(skiprows=13)\nL44"| B["Tabla cruda\n(50 401 filas × 16 cols)"]
    B -->|"Selección cols [1,2,3], [6,7,8], [11,12,13]\n+ dropna() por serie (L46-57)"| C["9 series temporales\n(229 281 lecturas a 1 Hz)"]
    C -->|"Submuestreo determinista\nt_sec % 60 == 0 (L64)"| D["3828 filas seleccionadas\n(paso 60 s, sin interpolar)"]
    D -->|"Cálculo Tiempo_Transcurrido_Min\ny Tiempo_Restante_Horas (L66-75)"| E["DataFrame limpio\n(dropna + reset_index, L80)"]
    E -->|"to_csv(index=False)\nL83"| F["data/dataset_secado_cafe.csv\n(3828 filas × 5 cols)"]
```

- **Naturaleza del intervalo de 60 segundos (`L64`):** Corresponde estrictamente a **selección / submuestreo determinista de mediciones reales existentes** (`if t_sec % step_seconds == 0`), **no** a interpolación, duplicación ni generación sintética.

| Etapa | Entrada | Operación (`línea`) | Salida | Reg. entrada | Reg. salida | Evidencia |
| :--- | :--- | :--- | :--- | :---: | :---: | :--- |
| **Extracción** | `Table S1 ...xlsx` (`Sheet1`) | `pd.read_excel(skiprows=13)` (`L44`) | `raw_df` (16 cols) | 50 415 filas | 50 401 | `prepare_zenodo_dataset.py:44` |
| **Selección de series** | `raw_df` | Iteración sobre 9 columnas de ensayos + `.dropna()` (`L46-57`) | 9 series 1 Hz (descarta `Mean`/`SD`) | 229 281 lecturas | 229 281 | `prepare_zenodo_dataset.py:46-57` |
| **Submuestreo** | 9 series 1 Hz | Filtro `t_sec % 60 == 0` (`L64`) | 1 lectura cada 60 s | 229 281 | **3828** | `prepare_zenodo_dataset.py:64` |
| **Transformación** | Filas submuestreadas | `t_sec / 60.0` (1 dec.), `(max_time_sec - t_sec) / 3600.0` (3 dec.), `round(temp, 2)` (`L66-75`) | Tabla larga (`Metodo_Secado`, `Trial`, ...) | 3828 | 3828 | `prepare_zenodo_dataset.py:60-75` |
| **Carga** | `clean_df` | `.dropna().reset_index(drop=True)` + `.to_csv(index=False)` (`L80-83`) | `data/dataset_secado_cafe.csv` | 3828 | **3828** | `prepare_zenodo_dataset.py:80-83` |

---

### 4.6. Reproducción controlada del ETL

Se ejecutó `process_zenodo_excel()` apuntando hacia una ruta temporal aislada (`dataset_repro.csv`) sin modificar `data/dataset_secado_cafe.csv`:

- **Dimensiones y estructura:** `3828 × 5` en ambos archivos; nombres de columnas, tipos de datos y orden de filas idénticos (`df_repro.equals(df_active) == True`).
- **Comparación de hashes SHA-256:**
  - `data/dataset_secado_cafe.csv` (activo): `7340c724655c70460aea6665acacc79120b4a18ce35c5426cb93a6323c648711` (`3829` saltos `LF`).
  - `dataset_repro.csv` (temporal Windows): `b86c0cae05ac252aa606d94fd82c07ab5fee334dd2273c7d5c12ccc4424d8ccd` (`3829` saltos `CRLF`).
  - Al normalizar saltos de línea (`\r\n` $\rightarrow$ `\n`), la comparación byte a byte resulta **`True`**.
- **Dictamen:** El proceso ETL es **reproducible con diferencias de formato (únicamente terminadores de línea LF vs. CRLF de sistema operativo)** y **100 % idéntico en contenido numérico y semántico**.

---

### 4.7. Caracterización y diccionario del dataset resultante

Verificado directamente en `data/dataset_secado_cafe.csv`: **3828 filas × 5 columnas**.

| Variable | Tipo | Unidad | Definición | Categorías / Rango | Papel en `DryingPredictor` | Relación con sensores IoT |
| :--- | :---: | :---: | :--- | :--- | :--- | :--- |
| `Metodo_Secado` | `object` | — | Tratamiento térmico aplicado. | `"Oven"` (2523), `"MW without Mixing"` (918), `"MW with Mixing"` (387). | **Predictor categórico** (`OneHotEncoder` en train e inferencia). | No medido por sensor; seleccionado en software (`DEFAULT_DRYING_METHOD = "Oven"`). |
| `Trial` | `object` | — | Identificador de repetición dentro de cada tratamiento. | `"Trial 1"` (1276), `"Trial 2"` (1276), `"Trial 3"` (1276). | **Identificador de agrupamiento** (separa Train `Trial 1–2` vs Test `Trial 3`). | No aplica en inferencia en vivo. |
| `Tiempo_Transcurrido_Min` | `float64` | min | Tiempo desde el inicio del ensayo (`t_sec / 60`). | `0,0` a `840,0` min (`0–14 h`). | **Variable auxiliar** (excluida de `FEATURE_COLUMNS`). | Análogo al tiempo transcurrido de corrida en SQLite. |
| `Temp_Grano` | `float64` | °C | Temperatura central de la masa de grano. | `20,60` a `56,80` °C. | **Predictor numérico** (`passthrough` en train e inferencia). | Mapeado directamente a la sonda **DS18B20** (`temp_grano`). |
| `Tiempo_Restante_Horas` | `float64` | h | Tiempo restante hasta alcanzar la duración total del ensayo. | `0,000` a `14,000` h. | **Variable objetivo** (`TARGET_COLUMN`). | Salida predicha en horas hacia Streamlit (`DryingPredictor.predict`). |

---

### 4.8. Análisis de calidad de datos

| Problema evaluado | Método de detección | Cantidad | Porcentaje | Interpretación | Acción recomendada |
| :--- | :--- | :---: | :---: | :--- | :--- |
| Valores faltantes (`NaN`) | `df.isnull().sum()` | 0 | 0,00 % | Dataset completo sin celdas vacías. | Ninguna. |
| Duplicados exactos de fila | `df.duplicated().sum()` | 0 | 0,00 % | No hay filas repetidas en `(Metodo, Trial, Tiempo)`. | Ninguna. |
| **Colisiones / duplicados de predictores** | `df.duplicated(subset=["Metodo_Secado", "Temp_Grano"])` | **3345** | **87,38 %** | Misma combinación `(Metodo_Secado, Temp_Grano)` ocurre en múltiples instantes distintos (mesetas térmicas). Limita la capacidad de distinguir inicio vs. fin solo con `Temp_Grano`. | Documentar como limitación estructural del conjunto de predictores actual. |
| Categorías inválidas | Comparación vs `DRYING_METHODS` | 0 | 0,00 % | Solo las 3 categorías válidas. | Ninguna. |
| Valores negativos | `Tiempo < 0` | 0 | 0,00 % | Sin tiempos negativos. | Ninguna. |
| Fuera de rango físico DS18B20 (`-10..85 °C`) | Filtro booleano | 0 | 0,00 % | Todas las temperaturas dentro del rango del sensor. | Ninguna. |
| **Temperaturas $> 45,0\text{ °C}$ (umbral crítico café)** | `Temp_Grano > 45.0` | **3133** | **81,84 %** | Refleja operación en horno/microondas (46–56 °C), superior al umbral crítico agronómico del nodo IoT (`45,0 °C`). | Declarar explícitamente en el desajuste de dominio (`4.16`). |
| Saltos temporales o desorden cronológico | `diff()` de `Tiempo_Transcurrido_Min` por `(Metodo, Trial)` | 0 | 0,00 % | Paso estrictamente monótono de `1,0 min`. | Ninguna. |
| Variaciones rápidas de temperatura | `|ΔT| > 5,0 °C/min` | 244 | 6,39 % | Máx. `15,40 °C/min`; transiciones válidas por calentamiento rápido en microondas / enfriamiento inicial. | Conservar (fenómeno experimental válido). |
| Valores atípicos univariados (`Temp_Grano`) | Criterio `1,5 × IQR` (`[36,80; 61,60] °C`) | 25 | 0,65 % | Corresponden a los primeros minutos de calentamiento desde temperatura ambiente (`20,6–36,7 °C`). | **No eliminar:** son datos válidos de arranque térmico. |

---

### 4.9. Estadísticos descriptivos

*Método de cálculo:* `ddof = 1` para desviación estándar (`DE`) y varianza (`Var`); cuartiles por interpolación lineal estándar (`pandas.quantile`).

#### A. Dataset completo ($n = 3828$ filas derivadas de $N = 9$ ensayos)

| Variable | $n$ | Media | Mediana | DE | Varianza | Mín | Q1 | Q3 | Máx | IQR |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `Tiempo_Transcurrido_Min` (min) | 3828 | 319,860 | 254,000 | 246,615 | 60 818,744 | 0,000 | 106,000 | 521,250 | 840,000 | 415,250 |
| `Temp_Grano` (°C) | 3828 | 49,014 | 49,500 | 4,203 | 17,667 | 20,600 | 46,100 | 52,300 | 56,800 | 6,200 |
| `Tiempo_Restante_Horas` (h) | 3828 | 5,333 | 4,234 | 4,109 | 16,882 | 0,000 | 1,769 | 8,687 | 14,000 | 6,918 |

#### B. Por método de secado y por Trial (filas derivadas)

| Agrupación | $n$ (%) | `Temp_Grano` Media ± DE (Mediana, Mín–Máx) [°C] | `Tiempo_Restante_Horas` Media ± DE (Mín–Máx) [h] |
| :--- | :---: | :---: | :---: |
| `Oven` (3 trials) | 2523 (65,91 %) | 49,895 ± 3,752 (50,500; 22,300–56,000) | 7,000 ± 4,047 (0,000–14,000) |
| `MW without Mixing` (3 trials) | 918 (23,98 %) | 47,652 ± 4,311 (47,500; 20,600–56,800) | 2,545 ± 1,473 (0,003–5,086) |
| `MW with Mixing` (3 trials) | 387 (10,11 %) | 46,498 ± 4,818 (46,400; 21,200–56,100) | 1,076 ± 0,621 (0,009–2,143) |
| `Trial 1` (3 métodos) | 1276 (33,33 %) | 48,784 ± 4,229 (49,150; 22,000–56,800) | 5,333 ± 4,110 (0,000–14,000) |
| `Trial 2` (3 métodos) | 1276 (33,33 %) | 49,058 ± 4,115 (49,400; 20,600–56,000) | 5,333 ± 4,110 (0,000–14,000) |
| `Trial 3` (3 métodos) | 1276 (33,33 %) | 49,199 ± 4,257 (49,900; 21,200–56,100) | 5,333 ± 4,110 (0,000–14,000) |

#### C. Por unidad experimental independiente ($N = 9$)

| Unidad experimental | $n$ (60 s) | `Temp_Grano` Media ± DE [°C] | `Temp_Grano` Mín–Máx [°C] | `Tiempo_Restante_Horas` Mín–Máx [h] |
| :--- | :---: | :---: | :---: | :---: |
| `MW with Mixing` · `Trial 1` | 129 | 46,512 ± 4,723 | 22,60–56,10 | 0,009–2,143 |
| `MW with Mixing` · `Trial 2` | 129 | 46,541 ± 5,010 | 21,50–55,80 | 0,009–2,143 |
| `MW with Mixing` · `Trial 3` | 129 | 46,441 ± 4,753 | 21,20–56,10 | 0,009–2,143 |
| `MW without Mixing` · `Trial 1` | 306 | 47,816 ± 4,343 | 22,00–56,80 | 0,003–5,086 |
| `MW without Mixing` · `Trial 2` | 306 | 47,584 ± 4,333 | 20,60–55,80 | 0,003–5,086 |
| `MW without Mixing` · `Trial 3` | 306 | 47,556 ± 4,265 | 21,40–55,40 | 0,003–5,086 |
| `Oven` · `Trial 1` | 841 | 49,485 ± 3,907 | 22,30–55,80 | 0,000–14,000 |
| `Oven` · `Trial 2` | 841 | 49,980 ± 3,529 | 24,10–56,00 | 0,000–14,000 |
| `Oven` · `Trial 3` | 841 | 50,220 ± 3,777 | 24,30–56,00 | 0,000–14,000 |

---

### 4.10. Construcción de la variable objetivo

- **Variable objetivo:** `Tiempo_Restante_Horas` (horas, `float64`, redondeado a 3 decimales).
- **Fórmula verificada en `src/ml/prepare_zenodo_dataset.py:60-67`:**

$$\text{Tiempo\_Restante\_Horas}(t) = \text{round}\left(\max\left(0,\; \frac{t_{\max} - t}{3600}\right),\; 3\right)$$

donde $t$ es `Time (sec)` (múltiplo de 60 s) y $t_{\max}$ es el último instante registrado en el ensayo (`7713 s` para `MW with Mixing`, `18 311 s` para `MW without Mixing`, `50 400 s` para `Oven`).
- **Naturaleza:** **Tiempo restante calculado retrospectivamente** a partir de la duración total observada en cada ensayo experimental. No existen valores negativos gracias a `max(0.0, ...)`. En `MW with Mixing` (`7713 % 60 = 33 s`) y `MW without Mixing` (`18311 % 60 = 11 s`), la última muestra cada 60 s no coincide con el segundo final exacto, por lo que el mínimo es `0,009 h` y `0,003 h` respectivamente.
- **Condición de finalización:** En Zenodo se acredita una humedad objetivo de **11–12 % (base húmeda)**, compatible con la cota superior del rango comercial mencionado en el artículo (**10 %–12 %**), aunque sin mediciones por debajo del 11 %.
- **Implicación científica:** El cálculo retrospectivo de la etiqueta es **válido como construcción de *ground truth*** (pues $t_{\max}$ no se entrega como predictor), pero implica que el modelo aprende únicamente cuánto falta hasta la duración fija de ese tratamiento bajo condiciones controladas de laboratorio.

---

### 4.11. Selección de variables predictoras

- **Variables que ingresan al modelo (`src/config.py:48`):** `Metodo_Secado` (categórica) y `Temp_Grano` (numérica).
- **Evaluación individual de variables:**
  - **`Temp_Grano`:** Presente en `Table S1` y en el DS18B20 del nodo IoT. Física y operativamente compatible, aunque su rango en Zenodo (`20,6–56,8 °C`) excede el umbral crítico del nodo (`45 °C`).
  - **`Metodo_Secado`:** Presente en `Table S1` como tratamiento experimental. En el nodo IoT no proviene de un sensor sino de selección de software (`"Oven"` por defecto).
  - **`Tiempo_Transcurrido_Min`:** Presente en el CSV (`0–840 min`), **excluida** de `FEATURE_COLUMNS` (correcto, pues su combinación con `Metodo_Secado` permitiría memorizar $t_{\max} - t$).
  - **`Temp_Ambiente`, `Hum_Ambiente`, `DPV`, `Hum_Grano`:** **Ausentes** en `Table S1` y en `data/dataset_secado_cafe.csv`; aunque `DHT22` mide temperatura y humedad ambiente en el nodo físico, el modelo actual no las utiliza.

---

### 4.12. Compatibilidad entre dataset y sistema IoT

| Variable del dataset | Significado físico en Zenodo | Fuente en ejecución IoT | Sensor / Mecanismo | Compatibilidad | Limitaciones |
| :--- | :--- | :--- | :--- | :---: | :--- |
| `Temp_Grano` | Temperatura central del grano de café (°C) | `temp_grano` en trama `TEL` | Sonda **DS18B20** (`D3`) | **Alta (en concepto)** / **Baja (en rango)** | 81,84 % de Zenodo supera `45 °C` (límite crítico del prototipo); en demo (`23 °C`) el modelo recibe temperaturas mucho menores a las de horno/MW. |
| `Metodo_Secado` | Tratamiento de laboratorio (`Oven`, `MW with Mixing`, `MW without Mixing`) | Parámetro `metodo_secado` (defecto `"Oven"`) | Selección software en `DryingPredictor.predict()` | **Baja (desajuste dominio)** | Ninguna de las 3 categorías representa secado solar en patio/marquesina. |
| *Ausente* (`Temp_Amb`, `Hum_Amb`) | No registradas en `Table S1` | `t_amb`, `hum` en trama `TEL` | Sensor **DHT22** (`D2`) | **No usadas por ML** | `DryingPredictor.predict(t_amb, hum, t_grano)` ignora las dos primeras por compatibilidad heredada (`model_manager.py:270-272`). |

- **Comportamiento ante método no visto en entrenamiento (`model_manager.py:85,237-246`):** `_normalize_method_name()` mapea cualquier texto desconocido a `"Oven"` (nunca pasa una categoría no entrenada al `OneHotEncoder`, y además `handle_unknown='ignore'` está activado).

---

### 4.13. Distribución por etapas de secado

*(Nota: Las frecuencias reflejan distribución de observaciones en el dataset, **no** desempeño predictivo.)*

| Subconjunto | $n$ | Orig: `> 30 h` | Orig: `10–30 h` | Orig: `≤ 10 h` | Alt: `0–2 h` | Alt: `> 2–5 h` | Alt: `> 5–10 h` | Alt: `> 10–14 h` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Dataset completo** | **3828** | 0 | 720 | **3108** | 1083 | 1107 | 918 | 720 |
| `MW with Mixing` | 387 | 0 | 0 | 387 | 360 | 27 | 0 | 0 |
| `MW without Mixing` | 918 | 0 | 0 | 918 | 360 | 540 | 18 | 0 |
| `Oven` | 2523 | 0 | 720 | 1803 | 363 | 540 | 900 | 720 |
| `Trial 1` (Train) | 1276 | 0 | 240 | 1036 | 361 | 369 | 306 | 240 |
| `Trial 2` (Train) | 1276 | 0 | 240 | 1036 | 361 | 369 | 306 | 240 |
| **Train (`Trial 1 y 2`)** | **2552** | 0 | 480 | **2072** | 722 | 738 | 612 | 480 |
| **Test (`Trial 3`)** | **1276** | 0 | 240 | **1036** | 361 | 369 | 306 | 240 |

- **Verificación:** Se confirma exactamente la cifra de **3108 filas** en `≤ 10 h` (`81,19 %` del dataset). Dado que el máximo del dataset es `14,0 h`, los intervalos originales (`> 30 h`) quedan vacíos y se proponen los tramos alternativos `0–2 h`, `> 2–5 h`, `> 5–10 h` y `> 10–14 h` para el análisis de errores por etapa.

---

### 4.14. Auditoría de entrenamiento, validación y prueba

- **Partición actual (`model_manager.py:167-174`):**
  - **Entrenamiento (`Trial 1` + `Trial 2`):** **2552 filas** (`66,67 %`), **6 unidades experimentales** (`2` repeticiones × `3` métodos: `Oven` 1682, `MW without Mixing` 612, `MW with Mixing` 258).
  - **Prueba (`Trial 3`):** **1276 filas** (`33,33 %`), **3 unidades experimentales** (`1` repetición × `3` métodos: `Oven` 841, `MW without Mixing` 306, `MW with Mixing` 129).
  - **Semilla aleatoria:** `RF_RANDOM_STATE = 42` en el modelo; la partición por `Trial` es **determinista**.
- **Identificadores de agrupamiento:** Los valores `"Trial 1"`, `"Trial 2"` y `"Trial 3"` **no son globales**, sino locales dentro de cada método. Si se aplicara `GroupKFold` usando solo `Trial`, se mezclarían los 3 métodos bajo 3 grupos artificiales; **la clave correcta de agrupación para unidad experimental independiente es `unit_id = Metodo_Secado + "_" + Trial` (9 grupos)**.
- **Estrategias viables:**
  - *Partición por réplica (`Trial 1–2` vs `Trial 3`):* Apropiada como evaluación fija (0 solapamiento de ensayos físicos).
  - *Validación cruzada agrupada por ensayo dentro de método (`GroupKFold(n_splits=3)` por `Trial`, equivalente a Leave-One-Trial-Out):* Viable y recomendable como complemento.
  - *Evaluación por tratamiento no observado (Leave-One-Method-Out):* **No viable** con solo 3 métodos categóricos en `OneHotEncoder` (el método excluido sería desconocido).
  - *Validación cruzada aleatoria por filas:* **Metodológicamente inapropiada** por alta autocorrelación temporal (paso 60 s).

---

### 4.15. Evaluación de fuga de información

| Riesgo analizado | Estado | Severidad | Evidencia y explicación | Recomendación |
| :--- | :---: | :---: | :--- | :--- |
| Presencia de variable objetivo en predictores | **Descartado** | — | `FEATURE_COLUMNS = ['Metodo_Secado', 'Temp_Grano']` (`src/config.py:48`). | Mantener. |
| Uso de `Tiempo_Transcurrido_Min` como predictor | **Descartado** | — | Aunque está en el CSV, no ingresa a `FEATURE_COLUMNS`. | Mantener excluida. |
| Solapamiento de un mismo ensayo entre Train y Test | **Descartado** | — | `Trial 1–2` y `Trial 3` separan las 9 unidades físicas sin solapamiento (`model_manager.py:167-174`). | Documentar clave `(Metodo_Secado, Trial)`. |
| Preprocesamiento ajustado sobre todo el dataset | **Descartado** | — | `OneHotEncoder` se ajusta dentro del `Pipeline` únicamente sobre `X_train` (`model_manager.py:89-97,182`). | Mantener uso de `Pipeline`. |
| **Fuga por ruta alternativa en ausencia de `Trial`** | **Potencial** | Media | Si falta `'Trial'`, `train()` cae en `train_test_split` aleatorio por filas (`model_manager.py:176-179`), lo que mezclaría puntos adyacentes de una misma serie. | Exigir siempre `Trial` o `run_id` en datos reales. |
| **Desbalance y dependencia temporal en métricas agregadas** | **Confirmado** | Alta | `Oven` representa `65,91 %` de las filas y las filas cada 60 s son dependientes; un $R^2$ global queda dominado por `Oven`. | Reportar métricas desglosadas por `Metodo_Secado` y por ensayo. |
| **Colisiones de `(Metodo_Secado, Temp_Grano)` (3345 duplicados)** | **Confirmado** | Alta | No es fuga, sino ambigüedad física: una misma temperatura ocurre en distintas horas del ensayo, limitando la precisión alcanzable sin una variable de progreso o humedad. | Declarar como restricción estructural del modelo. |

---

### 4.16. Representatividad y validez externa

- **Comparación de condiciones:**
  - *Dataset Zenodo:* Café verde en horno convectivo (`Oven`, 14 h) y microondas (`MW`, 2,14–5,09 h), temperatura central del grano `20,6–56,8 °C` (`81,84 %` $> 45\text{ °C}$), laboratorio controlado, humedad final `11–12 %`.
  - *Escenario objetivo (La Libertad):* Secado solar en patios o marquesinas rústicas (`> 24–48 h`), temperaturas seguras SCA/Cenicafé `35–40 °C` (crítico `45 °C`), clima variable (neblina, lluvias, alta HR), prototipo IoT solo con ventilador (`ENABLE_HEATER=0`) y consigna demo `23 °C`.
- **Niveles de validez:**
  - **Validez interna sobre los 9 ensayos Zenodo:** Alta (datos experimentales reales y ETL 100 % reproducible).
  - **Generalización a nuevos ensayos de horno/MW similares:** Moderada (sujeta al límite de solo 3 réplicas por método).
  - **Generalización a secado solar en marquesinas/patios de La Libertad:** **No acreditada** (*domain shift* severo en método de transferencia de calor, rango térmico y duración).

---

### 4.17. Datos experimentales propios y simulados

- Inspección exhaustiva del repositorio confirmó que **`data/experimentos.db` NO existe** en el directorio de trabajo actual, ni existen archivos CSV exportados de corridas `ANTES`/`DESPUÉS` o registros MQTT grabados.
- Las únicas fuentes de datos no pertenecientes a Zenodo en el repo son:
  1. `doc/dataset_secado_cafe.csv` (`250 × 7`, **datos de origen no acreditado / legado**).
  2. Generadores sintéticos en código: `create_synthetic_dataset()` (`model_manager.py:52-78`), `VirtualNodePublisher` (`sim1..sim4`) y `demo_reading()` (`app.py:173`).
- **Conclusión:** No existen actualmente mediciones reales propias almacenadas en el repositorio que puedan mezclarse con el dataset de entrenamiento.

---

### 4.18. Recursos visuales y tablas para el artículo

Para la actualización del artículo en Fase 05/06 se dejan preparados los insumos numéricos ya verificados en `4.1`–`4.14` para los siguientes recursos prioritarios (evitando redundancia):
1. **Tabla de procedencia y condiciones experimentales de Zenodo** (consolidando `4.2` y `4.4`: 3 tratamientos, 9 unidades, 229 281 obs. a 1 Hz $\rightarrow$ 3828 filas a 60 s).
2. **Diagrama del proceso ETL** (Mermaid en `4.5`).
3. **Tabla de estadísticos descriptivos y distribución por etapas** (consolidando `4.9` y `4.13`, diferenciando filas derivadas vs. $N=9$ unidades).
4. **Matriz de compatibilidad dataset–sensores IoT** (consolidando `4.12`).
5. **Gráficos a generar en evaluación posterior (no generados aún):** Curvas temporales `Temp_Grano` vs `Tiempo_Transcurrido_Min` por ensayo (`9` curvas), dispersión observado vs. predicho (`Trial 3`), importancia de variables (`Metodo_Secado` + `Temp_Grano`) y distribución de residuos.

---

### 4.19. Insumos científicos para la redacción posterior

- **Ficha 1 — Procedencia y ETL:** Dataset público Zenodo DOI `10.5281/zenodo.16729583` (Alfaifi & Mohamed, 2025; artículo DOI `10.1007/s11694-025-03625-8`). Archivo `Table S1 - for reviewing purpose.xlsx` (`50 401` instantes a 1 Hz). Submuestreo determinista cada 60 s (`t_sec % 60 == 0`) $\rightarrow$ `3828` filas × `5` cols. *Lo que NO puede afirmarse:* que represente 3828 experimentos independientes o ensayos en fincas de La Libertad.
- **Ficha 2 — Variable objetivo y predictores:** `Tiempo_Restante_Horas = max(0, (t_max - t)/3600)` calculado retrospectivamente; humedad objetivo acreditada en Zenodo: `11–12 %` (b.h.). Predictores: `Metodo_Secado` (One-Hot) y `Temp_Grano` (mapeada a `DS18B20`). *Lo que NO puede afirmarse:* que el modelo actual utilice `DHT22` (`Temp_Amb`, `Hum_Amb`) o `DPV` en la predicción.
- **Ficha 3 — Partición y validez externa:** `Trial 1–2` (`2552` filas, 6 unidades) para entrenamiento; `Trial 3` (`1276` filas, 3 unidades) para prueba; `3108` filas en etapa `≤ 10 h` (`1036` en `Trial 3`). *Lo que NO puede afirmarse:* validez directa en secado solar de La Libertad sin reentrenamiento por `run_id` (`train_from_labeled_runs`).

---

### 4.20. Protocolo recomendado de evaluación predictiva

Para la evaluación controlada en una fase posterior (sin ejecutarse aún):
- **Dataset y partición:** `data/dataset_secado_cafe.csv` (`3828` filas, `9` unidades `(Metodo_Secado, Trial)`). Evaluación principal: `Train = Trial 1 y 2` (`2552`), `Test = Trial 3` (`1276`). Evaluación complementaria: **Leave-One-Trial-Out (3 pliegues agrupados por `Trial`)** sobre las 9 unidades.
- **Modelos:** Principal: `Pipeline(OneHotEncoder(DRYING_METHODS) + RandomForestRegressor(100, max_depth=12, random_state=42))`. Línea base de comparación: `DummyRegressor(mean)` y `LinearRegression` (o `Ridge`) con el mismo `OneHotEncoder`.
- **Métricas:** $R^2$, $\text{MAE}$ (h), $\text{RMSE}$ (h) globales, **desglosados por `Metodo_Secado`**, por unidad experimental (`9` ensayos) y por tramos temporales (`0–2 h`, `>2–5 h`, `>5–10 h`, `>10–14 h`).
- **Dependencia temporal y pruebas estadísticas:** Dado que existen solo **$N = 9$ unidades experimentales independientes** (`3` en prueba), **no es metodológicamente válido** aplicar bootstrap simple fila a fila ni pruebas de Wilcoxon/Shapiro-Wilk asumiendo 1276 observaciones independientes; en su lugar, se recomienda **bootstrap por bloques** (remuestreo dentro de tramos o por ensayo) o reportar la variabilidad entre los 3 `Trials` sin sobreinterpretar $p$-valores con $N=3$ en prueba.

---

### 4.21. Seguimiento de brechas de la Fase 03

| ID Brecha | Estado tras Fase 04 | Detalle de actualización |
| :--- | :--- | :--- |
| `BRECHA-012` *(Dataset y procedencia)* | **Resuelta documentalmente** | Verificados DOI Zenodo `10.5281/zenodo.16729583`, artículo `10.1007/s11694-025-03625-8`, `3828` filas y relación con `doc/dataset_secado_cafe.csv`. |
| `BRECHA-013` *(Proceso ETL)* | **Resuelta y reproducida** | ETL reproducido en entorno aislado (`df_repro.equals(df_active) == True`, diferencia solo LF vs CRLF). |
| `BRECHA-014` *(Variables predictoras)* | **Verificada** | Confirmado uso exclusivo de `Metodo_Secado` + `Temp_Grano` y `3345` colisiones de predictores. |
| `BRECHA-015` *(Etapa final ≤ 10 h)* | **Verificada** | Confirmadas `3108` filas `≤ 10 h` (`1036` en `Trial 3`) y rango `0–14 h`. |
| `BRECHA-016` *(Modelo, split y sklearn)* | **Parcialmente resuelta** | Auditada partición `Trial 1–2` vs `Trial 3` y clave `(Metodo_Secado, Trial)`; pendiente evaluación numérica controlada. |
| `BRECHA-019` *(Recálculo de métricas)* | **Pendiente (siguiente fase)** | Protocolo definido en `4.20`; métricas no ejecutadas en Fase 04 por restricción. |
| `BRECHA-024` *(Referencias Zenodo)* | **Parcialmente resuelta** | Referencias exactas de Zenodo y *J. Food Meas. Charact.* listas; pendiente limpieza del desfase `[17]`–`[30]`. |

---

### 4.22. Matriz de trazabilidad y reproducibilidad

- **Comandos reproducibles de inspección (solo lectura):**
  - Verificación de hashes y reproducción aislada del ETL: `process_zenodo_excel(excel_path=Path("articulo/Table S1 - for reviewing purpose.xlsx"), output_csv_path=Path("<temp>/dataset_repro.csv"), step_seconds=60)`.
  - Verificación de equivalencia: `pd.read_csv(repro).equals(pd.read_csv("data/dataset_secado_cafe.csv"))` $\rightarrow$ `True`.
  - Conteo de unidades experimentales: `df.groupby(["Metodo_Secado", "Trial"]).size()` $\rightarrow$ `9` grupos (`129 × 3`, `306 × 3`, `841 × 3`).
- **Archivos fuente verificados:** `articulo/Table S1 - for reviewing purpose.xlsx` (`Sheet1`, filas `13–50415`, cols `A–P`), `src/ml/prepare_zenodo_dataset.py:23-84`, `data/dataset_secado_cafe.csv`, `doc/dataset_secado_cafe.csv`, `src/ml/model_manager.py:52-295`, `src/config.py:21-57`, `models/modelo_secado.pkl`.

---

### 4.23. Información pendiente de verificar

1. Licencia exacta asignada al registro Zenodo `10.5281/zenodo.16729583` y parámetros físicos detallados del ensayo (temperatura del horno, potencia de microondas, masa inicial y variedad de café) contenidos en el texto completo del artículo `10.1007/s11694-025-03625-8`.
2. Ejecución controlada del protocolo `4.20` para obtener las métricas vigentes del modelo ($R^2$, $\text{MAE}$, $\text{RMSE}$, importancia de variables y residuos).
3. Ejecución controlada de `pytest` y `flutter test` para certificar el estado actual de las pruebas de software.

---

### 4.24. Conclusiones de la fase

La auditoría profunda de la Fase 04 permitió acreditar de manera verificable y reproducible la procedencia del conjunto de datos activo (`data/dataset_secado_cafe.csv`, `SHA-256: 7340c7...`): proviene de **9 ensayos experimentales de laboratorio** (3 métodos × 3 réplicas, `229 281` mediciones a 1 Hz) publicados por Alfaifi & Mohamed (2025) en Zenodo (`DOI 10.5281/zenodo.16729583`, artículo `10.1007/s11694-025-03625-8`). El script `src/ml/prepare_zenodo_dataset.py` aplica un submuestreo determinista cada 60 s sin interpolación, generando **3828 filas** reproducibles con exactitud numérica (`df_repro.equals(df_active) == True`) y cubriendo la etapa final de secado (`3108` filas $\le 10\text{ h}$).

No obstante, la auditoría reveló tres restricciones científicas determinantes que deberán reflejarse con total transparencia en el artículo actualizado: (1) las **3828 filas** no son muestras independientes sino series temporales de **9 ensayos**; (2) existe un **desajuste de dominio** significativo entre el dataset (horno y microondas hasta `56,8 °C`, `81,84 %` sobre `45 °C`) y el secado solar en patios/marquesinas de La Libertad; y (3) al usar únicamente `Metodo_Secado` y `Temp_Grano`, el `87,38 %` de las filas presenta colisiones de predictores. Queda establecido en `4.20` el protocolo estadísticamente riguroso para la evaluación predictiva posterior.

---

## FASE 05 — Extracción de evidencias técnicas y científicas

> **Propósito de la fase:** Consolidar las evidencias técnicas, matemáticas, metodológicas, documentales y visuales extraídas de las Fases 01–04 en insumos autosuficientes para redactar posteriormente las secciones del artículo científico en formato *Ingeniare*, sin acceso directo al repositorio ni ejecución de entrenamientos o pruebas.

---

### 5.1. Revisión de consistencia y aclaraciones de fases anteriores

Tras revisar íntegramente las Fases 01–04 registradas en este documento, se establecen las siguientes aclaraciones interpretativas obligatorias (sin alterar los registros históricos previos):

| Afirmación o clasificación previa | Aclaración / Corrección interpretativa | Justificación técnica |
| :--- | :--- | :--- |
| **9 corridas como unidades independientes (`4.4`, `4.14`)** | Son **9 unidades experimentales físicas independientes** (`3 tratamientos × 3 repeticiones`), pero dentro de cada una existen series temporales altamente autocorrelacionadas (1 Hz original, 60 s tras ETL). | No debe confundirse $N=9$ unidades experimentales con $n=3828$ filas derivadas al calcular intervalos de confianza o pruebas de hipótesis. |
| **229 281 mediciones originales vs. 3828 filas (`4.4`, `4.5`)** | Las `229 281` lecturas corresponden a la suma de las 9 series a 1 Hz en `Table S1`; las `3828` filas son un **submuestreo determinista cada 60 s** (`t_sec % 60 == 0`), sin interpolación. | Evita presentar las 3828 filas como si fueran 3828 ensayos distintos o datos interpolados artificialmente. |
| **Validez interna clasificada como «alta» (`4.16`)** | Debe interpretarse estrictamente como **consistencia documental e integridad del ETL sobre los datos publicados en Zenodo**, **no** como validación experimental propia ni como ausencia de restricciones del modelo. | Persisten `3345` colisiones de predictores `(Metodo_Secado, Temp_Grano)` (`87,38 %`) y falta la evaluación numérica vigente (Fase 06). |
| **Capacidad de generalización «moderada» a ensayos similares (`4.16`)** | Debe interpretarse con cautela: con solo **3 repeticiones por método** en condiciones de laboratorio y **sin métricas recalculadas aún**, la generalización incluso dentro del dominio horno/microondas es **limitada e hipotética** hasta ejecutarse la Fase 06. | Con $N=3$ réplicas por tratamiento, la variabilidad inter-ensayo no puede estimarse con alta potencia estadística. |
| **Ausencia de resultados predictivos actualizados (`3.12`, `4.20`)** | Ninguna métrica de `ARTICULO_FASE3.docx` ($R^2=0,90$, $\text{MAE}=2,02\text{ h}$) es aplicable al modelo actual; todo desempeño vigente queda pendiente de la **Fase 06**. | Cambiaron el dataset (800 $\rightarrow$ 3828 filas), los predictores (3 ambientales $\rightarrow$ `Metodo_Secado` + `Temp_Grano`) y el split (`Trial 1–2` vs `Trial 3`). |
| **Falta de experimentación propia y contexto La Libertad (`4.16`, `4.17`)** | `data/experimentos.db` no existe en el repositorio y el dataset de entrenamiento proviene de **horno convectivo y microondas** (Alfaifi & Mohamed, 2025), **sin secado solar** ni mediciones en fincas de La Libertad. | El artículo debe enmarcar el despliegue en La Libertad como **contexto de diseño y protocolo futuro**, no como validación ejecutada. |
| **Dataset activo vs. dataset legado `doc/` (`4.1`)** | `data/dataset_secado_cafe.csv` (`3828 × 5`) es el único dataset activo; `doc/dataset_secado_cafe.csv` (`250 × 7`) es un remanente sin trazabilidad que no participa en el sistema. | No deben combinarse ni confundirse en la redacción. |
| **Licencia de Zenodo pendiente (`4.2`, `4.23`)** | Aunque el DOI `10.5281/zenodo.16729583` y el artículo `10.1007/s11694-025-03625-8` están verificados, la **licencia exacta de reutilización** del registro Zenodo permanece pendiente de confirmación directa. | No declarar una licencia específica (p. ej. CC-BY) sin verificarla en la página de metadatos de Zenodo. |

---

### 5.2. Arquitectura tecnológica definitiva

La arquitectura actual corresponde a un sistema **híbrido Edge–Cloud orientado a eventos** (evidencia `EV-ARQ-001`):

| Componente | Responsabilidad | Ubicación | Entradas / Salidas | Protocolo / Tecnología | Estado de validación |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Nodo Arduino Nano** (`EV-ARQ-001`) | Muestreo cada 2 s, control térmico autónomo (`0,15 °C`) y alarma (`≥ 45 °C`) | Edge embebido | Sensores `DHT22`, `DS18B20` $\rightarrow$ `TEL,...`, LCD, LEDs, PWM | C++ / Arduino, USB Serial `9600 bps`, 1-Wire, I2C | Compilado en docs; pruebas sobre stubs C++ (`harness.cpp`); pendiente prueba física. |
| **Puente `SerialMqttBridge` + `SerialPortLease`** (`EV-ARQ-002`) | Acceso exclusivo al puerto USB, parseo `TEL`/CSV, correlación `REQ`/`ACK` y persistencia directa | Edge local (PC) | Serial RX/TX $\leftrightarrow$ JSON MQTT + SQLite | Python, `pySerial`, `msvcrt`/`fcntl`, `paho-mqtt` | Probado con `FakeSerial` en `test_mqtt.py`. |
| **Persistencia SQLite WAL** (`EV-ARQ-003`) | Almacenar corridas `ANTES`/`DESPUÉS`, mediciones deduplicadas y eventos | Edge local (`data/experimentos.db`) | Payloads reales $\rightarrow$ tablas `experimentos`, `mediciones`, `eventos` | SQLite3 (`WAL`, `FK=ON`, triggers inmutabilidad) | Probado en `test_persistence.py`; sin corridas reales en repo. |
| **Modelo `DryingPredictor`** (`EV-ARQ-004`) | Inferencia local del tiempo restante (h) y clasificación de etapa | Edge local (PC, dentro de `app.py` / `monitoring.py`) | `(Metodo_Secado, Temp_Grano)` $\rightarrow$ horas restantes | `scikit-learn` (`Pipeline`, `RandomForestRegressor`), `joblib` | Incompatibilidad `1.9.1` vs `1.7.2` en `.pkl`; evaluación vigente pendiente (Fase 06). |
| **Broker EMQX** (`EV-ARQ-005`) | Enrutamiento pub/sub remoto entre puente, clientes y nodos virtuales | Cloud (`cafes.duckdns.org:443`) | Tópicos `secado/{nodo}/...` | MQTT 3.1.1 sobre `WSS/TLS` (`ssl.CERT_REQUIRED`) | Conexión TLS verificada desde Python; ACL de producción pendientes. |
| **App Web Streamlit** (`EV-ARQ-006`) | Dashboard en vivo, gestión de corridas, control de hardware y diagnóstico ML | Edge local (`app.py :8501`) | EMQX WSS + SQLite + `DryingPredictor` $\rightarrow$ UI web | Streamlit `>=1.30`, Altair | `AppTest` en `test_streamlit_confirmation.py`; 2 vistas ocultas en menú lateral. |
| **App Móvil Flutter** (`EV-ARQ-007`) | Monitoreo remoto y control seguro multiplataforma (6 pantallas) | Cliente remoto (Android/Web/Desktop) | EMQX WSS (`telemetria`, `estado`, `ack`) $\leftrightarrow$ `cmd` | Flutter / Dart, `mqtt_client`, `flutter_secure_storage` | 44 pruebas reportadas; sin prueba en Android físico ni ACL reales. |
| **Nodos virtuales `sim1..sim4`** (`EV-ARQ-008`) | Generar telemetría sintética (`simulado=true`) para pruebas sin hardware | Cliente simulado (`virtual_nodes.py`) | Generador interno $\rightarrow$ `secado/simX/telemetria` | Python, `paho-mqtt` (no suscribe `cmd`) | Probado en `test_mqtt.py`; excluido de análisis real. |

- **Operación con vs. sin Internet:** **Operan sin Internet:** adquisición en Arduino, LCD/LEDs, control térmico autónomo y alarma `45 °C`, puente local serial $\rightarrow$ SQLite, inferencia local `DryingPredictor` y Modo Demostración en Streamlit. **Requieren Internet:** comunicación remota vía `EMQX` (`cafes.duckdns.org:443`) hacia Streamlit (con `MQTT_STREAMLIT_ENABLED=true`), la aplicación móvil Flutter, `MqttTelemetryRecorder` y `sim1..sim4`.

```mermaid
flowchart LR
    subgraph EDGE_NODE["1. Nodo Físico (Edge Embebido - Sin Internet)"]
        SENS["Sensores\nDHT22 (D2: T_amb, HR)\nDS18B20 (D3: T_grano)"]
        MCU["Arduino Nano (ATmega328P)\nLazo térmico (histéresis 0,15 °C)\nAlarma crítica >= 45,0 °C"]
        ACT["Actuadores y Salidas Locales\nVentilador PWM (D9)\nLCD 1602 I2C (A4/A5)\n3 LEDs (D4-D6)\nRelé D8 (ENABLE_HEATER=0)"]
        SENS --> MCU --> ACT
    end

    subgraph EDGE_GW["2. Gateway Local (Edge Computing - PC)"]
        LOCK["SerialPortLease\n(Bloqueo exclusivo OS)"]
        BR["SerialMqttBridge\n(src/mqtt/bridge.py)\nCorrelación REQ/ACK"]
        DB[("SQLite WAL\nexperimentos.db")]
        ML["DryingPredictor\n(RandomForestRegressor .pkl)\nInferencia local"]
        REC["MqttTelemetryRecorder\n(src/mqtt/recorder.py)"]
        STR["App Web Streamlit (:8501)\nMonitoreo, Control, Experimentos"]
        LOCK --- BR
        BR -->|"Persistencia directa"| DB
        STR <-->|"Consultas/Indicadores"| DB
        STR -->|"Inferencia local"| ML
    end

    subgraph CLOUD["3. Mensajería Cloud (EMQX)"]
        EMQX(("Broker EMQX\ncafes.duckdns.org:443\nMQTT 3.1.1 sobre WSS/TLS"))
    end

    subgraph CLIENTS["4. Clientes Remotos y Simulación"]
        MOB["App Multiplataforma Flutter\n(Android / Web / Desktop)"]
        VNODE["Nodos Virtuales (sim1..sim4)\nsimulado=true (sin cmd)"]
    end

    MCU <-->|"USB Serial 9600 bps\nTEL (9 cols) / REQ / ACK"| BR
    BR <-->|"WSS/TLS QoS 1"| EMQX
    EMQX <-->|"WSS/TLS QoS 1"| STR
    EMQX <-->|"WSS/TLS QoS 1"| MOB
    EMQX -->|"telemetria"| REC
    REC -->|"INSERT OR IGNORE"| DB
    VNODE -->|"telemetria (solo sim)"| EMQX
```
*(Archivo fuente: `articulo/evidencias/fig1_arquitectura_edge_cloud.mmd`.)*

---

### 5.3. Arquitectura física y componentes del nodo IoT

Evidencia `EV-HW-001` (`arduino_secado.ino:4-43`, `docs/firmware_protocol.md:3-6,49-52`, `ARTICULO_FASE3.docx` `Tabla 1` y `Fig. 2`):

| Componente | Pin / Bus | Especificación técnica | Requerido por código | Documentado en `docs/` | Observable en `Fig. 2` | Confirmado físicamente | Costo histórico (`Tabla 1` original) |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| **Arduino Nano (ATmega328P)** | USB Serial (`9600 bps`), `5 V` | Lógica 5 V, ADC/GPIO | **Sí** | **Sí** | **Sí** (protoboard) | Pendiente en montaje actual | S/ 30,00 |
| **Sensor ambiental `DHT22`** | `D2` (`PIN_DHT = 2`) | `-40..80 °C` (±0,5 °C), `0..100 %` (±2–5 %) | **Sí** (`DHT22`) | **Sí** (`DHT22` o `DHT21`) | **Sí** | Pendiente confirmar si es DHT22 o DHT21 | S/ 35,00 |
| **Sonda de grano `DS18B20`** | `D3` (`PIN_ONEWIRE = 3`), 1-Wire + pull-up `4,7 kΩ` | Sonda acero, 10 bits (`350 ms`), `-10..85 °C` | **Sí** | **Sí** | **Sí** | Pendiente confirmar pull-up | S/ 10,00 |
| **Display `LCD 1602` I2C** | `A4` (SDA), `A5` (SCL), dir. `0x27` | 16×2 caracteres, `Wire.setWireTimeout(3000)` | **Sí** | **Sí** | **Sí** | Pendiente confirmar dirección `0x27` | S/ 18,00 |
| **Ventilador axial 5 VDC (PWM)** | `D9` (`PIN_VENTILADOR = 9`) | Control PWM `0..255` | **Sí** | **Sí** | **Sí** | Pendiente confirmar etapa de potencia | S/ 10,00 |
| **Driver MOSFET 15 A dual-MOS** | Interfaz `D9` $\rightarrow$ ventilador | PWM hasta `20 kHz`, $R_{DS(on)} < 10\text{ m}\Omega$ | Implícito (etapa PWM) | Solo en `ARTICULO_FASE3.docx` | No distinguible claramente | **No confirmado** | S/ 4,00 |
| **3 LEDs (Verde, Rojo, Amarillo)** | `D4`, `D5`, `D6` + res. `220 Ω` | Señalización de estado/alarma | **Sí** | **Sí** | Parcial (cables en protoboard) | Pendiente confirmar polaridad | S/ 4,70 (incl. res./cables) |
| **Relé calefactor / Bombilla** | `D8` (`PIN_FOCO_RELE = 8`) | **`ENABLE_HEATER = 0` (deshabilitado)** | Reservado (inactivo) | Explícitamente desactivado | **Sí** (relé azul + bombilla en `Fig. 2`) | **Prohibido activar sin carga protegida** | No cotizado |

- **Dictamen sobre costo (`EV-HW-002`):** El monto de **S/ 111,70** corresponde exclusivamente a una **cotización histórica de la versión preliminar del prototipo** (`ARTICULO_FASE3.docx`, `Tabla 1`). No existe cotización actualizada en el repositorio.

---

### 5.4. Firmware y adquisición de datos

Evidencia `EV-FW-001` (`firmware/arduino_secado/arduino_secado.ino:1-553`):

| Sensor | Variable física | Unidad | Pin | Frecuencia | Tratamiento en firmware | Destino |
| :--- | :--- | :---: | :---: | :---: | :--- | :--- |
| `DHT22` | Temperatura ambiente | °C | `D2` | `2000 ms` (`SAMPLE_INTERVAL_MS`) | Valida `!isnan` y `[-10,0; 80,0] °C`; 3 fallos seguidos invalidan lectura (`err("SENSOR_DHT")`) | LCD 1602 y campo 3 de `TEL` |
| `DHT22` | Humedad relativa ambiente | % | `D2` | `2000 ms` | Valida `!isnan` y `[0,0; 100,0] %`; mismo contador `dhtFailCount` | LCD 1602 y campo 4 de `TEL` |
| `DS18B20` | Temperatura de masa de grano | °C | `D3` | `2000 ms` (+`350 ms` conv. asíncrona) | Resolución 10 bits; valida `!= DEVICE_DISCONNECTED_C` y `[-10,0; 85,0] °C`; 3 fallos $\rightarrow$ `err("SENSOR_DS18B20")` | Lazo térmico (`applyControl`), alarma `45 °C`, LCD y campo 5 de `TEL` |

**Pseudocódigo fiel del ciclo principal (`setup` L509–535 y `loop` L537–553):**
```text
INICIALIZAR pines (D4, D5, D6, D9 OUTPUT; D8 solo si ENABLE_HEATER=1)
safeOutputs() // calefactor OFF, ventilador 0, LEDs OFF
Serial.begin(9600); Wire.setWireTimeout(3000 ms, true)
Inicializar DHT22, DS18B20 (resolución 10 bits, waitForConversion=false) y LCD 0x27
Mostrar "SECADO SEGURO / MONITOREO OFF" y emitir "SISTEMA,READY,MONITOREO,ACTUADORES_OFF"

EN CADA ITERACIÓN DE loop():
  1. readSerialCommands() // lectura no bloqueante hasta '\n'/'\r' (buffer 96 B)
  2. SI ENABLE_HEATER == 1 Y modo == CONTROL Y telemetriaActiva:
       SI (millis() - ultimoComandoControl > 15000 ms) -> safeOutputs(); err("WATCHDOG_CONTROL")
  3. finishSensorConversion():
       SI conversionPendiente Y (millis() - inicioConversion >= 350 ms):
         Leer DS18B20; si válido -> applyControl(); showLcd(); emitTelemetry()
  4. SI telemetriaActiva Y !conversionPendiente Y (millis() - ultimoMuestreo >= 2000 ms):
       ultimoMuestreo = millis()
       startSensorSample() // lee DHT22 y lanza requestTemperatures() asíncrono
```

---

### 5.5. Comunicación serial y protocolo transaccional

Evidencia `EV-COM-001` (`arduino_secado.ino:119-161,245-268,459-507`, `src/hardware/serial_manager.py`, `src/hardware/port_lock.py`, `src/mqtt/bridge.py:182-285`):

- **Parámetros:** `9600` baudios, `SERIAL_TIMEOUT_SECONDS = 2.5 s`, `SERIAL_STABILIZATION_DELAY = 1.5 s` tras abrir puerto; exclusividad inter-proceso mediante `SerialPortLease` (archivo `.serial-<sha256[:16]>.lock` con `msvcrt.locking` en Windows / `fcntl.flock` en Unix).
- **Trama `TEL` (9 campos):** `TEL,<seq>,<t_amb>,<hum>,<t_grano>,<sp>,<modo>,<foco>,<vent>` (ej. esperado: `TEL,12,24.50,62.00,23.80,23.00,CONTROL,NA,255`). También soporta CSV legado `t_amb,hum,t_grano`.
- **Protocolo transaccional `REQ`/`ACK` (Extensión 1.1):**
  - El puente genera `wire_id` aleatorio de 32 caracteres y envía: `REQ,<wire_id>,<comando>\n` (máx. `96` bytes totales, comando $\le 40$ caracteres).
  - El firmware responde sincrónicamente: `ACK:<detalle>|request_id=<wire_id>` o `ERR:<detalle>|request_id=<wire_id>`.
  - El puente correlaciona en un mapa acotado (`256` entradas, expiración `30 s`), restaura el `request_id` UUID original y publica en MQTT `source="firmware"`, `correlated=true`, `phase="applied"` o `"rejected"`.
  - **Diferencia clave:** Este flujo ha sido verificado mediante `FakeSerial` y compilación/ejecución del sketch sobre stubs C++ (`tests/firmware_stubs/harness.cpp`), **no sobre un Arduino Nano físico conectado por USB**.

```mermaid
sequenceDiagram
    autonumber
    participant CLI as Cliente (Flutter / Streamlit)
    participant EMQX as Broker EMQX (WSS :443)
    participant BR as SerialMqttBridge (Gateway)
    participant ARD as Arduino Nano (Firmware 1.1)

    CLI->>EMQX: Publish secado/{node_id}/cmd (QoS 1, retain=false)
    EMQX->>BR: Entrega comando {"command":"MODO:CONTROL","request_id":"uuid"}
    BR-->>EMQX: Publish ack {"source":"bridge","phase":"forwarded","request_id":"uuid"}
    BR->>ARD: Serial TX: REQ,<wire_id>,MODO:CONTROL
    ARD->>ARD: processSerialCommand() -> setMode(MODE_CONTROL)
    ARD-->>BR: Serial RX: ACK:MODO_CONTROL_APLICADO|request_id=<wire_id>
    BR-->>EMQX: Publish ack {"source":"firmware","correlated":true,"phase":"applied","request_id":"uuid"}
    EMQX-->>CLI: Confirmación correlacionada (timeout 12s móvil / 15s web)
```
*(Archivo fuente: `articulo/evidencias/fig_protocolo_req_ack.mmd`.)*

---

### 5.6. Comunicación MQTT y servicios en la nube

Evidencia `EV-COM-002` (`src/mqtt/config.py`, `client.py`, `topics.py`, `messages.py`, `docs/emqx_operador.md`, `docs/lab11_mobile.md`):

- **Transporte:** MQTT `3.1.1` sobre WebSockets seguros (`wss://cafes.duckdns.org:443/mqtt`), TLS con verificación estricta de certificado (`ssl.CERT_REQUIRED`, `tls_insecure_set(False)`), `keepalive = 60 s`, backoff de reconexión `1..60 s`.
- **Validación de frescura y seguridad en cliente móvil:** Rechaza mensajes `cmd` retenidos (`retain=true`), exige timestamp ISO-8601 con zona horaria, descarta lecturas adelantadas $> 5\text{ s}$ para habilitar control y exige recepción reciente ($\le 15\text{ s}$) para comandos de consigna/PWM. Las ACL administrativas en EMQX (`secado_operador`, `secado_monitor`) están diseñadas en `docs/emqx/*.json` pero **pendientes de instalación y verificación en producción**.

| Patrón de tópico | Publicador | Suscriptor | Propósito | Estructura / Campos clave | QoS / Retain | Flujo |
| :--- | :--- | :--- | :--- | :--- | :---: | :--- |
| `secado/{node_id}/telemetria` | Puente físico o nodos `sim1..sim4` | Streamlit, Flutter, `MqttTelemetryRecorder` | Mediciones en vivo | JSON: `node_id`, `timestamp`, `sequence`, `t_amb`, `hum`, `t_grano`, `sp`, `modo`, `foco`, `vent`, `simulado`, `version` | QoS 1 / `false` | Borde/Sim $\rightarrow$ Cloud $\rightarrow$ Clientes |
| `secado/{node_id}/estado` | Puente físico | Streamlit, Flutter | Estado de enlace del nodo | JSON: estado del puente y timestamp | QoS 1 / `true` | Borde $\rightarrow$ Cloud $\rightarrow$ Clientes |
| `secado/{node_id}/cmd` | Streamlit, Flutter (Operador) | Puente físico | Envío de órdenes remotas | JSON: `command`, `request_id` (UUID) | QoS 1 / `false` | Clientes $\rightarrow$ Cloud $\rightarrow$ Borde |
| `secado/{node_id}/ack` | Puente físico | Streamlit, Flutter | Acuse de puente y confirmación firmware | JSON: `source` (`bridge`\|`firmware`), `phase`, `correlated`, `request_id`, `command` | QoS 1 / `false` | Borde $\rightarrow$ Cloud $\rightarrow$ Clientes |
| `secado/{node_id}/test` | CLI `check_connection` | CLI `check_connection` | Prueba de eco del broker | Mensaje de prueba de conectividad | QoS 1 / `false` | Diagnóstico |

---

### 5.7. Formulación del algoritmo de control térmico

Evidencia `EV-FW-002` (`arduino_secado.ino:36-38,207-243`, `src/config.py:67-79`, `src/ml/regional_drying.py:23-91`):

#### A. Control real ejecutado en el firmware (`arduino_secado.ino:207-243`, `ENABLE_HEATER = 0`)
Sea $T_g(t)$ la temperatura medida de la masa del grano (°C), $T_{sp}$ la consigna activa ($[10,0;\; 50,0]\text{ °C}$; inicial `30,0 °C` en firmware o `23,0 °C` enviada en escala demo), $h = 0,15\text{ °C}$ la banda de histéresis (`HYSTERESIS_C`) y $T_{\text{crit}} = 45,0\text{ °C}$ (`MAX_SAFE_GRAIN_C`):

1. **Protección por fallo de sensor:** Si `sensorValido == false` $\rightarrow$ $\text{PWM}(t) = 0$, LEDs apagados (`safeOutputs()`).
2. **Alarma crítica por sobretemperatura:** Si $T_g(t) \ge 45,0\text{ °C}$ $\rightarrow$ $\text{PWM}(t) = 255$ (100 %), LED Rojo = ON (`alarmOutputs()`).
3. **Modo `CONTROL` con histéresis (dependiente del estado previo $\text{PWM}(t-1)$ en banda muerta):**

$$\text{PWM}(t) = \begin{cases}
255\;(100\,\%) & \text{si } T_g(t) > T_{sp} + 0,15 \\
0\;(0\,\%) & \text{si } T_g(t) < T_{sp} - 0,15 \\
\text{PWM}(t-1) & \text{si } T_{sp} - 0,15 \le T_g(t) \le T_{sp} + 0,15
\end{cases}$$

Con señalización LED en `MODE_CONTROL`: si $T_g(t) > T_{sp}+0,15$ $\rightarrow$ LEDs OFF; si $T_g(t) < T_{sp}-0,15$ $\rightarrow$ LED Verde; en banda muerta $\rightarrow$ LED Amarillo. *(Nota: En `MODE_MONITOREO`, `PWM` permanece fijo en `pwmVentiladorFijo` configurable `0..255`).*

#### B. Clasificación diagnóstica y consigna psicrométrica en el Gateway (`regional_drying.py:23-91`)
- **Consigna adaptativa (`calculate_optimal_setpoint`):** $T_{\text{base}} = 23,0\text{ °C}$ (escala prototipo, acotada $[20,0;\; 25,0]\text{ °C}$) o $38,0\text{ °C}$ (campo SCA, acotada $[35,0;\; 40,0]\text{ °C}$), ajustada con $+1,0\text{ °C}$ si $HR > 75\,\%$ y $-1,0\text{ °C}$ si $HR < 50\,\%$.
- **Clasificación diagnóstica (`evaluate_thermal_state`, usada por `TelemetryProcessor`):** $|T_g - T_{sp}| \le 0,8\text{ °C}$ (`VERDE`, `0 %`); $0,8 < |T_g - T_{sp}| \le 2,2\text{ °C}$ (`AMARILLO`, `60 % / 153`); $> 2,2\text{ °C}$ (`ROJO`, `100 % / 255`).

**Ejemplos ilustrativos calculados del algoritmo en firmware (`T_sp = 23,0 °C`, `ENABLE_HEATER = 0`):**
*(Nota: Cálculos deterministas de las reglas implementadas, no mediciones experimentales.)*

| Escenario ilustrativo | $T_g(t)$ (°C) | $\text{PWM}(t-1)$ | Estado resultante | $\text{PWM}(t)$ | LED activo |
| :--- | :---: | :---: | :--- | :---: | :--- |
| Grano frío | 22,50 | 255 | $T_g < 22,85$ | 0 (0 %) | Verde |
| Ingreso ascendente a banda muerta | 23,00 | 0 | $22,85 \le T_g \le 23,15$ (mantiene estado previo) | 0 (0 %) | Amarillo |
| Supera límite superior | 23,30 | 0 | $T_g > 23,15$ | 255 (100 %) | Todos OFF (enfriando) |
| Descenso a banda muerta | 23,00 | 255 | $22,85 \le T_g \le 23,15$ (mantiene estado previo) | 255 (100 %) | Amarillo |
| Sobrecalentamiento crítico | 45,10 | 0 | $T_g \ge 45,0$ (Alarma seguridad) | 255 (100 %) | Rojo |

---

### 5.8. Distribución del procesamiento Edge–Cloud

Evidencia `EV-ARQ-009` (`src/services/monitoring.py`, `src/mqtt/bridge.py`, `app.py`, `mobile/`):
El término **Edge Computing** es apropiado para el **lazo de control físico, el parseo, la persistencia y la inferencia ML**, que ocurren en el hardware local (Arduino + PC Gateway) —**no es TinyML** porque el Random Forest corre en Python en el PC Gateway, no en el microcontrolador ATmega328P—; la **nube (EMQX)** actúa únicamente como bus de mensajería para monitoreo/control remoto multiplataforma.

| Operación | Nodo Arduino | Gateway local (PC) | Nube (EMQX) | App Cliente (Web/Móvil) | Evidencia |
| :--- | :---: | :---: | :---: | :---: | :--- |
| Adquisición sensores (`DHT22`, `DS18B20`) | **Sí** | — | — | — | `arduino_secado.ino:270-311` |
| Control térmico autónomo (`0,15 °C`) y alarma `45 °C` | **Sí** | — | — | — | `arduino_secado.ino:207-243` |
| Bloqueo puerto, parseo `TEL` y correlación `REQ`/`ACK` | — | **Sí** (`bridge.py`) | — | — | `serial_manager.py`, `port_lock.py` |
| Persistencia SQLite WAL e idempotencia | — | **Sí** (`persistence/`) | — | — | `database.py`, `measurements.py` |
| Inferencia Random Forest (`DryingPredictor`) | — | **Sí** (`app.py` / `monitoring.py`) | — | — | `model_manager.py:248-295` |
| Cálculo de indicadores y pruebas estadísticas | — | **Sí** (`analysis/`) | — | — | `indicators.py`, `statistics.py` |
| Enrutamiento remoto pub/sub (`WSS :443`) | — | — | **Sí** | — | `src/mqtt/config.py`, `.env.example` |
| Visualización en vivo, alertas UI y envío de `cmd` | — | — | — | **Sí** (Streamlit / Flutter) | `app.py`, `mobile/.../lib/` |

---

### 5.9. Especificación técnica y matemática del modelo predictivo

Evidencia `EV-ML-001` (`src/ml/model_manager.py:81-295`, `src/config.py:48-57`, `models/modelo_secado.pkl`):

- **Arquitectura del Pipeline:** `Pipeline([('preprocessor', ColumnTransformer([('cat', OneHotEncoder(categories=[DRYING_METHODS], handle_unknown='ignore'), ['Metodo_Secado']), ('num', 'passthrough', ['Temp_Grano'])])), ('regressor', RandomForestRegressor(n_estimators=100, max_depth=12, random_state=42, n_jobs=1))])`.
- **Formulación matemática:**
  - *Fundamento general:* Dado un vector transformado $\mathbf{x}' = [\mathbb{I}(\text{Oven}),\; \mathbb{I}(\text{MW\_Mix}),\; \mathbb{I}(\text{MW\_NoMix}),\; T_g] \in \mathbb{R}^4$, un bosque aleatorio de $B = 100$ árboles de regresión CART $\{T_b\}_{b=1}^{B}$ entrenados sobre muestras *bootstrap* con profundidad máxima $d_{\max} = 12$ predice el tiempo restante $\hat{y}(\mathbf{x}')$ mediante el promedio:

$$\hat{y}(\mathbf{x}') = \frac{1}{B}\sum_{b=1}^{B} T_b(\mathbf{x}')$$

  - *Función predictiva implementada (`DryingPredictor.predict`, L294–295):*

$$\hat{t}_{\text{rest}}(m, T_g) = \max\!\left(0,0,\; \text{round}\!\left(\frac{1}{100}\sum_{b=1}^{100} T_b(\phi(m, T_g)),\; 2\right)\right)$$

donde $\phi(m, T_g)$ codifica la categoría normalizada $m = \text{\_normalize\_method\_name}(\text{metodo})$ (`"Oven"` por defecto) y deja $T_g$ sin escalar. Las lecturas del `DHT22` (`temp_amb`, `hum_amb`) **no participan en $\phi$** (solo en monitoreo y consigna).
- **Incompatibilidad de serialización (`EV-ML-002`):** `models/modelo_secado.pkl` fue guardado con `scikit-learn 1.9.1`, mientras el entorno actual tiene `scikit-learn 1.7.2`. `DryingPredictor.load()` (`L120-121`) intercepta `InconsistentVersionWarning` y lanza `RuntimeError`, provocando que `load_or_train_predictor()` (`L321-331`) reentrene automáticamente un nuevo modelo en disco al iniciar.
- **Fallback ante ausencia de dataset:** `create_synthetic_dataset(n_samples=800)` (`L52-78`).

```mermaid
flowchart LR
    IN["Entrada en ejecución\n(Metodo_Secado, Temp_Grano)\n[T_amb y HR_amb ignoradas]"] --> NORM["_normalize_method_name()\nOven | MW with Mixing | MW without Mixing"]
    NORM --> OHE["ColumnTransformer\nOneHotEncoder(Metodo_Secado)\n+ passthrough(Temp_Grano)"]
    OHE --> RF["RandomForestRegressor\n(B=100, max_depth=12, seed=42)"]
    RF --> OUT["max(0.0, round(pred, 2))\nHoras restantes estimadas"]
    OUT --> STAGE["get_drying_stage_info()\n>45°C: Alerta | >30h: F1 | >10h: F2 | <=10h: F3"]
```
*(Archivo fuente: `articulo/evidencias/fig_pipeline_ml.mmd`.)*

---

### 5.10. Evidencias científicas del dataset y proceso ETL

Evidencia `EV-DAT-001` (consolidada de la Fase 04):
- **Origen acreditado:** Zenodo `DOI 10.5281/zenodo.16729583` (*Drying coffee beans with an innovative microwave mixing system: Heat uniformity and drying kinetics*, Alfaifi & Mohamed, 2025) y publicación asociada en *Journal of Food Measurement and Characterization* (`DOI 10.1007/s11694-025-03625-8`). Humedad objetivo acreditada en Zenodo: **11–12 % (b.h.)**. Licencia exacta del registro Zenodo: pendiente de verificación directa.
- **Estructura y reproducibilidad:** `Table S1 - for reviewing purpose.xlsx` (`50 401` instantes a 1 Hz; `229 281` lecturas en `9` unidades experimentales: 3 métodos × 3 `Trials`). `prepare_zenodo_dataset.py` aplica submuestreo determinista ($t \bmod 60 = 0$) obteniendo **`3828` filas × `5` columnas** (`0` nulos, `0` duplicados exactos, `3108` filas $\le 10\text{ h}$, `81,84 %` con `Temp_Grano > 45 °C`, `3345` colisiones de predictores). Reproducido en directorio temporal aislado con equivalencia exacta de datos (`df_repro.equals(df_active) == True`, diferencia solo de fin de línea `LF` vs `CRLF`).
- **Ecuaciones verificadas del ETL (`prepare_zenodo_dataset.py:64-67`):**

$$t_{\min} = \text{round}\!\left(\frac{t_{\text{seg}}}{60},\; 1\right), \quad \text{con } t_{\text{seg}} \equiv 0 \pmod{60}$$

$$t_{\text{rest}} = \text{round}\!\left(\max\!\left(0,\; \frac{t_{\max} - t_{\text{seg}}}{3600}\right),\; 3\right)$$

- **Separación de autoría:** Los 9 ensayos de laboratorio (`Oven`, `MW with Mixing`, `MW without Mixing`) y sus temperaturas pertenecen al **estudio externo de Alfaifi & Mohamed (2025)**; el **pipeline ETL reproducible, la formulación retrospectiva de $t_{\text{rest}}$ y la partición por réplica (`Trial 1–2` vs `Trial 3`)** constituyen aportes de ingeniería de datos del proyecto `Arduino-Proyecto`.

---

### 5.11. Evidencias de la aplicación web

Evidencia `EV-UI-001` (`app.py:229-231,300-853`, `src/ui/telemetry_charts.py`, `src/services/bridge_process.py`):
- **Vistas activas en navegación (`st.sidebar.radio`):** `Dashboard general` (monitoreo cada 2 s vía `@st.fragment(run_every=2)`, distinción física vs. simulada, alerta `> 45 °C`, gráficos Altair), `Gestión de experimentos` (corridas `ANTES`/`DESPUÉS` con confirmación `ACK`, exportación CSV), `Control de hardware` (modos, setpoint manual/IA, PWM, LCD, LEDs, `PARAR`) e `IA y diagnóstico` (métricas, reentrenamiento manual, simulador rápido).
- **Vistas implementadas pero ocultas:** `render_history()` (`L684`) y `render_comparison()` (`L711`, con exportación CSV/Excel/PDF/PNG y pruebas estadísticas) no figuran en el `radio` lateral.
- **Capturas de pantalla existentes:** **Ninguna** en el repositorio (`find` = 0 capturas de Streamlit).
- **Guía de captura manual para el investigador:** Iniciar `.venv\Scripts\python.exe -m streamlit run app.py` (con Modo Demostración o nodo físico conectado) y capturar en `1920×1080`: (1) *Dashboard general* mostrando telemetría y gráficos Altair; (2) *Control de hardware* mostrando consigna sugerida y respuesta `ACK`; (3) *Gestión de experimentos* con una corrida en curso o finalizada.

---

### 5.12. Evidencias de la aplicación móvil

Evidencia `EV-UI-002` (`mobile/secado_iot_app/pubspec.yaml`, `lib/main.dart`, `lib/core/config/app_config.dart`, `docs/lab11_mobile.md`, `docs/evidencias/lab11/resultados.md`):
- **Arquitectura y alcance:** Flutter (`3.47.9` / Dart `3.13.7`), `ChangeNotifier` + `ListenableBuilder`, `mqtt_client: ^10.14.0` (`WSS/TLS`), `flutter_secure_storage: ^9.2.4`, `uuid: ^4.5.1`. **6 pantallas** (`DashboardScreen`, `NodesScreen`, `MonitoringScreen`, `ControlScreen`, `AlertsScreen`, `SettingsScreen`). Buffers en memoria (`300` lecturas/nodo, `200` eventos, `100` comandos); **sin SQLite ni ML**.
- **Plataformas declaradas en código/config:** Android (`minSdk 24`, `targetSdk 36`, APK debug compilado en `resultados.md`), Web (`web/index.html`, `iniciar_movil_edge.bat`) y Desktop Windows/Linux (`iniciar_movil_windows.bat`). **Pendiente de comprobación física:** no existe ejecución verificada en teléfono Android real (`integration_test/app_test.dart` bloqueado por falta de dispositivo) ni ACL activas en EMQX (`main.dart:28` fija `aclVerified: true`).
- **Capturas existentes:** **Ninguna** en el repositorio.
- **Guía de captura manual:** Capturar en emulador o teléfono Android real (junto al nodo físico o puente activo): (1) `DashboardScreen` con estado conectado a EMQX; (2) `MonitoringScreen` con curva en vivo; (3) `ControlScreen` mostrando diálogo de confirmación y acuse `Confirmado por Arduino`.

---

### 5.13. Persistencia y gestión experimental

Evidencia `EV-EXP-001` (`src/persistence/database.py`, `schema.py:16-99`, `experiments.py`, `measurements.py`, `history.py`):
- **Motor:** SQLite con `PRAGMA foreign_keys = ON`, `PRAGMA journal_mode = WAL`, `busy_timeout = 30000 ms`, transacciones `BEGIN IMMEDIATE` y triggers de inmutabilidad (`prevent_started_phase_change`, `prevent_experiment_origin_change`).
- **Estado real de datos propios:** **No existen corridas experimentales propias acreditadas ni archivo `data/experimentos.db` en el repositorio.** El protocolo está completamente implementado en software, pero **pendiente de ejecución en campo**.

```mermaid
erDiagram
    EXPERIMENTOS {
        INTEGER id PK
        TEXT run_code UK
        TEXT pair_id
        TEXT grain_type "cafe | cacao"
        TEXT phase "antes | despues (inmutable)"
        TEXT origin "real | simulado (inmutable)"
        REAL initial_weight_g
        REAL final_weight_g
        REAL initial_moisture_percent
        REAL final_moisture_percent
        REAL thermal_reference_c
        TEXT status "preparado|ejecutando|pausado|finalizado|interrumpido"
    }
    MEDICIONES {
        INTEGER id PK
        INTEGER experiment_id FK
        TEXT timestamp_utc
        TEXT node_id
        INTEGER sequence_number
        REAL ambient_temperature_c
        REAL ambient_humidity_percent
        REAL grain_temperature_c
        REAL setpoint_c
        INTEGER fan_pwm
        REAL predicted_remaining_hours
        TEXT dedup_key "UNIQUE(experiment_id, dedup_key)"
    }
    EVENTOS {
        INTEGER id PK
        INTEGER experiment_id FK
        TEXT timestamp_utc
        TEXT event_type
        TEXT mode_from
        TEXT mode_to
    }
    EXPERIMENTOS ||--o{ MEDICIONES : "contiene (CASCADE)"
    EXPERIMENTOS ||--o{ EVENTOS : "registra (CASCADE)"
```
*(Archivos fuente: `articulo/evidencias/fig_er_sqlite.mmd` y `fig_flujo_experimental.mmd`.)*

---

### 5.14. Formulación matemática de variables e indicadores

Evidencia `EV-EXP-002` (`src/analysis/indicators.py:85-138`, `src/analysis/statistics.py:19-48`, `ARTICULO_FASE3.docx` `Tabla 3`):

| Código | Indicador | Ecuación / Definición verificada | Unidad | Fuente / Estado actual |
| :---: | :--- | :--- | :---: | :--- |
| **I1** | Temperatura ambiente | Medición directa DHT22; media ponderada $\bar{T}_{\text{amb}} = \frac{\sum T_i \Delta t_i}{\sum \Delta t_i}$ | °C | `indicators.py:108` (sin datos de campo) |
| **I2** | Humedad relativa ambiente | Medición directa DHT22; media ponderada $\overline{HR} = \frac{\sum HR_i \Delta t_i}{\sum \Delta t_i}$ | % | `indicators.py:108` (sin datos de campo) |
| **I3** | Temperatura del grano | Medición directa DS18B20; media ponderada $\bar{T}_g = \frac{\sum T_{g,i} \Delta t_i}{\sum \Delta t_i}$ | °C | `indicators.py:109` (insumo ML) |
| **I4** | Déficit de presión de vapor (DPV) | Planteado en `ARTICULO_FASE3.docx` Ec. (1)–(2): $e^\circ(T)=0,6108\exp\left[\frac{17,27T}{T+237,3}\right]$, $\text{DPV}=e^\circ(T)(1-HR/100)$ | kPa | **No implementado en `src/`** (requiere decisión) |
| **I5** | Coeficiente de determinación ($R^2$) | $R^2 = 1 - \frac{\sum (y_i - \hat{y}_i)^2}{\sum (y_i - \bar{y})^2}$ | Adim. | `model_manager.py:155,185` (pendiente Fase 06) |
| **I6** | Error absoluto medio (MAE) | $\text{MAE} = \frac{1}{n}\sum_{i=1}^{n} |y_i - \hat{y}_i|$ | h | `model_manager.py:156,186`, `indicators.py:128` (pendiente Fase 06) |
| **I6b** | Raíz del error cuadrático medio (RMSE) | $\text{RMSE} = \sqrt{\frac{1}{n}\sum_{i=1}^{n} (y_i - \hat{y}_i)^2}$ | h | `indicators.py:129` (disponible para Fase 06) |
| **I7** | Desviación de humedad final | $\Delta H = \max(0, 10 - H_f, H_f - 12)$ respecto a rango comercial `[10, 12] %` | pp | Campo en `schema.py:34`; fórmula no en `indicators.py`; sin campo |
| **I8** | Merma comercial del lote ($M_c$) | $M_c = \frac{m_i - m_u}{m_i} \times 100$ | % | `indicators.py:97` (`mass_loss_percent`, sin datos de campo) |
| **I9** | Reducción relativa de merma ($R_M$) | $R_M = \frac{M_e - M_s}{M_e} \times 100$ | % | `statistics.py:19-20` (`_percent_change`, sin datos de campo) |

*Nota metodológica:* Debido a la dependencia temporal dentro de cada ensayo de Zenodo, $I5$ ($R^2$), $I6$ ($\text{MAE}$) e $I6b$ ($\text{RMSE}$) deberán evaluarse en Fase 06 de forma **global, por método de secado y por unidad experimental ($N=9$)**.

---

### 5.15. Inventario de pruebas y evidencias disponibles

Evidencia `EV-EXP-003` (inspección estática en Fase 02 y `docs/evidencias/lab11/resultados.md`, **no ejecutadas en Fase 05**):

| Archivo de prueba | Casos (`def test_` / `test`) | Componente evaluado | Tipo de dependencia / Mocks | Req. hardware / red | Estado |
| :--- | :---: | :--- | :--- | :---: | :--- |
| `tests/test_hardware.py` | 6 | `serial_manager.py` (CSV, `TEL`, ruido, rangos) | Sin hardware (strings simulados) | No / No | Definida; ejecución vigente en Fase 06 |
| `tests/test_firmware_protocol.py` | 2 | `arduino_secado.ino` vía `harness.cpp` | Compilación g++ con stubs (`tests/firmware_stubs/`) | No / No | Definida; ejecución vigente en Fase 06 |
| `tests/test_ml.py` | 5 | `model_manager.py` (train, load, predict, etapas) | Dataset sintético temporal (`tmp_path`) | No / No | Definida; ejecución vigente en Fase 06 |
| `tests/test_temp_control.py` | 6 | `regional_drying.py` (setpoint y bandas) | Puro en memoria | No / No | Definida; ejecución vigente en Fase 06 |
| `tests/test_mqtt.py` | 27 | `bridge.py`, `topics.py`, `messages.py`, `virtual_nodes.py` | `FakeSerial` + cliente MQTT mock | No / No | Definida; ejecución vigente en Fase 06 |
| `tests/test_persistence.py` | 6 | `database.py`, `experiments.py`, `measurements.py` | SQLite temporal (`tmp_path`) | No / No | Definida; ejecución vigente en Fase 06 |
| `tests/test_analysis.py` | 5 | `indicators.py`, `statistics.py`, `reports.py` | Datos sintéticos en memoria | No / No | Definida; ejecución vigente en Fase 06 |
| `tests/test_ui_charts.py` | 5 | `src/ui/telemetry_charts.py` | DataFrames en memoria | No / No | Definida; ejecución vigente en Fase 06 |
| `tests/test_streamlit_confirmation.py` | 1 | `app.py` (`AppTest` flujo ACK para corridas) | `AppTest` + fakes | No / No | Definida; ejecución vigente en Fase 06 |
| `mobile/.../test/*_test.dart` (4 archivos) | 33 bloques (`44` casos reportados) | `SecadoRepository`, modelos, widgets, TLS WSS | Fakes + servidor WSS loopback (`test/fixtures/`) | No / Localhost | Documentada (`resultados.md`); verificar en Fase 06 |
| `mobile/.../integration_test/app_test.dart` | 1 | Arranque Android | Requiere dispositivo/emulador Android | Android / Red | **Bloqueada / No ejecutada** |

---

### 5.16. Aportes tecnológicos y científicos sustentables

| Aporte | Clasificación | Evidencia técnica | Evidencia experimental | Limitación principal |
| :--- | :--- | :--- | :--- | :--- |
| Arquitectura híbrida Edge–Cloud (`EMQX WSS` + inferencia local) | **Implementación tecnológica comprobable mediante código** | `bridge.py`, `client.py`, `app.py`, `mobile/` | Conexión TLS verificada (`resultados.md`) | ACL de producción en EMQX pendientes; monitoreo remoto requiere Internet. |
| Protocolo transaccional `REQ`/`ACK` y `SerialPortLease` | **Implementación tecnológica comprobable mediante código** | `arduino_secado.ino:459`, `port_lock.py` | Probado con `FakeSerial` y `harness.cpp` | Sin validación física sobre Nano conectado por USB. |
| Control térmico autónomo con histéresis (`0,15 °C`) y alarma `45 °C` | **Implementación tecnológica comprobable mediante código** | `arduino_secado.ino:207-243` | Probado en stubs | `ENABLE_HEATER=0` (solo enfría); consigna demo `23 °C`. |
| App multiplataforma Flutter (6 pantallas) | **Implementación tecnológica comprobable mediante código** | `mobile/secado_iot_app/lib/` | 44 tests Dart en copia ASCII (`resultados.md`) | Sin ejecución en dispositivo físico Android. |
| Persistencia SQLite WAL para diseño `ANTES`/`DESPUÉS` | **Implementación tecnológica comprobable mediante código** | `schema.py`, `experiments.py`, `indicators.py` | 6 + 5 tests unitarios | **0 corridas reales ejecutadas** (`experimentos.db` inexistente). |
| ETL reproducible sobre Zenodo (`DOI 10.5281/zenodo.16729583`) | **Evidencia documentada y reproducida** | `prepare_zenodo_dataset.py` | 9 ensayos externos (3828 filas reproducidas) | Dominio laboratorio (horno/MW), no secado solar La Libertad. |
| Desempeño predictivo del Random Forest actualizado | **Aporte científico potencial** | `model_manager.py` | **Pendiente de cálculo en Fase 06** | Colisiones de predictores (`87,38 %`) y desfase `sklearn`. |
| Reducción de mermas y mejora de humedad final en La Libertad | **Aporte científico que requiere demostración** | Protocolo `O1–X–O2` y `I7–I9` | **Ninguna** | Requiere ensayos reales en fincas cafetaleras. |

---

### 5.17. Tablas preliminares para el artículo

Se seleccionan **8 tablas prioritarias** directamente reutilizables (sin incluir resultados predictivos aún no calculados):

1. **Tabla P1 (reemplaza `Tabla 1` original — *Materiales y Métodos*):** *Componentes del nodo IoT, interfaz de conexión, estado de verificación y costo histórico de referencia.* (Consolidada de `5.3`; costo total histórico `S/ 111,70`, relé `D8` deshabilitado `ENABLE_HEATER=0`).
2. **Tabla P2 (reemplaza `Tabla 2` original — *Materiales y Métodos*):** *Lógica de control térmico del firmware (`±0,15 °C`, `ENABLE_HEATER=0`) y clasificación diagnóstica del gateway (`0,8 / 2,2 °C`).* (Consolidada de `5.7`).
3. **Tabla P3 (nueva — *Materiales y Métodos*):** *Distribución computacional de responsabilidades en la arquitectura híbrida Edge–Cloud.* (Consolidada de `5.8`).
4. **Tabla P4 (nueva — *Materiales y Métodos*):** *Contrato de tópicos MQTT/WSS y flujo transaccional.* (Consolidada de `5.6`).
5. **Tabla P5 (reemplaza `Tabla 3` original — *Materiales y Métodos*):** *Operacionalización de variables e indicadores (`I1–I9` e indicadores térmicos complementarios).* (Consolidada de `5.14`).
6. **Tabla P6 (nueva — *Materiales y Métodos / Resultados*):** *Características de los 9 ensayos experimentales de Zenodo (`DOI 10.5281/zenodo.16729583`) y submuestreo ETL.* (Disponible en `articulo/evidencias/tabla_dataset_resumen.csv` y `4.4`).
7. **Tabla P7 (reemplaza `Tabla 4` original — *Resultados*):** *Estadísticos descriptivos de `data/dataset_secado_cafe.csv` ($n = 3828$ filas derivadas de $N = 9$ ensayos) y distribución por etapas (`0–14 h`).* (Consolidada de `4.9` y `4.13`).
8. **Tabla P8 (reemplaza `Tablas 5–7` originales — *Resultados*):** *Desempeño predictivo global, por método de secado y por ensayo ($R^2$, $\text{MAE}$, $\text{RMSE}$) frente a líneas base.* (**Estructura lista; valores numéricos pendientes de Fase 06**).

---

### 5.18. Figuras, diagramas y recursos visuales

| ID | Título académico sugerido | Sección | Fuente / Archivo | Estado actual | Prioridad |
| :--- | :--- | :--- | :--- | :--- | :---: |
| **Fig. A1** *(sust. Fig. 1)* | *Arquitectura híbrida Edge–Cloud y flujo de datos del sistema IoT* | Mat. y Mét. | `articulo/evidencias/fig1_arquitectura_edge_cloud.mmd` | Diagrama Mermaid listo | Crítica |
| **Fig. A2** *(sust./aclara Fig. 2)* | *Montaje físico del nodo de percepción y actuación* | Resultados | `ARTICULO_FASE3.docx` (`image2.jpg`) | Requiere nueva foto sin relé/bombilla o nota aclaratoria | Alta |
| **Fig. A3** *(nueva)* | *Protocolo transaccional `REQ`/`ACK` sobre Serial y MQTT/WSS* | Mat. y Mét. | `articulo/evidencias/fig_protocolo_req_ack.mmd` | Diagrama Mermaid listo | Alta |
| **Fig. A4** *(nueva)* | *Pipeline ETL (Zenodo) y flujo de inferencia Random Forest* | Mat. y Mét. | `articulo/evidencias/fig_pipeline_ml.mmd` + `4.5` | Diagrama Mermaid listo | Alta |
| **Fig. A5** *(nueva)* | *Modelo entidad–relación SQLite y protocolo experimental `ANTES`/`DESPUÉS`* | Mat. y Mét. | `articulo/evidencias/fig_er_sqlite.mmd`, `fig_flujo_experimental.mmd` | Diagramas Mermaid listos | Media |
| **Fig. A6–A8** *(sust. Fig. 3–5)* | *Curvas térmicas por ensayo, observado vs. predicho (`Trial 3`), importancia y residuos* | Resultados | `data/dataset_secado_cafe.csv` + `model_manager.py` | **Pendiente generación en Fase 06** | Crítica |
| **Fig. A9** *(nueva)* | *Interfaces multiplataforma: panel web Streamlit y aplicación móvil Flutter* | Resultados | Captura manual (`5.11`, `5.12`) | **Pendiente captura manual** | Media |

---

### 5.19. Evidencias bibliográficas

Evidencia `EV-BIB-001` (contraste con `ARTICULO_FASE3.docx` y búsquedas verificadas):
- **Referencias críticas que se conservan:** `[1]` Duque-Dussán et al. (2026, secado de café, costo 2–5×), `[2]` Codex CXC 69-2009 (ocratoxina A), `[3]` de Abreu et al. (2025), `[4]` Reg. (UE) 2022/1370, `[5]` MIDAGRI (2025), `[6]` La Torre & Chinchay (2021), `[8]` Vergara-Cobian (2011, La Libertad), `[9]` Jakkaew et al. (2024), `[10]` Quiñones-Huatangari et al. (2020), `[11]` Loja Acuña (2019, 35 °C), `[15]` Guevara-Sánchez et al. (2019), `[17]` DHT22, `[18]` DS18B20, `[19]` Breiman (2001, Random Forests), `[20]` Pedregosa et al. (2011, Scikit-learn), `[21]` Hernández-Sampieri & Mendoza (2018), `[22]` Campbell & Stanley (1966), `[25]` Shapiro & Wilk (1965), `[26]` Wilcoxon (1945), `[27]` Cohen (1988), `[30]` Nofriyanti et al. (2025).
- **Referencias nuevas verificadas a incorporar:**
  - **Dataset Zenodo:** B. Alfaifi and A. A. Mohamed, “Drying coffee beans with an innovative microwave mixing system: Heat uniformity and drying kinetics”, Zenodo, 2025, doi: `10.5281/zenodo.16729583`.
  - **Artículo asociado:** B. Alfaifi et al., “Drying coffee beans with an innovative microwave mixing system: heat uniformity and drying kinetics”, *Journal of Food Measurement and Characterization*, 2025, doi: `10.1007/s11694-025-03625-8`.
- **Correcciones pendientes en Word (sin renumerar aún):** Corregir el desfase de citas `+2` desde `[17]` a `[29]` (incluyendo `(12)` $\rightarrow$ `[11]` en `P133` y `⁽³¹⁾` $\rightarrow$ `[29]` en `P220`), y decidir sobre `[28]` (Bradford et al., 2018, presente en lista sin cita en texto) y `[23]` (FAO 56 DPV, si se retira DPV).

---

### 5.20. Matriz de afirmaciones y evidencias

| ID | Afirmación candidata para el artículo | Evidencia | Fuente | Sección | Estado de validación | Limitación / Condición |
| :---: | :--- | :--- | :--- | :--- | :--- | :--- |
| `AF-01` | Sistema híbrido Edge–Cloud con inferencia ML y control térmico locales en el borde y mensajería remota EMQX `WSS/TLS`. | Código y config | `bridge.py`, `app.py`, `mobile/` | Mat. y Mét. | **Sustentada mediante código** | Monitoreo remoto requiere Internet; ACL broker pendientes. |
| `AF-02` | Hardware base con costo histórico de referencia de `S/ 111,70` (versión preliminar). | `Tabla 1` original | `ARTICULO_FASE3.docx` | Mat. y Mét. | **Documentada (histórica)** | Sin recotización actual ni verificación física del relé/MOSFET. |
| `AF-03` | Firmware 1.1 con protocolo transaccional `REQ`/`ACK`, histéresis `0,15 °C`, protección `45 °C` y `ENABLE_HEATER=0`. | Código C++ y stubs | `arduino_secado.ino`, `harness.cpp` | Mat. y Mét. | **Sustentada mediante código** | Probado en stubs; sin prueba física en hardware ni calefactor activo. |
| `AF-04` | Dataset experimental reproducible de 3828 filas (9 ensayos, Zenodo `DOI 10.5281/zenodo.16729583`) con 3108 filas $\le 10\text{ h}$. | Inspección + ETL aislado | `prepare_zenodo_dataset.py`, `Table S1` | Mat. y Mét. / Res. | **Sustentada mediante reproducción computacional** | Horno/microondas de laboratorio; 87,38 % colisiones de predictores. |
| `AF-05` | Predicción de tiempo restante usando Random Forest con `Metodo_Secado` y `Temp_Grano` (desempeño vigente). | Código `DryingPredictor` | `model_manager.py`, `dataset_secado_cafe.csv` | Resultados | **Pendiente de evaluación** | Requiere ejecución controlada en Fase 06. |
| `AF-06` | Aplicación móvil Flutter multiplataforma integrada al protocolo MQTT/WSS. | Código Dart y `resultados.md` | `mobile/secado_iot_app/` | Resultados | **Sustentada mediante código** | Sin ejecución en dispositivo físico Android. |
| `AF-07` | El sistema reduce las mermas comerciales ($I8, I9$) y mejora la humedad final ($I7$) en La Libertad. | Esquema SQLite (`experimentos.db` inexistente) | `schema.py`, `indicators.py` | Resultados / Concl. | **No sustentable actualmente** | Sin corridas reales en campo; solo debe presentarse como protocolo futuro. |

---

### 5.21. Fichas técnicas para la redacción posterior

*(Consolidado autosuficiente para redacción externa sin acceso al repo):*
- **Introducción y Marco:** Contexto café Perú (US$ 1103 M, >220 000 familias `[5]`) y La Libertad (`[8]`); problema de humedad (10–12 %) y ocratoxina A (`[2]`, `[4]`); OE1 (nodo + web + móvil MQTT), OE2 (ETL reproducible Zenodo `10.5281/zenodo.16729583`), OE3 (evaluación RF por réplica y protocolo de campo).
- **Arquitectura, Hardware y Firmware:** 4 zonas (Nodo Arduino Nano $\leftrightarrow$ Gateway PC `SerialMqttBridge` + SQLite WAL + `DryingPredictor` + Streamlit `:8501` $\leftrightarrow$ Broker EMQX `wss://cafes.duckdns.org:443/mqtt` $\leftrightarrow$ App Flutter 6 pantallas / nodos `sim1..sim4`). Pines: `DHT22` (`D2`), `DS18B20` (`D3`, pull-up `4,7 kΩ`), LEDs (`D4–D6`), PWM (`D9`), LCD I2C (`A4/A5`, `0x27`), relé `D8` (`ENABLE_HEATER=0`). Trama `TEL` 9 campos cada 2 s a 9600 bps; `REQ,<wire_id>,<cmd>` (buffer 96 B, mapa 256, TTL 30 s). Histéresis firmware `±0,15 °C`, crítico `45,0 °C`, consigna demo `23,0 °C` (campo SCA `35–40 °C`, base `38,0 °C`); sin perfiles regionales en `regional_drying.py`.
- **Dataset, ETL y Modelo ML:** Zenodo `DOI 10.5281/zenodo.16729583` (`Table S1`, 50 401 instantes a 1 Hz, 9 unidades: `Oven` 14 h, `MW without Mixing` 5,086 h, `MW with Mixing` 2,143 h). Submuestreo `t % 60 == 0` $\rightarrow$ 3828 filas (`2552` Train `Trial 1–2` / `1276` Test `Trial 3`). Pipeline: `OneHotEncoder(Metodo_Secado) + passthrough(Temp_Grano)` + `RandomForestRegressor(100, max_depth=12, random_state=42)`. Variables DHT22 excluidas del ML.
- **Metodología y Limitaciones:** Diseño $O_1 - X - O_2$ operacionalizado en SQLite (`pair_id`, triggers), sin ejecución real aún (`experimentos.db` inexistente). Alcance actual: desarrollo de ingeniería y evaluación computacional retrospectiva sobre datos externos de horno/MW.

---

### 5.22. Inventario de archivos complementarios

| Archivo creado en `articulo/evidencias/` | Finalidad | Fuente en el repositorio | Sección del artículo |
| :--- | :--- | :--- | :--- |
| `articulo/evidencias/fig1_arquitectura_edge_cloud.mmd` | Diagrama Mermaid de arquitectura híbrida Edge–Cloud (nueva Fig. 1) | `bridge.py`, `app.py`, `mobile/`, `.env.example` | Materiales y Métodos |
| `articulo/evidencias/fig_protocolo_req_ack.mmd` | Diagrama de secuencia `REQ`/`ACK` end-to-end | `arduino_secado.ino`, `bridge.py`, `lib/` | Materiales y Métodos |
| `articulo/evidencias/fig_pipeline_ml.mmd` | Diagrama del pipeline `OneHotEncoder` + `RandomForestRegressor` | `model_manager.py`, `config.py` | Materiales y Métodos |
| `articulo/evidencias/fig_er_sqlite.mmd` | Diagrama entidad–relación de SQLite `experimentos.db` | `src/persistence/schema.py` | Materiales y Métodos |
| `articulo/evidencias/fig_flujo_experimental.mmd` | Diagrama de flujo del protocolo `ANTES`/`DESPUÉS` | `experiments.py`, `app.py`, `indicators.py` | Materiales y Métodos |
| `articulo/evidencias/tabla_dataset_resumen.csv` | Resumen numérico verificado de las 9 unidades experimentales Zenodo | `Table S1`, `data/dataset_secado_cafe.csv` | Materiales y Métodos / Resultados |

---

### 5.23. Protocolo de evaluación para la Fase 06

Protocolo seguro y reproducible para ejecutar en la Fase 06 **sin modificar** `models/modelo_secado.pkl`, `data/dataset_secado_cafe.csv` ni `data/experimentos.db`:
1. **Entorno y aislamiento:** Ejecutar scripts de evaluación en Python (`3.13.7`, `scikit-learn 1.7.2`) leyendo `data/dataset_secado_cafe.csv` en modo solo lectura y guardando artefactos/tablas/gráficos temporales exclusivamente en `articulo/evidencias/` o un directorio temporal.
2. **Evaluación del modelo predictivo (`random_state = 42`):**
   - Partición principal: `Train = Trial 1 y 2` (`2552`), `Test = Trial 3` (`1276`).
   - Líneas base obligatorias: `DummyRegressor(strategy="mean")` y `LinearRegression()` (con el mismo `OneHotEncoder`).
   - Validación complementaria: **Leave-One-Trial-Out** (3 pliegues agrupados por `Trial`, evaluando las 9 unidades).
   - Métricas a calcular: $R^2$, $\text{MAE}$ (h), $\text{RMSE}$ (h) **globales**, **por `Metodo_Secado`**, **por unidad experimental ($N=9$)** y **por tramos (`0–2 h`, `>2–5 h`, `>5–10 h`, `>10–14 h`)**, más análisis de residuos e importancia de variables (`OneHot` + `Temp_Grano`).
   - Restricción estadística: No aplicar bootstrap simple ni Wilcoxon por filas asumiendo 1276 muestras independientes; reportar variabilidad por ensayo ($N=9$).
3. **Ejecución de pruebas automatizadas:**
   - Python: `.venv\Scripts\python.exe -m pytest tests/ -v` (o `python -m pytest tests/ -v`, verificando uso de `tmp_path` sin tocar `data/`).
   - Flutter: `flutter test` únicamente si el SDK Flutter/Dart está disponible en el entorno.

---

### 5.24. Seguimiento de brechas pendientes

| Estado tras Fase 05 | Brechas |
| :--- | :--- |
| **Resueltas documentalmente / en insumos** | `BRECHA-001`, `002`, `004`, `005`, `006`, `007`, `008`, `011`, `012`, `013`, `014`, `015`, `018` (matriz lista), `020`, `023` |
| **Pendientes de ejecución controlada (Fase 06)** | `BRECHA-016` (evaluación ML y versión `sklearn`), `BRECHA-017` (ejecución `pytest`/`flutter`), `BRECHA-019` (métricas y gráficos `Fig. 3–5`, `Tablas 5–7`) |
| **Pendientes de decisión del investigador o verificación física/editorial** | `BRECHA-003` (`Fig. 2` y hardware físico), `BRECHA-009` (vistas ocultas en `app.py`), `BRECHA-010` (prueba Android real / ACL), `BRECHA-021` (costo actual vs histórico), `BRECHA-022` (alcance café), `BRECHA-024` (limpieza citas `[17]`–`[30]`), `BRECHA-025` (plantilla *Ingeniare*) |

---

### 5.25. Información que requiere confirmación del investigador

1. Decisión final sobre el **título** (conservar original acotado vs. alternativa *Edge–Cloud*) y exclusividad en **café**.
2. Confirmación física del hardware (`DHT22` vs `DHT21`, MOSFET vs relé/bombilla en `Figura 2`) y criterio sobre el costo (`S/ 111,70` histórico vs recotización).
3. Decisión sobre `render_history`/`render_comparison` en `app.py` y sobre mantener o retirar el DPV ($I4$) del artículo.
4. Capturas manuales de las pantallas de Streamlit y Flutter en ejecución real o demostrativa (`5.11`, `5.12`).
5. Confirmación de licencia exacta del registro Zenodo `10.5281/zenodo.16729583` si se requiere citarla explícitamente.

---

### 5.26. Conclusiones de la fase

La Fase 05 consolidó el paquete completo de evidencias técnicas, matemáticas, arquitectónicas, documentales y visuales necesarias para actualizar el artículo científico sin requerir acceso al repositorio. Se formalizaron los diagramas Mermaid de arquitectura Edge–Cloud, protocolo `REQ`/`ACK`, pipeline ML y esquema SQLite en `articulo/evidencias/`, las ecuaciones exactas de control térmico (con histéresis dependiente de estado `±0,15 °C`), ETL y modelos, las matrices de trazabilidad de afirmaciones frente a evidencias, y el protocolo seguro para ejecutar la evaluación numérica y de pruebas en la **Fase 06**.

---

## FASE 06 — Evaluación de pruebas, métricas y resultados científicos

> **Naturaleza de los resultados:** Los resultados predictivos reportados en esta fase corresponden a la **evaluación computacional de una reconstrucción en memoria del pipeline predictivo actual** (`RandomForestRegressor` + `OneHotEncoder`) sobre `data/dataset_secado_cafe.csv`, ejecutada de forma aislada en `articulo/evidencias/evaluacion/` sin sobrescribir `models/modelo_secado.pkl` ni los datasets productivos.

---

### 6.1. Entorno de evaluación y protocolo de aislamiento

- **Fecha y hora de inicio:** `2026-11-30T14:28:37` (hora local `-05:00`).
- **Commit Git evaluado:** `91bbacde154167a4763626bdc0571f8b6fff86a6` (`HEAD -> main`).
- **Hardware y SO del entorno:** `Windows-11-10.0.26300-SP0` (`AMD64`, `AMD64 Family 23 Model 96 Stepping 1, AuthenticAMD`).
- **Versiones de software:** Python `3.13.7`, `scikit-learn 1.7.2`, `numpy 2.1.3`, `pandas 2.2.3`, `scipy 1.16.2`, `matplotlib 3.10.6`, `joblib 1.5.2`, `pytest 9.0.3`.
- **Herramientas ausentes en el entorno:** `g++: None`, `flutter: None`, `dart: None`, `.venv: False`, y `pyserial` no instalado en el Python global (no se instalaron dependencias).
- **Aislamiento aplicado:** No se invocó `load_or_train_predictor()` sobre rutas productivas; los scripts de evaluación y generación de figuras se alojaron en `articulo/evidencias/evaluacion/scripts/` y todas las salidas en `metricas/`, `predicciones/`, `figuras/`, `pruebas/` y `reproducibilidad/`.

---

### 6.2. Verificación del dataset activo

Inspección directa previa al entrenamiento sobre `data/dataset_secado_cafe.csv` (`SHA-256: 7340c724655c70460aea6665acacc79120b4a18ce35c5426cb93a6323c648711`):
- Confirmadas **3828 filas × 5 columnas** (`Metodo_Secado`, `Trial`, `Tiempo_Transcurrido_Min`, `Temp_Grano`, `Tiempo_Restante_Horas`), `0` valores faltantes, `0` duplicados exactos, **3** métodos de secado, **9** corridas experimentales (`Metodo_Secado + Trial`), **2552** filas en `Trial 1–2`, **1276** en `Trial 3`, **3108** filas con `Tiempo_Restante_Horas <= 10,0 h`, **3345** repeticiones de `(Metodo_Secado, Temp_Grano)`, rango `Temp_Grano` de `20,60` a `56,80 °C` y `Tiempo_Restante_Horas` de `0,000` a `14,000 h`. Sin discrepancias frente a la Fase 04.

---

### 6.3. Reconstrucción del pipeline predictivo

Se reconstruyó en memoria el `Pipeline` definido en `src/ml/model_manager.py:81-97` y `src/config.py:48-56`:
- **Preprocesador:** `ColumnTransformer([('cat', OneHotEncoder(categories=[['Oven', 'MW with Mixing', 'MW without Mixing']], handle_unknown='ignore'), ['Metodo_Secado']), ('num', 'passthrough', ['Temp_Grano'])])`.
- **Regresor y parámetros efectivos (`RandomForestRegressor.get_params()`):** `n_estimators=100`, `max_depth=12`, `random_state=42`, `n_jobs=1`, `criterion='squared_error'`, `min_samples_split=2`, `min_samples_leaf=1`, `max_features=1.0`, `bootstrap=True`, `oob_score=False`. En inferencia, las predicciones se acotan con `max(0.0, y_pred)`.

---

### 6.4. Incompatibilidad y estado del modelo serializado

- **Artefacto inspeccionado:** `models/modelo_secado.pkl` (`3 880 762` bytes, `SHA-256: edf4477444acdab287455109084186079a306f684d9ee53ca1e24b7096321f8f`).
- **Incompatibilidad verificada:** Serializado originalmente con `scikit-learn 1.9.1`, frente a `scikit-learn 1.7.2` en el entorno actual. Al cargarlo se emite `InconsistentVersionWarning` en todos los estimadores del `Pipeline`.
- **Comportamiento del software (`model_manager.py:120-121,321-331`):** `DryingPredictor.load()` lanza `RuntimeError` y `load_or_train_predictor()` reentrena automáticamente. En esta evaluación **no se forzó la ejecución del `.pkl` incompatible ni se sobrescribió**; se reportan resultados de la reconstrucción exacta del pipeline en `scikit-learn 1.7.2`.

---

### 6.5. Partición de entrenamiento y prueba

- **Entrenamiento (`Trial 1` y `Trial 2`):** `2552` filas, `6` corridas (`Oven`: 1682; `MW without Mixing`: 612; `MW with Mixing`: 258).
- **Prueba (`Trial 3`):** `1276` filas, `3` corridas (`Oven`: 841; `MW without Mixing`: 306; `MW with Mixing`: 129).
- **Verificación:** `set(train_df["Run_ID"]).isdisjoint(set(test_df["Run_ID"])) == True` (0 solapamiento de corridas físicas), los 3 métodos están presentes en ambos subconjuntos y el `OneHotEncoder` se ajustó exclusivamente sobre `X_train`.

---

### 6.6. Modelos de comparación

Se entrenaron y evaluaron bajo exactamente la misma partición (`2552` / `1276`):
1. **Random Forest** (configuración reconstruida descrita en `6.3`).
2. **Regresión Lineal Múltiple** (`OneHotEncoder` + `passthrough` + `LinearRegression`).
3. **Media por Método** (`OneHotEncoder(Metodo_Secado)` + `LinearRegression` sin `Temp_Grano`, equivalente a predecir el promedio de entrenamiento de cada método).
4. **Dummy (Media Global)** (`DummyRegressor(strategy="mean")`).

---

### 6.7. Resultados predictivos globales

Evaluación en el conjunto principal de prueba (`Trial 3`, $n = 1276$ filas, $3$ corridas; $\text{Residuo} = y_{\text{ref}} - \hat{y}$):

| Modelo | $n$ | Corridas | $R^2$ | MAE (h) | MAE (min) | MSE ($\text{h}^2$) | RMSE (h) | Sesgo (h) | Mediana EA (h) | P90 EA (h) | Máx EA (h) | `% EA <= 45 min` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Random Forest** | 1276 | 3 | **0,7602** | **1,5574** | **93,44** | **4,0471** | **2,0117** | +0,5129 | 1,2165 | 3,5334 | 5,5128 | **33,23 %** |
| **Regresión Lineal Múltiple** | 1276 | 3 | 0,5898 | 2,2357 | 134,14 | 6,9229 | 2,6311 | +0,1493 | 2,1499 | 3,9254 | 12,5294 | 16,14 % |
| **Media por Método** | 1276 | 3 | 0,3275 | 2,6697 | 160,18 | 11,3495 | 3,3689 | 0,0000 | 2,1208 | 5,9415 | 7,0000 | 21,16 % |
| **Dummy (Media Global)** | 1276 | 3 | 0,0000 | 3,5392 | 212,35 | 16,8778 | 4,1083 | 0,0000 | 3,5141 | 6,5424 | 8,6674 | 9,48 % |

*Fórmulas:* $R^2 = 1 - \frac{\sum(y_i-\hat{y}_i)^2}{\sum(y_i-\bar{y})^2}$, $\text{MAE}=\frac{1}{n}\sum|y_i-\hat{y}_i|$, $\text{RMSE}=\sqrt{\frac{1}{n}\sum(y_i-\hat{y}_i)^2}$, $\text{Sesgo}=\frac{1}{n}\sum(y_i-\hat{y}_i)$.

---

### 6.8. Evaluación de las metas originales

| Meta original | Resultado obtenido (RF en `Trial 3`) | Diferencia frente a meta | Estado | Interpretación técnica |
| :--- | :---: | :---: | :---: | :--- |
| **$R^2 > 0,85$** | $R^2 = 0,7602$ | $-0,0898$ | **No alcanzada** | No alcanza el umbral con solo `Metodo_Secado` y `Temp_Grano` sobre Zenodo. |
| **$\text{MAE} \le 45\text{ min}$ (`0,75 h`)** | $\text{MAE} = 93,44\text{ min}$ (`1,5574 h`) | $+48,44\text{ min}$ (`+0,8074 h`) | **No alcanzada** | Solo `33,23 %` de las observaciones en `Trial 3` caen dentro de `±45 min`. |

*Nota:* Esta evaluación constituye una **comparación descriptiva** sobre `Trial 3` ($3$ corridas independientes); no demuestra ni refuta hipótesis inferenciales poblacionales.

---

### 6.9. Resultados por método de secado

Evaluación en `Trial 3` ($1$ corrida por método):

| Modelo | Método de secado | $n$ | $R^2$ | MAE (h) | MAE (min) | RMSE (h) | Sesgo (h) | Máx EA (h) | `% EA <= 45 min` |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Random Forest** | `MW with Mixing` | 129 | -0,3077 | **0,5909** | **35,45** | 0,7097 | +0,0034 | 1,6600 | 62,79 % |
| **Random Forest** | `MW without Mixing` | 306 | -0,0592 | 1,2853 | 77,12 | 1,5152 | -0,0330 | 3,8606 | 32,03 % |
| **Random Forest** | `Oven` | 841 | **0,6807** | **1,8046** | **108,28** | 2,2864 | +0,7896 | 5,5128 | 29,13 % |
| **Random Forest** | **Promedio Uniforme (3 métodos)** | 1276 | — | **1,2269** | **73,62** | — | — | — | — |
| **Media por Método** | `MW with Mixing` | 129 | 0,0000 | 0,5375 | 32,25 | 0,6206 | 0,0000 | 1,0672 | 69,77 % |
| **Media por Método** | `MW without Mixing` | 306 | 0,0000 | 1,2750 | 76,50 | 1,4722 | 0,0000 | 2,5417 | 29,41 % |
| **Media por Método** | `Oven` | 841 | 0,0000 | 3,5042 | 210,25 | 4,0463 | 0,0000 | 7,0000 | 10,82 % |
| **Regresión Lineal** | `Oven` | 841 | 0,5873 | 2,2933 | 137,60 | 2,5993 | +0,2618 | 6,6533 | 13,32 % |

- **Hallazgo crítico:** El método con **menor error absoluto** es `MW with Mixing` (`0,5909 h` = `35,45 min`), mientras que el método con **mayor error** es `Oven` (`1,8046 h` = `108,28 min`). Sin embargo, en ambos métodos de microondas el $R^2$ de Random Forest es **negativo** (`-0,3077` y `-0,0592`), lo que significa que predice peor que la simple media del método (`Media por Método`: `0,5375 h` y `1,2750 h`), mientras que en `Oven` (`65,91 %` de las filas) `Temp_Grano` sí aporta ganancia sustancial (`R² = 0,6807` vs `0,0000`). El promedio uniforme entre métodos (`1,2269 h`) es menor que el MAE global ponderado por filas (`1,5574 h`) precisamente por el predominio de `Oven`.

---

### 6.10. Resultados por ensayo experimental

Métricas fuera del entrenamiento (OOF) para las **9 corridas independientes** obtenidas mediante Leave-One-Trial-Out:

| Corrida (`Metodo \| Trial`) | $n$ | Duración (h) | Rango `Temp_Grano` (°C) | $R^2$ (OOF) | MAE (h) | RMSE (h) | Sesgo (h) | Autocorr. Lag-1 / Lag-5 |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `MW with Mixing \| Trial 1` | 129 | 2,133 | 22,60–56,10 | -0,1057 | 0,5535 | 0,6526 | -0,0311 | 0,8405 / 0,8226 |
| `MW with Mixing \| Trial 2` | 129 | 2,133 | 21,50–55,80 | -0,0298 | 0,5394 | 0,6298 | +0,0071 | 0,8857 / 0,8481 |
| `MW with Mixing \| Trial 3` | 129 | 2,133 | 21,20–56,10 | -0,3077 | 0,5909 | 0,7097 | +0,0034 | 0,8069 / 0,7782 |
| `MW without Mixing \| Trial 1` | 306 | 5,083 | 22,00–56,80 | -0,1135 | 1,3213 | 1,5535 | +0,0067 | 0,9219 / 0,9000 |
| `MW without Mixing \| Trial 2` | 306 | 5,083 | 20,60–55,80 | -0,0555 | 1,2955 | 1,5125 | +0,0364 | 0,9056 / 0,9025 |
| `MW without Mixing \| Trial 3` | 306 | 5,083 | 21,40–55,40 | -0,0592 | 1,2853 | 1,5152 | -0,0330 | 0,9415 / 0,9283 |
| `Oven \| Trial 1` | 841 | 14,000 | 22,30–55,80 | 0,7803 | 1,4557 | 1,8967 | -0,4376 | 0,9624 / 0,8546 |
| `Oven \| Trial 2` | 841 | 14,000 | 24,10–56,00 | 0,7580 | 1,5998 | 1,9904 | +0,1934 | 0,9604 / 0,8868 |
| `Oven \| Trial 3` | 841 | 14,000 | 24,30–56,00 | 0,6807 | 1,8046 | 2,2864 | +0,7896 | 0,9693 / 0,8848 |

---

### 6.11. Resultados por intervalo temporal

Random Forest sobre `Trial 3` ($n = 1276$, $3$ corridas):

| Intervalo de tiempo restante | $n$ | MAE (h) | MAE (min) | RMSE (h) | Sesgo (h) | Máx EA (h) | `% EA <= 45 min` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `0 a 2 h` | 361 | 1,2096 | 72,58 | 1,6425 | -0,9823 | 5,5128 | 43,77 % |
| `> 2 a 5 h` | 369 | 1,3909 | 83,45 | 1,6939 | +0,6181 | 4,5931 | 34,42 % |
| `> 5 a 10 h` | 306 | 2,1645 | 129,87 | 2,5881 | +1,6250 | 5,2342 | 20,59 % |
| `> 10 a 14 h` | 240 | 1,5624 | 93,74 | 2,1231 | +1,1820 | 5,3458 | 31,67 % |
| *Ref. histórica `≤ 10 h`* | 1036 | 1,5562 | 93,37 | 1,9850 | +0,3578 | 5,5128 | 33,59 % |

*(Nota: No existen observaciones `> 14 h`, por lo que `> 30 h` está vacío y no se reporta.)*

---

### 6.12. Evaluación cercana a la finalización del secado

Random Forest sobre `Trial 3` en los tramos próximos a `0 h`:

| Umbral | $n$ | MAE (h) | MAE (min) | Sesgo (h) | `% EA <= 45 min` | `% Anticipa fin` ($\text{Res} > 0$) | `% Retrasa fin` ($\text{Res} < 0$) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `≤ 2 h` | 361 | 1,2096 | 72,58 | -0,9823 | 43,77 % | 23,82 % | 76,18 % |
| `≤ 1 h` | 181 | 1,2629 | 75,78 | -1,2438 | 39,78 % | 4,42 % | 95,58 % |
| `≤ 45 min (0,75 h)` | 136 | 1,4484 | 86,91 | -1,4417 | 31,62 % | 2,21 % | 97,79 % |
| `≤ 30 min (0,50 h)` | 91 | 1,7076 | 102,45 | -1,7076 | 20,88 % | 0,00 % | **100,00 %** |
| `≤ 15 min (0,25 h)` | 46 | 2,1444 | 128,66 | -2,1444 | 2,17 % | 0,00 % | **100,00 %** |

- **Hallazgo:** Al acercarse al final del ensayo (`≤ 30 min`), **el 100 % de las predicciones retrasa la finalización** (predice en promedio `1,71–2,14 h` restantes cuando falta `≤ 0,5 h`), porque en la etapa final `Temp_Grano` se estabiliza en meseta térmica y el modelo no dispone de tiempo transcurrido ni humedad del grano.

---

### 6.13. Validación cruzada agrupada

Evaluación **Leave-One-Trial-Out (3 pliegues)**:

| Pliegue | $n$ | Corridas prueba | $R^2$ | MAE (h) | MAE (min) | RMSE (h) | Sesgo (h) | `% EA <= 45 min` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| Pliegue 1 (Prueba: `Trial 1`) | 1276 | 3 | 0,8227 | 1,3323 | 79,94 | 1,7300 | -0,2900 | 37,70 % |
| Pliegue 2 (Prueba: `Trial 2`) | 1276 | 3 | 0,8104 | 1,4196 | 85,18 | 1,7888 | +0,1369 | 34,80 % |
| Pliegue 3 (Prueba: `Trial 3`) | 1276 | 3 | 0,7602 | 1,5574 | 93,44 | 2,0117 | +0,5129 | 33,23 % |
| **Media ± DE (3 pliegues)** | — | 3 | **0,7978 ± 0,0331** | **1,4364 ± 0,1135** | **86,19** | **1,8435 ± 0,1486** | — | — |
| **OOF Global (todas las predicciones)** | **3828** | **9** | **0,7978** | **1,4364** | **86,19** | **1,8475** | **+0,1199** | **35,24 %** |

*(Rango entre pliegues: $R^2 \in [0,7602;\; 0,8227]$, $\text{MAE} \in [1,3323;\; 1,5574]\text{ h}$. Los 3 pliegues no son independientes entre sí porque comparten corridas en entrenamiento.)*

---

### 6.14. Análisis estadístico y de residuos

- **Estadísticos de residuos en `Trial 3` (RF, $n = 1276$):** Media $= +0,5129\text{ h}$, Mediana $= +0,3774\text{ h}$, DE $= 1,9460\text{ h}$, Mín $= -5,5128\text{ h}$, Q1 $= -0,7622\text{ h}$, Q3 $= +1,5286\text{ h}$, Máx $= +5,4672\text{ h}$.
- **Dependencia temporal y heterocedasticidad:** Las autocorrelaciones lag-1 por corrida oscilan entre **`0,8069` y `0,9693`** (`6.10`), demostrando fuerte dependencia temporal. En `Fig. 05` se observa sesgo positivo en tramos medios (`5–10 h`, `+1,63 h`) y negativo cerca del final (`0–2 h`, `-0,98 h`), con mayor dispersión en `Oven`.
- **Decisión metodológica sobre pruebas inferenciales:** Debido a que existen solo **$3$ corridas en prueba** ($9$ en total) con autocorrelación $> 0,80$, **no es metodológicamente válido** aplicar Shapiro-Wilk, Wilcoxon ni bootstrap i.i.d. sobre las `1276` filas para declarar significancia estadística o intervalos de confianza al 95 %. Se priorizan las diferencias descriptivas de MAE/RMSE y la variabilidad entre corridas y pliegues.

---

### 6.15. Evaluación de hipótesis

| Hipótesis original (`P82`) | Evaluabilidad actual | Resultado / Estado |
| :--- | :--- | :--- |
| **H1:** $H_0: R^2 \le 0,85$ vs $H_1: R^2 > 0,85$ | Solo comparación descriptiva (por $N=3$ corridas en prueba) | $R^2 = 0,7602$ (`Trial 3`) y $0,7978$ (LOTO): **no supera la meta de `0,85`**. |
| **H2:** Desviación media de humedad final ($I7$) | Requiere experimentación física en campo | **Permanece sin evaluar** (0 corridas reales). |
| **H3:** Reducción media de mermas ($I8, I9$) | Requiere experimentación física en campo | **Permanece sin evaluar** (0 corridas reales). |

---

### 6.16. Importancia de variables

Random Forest entrenado en `Trial 1–2` y evaluado en `Trial 3` (`n_repeats = 30`, `random_state = 42` para permutación exploratoria):

| Variable / Categoría | Importancia MDI (Impureza) | MDI (%) | Caída media de $R^2$ por permutación (DE) |
| :--- | :---: | :---: | :---: |
| `Temp_Grano` | 0,6244 | **62,44 %** | 1,0974 (0,0354) |
| `Metodo_Secado` **(Agrupado)** | 0,3756 | **37,56 %** | **1,3569** (0,0661) |
| — `Metodo_Secado_Oven` | 0,3652 | 36,52 % | — |
| — `Metodo_Secado_MW without Mixing` | 0,0094 | 0,94 % | — |
| — `Metodo_Secado_MW with Mixing` | 0,0010 | 0,10 % | — |

*(Nota: En MDI domina `Temp_Grano` (`62,44 %`) porque es continua con muchos puntos de corte; en permutación exploratoria sobre `Trial 3` domina `Metodo_Secado` (`1,3569`), pues distingue las escalas de duración 2 h, 5 h y 14 h. Ninguna medida implica causalidad.)*

---

### 6.17. Análisis de ablación y colisiones de predictores

- **Ablación en `Trial 3` ($n = 1276$, RF con los mismos hiperparámetros):**

| Configuración de predictores | $R^2$ | MAE (h) | MAE (min) | RMSE (h) | `% EA <= 45 min` |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **`Metodo_Secado + Temp_Grano` (Actual)** | **0,7602** | **1,5574** | **93,44** | **2,0117** | **33,23 %** |
| Solo `Metodo_Secado` | 0,3275 | 2,6697 | 160,18 | 3,3689 | 21,16 % |
| Solo `Temp_Grano` | 0,0970 | 3,2403 | 194,42 | 3,9039 | 14,42 % |

- **Colisiones de predictores (`Metodo_Secado + Temp_Grano`):** De `3828` filas existen solo `483` combinaciones únicas (`3345` filas repetidas). De esas `483` combinaciones, **`381` (`78,88 %`) están asociadas a múltiples tiempos restantes distintos**, con un rango promedio de **`3,0764 h`** (máximo **`8,8660 h`** y desviación estándar promedio **`1,1905 h`**). Esto explica directamente por qué el error residual de `~1,56 h` es estructural bajo este par de predictores.

---

### 6.18. Validez externa y pruebas exploratorias

Sondeos exploratorios controlados (`sondeos_exploratorios_inferencia.csv`, **no constituyen validación en campo ni métricas predictivas**):
- **`Oven`:** `23,0 °C` (baja densidad/arranque) $\rightarrow$ `14,00 h`; `35,0 °C` $\rightarrow$ `13,95 h`; `38,0 °C` $\rightarrow$ `13,92 h`; `40,0 °C` $\rightarrow$ `13,89 h`; `45,0 °C` $\rightarrow$ `12,62 h`; `50,0 °C` $\rightarrow$ `6,27 h`.
- **`MW with Mixing`:** `23,0 °C` $\rightarrow$ `2,14 h`; `38,0 °C` $\rightarrow$ `1,91 h`; `45,0 °C` $\rightarrow$ `1,07 h`; `50,0 °C` $\rightarrow$ `1,21 h`.
- **`MW without Mixing`:** `23,0 °C` $\rightarrow$ `5,08 h`; `38,0 °C` $\rightarrow$ `4,96 h`; `45,0 °C` $\rightarrow$ `2,75 h`; `50,0 °C` $\rightarrow$ `2,96 h`.
- **Método desconocido (`"Solar (desconocido)"`):** `_normalize_method_name()` lo reasigna silenciosamente a `"Oven"` (`14,00 h` a `23 °C`, `13,92 h` a `38 °C`). *Riesgo:* Aplicar tiempos de horno (`14 h`) a secado solar en marquesina no tiene respaldo empírico.

---

### 6.19. Rendimiento computacional de inferencia local

Medición con `time.perf_counter()` sobre 1000 inferencias individuales (`DataFrame 1×2`) tras 100 iteraciones de calentamiento en el equipo de evaluación (`Windows 11`, `AMD64 Family 23 Model 96 Stepping 1`, Python `3.13.7`, `scikit-learn 1.7.2`, `RandomForestRegressor` 100 árboles / prof. 12):
- **Media:** `10,0560 ms` · **Mediana:** `8,8915 ms` · **DE:** `7,0377 ms` · **P95:** `17,8081 ms` · **Mín:** `5,4628 ms` · **Máx:** `162,8313 ms`.
- *Nota:* Corresponde exclusivamente a la latencia de `pipeline.predict()` en el PC evaluado (no incluye serial, MQTT ni sensores, y no se extrapola a Raspberry Pi ni Arduino).

---

### 6.20. Resultados de pruebas Python

- **Recolección inicial (`python -m pytest tests/ --collect-only -q`):** `23` casos recolectados en 5 módulos y **`4` errores de importación** (`ModuleNotFoundError: No module named 'serial'`, porque `.venv` no existe y `pyserial` no está instalado en el Python global).
- **Ejecución controlada (`python -m pytest tests/test_analysis.py tests/test_ml.py tests/test_persistence.py tests/test_streamlit_confirmation.py tests/test_temp_control.py -v`, log en `pruebas/pytest_log.txt`):**
  - **23 ejecutados: 22 aprobados, 1 fallido, 0 omitidos** en **`8,21 s`**:
    - `test_analysis.py`: **5/5 aprobados**.
    - `test_ml.py`: **5/5 aprobados** (todos en `tmp_path` + lectura de `DATASET_PATH`).
    - `test_persistence.py`: **6/6 aprobados** (SQLite en `tmp_path`).
    - `test_temp_control.py`: **6/6 aprobados**.
    - `test_streamlit_confirmation.py`: **0/1** (falló al importar `src.mqtt.streamlit_adapter` $\rightarrow$ `serial_manager.py` $\rightarrow$ `No module named 'serial'`).
- **Módulos bloqueados por falta de `pyserial` (40 casos definidos):** `test_hardware.py` (`6`), `test_firmware_protocol.py` (`2`), `test_mqtt.py` (`27` funciones `def test_`, con `@pytest.mark.parametrize` de 6 valores en una función), `test_ui_charts.py` (`5`).
- **Explicación de la diferencia `63` vs `64` histórica (`docs/evidencias/lab11/resultados.md`):** En el código actual existen `63` funciones `def test_`, pero `test_mqtt.py` incluye `@pytest.mark.parametrize('command', [...6 casos...])` (lo que expande a `68` casos totales en el commit `91bbacd` cuando `pyserial` y `g++` están presentes); los `64` casos históricos de `resultados.md` corresponden a la revisión previa del 2026-11-10 antes de los últimos commits.

---

### 6.21. Resultados de pruebas Flutter

- **Estado:** **Pendiente de ejecución en el entorno actual.**
- **Causa:** `flutter: None` y `dart: None` en el sistema (`PATH` sin SDK Flutter/Dart, y restricción de no instalar dependencias/SDK).
- **Evidencia histórica preservada (no reejecutada aquí):** `docs/evidencias/lab11/resultados.md:6` reportó `44` pruebas aprobadas en `flutter test` y `0` incidencias en `flutter analyze` el `2026-11-10`; `integration_test/app_test.dart` nunca ha sido ejecutado en Android físico.

---

### 6.22. Evaluación del firmware

- **Estado:** **No ejecutable en este entorno** (`g++: None`, impide compilar `tests/firmware_stubs/harness.cpp`; y `pyserial` ausente en Python impide `test_firmware_protocol.py`).
- **Evidencia histórica:** Compilación verificada en `docs/firmware_protocol.md:98-108` (`17 462` B flash, `1318` B RAM) y pruebas sobre stubs documentadas en `resultados.md:8`. **No existen pruebas físicas ejecutadas sobre hardware Arduino conectado.**

---

### 6.23. Matriz de cobertura funcional

*(Cobertura funcional por componente; no se reporta % de cobertura de líneas por no haberse ejecutado `coverage`.)*

| Funcionalidad | Componente | Prueba asociada | Resultado en Fase 06 | Tipo de validación | Limitación |
| :--- | :--- | :--- | :---: | :--- | :--- |
| Indicadores y estadística | `src/analysis/` | `test_analysis.py` | **5/5 aprobadas** | Unitaria | Sin datos reales de campo |
| Persistencia SQLite WAL | `src/persistence/` | `test_persistence.py` | **6/6 aprobadas** | Unitaria (`tmp_path`) | Sin BD productiva |
| Control térmico gateway | `regional_drying.py` | `test_temp_control.py` | **6/6 aprobadas** | Unitaria | No prueba firmware real |
| ML `DryingPredictor` | `src/ml/` | `test_ml.py` | **5/5 aprobadas** | Unitaria + integridad CSV | Usa datos sintéticos y Zenodo |
| Confirmación Streamlit | `app.py` | `test_streamlit_confirmation.py` | **1 fallida** (`pyserial`) | `AppTest` bloqueado | Falta `pyserial` en Python global |
| Serial, MQTT, `REQ`/`ACK`, Charts | `hardware/`, `mqtt/`, `ui/` | `test_hardware/mqtt/firmware/ui` | **No ejecutadas (40)** | Bloqueada (`pyserial`/`g++`) | Requiere `.venv` con `requirements.txt` |
| App Flutter (6 pantallas) | `mobile/secado_iot_app/` | `*_test.dart` | **No ejecutadas** | Bloqueada (sin Flutter SDK) | Histórico `44` aprobadas (`resultados.md`) |
| Adquisición y actuadores físicos | Hardware Arduino | Ninguna en campo | **No ejecutada** | Pendiente físico | Sin conexión USB ni fincas |

---

### 6.24. Tablas científicas definitivas de evaluación

Las tablas definitivas en formato CSV están guardadas en `articulo/evidencias/evaluacion/metricas/`:
- **Tabla A (Configuración experimental):** En `6.1`–`6.5` y `resumen_evaluacion.json` *(material complementario / Métodos)*.
- **Tabla B (Comparación de modelos):** `tabla_b_comparacion_modelos.csv` *(indispensable en Resultados, `6.7`)*.
- **Tabla C (Validación cruzada LOTO):** `tabla_c_validacion_cruzada_loto.csv` *(indispensable en Resultados, `6.13`)*.
- **Tabla D (Desempeño por método):** `tabla_d_desempeno_por_metodo.csv` *(indispensable en Resultados, `6.9`)*.
- **Tabla E (Error por intervalo temporal):** `tabla_e_error_por_intervalo.csv` *(indispensable en Resultados, `6.11`)*.
- **Tabla F (Importancia de variables):** `tabla_f_importancia_variables.csv` *(indispensable en Resultados, `6.16`)*.
- **Tabla G (Pruebas automatizadas):** Consolidada en `6.20`–`6.23` *(recomendada en Resultados — Estado del prototipo)*.
- **Tabla H (Objetivos e indicadores):** Consolidada en `6.26`–`6.27` *(síntesis de Resultados y Conclusiones)*.

---

### 6.25. Figuras científicas generadas

Generadas en `articulo/evidencias/evaluacion/figuras/` (todas en **PNG 300 DPI** y **SVG**, fondo blanco, sin títulos internos extensos):
1. `fig01_obs_vs_pred_rf.png/.svg` (Dispersión referencia vs. predicho RF, `Trial 3`, $n=1276$, ejes iguales + $y=x$).
2. `fig02_comparacion_modelos.png/.svg` (MAE y RMSE de los 4 modelos + línea meta `0,75 h`).
3. `fig03_importancia_variables.png/.svg` (Importancia MDI agrupada y permutación en `Trial 3`).
4. `fig04_distribucion_residuos.png/.svg` (Histograma de residuos RF en `Trial 3`).
5. `fig05_residuos_vs_referencia.png/.svg` (Residuos vs. tiempo de referencia + bandas `±0,75 h`).
6. `fig06_mae_por_metodo.png/.svg` (MAE por método de secado + meta `0,75 h`).
7. `fig07_mae_por_intervalo.png/.svg` (MAE por intervalo temporal `0–14 h`).
8. `fig08_curvas_prueba_trial3.png/.svg` (Series temporales referencia vs. predicho para los 3 ensayos de `Trial 3`).
9. `fig09_curvas_originales_temp.png/.svg` (Curvas originales de `Temp_Grano` de los 9 ensayos + línea crítica `45 °C`).
10. `fig10_loto_cv.png/.svg` ($R^2$ y MAE por pliegue en LOTO CV).

---

### 6.26. Evaluación de objetivos de investigación

| Objetivo original | Evidencia técnica y computacional | Resultados cuantitativos | Estado de cumplimiento | Información pendiente |
| :--- | :--- | :--- | :--- | :--- |
| **OG** *(Sistema IoT + ML para café en La Libertad)* | Arquitectura Edge–Cloud implementada; `22` pruebas Python aprobadas en módulos núcleo. | RF $R^2=0,7602$, $\text{MAE}=1,56\text{ h}$ en Zenodo; latencia `10,06 ms`. | **Parcialmente sustentado** | Validación física en hardware y en fincas de La Libertad. |
| **OE1** *(Nodo IoT + app monitoreo)* | Firmware 1.1, puente, Streamlit y Flutter implementados en código. | `6/6` tests control térmico; `5/5` análisis; `6/6` persistencia. | **Parcialmente sustentado** | Ejecución en `.venv` (40 tests `serial`), Flutter SDK y hardware físico. |
| **OE2** *(ETL y procedencia)* | `prepare_zenodo_dataset.py` reproducible (`DOI 10.5281/zenodo.16729583`). | `3828` filas reproducidas; `0` nulos; `3108` filas `≤ 10 h`. | **Sustentado mediante evidencia disponible** *(con aclaración de dominio horno/MW)* | Licencia exacta de Zenodo. |
| **OE3** *(Evaluar RF con $R^2$/MAE y requisitos campo)* | Reconstrucción controlada sobre `Trial 1–2` vs `Trial 3` y LOTO 3 pliegues. | $R^2=0,7602$ (`0,7978` LOTO); $\text{MAE}=1,56\text{ h}$ (`93,44 min`). Metas `0,85` y `45 min` no alcanzadas. | **Sustentado mediante evidencia disponible** *(evaluación computacional completada; metas no alcanzadas)* | Reentrenamiento futuro con corridas reales de secado solar. |

---

### 6.27. Evaluación de indicadores I1–I9

| Código | Indicador | Fuente de información | Resultado disponible | Estado |
| :---: | :--- | :--- | :--- | :--- |
| **I1–I2** | T y HR ambiente (DHT22) | Nodo IoT (no en Zenodo ni ML) | **Sin mediciones propias** | Pendiente de validación física |
| **I3** | T masa del grano (DS18B20) | Zenodo (`20,6–56,8 °C`) / Nodo IoT | Solo datos externos Zenodo | Pendiente de validación física |
| **I4** | DPV (kPa) | No implementado en `src/` | **No disponible** | Pendiente decisión / código |
| **I5** | $R^2$ | `evaluar_modelos.py` (`Trial 3` / LOTO) | **`0,7602`** (`Trial 3`) / **`0,7978`** (LOTO) | Evaluado (meta `>0,85` no alcanzada) |
| **I6** | MAE (h / min) | `evaluar_modelos.py` (`Trial 3` / LOTO) | **`1,5574 h` (`93,44 min`)** / **`1,4364 h`** (LOTO) | Evaluado (meta `≤45 min` no alcanzada) |
| **I7–I9** | Humedad final, merma y reducción | `experimentos.db` (inexistente) | **Sin mediciones de campo** | **No sustentado actualmente** (pendiente campo) |

---

### 6.28. Interpretación científica de resultados

- **Desempeño real y comparación con líneas base:** La reconstrucción del modelo actual logra $R^2 = 0,7602$ y $\text{MAE} = 1,5574\text{ h}$ (`93,44 min`) en `Trial 3`, superando claramente a `Dummy` ($R^2 = 0,0$, $\text{MAE} = 3,54\text{ h}$), `Media por Método` ($R^2 = 0,33$, $\text{MAE} = 2,67\text{ h}$) y `Regresión Lineal Múltiple` ($R^2 = 0,59$, $\text{MAE} = 2,24\text{ h}$). La ablación confirma que combinar `Metodo_Secado + Temp_Grano` es indispensable (`R² = 0,76` vs `0,33` solo método y `0,10` solo temperatura).
- **Por qué no se alcanzan las metas originales (`R² > 0,85` y `MAE ≤ 45 min`):**
  1. **Ambigüedad estructural (`381` combinaciones colisionantes):** `Temp_Grano` presenta mesetas térmicas donde una misma temperatura ocurre con diferencias de hasta `8,87 h` (rango medio `3,08 h`).
  2. **Degradación en microondas y al final del secado:** En `MW with Mixing` y `MW without Mixing`, el $R^2$ es negativo (`-0,31` y `-0,06`) porque la temperatura fluctúa sin caída monotónica del tiempo restante; y cerca del final (`≤ 30 min`), el `100 %` de las predicciones retrasa la finalización (`MAE = 1,71–2,14 h`).
  3. **No comparabilidad directa con el artículo original:** Las métricas previas ($R^2=0,90$, $\text{MAE}=2,02\text{ h}$) provenían de otro dataset (`800` filas, `3` variables ambientales, split aleatorio); no debe afirmarse superioridad ni inferioridad directa entre ambos, sino reportar las métricas vigentes con rigor.

---

### 6.29. Matriz actualizada de afirmaciones y evidencias

- **Sustentadas mediante resultados computacionales:** Desempeño de Random Forest sobre Zenodo (`R² = 0,7602` en `Trial 3`, `0,7978` en LOTO), superioridad descriptiva frente a líneas base, ablación de variables, colisiones de predictores (`381` pares ambiguos), sesgo de retraso al final del secado y latencia local (`10,06 ms`). *(Aptas para Resumen, Resultados y Conclusiones).*
- **Sustentadas mediante pruebas automatizadas:** `22/23` pruebas Python ejecutadas aprobadas en `analysis`, `ml`, `persistence` y `temp_control`. *(Aptas para Resultados — Estado del prototipo, aclarando el bloqueo de `pyserial` en el entorno global).*
- **Sustentadas únicamente mediante código:** Arquitectura híbrida Edge–Cloud, protocolo `REQ`/`ACK`, firmware `ENABLE_HEATER=0`, app Flutter. *(Aptas para Materiales y Métodos).*
- **Pendientes de validación física / en campo / No sustentables:** Operación de sensores en finca ($I1$–$I3$), `flutter test` actual, reducción de mermas ($I8, I9$), mejora de humedad final ($I7$) y validez en La Libertad. *(No pueden afirmarse como logros demostrados).*

---

### 6.30. Inventario de archivos generados

Se generaron **35 archivos** trazados en `articulo/evidencias/evaluacion/reproducibilidad/manifiesto.csv` (con rutas, tamaños, fechas, script responsable y hashes SHA-256):
- `scripts/`: `evaluar_modelos.py`, `generar_figuras.py` (`2` archivos).
- `metricas/`: `tabla_b_comparacion_modelos.csv`, `tabla_c_validacion_cruzada_loto.csv`, `tabla_d_desempeno_por_metodo.csv`, `tabla_e_error_por_intervalo.csv`, `cercano_al_final_trial3.csv`, `metricas_por_corrida_9_ensayos.csv`, `tabla_f_importancia_variables.csv`, `ablacion_variables.csv`, `sondeos_exploratorios_inferencia.csv`, `resumen_evaluacion.json` (`10` archivos).
- `predicciones/`: `predicciones_trial3.csv`, `predicciones_loto_3828.csv` (`2` archivos).
- `figuras/`: `fig01` a `fig10` en `.png` (300 DPI) y `.svg` (`20` archivos).
- `pruebas/`: `pytest_log.txt` (`1` archivo).
- `reproducibilidad/`: `manifiesto.csv`, `hashes_productivos.json` (`2` archivos).

---

### 6.31. Seguimiento de brechas pendientes

| Brecha | Estado tras Fase 06 |
| :--- | :--- |
| `BRECHA-016`, `BRECHA-019` *(Evaluación ML, métricas, `Tablas 5–7`, `Fig. 3–5`)* | **Resueltas computacionalmente** (métricas, LOTO CV y 10 figuras generadas en `evaluacion/`). |
| `BRECHA-017` *(Pruebas automatizadas)* | **Parcialmente resuelta** (`22/23` `pytest` ejecutadas; `40` bloqueadas por falta de `pyserial`/`g++`; Flutter pendiente por falta de SDK). |
| `BRECHA-003`, `009`, `010`, `021`, `022`, `024`, `025` | **Pendientes de decisión del investigador / verificación física o redacción final (Fase 07)**. |

---

### 6.32. Información pendiente de validación física o documental

1. Ejecución completa de las `40` pruebas restantes de `pytest` y `flutter test` en un entorno con `.venv` (`pyserial`), `g++` y SDK Flutter instalados.
2. Confirmación física del hardware (`Fig. 2`, `DHT22` vs `DHT21`, MOSFET/relé) y vigencia del costo histórico (`S/ 111,70`).
3. Validación en campo ($O_1 - X - O_2$) en fincas de La Libertad para $I1$–$I3$ e $I7$–$I9$.
4. Decisiones editoriales pendientes (`3.19` / `5.25`) antes de redactar la versión definitiva en Word.

---

### 6.33. Verificación de integridad de los archivos originales

Recálculo de hashes SHA-256 posterior a toda la Fase 06 (`hashes_productivos.json`), **100 % idénticos** a los iniciales (`6.1`):
- `ARTICULO_FASE3.docx`: `505143980e00e119f5d4096e2900e2d781fb3bc943973e3386525c508300b013` (**Intacto**).
- `data/dataset_secado_cafe.csv`: `7340c724655c70460aea6665acacc79120b4a18ce35c5426cb93a6323c648711` (**Intacto**).
- `models/modelo_secado.pkl`: `edf4477444acdab287455109084186079a306f684d9ee53ca1e24b7096321f8f` (**Intacto**).
- `src/config.py`, `src/ml/model_manager.py`, `src/ml/prepare_zenodo_dataset.py`, `firmware/arduino_secado/arduino_secado.ino`: **Todos intactos**.

---

### 6.34. Conclusiones de la fase

La Fase 06 produjo evidencias cuantitativas completas, reproducibles y auditables del modelo predictivo vigente y del núcleo de pruebas del sistema. La reconstrucción del `Pipeline` (`RandomForestRegressor` con `Metodo_Secado + Temp_Grano`) sobre Zenodo obtuvo $R^2 = 0,7602$ y $\text{MAE} = 1,5574\text{ h}$ (`93,44 min`) en `Trial 3`, y $R^2 = 0,7978 \pm 0,0331$ ($\text{MAE} = 1,4364 \pm 0,1135\text{ h}$) en Leave-One-Trial-Out. Aunque supera holgadamente a las líneas base (`Dummy`, `Media por Método` y `Regresión Lineal`), **no alcanza las metas originales ($R^2 > 0,85$ y $\text{MAE} \le 45\text{ min}$)** debido a la ambigüedad térmica de los predictores (`381` combinaciones colisionantes) y al sesgo de retraso en la etapa final (`≤ 30 min`). Se dejan generadas las tablas CSV, las 10 figuras científicas en PNG/SVG a 300 DPI y el manifiesto de reproducibilidad con integridad verificada de todos los archivos originales.

---

## FASE 07 — Consolidación de información para la actualización del artículo

> **Propósito editorial:** Esta fase consolida los hallazgos verificados de las Fases 01–06 en un paquete editorial autosuficiente para que un asistente de investigación actualice `ARTICULO_FASE3.docx` en formato *Ingeniare*, sin acceder al repositorio, sin redactar aún la prosa definitiva y sin alterar el rigor científico ni las metas originales.

---

### 7.1. Enfoque científico actualizado

El artículo actualizado debe enmarcarse como una **investigación aplicada de enfoque cuantitativo y alcance descriptivo–tecnológico con evaluación computacional retrospectiva** (manteniendo el protocolo pre-experimental $O_1 - X - O_2$ como diseño implementado en software y listo para futura validación en campo):

- **Qué SÍ es el artículo:** (1) Diseño e implementación en software/firmware de un **sistema IoT híbrido Edge–Cloud** para monitoreo térmico y control de ventilación PWM (`ENABLE_HEATER=0`, solo enfriamiento), con protocolo transaccional `REQ`/`ACK`, persistencia SQLite WAL pareada (`ANTES`/`DESPUÉS`), aplicación web local (Streamlit) y aplicación móvil/web multiplataforma (Flutter); (2) integración de un **pipeline ETL reproducible** sobre datos experimentales públicos de Zenodo (`DOI 10.5281/zenodo.16729583`) y evaluación computacional honesta de un modelo `RandomForestRegressor` con partición por réplica (`Trial 1–2` vs `Trial 3`) y validación cruzada agrupada Leave-One-Trial-Out.
- **Qué NO debe afirmarse:** No debe presentarse como un sistema validado en fincas de La Libertad, ni con capacidad de calefacción activa, ni con mejoras demostradas en humedad final o reducción de mermas ($I7$–$I9$). Se conserva provisionalmente el **enfoque exclusivo en café** (citando la extensibilidad multi-grano de BD/UI a cacao solo como característica arquitectónica menor si el investigador lo aprueba).
- **Verificación de cifras de Fase 06:** Todos los valores indicados para consolidación (`10.5281/zenodo.16729583`, `10.1007/s11694-025-03625-8`, `229 281` mediciones, `3828` filas, `9` corridas, `3` métodos, `60 s`, `2552`/`1276`, $R^2=0,7602$, $\text{MAE}=1,5574\text{ h}$ [`93,44 min`], LOTO $R^2=0,7978$, LOTO $\text{MAE}=1,4364\text{ h}$, latencia `10,06 ms` [`10,0560 ms`], `22/23` `pytest` con `1` fallo por `pyserial`, Flutter pendiente, `10` figuras) coinciden exactamente con los registros de la Fase 06.

---

### 7.2. Evaluación y propuestas de título

- **Título original (`P0`):** *«Sistema IoT de bajo costo con Machine Learning en el borde para la predicción del tiempo de secado de café en la región La Libertad, Perú»*.
- **Evaluación:** El término *«en el borde»* sin matiz omite la capa cloud EMQX; *«en la región La Libertad»* puede inducir a pensar que hubo validación en fincas locales; y *«bajo costo»* requiere conservar `S/ 111,70` como referencia histórica. Se recomienda la **Alternativa 1** (o conservar el original delimitando expresamente el alcance en el Resumen):

| Opción | Título propuesto (ES / EN) | Justificación e implicaciones |
| :--- | :--- | :--- |
| **Alt. 1 *(Recomendada)*** | **ES:** *Sistema IoT híbrido Edge–Cloud con Machine Learning para la predicción del tiempo de secado de café: diseño y evaluación computacional orientada a La Libertad, Perú*<br>**EN:** *Hybrid Edge–Cloud IoT system with Machine Learning for coffee drying time prediction: design and computational evaluation oriented to La Libertad, Peru* | Refleja la arquitectura real (EMQX + inferencia local) y distingue con precisión **orientación a La Libertad** de validación en campo. |
| **Alt. 2 *(Conservadora)*** | **ES:** *Sistema IoT de bajo costo con arquitectura Edge–Cloud y Machine Learning para la predicción del tiempo de secado de café en La Libertad, Perú*<br>**EN:** *Low-cost IoT system with Edge–Cloud architecture and Machine Learning for predicting coffee drying time in La Libertad, Peru* | Mantiene «bajo costo» (como referencia histórica) y estructura original incorporando *Edge–Cloud*. |
| **Alt. 3 *(Neutra)*** | **ES:** *Arquitectura IoT Edge–Cloud con Random Forest para monitoreo térmico y predicción del tiempo de secado de café*<br>**EN:** *Edge–Cloud IoT architecture with Random Forest for thermal monitoring and coffee drying time prediction* | Evita la mención geográfica en el título, reservando La Libertad para la motivación y protocolo futuro. |

---

### 7.3. Insumos para resumen y abstract

| Elemento del Resumen / Abstract | Contenido verificado a incluir |
| :--- | :--- |
| **Contexto y objetivo** | Importancia del secado postcosecha del café (10–12 % humedad, prevención de ocratoxina A) en La Libertad; diseñar un sistema IoT híbrido y evaluar su modelo predictivo. |
| **Arquitectura y tecnología** | Arquitectura **Edge–Cloud**: nodo Arduino Nano (`DHT22`, `DS18B20`, LCD I2C, 3 LEDs, ventilador PWM con histéresis `0,15 °C`, alarma `45 °C`, `ENABLE_HEATER=0`; costo histórico `S/ 111,70`), puente Python (`SerialMqttBridge` con `REQ`/`ACK` y SQLite WAL), broker **EMQX** (`WSS/TLS :443`), aplicación web **Streamlit** (inferencia local en el borde) y aplicación móvil/web **Flutter**. |
| **Dataset y ETL** | `229 281` mediciones a 1 Hz de `9` ensayos externos (Zenodo `DOI 10.5281/zenodo.16729583`, horno y microondas), submuestreadas cada `60 s` $\rightarrow$ **`3828` filas** (`2552` `Trial 1–2` entrenamiento / `1276` `Trial 3` prueba), predictores `Metodo_Secado` y `Temp_Grano`. |
| **Resultados ML y pruebas** | RF en `Trial 3`: **$R^2 = 0,7602$**, **$\text{MAE} = 1,5574\text{ h}$ (`93,44 min`)**, $\text{RMSE} = 2,0117\text{ h}$ (supera líneas base `Dummy`, `Media por Método` y `Regresión Lineal`). LOTO CV: $R^2 = 0,7978$, $\text{MAE} = 1,4364\text{ h}$. Latencia local: `10,06 ms`. Metas (`R² > 0,85`, `MAE ≤ 45 min`) no alcanzadas. `22/23` `pytest` aprobadas (`1` fallo y `40` bloqueadas por `pyserial`; Flutter pendiente). |
| **Limitaciones y conclusión** | `381` colisiones de predictores, desajuste de dominio horno/MW vs. secado solar, ausencia de validación en campo ($I7$–$I9$). Demuestra viabilidad de ingeniería Edge–Cloud y reproducibilidad ETL, quedando pendiente validación en fincas. |
| **Palabras clave / Keywords** | **ES:** Agricultura de precisión, arquitectura Edge–Cloud, Internet de las Cosas, Random Forest, secado de café, MQTT.<br>**EN:** Precision agriculture, Edge–Cloud architecture, Internet of Things, Random Forest, coffee drying, MQTT. |

---

### 7.4. Insumos para introducción

- **Párrafos a conservar (`P26`–`P29`):** Relevancia económica en Perú (`US$ 1103` M, `>220 000` familias `[5]`), riesgo de ocratoxina A (`[1]–[4]`), zonas de La Libertad (`[8]`) y antecedentes (`[9]–[16]`, `[30]`), limpiando los marcadores `[VERIFICAR ANTECEDENTE]` / `[VERIFICAR DATO]`.
- **Párrafos a actualizar (`P30`–`P31`):**
  - Eliminar toda mención a «800 registros de fuente pendiente», «14 columnas» y «3 campos de prueba».
  - Incorporar la trazabilidad al dataset público de Zenodo (`DOI 10.5281/zenodo.16729583`, Alfaifi & Mohamed, 2025) y al artículo `10.1007/s11694-025-03625-8`.
  - Actualizar **OE1** (incluyendo comunicación MQTT/EMQX y monitoreo web + móvil), **OE2** (ETL reproducible sobre `Table S1` de Zenodo con `Metodo_Secado` y `Temp_Grano`) y **OE3** (evaluación de RF frente a líneas base con partición por réplica y Leave-One-Trial-Out).
- **Afirmaciones no sustentadas a eliminar:** Cualquier sugerencia de que el dataset actual proviene de sensores ambientales en patios de La Libertad o que el sistema opera íntegramente sin Internet en monitoreo remoto.

---

### 7.5. Insumos para materiales y métodos

| Subsección | Contenido indispensable y parámetros exactos | Tablas / Figuras | Estado ejecutado vs. planificado |
| :--- | :--- | :--- | :--- |
| **Arquitectura (`2.1`)** | Sistema híbrido **Edge–Cloud**: Nodo Arduino Nano $\leftrightarrow$ USB Serial (`9600 bps`, `TEL` 9 cols, `REQ`/`ACK`) $\leftrightarrow$ `SerialMqttBridge` + `SerialPortLease` + SQLite WAL + `DryingPredictor` + Streamlit (`:8501`) $\leftrightarrow$ EMQX (`wss://cafes.duckdns.org:443/mqtt`, QoS 1, TLS) $\leftrightarrow$ Flutter (6 pantallas) y nodos virtuales (`sim1..sim4`). Diferenciar control/inferencia local (sin Internet) de mensajería remota (con Internet). | **Nueva Fig. 1** (`fig1_arquitectura_edge_cloud.mmd`), **Tabla P3** (`Edge–Cloud`) | **Implementada en código** (ACL EMQX pendientes). |
| **Hardware (`2.2`)** | Arduino Nano (`5 V`), `DHT22` (`D2`), `DS18B20` (`D3`, `4,7 kΩ`), LCD I2C (`A4/A5`, `0x27`), 3 LEDs (`D4–D6`), ventilador PWM (`D9`), `PIN_FOCO_RELE = 8` (`ENABLE_HEATER = 0`). Costo `S/ 111,70` como referencia histórica; señalar verificaciones físicas pendientes (`DHT22/21`, MOSFET/relé). | **Tabla 1 actualizada** (`5.3`) | **Documentada en código**; verificación física pendiente. |
| **Firmware y Comunicación (`2.3`)** | Temporización `millis()` (`2000 ms`, conv. DS18B20 `350 ms`, 10 bits), buffer `96 B`, 3 fallos sensor $\rightarrow$ `safeOutputs()`, correlación `REQ,<wire_id>,<cmd>` (mapa 256, TTL `30 s`), whitelist de comandos, Streamlit (`4` vistas activas, `2` ocultas) y Flutter (`6` pantallas, frescura `15 s`, `aclVerified: true` en código). | **Nueva Fig. 3** (`fig_protocolo_req_ack.mmd`) | **Implementado** (`22/23` `pytest`; `40` bloqueadas por `pyserial`; Flutter pendiente). |
| **Control térmico (`2.4`)** | Firmware `MODE_CONTROL`: histéresis **`±0,15 °C`**, crítico **`45,0 °C`**, `ENABLE_HEATER = 0` (solo ventilador `0`/`255`). Gateway (`regional_drying.py`): consigna psicrométrica SCA (`23,0 °C` demo / `38,0 °C` campo, ajuste `±1,0 °C` si `HR > 75 %` o `< 50 %`) y bandas diagnósticas (`0,8 / 2,2 °C`). **Sin perfiles regionales** (tampoco La Libertad). | **Tabla 2 actualizada** (`5.7`) | **Implementado**; validación térmica física pendiente. |
| **Diseño, Dataset y ETL (`2.5–2.6`)** | Estudio aplicado, cuantitativo, descriptivo–tecnológico con evaluación retrospectiva. Dataset Zenodo (`DOI 10.5281/zenodo.16729583`, `Table S1`), `3` métodos × `3` `Trials` = `9` unidades (`229 281` obs. a 1 Hz), submuestreo `t % 60 == 0` $\rightarrow$ `3828` filas, $t_{\text{rest}} = \max(0, (t_{\max}-t)/3600)$. | **Fig. A4** (ETL + ML), **Tabla P6** (`tabla_dataset_resumen.csv`) | **Ejecutado y reproducido**. |
| **Modelado y Evaluación (`2.7–2.9`)** | `Pipeline(OneHotEncoder(Metodo_Secado) + passthrough(Temp_Grano) + RandomForestRegressor(100, max_depth=12, seed=42))`. Partición `Trial 1–2` (`2552`) vs `Trial 3` (`1276`) + LOTO 3 pliegues. Comparación descriptiva vs `DummyRegressor`, `Media por Método` y `Regresión Lineal`. Sin pruebas i.i.d. por autocorrelación (`0,81–0,97`). Protocolo $O_1 - X - O_2$ en SQLite (`ANTES`/`DESPUÉS`, `pair_id`). | **Fig. A5** (`fig_er_sqlite.mmd`, `fig_flujo_experimental.mmd`), **Tabla P5** (`I1–I9`) | **Evaluación ML ejecutada**; protocolo de campo **planificado (no ejecutado)**. |

---

### 7.6. Insumos para resultados y discusión

Organizados según **OE1–OE3** (con valores exactos de la Fase 06):
- **OE1 (Prototipo, web, móvil y pruebas):** Arquitectura Edge–Cloud implementada; latencia de inferencia local en PC = **`10,06 ms`** (mediana `8,89 ms`, P95 `17,81 ms`, `n=1000`); `22/23` pruebas `pytest` aprobadas (`analysis` 5/5, `ml` 5/5, `persistence` 6/6, `temp_control` 6/6; `1` fallo y `40` bloqueadas por ausencia de `pyserial`/`g++`; Flutter pendiente por falta de SDK).
- **OE2 (Dataset y ETL):** `3828` filas reproducidas exactamente (`df_repro.equals(df_active) == True`, `0` nulos, `0` duplicados exactos, `3108` filas $\le 10\text{ h}$); `81,84 %` de temperaturas $> 45\text{ °C}$ y `381` combinaciones colisionantes de `(Metodo_Secado, Temp_Grano)` (rango medio `3,08 h`, máx. `8,87 h`).
- **OE3 (Desempeño predictivo y análisis):**
  - *Principal (`Trial 3`, $n=1276$):* **RF** $R^2 = 0,7602$, $\text{MAE} = 1,5574\text{ h}$ (`93,44 min`), $\text{RMSE} = 2,0117\text{ h}$ > Reg. Lineal ($R^2=0,5898$, $\text{MAE}=2,24\text{ h}$) > Media por Método ($R^2=0,3275$, $\text{MAE}=2,67\text{ h}$) > Dummy ($R^2=0,0$, $\text{MAE}=3,54\text{ h}$). **Metas (`R² > 0,85` y `MAE ≤ 45 min`) no alcanzadas.**
  - *LOTO CV (3 pliegues):* $R^2 = 0,7978 \pm 0,0331$, $\text{MAE} = 1,4364 \pm 0,1135\text{ h}$ (`86,19 min`), $\text{RMSE} = 1,8435 \pm 0,1486\text{ h}$.
  - *Por método (`Trial 3`):* `MW with Mixing` ($\text{MAE}=0,5909\text{ h}$, $R^2=-0,3077$), `MW without Mixing` ($\text{MAE}=1,2853\text{ h}$, $R^2=-0,0592$), `Oven` ($\text{MAE}=1,8046\text{ h}$, $R^2=0,6807$); promedio uniforme `1,2269 h`.
  - *Cerca del final (`≤ 30 min`, `≤ 15 min`):* `100 %` de predicciones retrasa el fin ($\text{MAE} = 1,71\text{–}2,14\text{ h}$).
  - *Ablación e importancia (exploratorio):* `Metodo + Temp` ($R^2=0,7602$) > `Solo Metodo` ($0,3275$) > `Solo Temp` ($0,0970$). MDI: `Temp_Grano` (`62,44 %`), `Metodo_Secado` (`37,56 %`).
- **Discusión y límites:** No comparar numéricamente $R^2=0,76$ con el $0,90$ histórico como mejora/deterioro (distintos datasets); explicar el impacto de mesetas térmicas y el *domain shift* horno/MW vs. secado solar.

---

### 7.7. Insumos para conclusiones

- **OG:** Se consolidó una plataforma IoT híbrida Edge–Cloud con monitoreo multiplataforma (Streamlit + Flutter), persistencia SQLite pareada y predicción local en el borde (`10,06 ms`).
- **OE1:** Implementación técnica verificada en código y pruebas de módulos núcleo (`22/23` `pytest`), pendiente validación física en hardware/Android y ejecución en entorno completo (`pyserial`/Flutter).
- **OE2:** ETL 100 % reproducible sobre `3828` filas de `9` ensayos Zenodo (`DOI 10.5281/zenodo.16729583`), superando la falta de trazabilidad del borrador previo, aunque limitado al dominio de horno y microondas.
- **OE3:** Random Forest supera descriptivamente a las líneas base ($R^2 = 0,7602$, $\text{MAE} = 1,56\text{ h}$ en `Trial 3`; $R^2 = 0,7978$ en LOTO), pero **no alcanza las metas (`R² > 0,85`, `MAE ≤ 45 min`)** por ambigüedad térmica (`381` pares colisionantes) y retraso al final del secado.
- **Trabajo futuro:** Validar hardware físico y ACL EMQX, incorporar variables de progreso temporal/humedad o reentrenar con `train_from_labeled_runs()` sobre los 6 lotes reales de La Libertad bajo el protocolo $O_1 - X - O_2$ ($I7$–$I9$).

---

### 7.8. Selección definitiva de tablas

Se seleccionan **8 tablas definitivas** (de las 7 originales + evaluaciones nuevas):

| Tabla propuesta | Acción vs. original | Ubicación | Fuente / Contenido numérico |
| :--- | :--- | :--- | :--- |
| **Tabla 1** *(Componentes del nodo IoT)* | **Actualizar** | Mat. y Mét. | `5.3`: Pines (`D2`, `D3`, `D4–D6`, `D9`, `A4/A5`, `D8` deshabilitado), estado físico pendiente y costo histórico `S/ 111,70`. |
| **Tabla 2** *(Lógica de control térmico)* | **Actualizar** | Mat. y Mét. | `5.7`: Firmware (`±0,15 °C`, `ENABLE_HEATER=0`, crítico `45 °C`) vs. diagnóstico gateway (`0,8`/`2,2 °C`, demo `23 °C`). |
| **Tabla 3** *(Arquitectura Edge–Cloud)* | **Incorporar** | Mat. y Mét. | `5.8`: Matriz Nodo Arduino / Gateway PC / EMQX Cloud / Clientes. |
| **Tabla 4** *(Variables e indicadores I1–I9)* | **Actualizar** | Mat. y Mét. | `5.14` / `6.27`: `I1–I9` con estado real (`I4` DPV ausente en código, `I7–I9` pendientes de campo). |
| **Tabla 5** *(Dataset Zenodo y descriptivos)* | **Sustituir** (`Tabla 4` orig.) | Resultados | `4.4` / `4.9`: `9` unidades, `229 281` obs. $\rightarrow$ `3828` filas (`Oven` 2523, `MW NoMix` 918, `MW Mix` 387), `Temp_Grano` `49,01 ± 4,20 °C`, `t_rest` `5,33 ± 4,11 h`. |
| **Tabla 6** *(Comparación de modelos en `Trial 3`)* | **Sustituir** (`Tablas 5 y 7` orig.) | Resultados | `6.7` (`tabla_b_comparacion_modelos.csv`): RF ($R^2=0,7602$, $\text{MAE}=1,56\text{ h}$), Reg. Lineal ($0,5898$, $2,24\text{ h}$), Media Método ($0,3275$, $2,67\text{ h}$), Dummy ($0,0$, $3,54\text{ h}$). |
| **Tabla 7** *(Desempeño por método, intervalo y LOTO)* | **Sustituir** (`Tabla 6` orig.) | Resultados | `6.9`, `6.11`, `6.13` (`tabla_c`, `tabla_d`, `tabla_e`): LOTO $0,7978 \pm 0,0331$, `MW Mix` $0,59\text{ h}$, `Oven` $1,80\text{ h}$, `0–2 h` $1,21\text{ h}$, `>5–10 h` $2,16\text{ h}$. |
| **Tabla 8** *(Pruebas automatizadas)* | **Incorporar** | Resultados | `6.20`–`6.23`: `22/23` `pytest` (`1` fallo/`40` bloqueadas por `pyserial`), Flutter pendiente. |

*(Los archivos CSV exactos de `Tabla 5` a `Tabla 7` residen en `articulo/evidencias/tabla_dataset_resumen.csv` y `articulo/evidencias/evaluacion/metricas/`.)*

---

### 7.9. Selección definitiva de figuras

De las `5` figuras originales y `15` recursos generados (`5` Mermaid + `10` gráficos), se seleccionan **9 figuras definitivas** de máximo valor científico:

| Fig. propuesta | Título y pie sugerido | Ruta exacta | Sección | Estado |
| :---: | :--- | :--- | :--- | :--- |
| **Figura 1** *(sust. Fig. 1)* | *Arquitectura híbrida Edge–Cloud y flujo de datos del sistema IoT.* | `articulo/evidencias/fig1_arquitectura_edge_cloud.mmd` | Mat. y Mét. | Lista (renderizar `.mmd`) |
| **Figura 2** *(sust. Fig. 2)* | *Montaje físico del nodo de percepción y actuación.* | `ARTICULO_FASE3.docx` (`image2.jpg`) o nueva foto | Resultados | **Requiere confirmación / nueva foto** |
| **Figura 3** *(nueva)* | *Protocolo transaccional `REQ`/`ACK` entre cliente, EMQX, puente y Arduino.* | `articulo/evidencias/fig_protocolo_req_ack.mmd` | Mat. y Mét. | Lista (renderizar `.mmd`) |
| **Figura 4** *(nueva)* | *Flujo de inferencia y pipeline Random Forest en el borde.* | `articulo/evidencias/fig_pipeline_ml.mmd` | Mat. y Mét. | Lista (renderizar `.mmd`) |
| **Figura 5** *(sust. Fig. 3)* | *Tiempo restante de referencia frente al predicho por Random Forest (`Trial 3`, $n=1276$, 3 corridas).* | `articulo/evidencias/evaluacion/figuras/fig01_obs_vs_pred_rf.png` | Resultados | **Lista (300 DPI / SVG)** |
| **Figura 6** *(nueva)* | *Comparación de MAE y RMSE entre Random Forest y líneas base (`Trial 3`).* | `articulo/evidencias/evaluacion/figuras/fig02_comparacion_modelos.png` | Resultados | **Lista (300 DPI / SVG)** |
| **Figura 7** *(sust. Fig. 4)* | *Importancia de variables (MDI agrupado y permutación en `Trial 3`).* | `articulo/evidencias/evaluacion/figuras/fig03_importancia_variables.png` | Resultados | **Lista (300 DPI / SVG)** |
| **Figura 8** *(sust. Fig. 5)* | *Distribución de residuos y comportamiento frente al tiempo restante (`Trial 3`).* | `fig04_distribucion_residuos.png` / `fig05_residuos_vs_referencia.png` | Resultados | **Listas (300 DPI / SVG)** |
| **Figura 9** *(nueva)* | *Curvas temporales de referencia y predicción por corrida en `Trial 3`.* | `articulo/evidencias/evaluacion/figuras/fig08_curvas_prueba_trial3.png` | Resultados | **Lista (300 DPI / SVG)** |

*(Material complementario opcional: `fig06`, `fig07`, `fig09`, `fig10`, `fig_er_sqlite.mmd`, `fig_flujo_experimental.mmd`, y capturas manuales de Streamlit/Flutter si el investigador las provee).*

---

### 7.10. Inventario de ecuaciones

| Ecuación | Expresión matemática | Símbolos y unidades | Estado | Sección destino |
| :--- | :--- | :--- | :--- | :--- |
| **Ec. (1) ETL: Tiempo restante** | $t_{\text{rest}} = \text{round}\!\left(\max\!\left(0,\;\frac{t_{\max}-t_{\text{seg}}}{3600}\right),\;3\right)$ | $t_{\text{seg}}$ (s, $t_{\text{seg}} \equiv 0 \pmod{60}$), $t_{\max}$ (s), $t_{\text{rest}}$ (h) | **Implementada** (`prepare_zenodo_dataset.py:67`) | Mat. y Mét. |
| **Ec. (2) Random Forest** | $\hat{t}_{\text{rest}}(m,T_g) = \max\!\left(0,0,\;\text{round}\!\left(\frac{1}{B}\sum_{b=1}^{B} T_b(\phi(m,T_g)),\;2\right)\right)$ | $B=100$, $d_{\max}=12$, $m$ método, $T_g$ (°C) | **Implementada** (`model_manager.py:294-295`) | Mat. y Mét. |
| **Ec. (3) Control térmico firmware** | $\text{PWM}(t)=\begin{cases}255 & T_g > T_{sp}+0,15\\ 0 & T_g < T_{sp}-0,15\\ \text{PWM}(t-1) & |T_g-T_{sp}|\le 0,15\end{cases}$ | $T_g, T_{sp}$ (°C), $h=0,15\text{ °C}$, $\text{PWM}\in[0,255]$ | **Implementada** (`arduino_secado.ino:228-236`) | Mat. y Mét. |
| **Ec. (4)–(6) Métricas ML** | $R^2=1-\frac{\sum(y_i-\hat{y}_i)^2}{\sum(y_i-\bar{y})^2}$, $\text{MAE}=\frac{1}{n}\sum|y_i-\hat{y}_i|$, $\text{RMSE}=\sqrt{\frac{1}{n}\sum(y_i-\hat{y}_i)^2}$ | $y_i, \hat{y}_i$ (h), $n$ observaciones | **Implementadas** (`model_manager.py`, `indicators.py`) | Mat. y Mét. |
| **Ec. (7)–(8) Merma ($M_c, R_M$)** | $M_c=\frac{m_i-m_u}{m_i}\times 100$, $R_M=\frac{M_e-M_s}{M_e}\times 100$ | $m_i, m_u$ (g), $M_e, M_s$ (%) | **Implementadas, sin datos de campo** (`indicators.py:97`, `statistics.py:19`) | Mat. y Mét. |
| **Ec. orig. (1)–(2) DPV** | $e^\circ(T)=0,6108\exp\left[\frac{17,27T}{T+237,3}\right]$, $\text{DPV}=e^\circ(T)(1-HR/100)$ | $T$ (°C), $HR$ (%), $\text{DPV}$ (kPa) | **No implementadas en `src/`** — **Recomendación:** retirar salvo que se implemente DPV | Decisión autor |

---

### 7.11. Consolidación bibliográfica

- **Referencias a conservar (`[1]`–`[22]`, `[25]`–`[27]`, `[30]`):** Base de café (`[1]`–`[6]`, `[8]–[16]`, `[30]`), sensores (`[17]`–`[18]`), ML (`[19]`–`[20]`), metodología/estadística (`[21]`–`[22]`, `[25]`–`[27]`).
- **Referencias nuevas verificadas a incorporar:**
  - **Dataset Zenodo:** B. Alfaifi and A. A. Mohamed, “Drying coffee beans with an innovative microwave mixing system: Heat uniformity and drying kinetics”, Zenodo, 2025, doi: `10.5281/zenodo.16729583`.
  - **Artículo asociado:** B. Alfaifi et al., “Drying coffee beans with an innovative microwave mixing system: heat uniformity and drying kinetics”, *Journal of Food Measurement and Characterization*, 2025, doi: `10.1007/s11694-025-03625-8`.
- **Correcciones obligatorias en el Word (sin renumerar aún):**
  1. Corregir el **desfase `+2`** en el cuerpo desde `[17]` hasta `[29]` (en `P98` DHT22/DS18B20, `P127` Breiman, `P154`/`P166` Sampieri/Campbell, `P232` Shapiro/Wilk/Wilcoxon/Cohen, `P220` ISO `⁽³¹⁾` $\rightarrow$ `[29]`, `P133` `(12)` $\rightarrow$ `[11]`).
  2. **Verificar independientemente antes de publicar:** `[7]` Destre Roldan (marcada `[VERIFICAR ANTECEDENTE]`), `[29]` ISO 6673:2025 (marcada `[VERIFICAR REFERENCIA]`), `[30]` Nofriyanti et al. (`[VERIFICAR ANTECEDENTE]`), `[28]` Bradford et al. (sin cita en texto), `[23]` Allen FAO 56 (solo si se mantiene DPV) y `[24]` Efron & Tibshirani (solo si se usa bootstrap).

---

### 7.12. Correcciones y aclaraciones documentales

| Tema | Aclaración consolidada para la redacción |
| :--- | :--- |
| **Mediciones originales vs. filas** | `229 281` mediciones a 1 Hz (`Table S1`) $\neq$ `3828` filas submuestreadas a `60 s` $\neq$ `9` unidades experimentales independientes (`3 métodos × 3 Trials`). |
| **Identificadores de corrida** | `Trial 1..3` se repiten por método; la clave real de unidad independiente es `Metodo_Secado + Trial`. |
| **Predictores e importancia** | El modelo usa únicamente `Metodo_Secado` + `Temp_Grano` (`DHT22` no entra al ML). En MDI domina `Temp_Grano` (`62,44 %`); en permutación sobre `Trial 3` domina `Metodo_Secado` (`1,3569`). |
| **LOTO CV vs. OOF** | Media de 3 pliegues ($R^2 = 0,7978 \pm 0,0331$, $\text{MAE} = 1,4364 \pm 0,1135\text{ h}$) y métrica OOF sobre `3828` filas ($R^2 = 0,7978$, $\text{RMSE} = 1,8475\text{ h}$); los pliegues no son independientes entre sí. |
| **`.pkl` incompatible** | `models/modelo_secado.pkl` (`sklearn 1.9.1`) es incompatible con `1.7.2`; los resultados reportados provienen de la reconstrucción exacta del pipeline en `1.7.2`. |
| **Pruebas Python y Flutter** | Existen `63` `def test_` en `tests/` (`68` casos con `@pytest.mark.parametrize` de 6 valores en `test_mqtt.py`; `64` era el conteo histórico del `2026-11-10`). En Fase 06 aprobaron `22/23` ejecutadas; `1` falló y `40` se bloquearon por ausencia de `pyserial` (no es defecto funcional del software). `flutter test` (`44` históricas) quedó pendiente por ausencia de SDK Flutter/Dart. |
| **Hardware y costo** | `ENABLE_HEATER=0` (solo enfría, sin calefacción activa); `S/ 111,70` se conserva como costo histórico de referencia; `La Libertad` es contexto de diseño/aplicación futura, sin validación en campo aún. |

---

### 7.13. Matriz editorial de actualización del Word

| Ubicación (`ARTICULO_FASE3.docx`) | Sección | Acción | Conservar | Actualizar / Incorporar | Evidencia / Recurso | Prioridad |
| :--- | :--- | :--- | :--- | :--- | :--- | :---: |
| `P0`–`P1` | Título ES/EN | **Actualizar** *(según decisión)* | Enfoque IoT + ML + café | Añadir *Edge–Cloud* y acotar *orientada a La Libertad* (ver `7.2`) | `7.2` | Alta |
| `P3`–`P12`, `P22`–`P23` | Autores / Fechas | **Completar** | Nombres y filiación UNT | Reemplazar ORCID `xxxx-...` y fechas `20##`; limpiar `core.xml` («café y cacao») | Fase 01 | Media |
| `P14`–`P20` | Resumen / Abstract | **Reescribir** | Problemática y estructura | Edge–Cloud, EMQX, Flutter, Zenodo `3828` filas, $R^2=0,7602$, $\text{MAE}=1,56\text{ h}$, LOTO, `22/23` `pytest`, metas no alcanzadas | `7.3`, Fase 06 | Crítica |
| `P25`–`P31` | Introducción | **Actualizar** | Contexto café Perú/La Libertad (`P26`–`P29`) | Actualizar OE1–OE3 y citas `[1]`–`[16]`; quitar 800 filas / 14 cols | `7.4` | Alta |
| `P34`–`P38`, `Fig. 1` | Arq. del sistema | **Sustituir** | Enfoque desacoplado en borde | Edge–Cloud con EMQX WSS, `SerialMqttBridge`, `SerialPortLease`, SQLite, Flutter | `7.5`, **Nueva Fig. 1** | Crítica |
| `P39`–`P44`, `Tabla 1` | Hardware | **Actualizar** | Pines base `D2..D9`, `A4/A5` | `PIN_FOCO_RELE=8` (`ENABLE_HEATER=0`), verificaciones físicas pendientes, `S/ 111,70` histórico | `7.5`, **Tabla 1** | Alta |
| `P45`–`P47` | Software y ML | **Reescribir** | Python, Arduino IDE, RF (100, 12) | Trama `TEL`, `REQ`/`ACK`, Streamlit, Flutter, SQLite, `OneHotEncoder(Metodo_Secado)+Temp_Grano` | `7.5`, **Figs. 3–4** | Crítica |
| `P49`–`P54`, `Tabla 2` | Control térmico | **Actualizar** | Escala demo `-15 °C` (`23 °C`) | Firmware `±0,15 °C`, crítico `45 °C`, `ENABLE_HEATER=0`; distinguir bandas `0,8/2,2 °C` | `7.5`, **Tabla 2** | Crítica |
| `P55`–`P83`, `Tabla 3` | Metodología e Indicadores | **Actualizar** | Diseño futuro $O_1-X-O_2$ | Alcance descriptivo–tecnológico + eval. retrospectiva; Zenodo `10.5281/zenodo.16729583`; LOTO; sin pruebas i.i.d.; `Tabla 4` (`I1–I9`) | `7.5`, `7.10` | Crítica |
| `P84`–`P132`, `Tablas 4–7`, `Fig. 2–5` | Resultados y Discusión | **Reescribir** | Estructura por OE1–OE3 | `22/23` `pytest`, quitar 7 perfiles regionales, insertar `Tablas 5–8` y `Figs. 5–9`, ablación, colisiones, `10,06 ms`, nuevas limitaciones | `7.6`, `7.8`, `7.9` | Crítica |
| `P134`–`P138` | Conclusiones | **Reescribir** | Trabajo futuro en 6 lotes | Alinear con logros Edge–Cloud, $R^2=0,7602$, metas no alcanzadas y brechas vigentes | `7.7` | Crítica |
| `P140`–`P170` | Referencias | **Corregir y Ampliar** | `[1]`–`[22]`, `[25]`–`[27]`, `[30]` | Corregir desfase `[17]`–`[29]`, unificar estilo *Ingeniare*, agregar Alfaifi & Mohamed (2025) | `7.11` | Crítica |

---

### 7.14. Decisiones pendientes del investigador

1. **Título definitivo:** Conservar original (delimitado) o adoptar **Alt. 1** (*Edge–Cloud orientada a La Libertad*)? *(Recomendado: Alt. 1).*
2. **Alcance café vs. cacao:** Confirmar exclusividad científica en **café** (mencionando soporte de UI/BD a cacao solo como extensibilidad). *(Recomendado: Solo café).*
3. **Hardware y `Figura 2`:** Aclarar si se tomará nueva fotografía sin relé/bombilla o si se agregará nota aclaratoria sobre `ENABLE_HEATER=0`; confirmar `DHT22` vs `DHT21` y si `S/ 111,70` queda como costo histórico.
4. **Ecuaciones de DPV ($I4$) y vistas ocultas (`app.py`):** Decidir si se retiran las ecuaciones de DPV al no estar en `src/`, y si se omiten o habilitan `render_history`/`render_comparison`.
5. **Capturas y pruebas bloqueadas:** Proveer capturas de Streamlit/Flutter si se desea incluirlas como figura, y decidir si se reejecutará `pytest`/`flutter test` en un entorno completo (`.venv` con `pyserial`, `g++`, Flutter SDK) antes del envío a *Ingeniare*.
6. **Licencia exacta de Zenodo (`10.5281/zenodo.16729583`) y verificación de referencias `[7]`, `[28]`, `[29]`, `[30]`:** Confirmar manualmente antes de la versión final.

---

### 7.15. Matriz final de afirmaciones y evidencias

1. **Sustentadas mediante código:** Arquitectura híbrida Edge–Cloud, `SerialPortLease`, protocolo `REQ`/`ACK`, firmware `ENABLE_HEATER=0` con histéresis `±0,15 °C` y alarma `45 °C`, SQLite WAL con triggers, Streamlit y Flutter (6 pantallas), ausencia de perfiles regionales en `regional_drying.py`.
2. **Sustentadas mediante análisis de datos:** Procedencia Zenodo (`10.5281/zenodo.16729583` / `10.1007/s11694-025-03625-8`), `229 281` obs. a 1 Hz $\rightarrow$ `3828` filas (`60 s`), `9` corridas, `3108` filas $\le 10\text{ h}$, `381` combinaciones colisionantes de predictores (`87,38 %` de filas repetidas).
3. **Sustentadas mediante experimentos computacionales:** RF en `Trial 3` ($R^2=0,7602$, $\text{MAE}=1,5574\text{ h}$ [`93,44 min`], $\text{RMSE}=2,0117\text{ h}$), superioridad descriptiva sobre líneas base (`Dummy`, `Media Método`, `Reg. Lineal`), LOTO CV ($R^2=0,7978$, $\text{MAE}=1,4364\text{ h}$), ablación (`0,76` vs `0,33`/`0,10`), latencia local (`10,06 ms`).
4. **Sustentadas mediante pruebas automatizadas:** `22/23` pruebas `pytest` aprobadas en módulos núcleo (`analysis`, `ml`, `persistence`, `temp_control`).
5. **Sustentadas bibliográficamente:** Importancia y riesgos del secado de café (`[1]`–`[5]`), límites de temperatura SCA/Cenicafé y diseño experimental (`[21]`–`[22]`), ensayos de laboratorio Zenodo (Alfaifi & Mohamed, 2025).
6. **Pendientes de validación:** `40` pruebas `pytest` (`pyserial`/`g++`), `flutter test` actual, pruebas en Android real, ACL EMQX en producción, confirmación física de sensores/potencia y ensayos de campo en La Libertad ($I1$–$I3$, $I7$–$I9$).
7. **No deben incorporarse como resultados:** Métricas antiguas ($R^2=0,90$, $\text{MAE}=2,02\text{ h}$, Wilcoxon $p=0,012$), 800 filas / 14 cols, 7 perfiles regionales, afirmaciones de calefacción activa, operación 100 % sin Internet en monitoreo remoto, ni reducción demostrada de mermas o humedad final.

---

### 7.16. Inventario del paquete documental

Verificados **`43` archivos** en `articulo/evidencias/` (todos presentes, sin enlaces rotos):
- **Diagramas Mermaid (`.mmd`, `5`):** `fig1_arquitectura_edge_cloud.mmd`, `fig_protocolo_req_ack.mmd`, `fig_pipeline_ml.mmd`, `fig_er_sqlite.mmd`, `fig_flujo_experimental.mmd`.
- **Tablas CSV (`11`):** `tabla_dataset_resumen.csv` + `10` CSVs en `evaluacion/metricas/` (`tabla_b`..`tabla_f`, `ablacion`, `cercano_al_final`, `metricas_por_corrida`, `sondeos`) y `2` predicciones en `evaluacion/predicciones/` (`predicciones_trial3.csv`, `predicciones_loto_3828.csv`).
- **Resultados JSON (`2`):** `evaluacion/metricas/resumen_evaluacion.json`, `evaluacion/reproducibilidad/hashes_productivos.json`.
- **Figuras científicas (`20`):** `fig01` a `fig10` en `.png` (300 DPI) y `.svg` en `evaluacion/figuras/`.
- **Scripts reproducibles (`2`):** `evaluacion/scripts/evaluar_modelos.py`, `evaluar_figuras.py` (`generar_figuras.py`).
- **Registros y manifiestos (`2`):** `evaluacion/pruebas/pytest_log.txt`, `evaluacion/reproducibilidad/manifiesto.csv`.
- **Faltantes externos (dependen del investigador):** Nueva foto de `Figura 2` (si se reemplaza), capturas manuales de Streamlit y Flutter.

---

### 7.17. Información pendiente para la auditoría final

Para la **Fase 08** (auditoría final y preparación de entrega) quedará verificar: (1) coherencia integral entre las Fases 01–07 en `BASE_ARTICULO_ACTUALIZADO.md`, (2) ausencia de modificaciones en archivos productivos y `ARTICULO_FASE3.docx`, (3) completitud del paquete en `articulo/evidencias/` y (4) registro de las decisiones del investigador que queden abiertas antes de la edición final en Word.

---

### 7.18. Conclusiones de la fase

La Fase 07 deja completamente consolidada la base editorial para actualizar `ARTICULO_FASE3.docx` en formato *Ingeniare* sin necesidad de volver al código fuente. Se definió un enfoque científico riguroso (arquitectura híbrida Edge–Cloud + evaluación computacional retrospectiva sobre Zenodo orientada a La Libertad), se seleccionaron **8 tablas definitivas**, **9 figuras principales** y las ecuaciones vigentes, se resolvieron documentalmente todas las inconsistencias de conteos, versiones y citas, y se delimitó con exactitud qué afirmaciones están respaldadas por evidencia y cuáles permanecen pendientes de validación física o en campo.

---

## FASE 08 — Auditoría final y preparación del paquete documental

> **Regla de prevalencia:** Las aclaraciones, conteos verificados y correcciones documentadas en esta **Fase 08** prevalecen sobre cualquier ambigüedad o discrepancia menor registrada en las Fases 01–07.

---

### 8.1. Auditoría de integridad documental

La revisión integral de `articulo/BASE_ARTICULO_ACTUALIZADO.md` confirma:
- Presencia íntegra de las **7 fases anteriores** (`FASE 01` a `FASE 07`) con todos sus apartados y trazabilidad.
- Coherencia estructural entre evidencias de código (Fases 02 y 05), auditoría de datos (Fase 04), resultados computacionales (Fase 06) y consolidación editorial (Fase 07).
- Distinción explícita entre: (a) datos históricos de `ARTICULO_FASE3.docx`, (b) implementación actual en código, (c) evaluación computacional sobre Zenodo y (d) validación física/de campo pendiente.
- **Inconsistencias menores detectadas en Fases 01–07** (resueltas en `8.9`): error tipográfico `evaluar_figuras.py` por `generar_figuras.py` en `7.16`; conteo de `10` CSVs en `evaluacion/metricas/` en `7.16` (son `9` CSVs + `1` JSON = `10` archivos en `metricas/`); diferencia `43` vs `44` en la suma de categorías de `7.16`; y precisión sobre redondeo `2` vs `4` decimales en predicciones de Fase 06 (`8.3`).

---

### 8.2. Auditoría del dataset

Verificados nuevamente todos los valores consolidados de `data/dataset_secado_cafe.csv` y `articulo/Table S1 - for reviewing purpose.xlsx`:
- **`229 281` mediciones originales** a `1 Hz` en `9` corridas (`3` métodos × `3` `Trials`) $\rightarrow$ submuestreo determinista cada `60 s` (`t_sec % 60 == 0`, sin interpolación) $\rightarrow$ **`3828` filas × `5` columnas** (`0` nulos, `0` duplicados exactos de fila).
- Partición principal: **`2552` filas** en `Trial 1–2` (`6` corridas) y **`1276` filas** en `Trial 3` (`3` corridas); **`3108` filas** con `Tiempo_Restante_Horas <= 10,0 h` (`1036` en `Trial 3`).
- **Distinción exacta de colisiones de predictores (`Metodo_Secado + Temp_Grano`):**
  - **`483`** combinaciones únicas `(Metodo_Secado, Temp_Grano)` existen en el dataset.
  - **`3345`** filas (`3828 - 483 = 3345`, es decir, **`87,38 %`** del total de filas) son repeticiones de alguna de esas `483` combinaciones.
  - **`381`** combinaciones únicas (de las `483`) están asociadas a **más de un valor distinto de `Tiempo_Restante_Horas`** (rango promedio `3,0764 h`, máximo `8,8660 h`).
- **Procedencia y licencia:** Zenodo `DOI 10.5281/zenodo.16729583` (*Access Status: Publicly available / Open Access*, no restringido; artículo asociado `DOI 10.1007/s11694-025-03625-8`). El sabor exacto de licencia Creative Commons (p. ej. CC BY 4.0) permanece **pendiente de verificación visual en la barra lateral de Zenodo**; por ello, en `ENTREGA_FINAL/` se incluye únicamente `data/dataset_secado_cafe.csv` (producto ETL del proyecto) y se excluye `Table S1 - for reviewing purpose.xlsx`.
- **Independencia:** Las `3828` filas no son experimentos independientes; existen `9` unidades experimentales (`Metodo_Secado + Trial`) con mediciones repetidas autocorrelacionadas.

---

### 8.3. Auditoría de resultados predictivos

Contraste cruzado entre `6.7–6.19`, `metricas/*.csv`, `resumen_evaluacion.json`, `predicciones/*.csv` y `figuras/*.png`:
- **Coherencia verificada al 100 %:**
  - **Random Forest (`Trial 3`, $n=1276$):** $R^2 = 0,7602$, $\text{MAE} = 1,5574\text{ h}$ (`93,44 min`), $\text{RMSE} = 2,0117\text{ h}$, Sesgo $= +0,5129\text{ h}$, Mediana EA $= 1,2165\text{ h}$, P90 EA $= 3,5334\text{ h}$, Máx EA $= 5,5128\text{ h}$, `% EA <= 45 min` $= 33,23\,\%$.
  - **Comparación (`Trial 3`):** Regresión Lineal Múltiple ($R^2 = 0,5898$, $\text{MAE} = 2,2357\text{ h}$, $\text{RMSE} = 2,6311\text{ h}$); Media por Método ($R^2 = 0,3275$, $\text{MAE} = 2,6697\text{ h}$, $\text{RMSE} = 3,3689\text{ h}$); Dummy Media Global ($R^2 = 0,0000$, $\text{MAE} = 3,5392\text{ h}$, $\text{RMSE} = 4,1083\text{ h}$).
  - **LOTO CV (`3` pliegues):** Media por pliegue: $R^2 = 0,7978 \pm 0,0331$, $\text{MAE} = 1,4364 \pm 0,1135\text{ h}$ (`86,19 min`), $\text{RMSE} = 1,8435 \pm 0,1486\text{ h}$. OOF agregado (`3828` filas, `9` corridas): $R^2 = 0,7978$, $\text{MAE} = 1,4364\text{ h}$, $\text{RMSE} = 1,8475\text{ h}$.
  - **Latencia local:** Media `10,0560 ms` (`10,06 ms`), mediana `8,8915 ms`, P95 `17,8081 ms`.
- **Diferencia entre predicción directa del pipeline vs. redondeo a 2 decimales (`DryingPredictor.predict()`):** En `evaluar_modelos.py` las métricas se calcularon sobre la salida directa del pipeline acotada a $\ge 0$ (`R² = 0,7602`, `MAE = 1,5574 h`, `RMSE = 2,0117 h`). Al recalcular desde `predicciones_trial3.csv` aplicando `round(..., 2)` (como hace `DryingPredictor.predict()`), se obtiene `R² = 0,7602`, `MAE = 1,5573 h`, `RMSE = 2,0119 h` (diferencia despreciable $\le 0,0002\text{ h}$).
- **Aclaración:** Todas las métricas corresponden al **pipeline reconstruido en `scikit-learn 1.7.2`**, no al `.pkl` original serializado en `1.9.1`, y las metas originales ($R^2 > 0,85$, $\text{MAE} \le 45\text{ min}$) se conservan intactas y **no fueron alcanzadas**.

---

### 8.4. Auditoría metodológica

Se confirma que el marco propuesto en `7.1` cumple íntegramente las exigencias de rigor científico:
- Investigación aplicada, cuantitativa, de alcance **descriptivo–tecnológico** con **evaluación computacional retrospectiva** sobre datos externos de Zenodo, y protocolo pre-experimental $O_1 - X - O_2$ implementado en SQLite para futura validación en campo.
- No se tratan las filas temporales como muestras i.i.d., no se reportan $p$-valores ni bootstrap i.i.d. sobre `1276` filas, no se atribuye causalidad a MDI/permutación, y no se declara validación en La Libertad, reducción de mermas ni mejora de humedad final.

---

### 8.5. Auditoría de pruebas automatizadas

Reconciliación exacta de todas las cifras de pruebas reportadas en las Fases 02–07:

| Cantidad | Significado exacto verificado | Clasificación |
| :---: | :--- | :--- |
| **`63`** | Funciones `def test_` definidas en los 9 archivos `tests/test_*.py` del repositorio actual (`91bbacd`). | Conteo estático de código |
| **`68`** | Casos potenciales totales en `tests/test_*.py` considerando que `test_mqtt.py` tiene `@pytest.mark.parametrize` con `6` valores sobre 1 función (`63 - 1 + 6 = 68`). | Casos potenciales actuales |
| **`23`** | Casos recolectados y ejecutados en Fase 06 en los 5 módulos que no importan `pyserial` (`analysis` 5, `ml` 5, `persistence` 6, `temp_control` 6, `streamlit_confirmation` 1). | Ejecutados en Fase 06 |
| **`22`** | Casos aprobados en Fase 06 (`analysis` 5/5, `ml` 5/5, `persistence` 6/6, `temp_control` 6/6). | Aprobados en Fase 06 |
| **`1`** | Caso fallido en ejecución (`test_streamlit_confirmation.py`) por `ModuleNotFoundError: No module named 'serial'`. | **Error de entorno** (no defecto funcional) |
| **`40`** | Funciones definidas en `test_hardware.py` (6), `test_firmware_protocol.py` (2), `test_mqtt.py` (27) y `test_ui_charts.py` (5) que no pudieron recolectarse por ausencia de `pyserial` (`g++` también ausente para `harness.cpp`). | **Error de recolección por entorno** |
| **`64`** | Total de pruebas `pytest` aprobadas reportado históricamente el `2026-11-10` en `docs/evidencias/lab11/resultados.md` (revisión previa del repo). | Evidencia histórica |
| **`44`** | Total de pruebas `flutter test` aprobadas reportado históricamente el `2026-11-10` en `resultados.md` (`33` bloques `test`/`testWidgets` en `mobile/secado_iot_app/test/`); no ejecutables en Fase 06 por ausencia de SDK Flutter/Dart. | Evidencia histórica / Pendiente en entorno |

---

### 8.6. Auditoría de arquitectura y hardware

- Confirmada la separación computacional: **Arduino Nano** (adquisición `DHT22`/`DS18B20` cada `2 s`, control térmico autónomo con histéresis `±0,15 °C`, alarma `45 °C`, `ENABLE_HEATER=0` solo enfriamiento, sin Internet) $\leftrightarrow$ **Gateway PC** (`SerialPortLease`, `SerialMqttBridge` con `REQ`/`ACK`, SQLite WAL, `DryingPredictor` inferencia local `10,06 ms`, Streamlit `:8501`) $\leftrightarrow$ **EMQX Cloud** (`wss://cafes.duckdns.org:443/mqtt`, TLS, dependiente de Internet) $\leftrightarrow$ **App Flutter** (`6` pantallas, sin SQLite/ML).
- **Seguridad:** Ni TLS en cliente ni `aclVerified: true` en `main.dart:28` equivalen a certificación de seguridad mientras las ACL en EMQX sigan pendientes de instalación administrativa.
- **Hardware y costo:** `S/ 111,70` se conserva estrictamente como **costo histórico de referencia**; requiere confirmación física del investigador si el sensor es `DHT22` o `DHT21`, presencia de MOSFET vs. relé/bombilla (`Figura 2`), pull-up de `DS18B20` y dirección LCD `0x27`.

---

### 8.7. Selección auditada de tablas y figuras

- **Tablas definitivas (`8`, ordenadas por aparición real en el artículo):**
  - *Materiales y Métodos:* **Tabla 1** (Componentes IoT y costo histórico, *Indispensable*), **Tabla 2** (Control térmico firmware vs. diagnóstico gateway, *Indispensable*), **Tabla 3** (Distribución Edge–Cloud, *Recomendada*), **Tabla 4** (Indicadores `I1–I9`, *Indispensable*).
  - *Resultados y Discusión:* **Tabla 5** (Dataset Zenodo `3828` filas y descriptivos, *Indispensable*), **Tabla 6** (Comparación de modelos en `Trial 3`, *Indispensable*), **Tabla 7** (Desempeño por método, intervalo y LOTO CV, *Indispensable*), **Tabla 8** (Pruebas automatizadas `pytest`/históricas, *Recomendada*).
- **Figuras definitivas (`9`, ordenadas por aparición real; todos los PNG/SVG verificados válidos):**
  - *Materiales y Métodos:* **Figura 1** (`fig1_arquitectura_edge_cloud.mmd`, *Indispensable*), **Figura 2** (`fig_protocolo_req_ack.mmd`, *Recomendada*), **Figura 3** (`fig_pipeline_ml.mmd`, *Recomendada*).
  - *Resultados y Discusión:* **Figura 4** (Montaje físico del nodo — `image2.jpg` o nueva foto, *Pendiente de confirmación*), **Figura 5** (`fig01_obs_vs_pred_rf.png`, *Indispensable*), **Figura 6** (`fig02_comparacion_modelos.png`, *Indispensable*), **Figura 7** (`fig03_importancia_variables.png`, *Indispensable*), **Figura 8** (`fig04_distribucion_residuos.png` / `fig05_residuos_vs_referencia.png`, *Indispensable*), **Figura 9** (`fig08_curvas_prueba_trial3.png`, *Recomendada*).
  - *Nota sobre Mermaid:* `mmdc` no está instalado localmente; se entregan los 5 archivos `.mmd` y su código completo en `BASE_ARTICULO_ACTUALIZADO.md` para renderizado directo en la edición final.

---

### 8.8. Auditoría bibliográfica

- **Referencias verificadas:** `[1]`–`[6]`, `[8]`–`[22]`, `[25]`–`[27]`, más **Alfaifi & Mohamed (2025) Zenodo `DOI 10.5281/zenodo.16729583`** y **Alfaifi et al. (2025) *J. Food Meas. Charact.* `DOI 10.1007/s11694-025-03625-8`**.
- **Desfases en `ARTICULO_FASE3.docx`:** Desplazamiento `+2` desde `[17]` hasta `[29]`, `(12)` $\rightarrow$ `[11]` en `P133`, y `⁽³¹⁾` inexistente $\rightarrow$ `[29]` en `P220`.
- **Referencias pendientes de verificación independiente:** `[7]` Destre Roldan, `[28]` Bradford et al. (sin cita en el cuerpo del texto), `[29]` ISO 6673:2025, `[30]` Nofriyanti et al., y licencia exacta de Zenodo `10.5281/zenodo.16729583`.

---

### 8.9. Resolución final de inconsistencias

| ID | Apartado | Contradicción detectada | Valor / Interpretación correcta definitiva |
| :--- | :--- | :--- | :--- |
| `INC-01` | `7.16` | Nombre de script `evaluar_figuras.py` | El nombre real verificado es **`generar_figuras.py`**. |
| `INC-02` | `7.16` | Conteo `43` archivos vs suma de categorías (`44`) | En `articulo/evidencias/` hay exactamente **`43` archivos**: `20` figuras (`10` PNG + `10` SVG), `13` CSV (`1` resumen + `9` métricas + `2` predicciones + `1` manifiesto), `5` `.mmd`, `2` `.json`, `2` `.py`, `1` `.txt`. |
| `INC-03` | `6.7` vs `model_manager.py` | Predicción directa vs redondeo a 2 decimales | Diferencia $\le 0,0002\text{ h}$ (`MAE 1,5574` vs `1,5573`), sin impacto científico. |
| `INC-04` | `2.12` / `6.20` / `lab11` | `63` vs `64` vs `68` pruebas Python | `63` `def test_` en `tests/`, `68` casos con `parametrize`, `64` histórico (`2026-11-10`), `22/23` aprobadas en Fase 06 (`40` bloqueadas por `pyserial`/`g++`). |
| `INC-05` | `2.18` / `4.1` | Tolerancia `0,15 °C` (`indicators.py`) vs `0,8 °C` (`analysis_protocol.md`) | Se conserva la nota técnica: `indicators.py:85` usa `0,15 °C` (alineado al firmware); `analysis_protocol.md:12` documenta `0,8 °C`. |

---

### 8.10. Inventario definitivo de evidencias

Verificados **`43` archivos** en `articulo/evidencias/` (todos presentes, `0` enlaces rotos, `0` duplicados; inventario detallado con SHA-256 en `articulo/evidencias/evaluacion/reproducibilidad/manifiesto.csv` y replicado para entrega en `articulo/ENTREGA_FINAL/MANIFIESTO_ENTREGA.csv`):
- `5` diagramas Mermaid (`.mmd`) en raíz de `evidencias/`.
- `1` tabla resumen CSV (`tabla_dataset_resumen.csv`) en raíz de `evidencias/`.
- `37` archivos en `evidencias/evaluacion/`: `2` scripts (`.py`), `9` CSVs y `1` JSON en `metricas/`, `2` CSVs en `predicciones/`, `10` PNG + `10` SVG en `figuras/`, `1` log (`pytest_log.txt`) en `pruebas/`, `2` archivos (`manifiesto.csv`, `hashes_productivos.json`) en `reproducibilidad/`.

---

### 8.11. Ficha maestra definitiva para la redacción del artículo

> **Fuente prioritaria para ChatGPT:** Todo lo requerido para redactar la actualización del artículo en Word sin consultar el código fuente se resume a continuación.

- **Enfoque y alcance:** Investigación aplicada, cuantitativa, de alcance **descriptivo–tecnológico con evaluación computacional retrospectiva**, enfocada en **café** (*Coffea arabica* L.) y orientada al contexto de La Libertad, Perú, con protocolo futuro $O_1 - X - O_2$ implementado en software pero **sin validación experimental en campo**.
- **Títulos propuestos (pendiente elección del investigador):**
  - *Recomendado (Alt. 1):* **ES:** *Sistema IoT híbrido Edge–Cloud con Machine Learning para la predicción del tiempo de secado de café: diseño y evaluación computacional orientada a La Libertad, Perú* | **EN:** *Hybrid Edge–Cloud IoT system with Machine Learning for coffee drying time prediction: design and computational evaluation oriented to La Libertad, Peru*.
- **Objetivos (manteniendo estructura OE1–OE3):** OG: desarrollar sistema IoT + ML para secado de café orientado a La Libertad; OE1: implementar nodo IoT, puente MQTT, app web y app móvil; OE2: estructurar mediante ETL reproducible datos experimentales trazables (`Zenodo`); OE3: evaluar Random Forest frente a líneas base con métricas $R^2$, MAE y RMSE por réplica/ensayo y establecer protocolo de campo.
- **Arquitectura Edge–Cloud:**
  - *Edge embebido:* **Arduino Nano (ATmega328P, 5 V)** + `DHT22` (`D2`, T/HR amb) + `DS18B20` (`D3`, pull-up `4,7 kΩ`, T grano) + `LCD 1602 I2C` (`A4/A5`, `0x27`) + `3 LEDs` (`D4–D6`) + `Ventilador PWM` (`D9`) + `PIN_FOCO_RELE = 8` con **`ENABLE_HEATER = 0`** (solo enfriamiento). Muestreo cada `2 s`, `9600 bps`, trama `TEL,seq,t_amb,hum,t_grano,sp,modo,foco,vent`. Control en `MODE_CONTROL` con **histéresis `±0,15 °C`** y alarma crítica a **`45,0 °C`**. Costo histórico de referencia: **`S/ 111,70`**.
  - *Edge Gateway (PC):* `SerialPortLease` + `SerialMqttBridge` (correlación `REQ,<wire_id>,<cmd>` / `ACK|request_id=...`, buffer `96 B`, mapa `256`, TTL `30 s`), **SQLite WAL** (`experimentos`, `mediciones`, `eventos`, triggers de inmutabilidad), **`DryingPredictor`** (inferencia local `10,06 ms`), **Streamlit** (`:8501`, `4` vistas activas, consigna demo `23,0 °C` / campo SCA `35–40 °C`, sin perfiles regionales).
  - *Cloud y Clientes:* Broker **EMQX** (`wss://cafes.duckdns.org:443/mqtt`, MQTT 3.1.1 sobre WSS/TLS, QoS 1) + **App Flutter v1.1.0+2** (`6` pantallas, Android/Web/Desktop, sin SQLite/ML) + nodos virtuales `sim1..sim4` (`simulado=true`).
- **Dataset y ETL:** Zenodo `DOI 10.5281/zenodo.16729583` (Alfaifi & Mohamed, 2025; artículo `10.1007/s11694-025-03625-8`), `229 281` mediciones a `1 Hz` en `9` ensayos (`3` métodos × `3` `Trials`: `Oven` `14,0 h`, `MW without Mixing` `5,086 h`, `MW with Mixing` `2,143 h`, humedad objetivo `11–12 %` b.h.). Submuestreo determinista cada `60 s` $\rightarrow$ **`3828` filas × `5` columnas** (`0` nulos, `0` duplicados exactos, `3108` filas $\le 10\text{ h}$). Target retrospectivo: $t_{\text{rest}} = \max(0, (t_{\max} - t)/3600)$.
- **Modelo ML y resultados definitivos:** `Pipeline(OneHotEncoder(Metodo_Secado) + passthrough(Temp_Grano) + RandomForestRegressor(n_estimators=100, max_depth=12, random_state=42))`. `DHT22` no ingresa al modelo.
  - *Partición `Trial 1–2` (`2552` filas, `6` corridas) vs `Trial 3` (`1276` filas, `3` corridas):* **RF** $R^2 = 0,7602$, $\text{MAE} = 1,5574\text{ h}$ (`93,44 min`), $\text{RMSE} = 2,0117\text{ h}$, Sesgo $= +0,5129\text{ h}$ > Reg. Lineal ($0,5898$; $2,2357\text{ h}$) > Media Método ($0,3275$; $2,6697\text{ h}$) > Dummy ($0,0$; $3,5392\text{ h}$). **Metas originales (`R² > 0,85`, `MAE ≤ 45 min`) no alcanzadas.**
  - *LOTO CV (3 pliegues):* $R^2 = 0,7978 \pm 0,0331$, $\text{MAE} = 1,4364 \pm 0,1135\text{ h}$ (`86,19 min`), $\text{RMSE} = 1,8435 \pm 0,1486\text{ h}$.
  - *Por método (`Trial 3`):* `MW with Mixing` (`0,5909 h`, $R^2=-0,3077$), `MW without Mixing` (`1,2853 h`, $R^2=-0,0592$), `Oven` (`1,8046 h`, $R^2=0,6807$).
  - *Ablación e importancia:* `Metodo + Temp` ($0,7602$) > `Solo Metodo` ($0,3275$) > `Solo Temp` ($0,0970$). MDI: `Temp_Grano` `62,44 %`, `Metodo_Secado` `37,56 %`. `381` combinaciones colisionantes (`87,38 %` de filas repetidas) y retraso del `100 %` cerca del final (`≤ 30 min`).
- **Pruebas:** `22/23` `pytest` aprobadas (`1` fallo y `40` bloqueadas por `pyserial`/`g++`); Flutter pendiente por falta de SDK.
- **Tablas y figuras prioritarias:** `8` tablas (`7.8`) y `9` figuras (`8.7`); ecuaciones (`7.10`).

---

### 8.12. Instrucciones editoriales para actualizar el Word

Guía obligatoria para el asistente que editará el manuscrito (ChatGPT):
1. **Preservación de archivo y formato:** Trabajar **exclusivamente sobre una copia** de `ARTICULO_FASE3.docx`. Conservar íntegramente la estructura y formato *Ingeniare* (autores, filiación, estilos de párrafo, tipografías, tamaños, márgenes, títulos/subtítulos, estilos de tablas, pies de figura y estilo de citación numérica).
2. **Actualización técnica y matemática:** Conservar el contenido vigente (contexto café, problemática, referencias válidas) y sustituir toda información obsoleta (arquitectura sin nube, 800 filas/14 cols, 7 perfiles regionales, $R^2=0,90$ / $\text{MAE}=2,02\text{ h}$). Actualizar ecuaciones en formato matemático editable OMML, corregir el desfase de citas `[17]`–`[29]` y actualizar todas las referencias cruzadas a tablas y figuras.
3. **Estilo de redacción:** Redacción académica en español clara, natural y coherente, adecuada para estudiantes universitarios de Ingeniería de Sistemas; evitar lenguaje promocional, redundancias y tono de manual de usuario. Asegurar equivalencia exacta entre *Resumen* y *Abstract* y trazabilidad directa entre Objetivos (`OE1–OE3`), Metodología, Resultados y Conclusiones.
4. **Rigor científico:** No inventar información, no presentar datos externos de Zenodo como ensayos propios, no afirmar validación en La Libertad ni mejoras de merma/humedad sin mediciones de campo, y mantener las propuestas de cambio de título/objetivos como opciones sujetas a aprobación del investigador.

---

### 8.13. Afirmaciones científicas sustentables y no sustentables

- **Sustentables:**
  - *Por código:* Arquitectura híbrida Edge–Cloud, protocolo `REQ`/`ACK`, `SerialPortLease`, firmware `ENABLE_HEATER=0` (`±0,15 °C`, `45 °C`), SQLite WAL pareado, Streamlit y Flutter (`6` pantallas).
  - *Por datos y experimentos computacionales:* ETL reproducible de `3828` filas sobre `9` ensayos Zenodo (`10.5281/zenodo.16729583`), RF $R^2=0,7602$ / $\text{MAE}=1,5574\text{ h}$ en `Trial 3`, LOTO CV $R^2=0,7978$ / $\text{MAE}=1,4364\text{ h}$, ablación, `381` pares colisionantes y latencia local `10,06 ms`.
  - *Por pruebas automatizadas:* `22/23` `pytest` aprobadas en módulos núcleo (`analysis`, `ml`, `persistence`, `temp_control`).
- **No sustentables (prohibido afirmar como logros demostrados):**
  - Cumplimiento de metas $R^2 > 0,85$ o $\text{MAE} \le 45\text{ min}$, significancia estadística inferencial sobre filas i.i.d., operación 100 % sin Internet en monitoreo remoto, calefacción activa del prototipo, validación física en hardware/Android real, reducción de mermas ($I8, I9$), mejora de humedad final ($I7$) o validación en fincas de La Libertad.

---

### 8.14. Información pendiente del investigador

| Elemento pendiente | Clasificación | Impacto |
| :--- | :--- | :--- |
| **Confirmación del título definitivo** (conservar original acotado vs. Alt. 1 *Edge–Cloud*) | **Obligatorio antes de la redacción** | Define portada, enfoque y abstract. |
| **Confirmación del enfoque exclusivo en café** (vs. mención de extensibilidad a cacao) | **Obligatorio antes de la redacción** | Delimita alcance en Introducción y Métodos. |
| **Confirmación física del hardware y nueva foto para `Figura 2`** (`DHT22` vs `DHT21`, MOSFET vs relé/bombilla, `ENABLE_HEATER=0`) | **Obligatorio antes de la redacción** | Resuelve contradicción visual en `Figura 2` / `Tabla 1`. |
| **Decisión sobre DPV ($I4$) y vistas ocultas en `app.py`** | **Recomendado para mejorar el artículo** | Evita inconsistencias entre ecuaciones/texto y código. |
| **Capturas reales de Streamlit y Flutter** + **reejecución de pruebas bloqueadas (`pyserial`/`g++`/Flutter)** | **Recomendado para mejorar el artículo** | Fortalece evidencias visuales y cobertura de pruebas (`Tabla 8`). |
| **Costo actualizado del hardware** (si no se recotiza, se mantiene `S/ 111,70` como histórico) | **Opcional** | Precisión económica en `Tabla 1`. |
| **Identificadores ORCID reales**, **fechas editoriales**, **verificación de `[7]`, `[28]`, `[29]`, `[30]`** y **licencia exacta de Zenodo** | **Necesario únicamente antes de una eventual publicación** | Requisitos formales de envío a revista *Ingeniare*. |

---

### 8.15. Verificación de integridad del proyecto

Hashes SHA-256 verificados al cierre de la Fase 08 y estado Git (`git status --short`):
- `ARTICULO_FASE3.docx`: `505143980e00e119f5d4096e2900e2d781fb3bc943973e3386525c508300b013` (**Intacto**).
- `data/dataset_secado_cafe.csv`: `7340c724655c70460aea6665acacc79120b4a18ce35c5426cb93a6323c648711` (**Intacto**).
- `articulo/Table S1 - for reviewing purpose.xlsx`: `60f8e07c8987ad1f37aa40458dcca9dac5bb4a62d0c247797aac6bd98f53d30b` (**Intacto**).
- `models/modelo_secado.pkl`: `edf4477444acdab287455109084186079a306f684d9ee53ca1e24b7096321f8f` (**Intacto**).
- `src/config.py`, `src/ml/model_manager.py`, `src/ml/prepare_zenodo_dataset.py`, `firmware/arduino_secado/arduino_secado.ino`, `mobile/`: **Todos intactos** (sin archivos modificados en Git).

---

### 8.16. Inventario del paquete de entrega

El paquete final en `articulo/ENTREGA_FINAL/` y comprimido en `articulo/PAQUETE_ARTICULO_INGENIARE.zip` contiene:
1. `ARTICULO_FASE3.docx` (copia íntegra del artículo original a actualizar).
2. `BASE_ARTICULO_ACTUALIZADO.md` (con las 8 fases completas y la Ficha Maestra `8.11`).
3. `evidencias/` (copia completa de los `43` archivos verificados: `5` `.mmd`, `1` `tabla_dataset_resumen.csv`, `37` archivos de `evaluacion/`).
4. `dataset_secado_cafe.csv` (copia del dataset procesado en `data/`, excluyendo `Table S1` original por prudencia editorial hasta confirmar el sabor exacto de licencia CC en Zenodo).
5. `LEEME_ENTREGA.md` (guía de navegación y orden de consulta para ChatGPT).
6. `MANIFIESTO_ENTREGA.csv` (inventario completo con rutas relativas, tamaños y hashes SHA-256 de cada archivo del paquete).

---

### 8.17. Dictamen final de preparación documental

- **Dictamen:** **Listo para actualización del artículo con observaciones.**
- **Justificación:** La base técnica, científica, matemática, visual y bibliográfica está 100 % consolidada, verificada y empaquetada de forma autosuficiente para redactar la actualización del manuscrito sin acceder al repositorio. Las observaciones corresponden únicamente a las **decisiones editoriales y confirmaciones físicas pendientes del investigador** (`8.14`) y a la aclaración explícita de que **el paquete documental está listo para redactar/actualizar el borrador, mas no listo aún para envío/publicación final en revista** hasta resolver las validaciones pendientes.

---

### 8.18. Conclusiones generales de las ocho fases

A lo largo de las ocho fases se completó el diagnóstico integral de `ARTICULO_FASE3.docx`, la ingeniería inversa del repositorio `Arduino-Proyecto`, la identificación de `25` brechas técnicas y científicas, la auditoría reproducible del dataset Zenodo (`3828` filas de `9` ensayos, `229 281` lecturas a 1 Hz), la extracción de evidencias arquitectónicas y matemáticas, la evaluación computacional controlada del pipeline (`R² = 0,7602`, `MAE = 1,5574 h` en `Trial 3`; `R² = 0,7978` en LOTO; `22/23` `pytest` aprobadas), la consolidación editorial y la verificación final de integridad. El paquete `articulo/PAQUETE_ARTICULO_INGENIARE.zip` queda listo para su entrega al asistente de redacción.
