# Generador Masivo de Diagramas UML (Dataset Sintético)

Este proyecto implementa un generador automático de **diagramas UML de Casos de Uso** utilizando PlantUML.
Permite producir **datasets sintéticos de alta escala** para entrenar modelos de IA que deban comprender estructuras UML, relaciones actor–caso de uso e interacciones include/extend.

Incluye dos scripts:

| Archivo             | Propósito                                                                       |
| ------------------- | ------------------------------------------------------------------------------- |
| **script_small.py** | Crea diagramas pequeños (dataset ligero/ejemplo).                               |
| **script.py**       | Crea diagramas grandes, complejos y variados (dataset para entrenamiento real). |

---

# 🖼️ 0. Ejemplos de Diagramas (BIG)

![Ejemplo 1](img/diagrama_001.png)
![Ejemplo 1](img/diagrama_002.png)
![Ejemplo 1](img/diagrama_003.png)

---

# 🎯 1. Objetivo del Proyecto

El propósito principal es **generar miles de diagramas UML únicos**, con:

* Múltiples actores
* Entre 15 y 30 casos de uso
* Conexiones masivas actor → caso
* Relaciones include/extend múltiples
* Paquetes modulares (tres módulos diferentes)
* Variación sintética en estructura, tamaño y contenido

Esto permite entrenar:

* Modelos de visión (OCR estructural)
* LLMs multimodales
* Clasificadores de elementos UML
* Sistemas de segmentación de diagramas

---

# 🧩 2. Descripción Técnica del Script (script.py)

A continuación se documenta cada sección del script grande.

---

## **2.1 Base de datos ampliada**

Los arrays incluyen:

* 10 sistemas posibles
* 20 actores
* 30 casos de uso
* 9 eventos posibles para include/extend

Esto crea **una combinatoria enorme de diagramas posibles**.

---

## **2.2 Limpieza de texto**

La función:

```python
limpiar(s)
```

* Elimina caracteres especiales
* Asegura compatibilidad con PlantUML
* Previene errores de compilación

---

## **2.3 Generación del diagrama**

La función:

```python
generar_diagrama(sistema, actores, casos)
```

Crea un diagrama completo con:

### ✔️ Título

El nombre del sistema elegido aleatoriamente.

### ✔️ Estilos visuales personalizados

Incluye:

* Dirección left-to-right
* Paquetes rectangulares
* Casos de uso con fondo azul claro
* Actores con fondo blanco

### ✔️ Actores con alias

Cada actor se asigna como:

* `A0, A1, A2, …`
* Asegura referencias internas correctas

### ✔️ Tres módulos de casos de uso

Los casos se distribuyen en:

1. **Módulo Principal**
2. **Módulo Secundario**
3. **Módulo Complementario**

Cada caso recibe alias `U0, U1, …`.

### ✔️ Conexiones actor → caso

Cada actor se conecta a:

* **entre 3 y 6 casos aleatorios**

Esto crea diagramas grandes y densos.

### ✔️ Relaciones include/extend masivas

Se generan hasta:

* **5 include**
* **5 extend**

Lo que incorpora comportamientos avanzados y variados.

---

## **2.4 Validación del UML**

La función:

```python
validar(codigo)
```

* Extrae todos los alias definidos (`as X`)
* Extrae todos los alias referenciados
* Comprueba consistencia

Si falla, reintenta generar el diagrama (hasta 3 veces).

---

## **2.5 Codificación para PlantUML**

La función:

```python
plantuml_encode(text)
```

Realiza:

1. Compresión zlib
2. Base64
3. Conversión al alfabeto especial de PlantUML

Esto permite enviar UML comprimido por URL.

---

## **2.6 Generación de PNG**

El código envía la URL al servidor público de PlantUML:

```
https://www.plantuml.com/plantuml/png/~1<encoded>
```

Luego:

* Si recibe un PNG válido → lo guarda
* Si no, guarda un `.txt` con el UML no renderizado

---

## **2.7 Control de cantidad de diagramas**

```python
NUM_DIAGRAMAS = 20
```

Simple de extender (ver sección 4).

---

# 🛠️ 3. Cómo extender el dataset

## **3.1 Añadir nuevos actores**

En `actores_base`:

```python
actores_base.append("Nuevo Actor")
```

Recomendación:

* Combinar roles humanos, sistemas, módulos y servicios

---

## **3.2 Añadir nuevos casos de uso**

En `casos_uso_base`:

```python
casos_uso_base.append("Sincronizar dispositivo")
```

Con 40+ casos obtendrás diagramas más variados.

---

## **3.3 Añadir nuevos sistemas**

En `sistemas`:

```python
sistemas.append("Sistema de Gestión Financiera")
```

---

## **3.4 Nuevos comportamientos include/extend**

En `incl_ext_pool`:

```python
incl_ext_pool.append("Reintentar procesamiento")
```

---

# 📈 4. Escalar a 50, 100, 200 o miles de diagramas

## ✔️ Generar 50 diagramas:

```python
NUM_DIAGRAMAS = 50
```

## ✔️ Generar 200:

```python
NUM_DIAGRAMAS = 200
```

## ✔️ Generar miles (dataset grande):

1. Ejecutar PlantUML server local:

```
docker run -p 8080:8080 plantuml/plantuml-server
```

2. Cambiar la URL en el script:

```
url = f"http://localhost:8080/png/~1{encoded}"
```

3. Quitar el `sleep`:

```python
# time.sleep(1)
```

---

# 📦 5. script_small.py (versión educativa)

Pequeño, sencillo, perfecto para tests:

* Solo 3 actores
* Solo 6 casos
* 1 include y 1 extend
* Diagramas livianos y rápidos

Incluido como **ejemplo minimalista**.

---

# 🧠 6. script.py (versión BIG)

El script principal:

* Genera grandes diagramas sintéticos
* Produce mucha variabilidad
* Perfecto para entrenar modelos visuales complejos
* Alta densidad de relaciones

---

# ✔️ Conclusión

Este repositorio permite:

* Crear datasets enormes de diagramas UML
* Controlar su complejidad y tamaño
* Extenderlo fácilmente con nuevos actores, módulos, sistemas
* Usarlo para entrenar o evaluar modelos de IA

