# 🚀 PRESENTACIÓN DEL PROYECTO: Simulación de Auto Rebasando Camión

## 📋 RESUMEN EJECUTIVO

Este proyecto es una **simulación interactiva de física** que visualiza cómo un auto acelera para rebasar a un camión que viaja a velocidad constante.

**Resultado esperado:**

- ⏱️ Tiempo de rebase: **15.9 segundos**
- 📏 Distancia total: **392.8 metros**
- 🏎️ Velocidad final del auto: **29.5 m/s**

---

## 🛠️ TECNOLOGÍAS UTILIZADAS

### Lenguaje

- **Python 3.11+** → Lenguaje de programación (multiplataforma, fácil de aprender)

### Editor/IDE

- **Visual Studio Code** → Donde escribimos y ejecutamos el código

### Framework Principal

- **Manim v0.20.1** → Librería para crear animaciones matemáticas
  - Animations: `Scene`, `ValueTracker`, `updaters`
  - Graphics: `Rectangle`, `Circle`, `VGroup`, `Text`, `Line`
  - Colors: `BLACK`, `WHITE`, `BLUE_D`, `GREY_D`

### Dependencias

- **FFmpeg** → Para procesar video (requiere Manim)
- **MiKTeX + LaTeX** → Para renderizar ecuaciones (requiere Manim)

### Control de Versiones

- **Git** → Para rastrear cambios (opcional pero recomendado)

---

## 🏗️ ARQUITECTURA DEL PROYECTO

```
manim-project/
├── main.py                          ← PUNTO DE ENTRADA (animación)
├── physics/
│   └── kinematics.py               ← LÓGICA: Ecuaciones de MRU/MRUV
├── simulations/
│   ├── __init__.py                 ← Importa clases + controlador
│   ├── controller.py               ← LOGICA: Gestiona simulación
│   └── classes/
│       ├── __init__.py             ← Exporta vehículos
│       ├── vehicle.py              ← Clase base abstracta
│       ├── truck.py                ← Camión (MRU)
│       └── car.py                  ← Auto (MRUV)
├── .gitignore                       ← Archivos a ignorar en Git
├── requirements.txt                 ← Dependencias Python
└── PRESENTACION.md                  ← Este archivo
```

---

## 📚 COMPONENTES PRINCIPALES

### 1. **physics/kinematics.py** → PURAS MATEMÁTICAS

```python
# Ecuaciones de movimiento:
x(t) = x₀ + v₀·t + ½a·t²    # Posición = posición inicial + velocidad×tiempo + aceleración
v(t) = v₀ + a·t              # Velocidad = velocidad inicial + aceleración×tiempo

# Funciones:
- calculate_position()       # Calcula posición en cualquier tiempo
- calculate_velocity()       # Calcula velocidad en cualquier tiempo
- calculate_time_to_overtake() # Resuelve: ¿Cuándo termina el rebase?
```

✅ **¿Por qué separado?**

- Fácil de testear
- Reutilizable en otros proyectos
- Sin dependencias Manim

---

### 2. **simulations/controller.py** → LÓGICA DE SIMULACIÓN

```python
# Constantes del problema:
TRUCK_VELOCITY = 20.0        # Camión viaja a 20 m/s (constante)
AUTO_INITIAL_VELOCITY = 20.0 # Auto comienza a 20 m/s
AUTO_ACCELERATION = 0.6      # Auto acelera a 0.6 m/s²
INITIAL_SEPARATION = 24.0    # Distancia inicial entre vehículos

# Responsabilidades:
- get_truck_position(t)      # ¿Dónde está el camión en tiempo t?
- get_car_position(t)        # ¿Dónde está el auto en tiempo t?
- get_car_velocity(t)        # ¿Cuál es la velocidad del auto en tiempo t?
- get_status(t)              # ¿Está rebasado? ¿Completado?
- total_time                 # Tiempo total del rebase calculado
```

✅ **¿Por qué separado?**

- Toda la lógica en UN lugar
- Fácil cambiar valores (experimenta con aceleración, velocidades, etc.)
- La visualización NO toca la lógica

---

### 3. **simulations/classes/** → REPRESENTACIÓN DE VEHÍCULOS

#### `vehicle.py` (Clase Base)

```python
class Vehicle:
    - length            # Largo en metros
    - velocity          # Velocidad en m/s
    - acceleration      # Aceleración en m/s²
    - create_mobject()  # Método que CADA subclase implementa
    - set_position()    # Mueve el vehículo en pantalla
    - update_velocity_label() # Actualiza etiqueta de velocidad
```

#### `truck.py` (Camión)

```python
class Truck(Vehicle):
    # Visualización:
    - Remolque (rectángulo grande gris)
    - Cabina (rectángulo azul más pequeño)
    - Ventana (pequeño rectángulo azul)
    - 3 ruedas (círculos negros con detalle)
    - Unión (línea blanca entre remolque y cabina)

    # Física:
    - MRU (Movimiento Rectilíneo Uniforme)
    - Velocidad constante
```

#### `car.py` (Auto)

```python
class Car(Vehicle):
    # Visualización:
    - Cuerpo (rectángulo azul mediano)
    - 2 ruedas (círculos negros con detalle)

    # Física:
    - MRUV (Movimiento Rectilíneo Uniformemente Variado)
    - Velocidad que aumenta constantemente
```

✅ **¿Por qué jerarquía de clases?**

- Reutilización: ambos heredan de `Vehicle`
- Polimorfismo: cada uno define su propio `create_mobject()`
- Mantenibilidad: fácil agregar más vehículos

---

### 4. **main.py** → VISUALIZACIÓN (Manim Scene)

```python
class OvertakingSimulation(Scene):
    # Método principal: construct()

    _create_ui()          # Título, panel de datos, ecuaciones
    _create_vehicles()    # Instancia Truck y Car, crea gráficos
    _setup_updaters()     # Conexiona física con visualización (¡CLAVE!)
    _run()                # Ejecuta la animación
```

#### 🎯 **¿Cómo funciona el sistema de Updaters?**

Los **updaters** son funciones que se ejecutan **cada frame** (30 veces por segundo):

```python
def update_truck(obj):
    t = self.time_tracker.get_value()           # Obtiene tiempo actual
    x = self.controller.get_truck_screen_x(t)   # Calcula nueva posición
    self.truck.mobject.set_x(x)                 # Dibuja en pantalla

# Agregar updater:
self.truck.mobject.add_updater(update_truck)
```

Flujo:

```
tiempo 0s → pos=0m
tiempo 1s → pos=20m
...
tiempo 15.9s → Auto rebasó ✓
```

✅ **¿Por qué esta arquitectura?**

- **Separación clara:** Física ≠ Visualización
- **Tiempo real:** Los datos se recalculan cada frame
- **Extensible:** Fácil agregar gráficos, deslizadores, etc.

---

## 🚀 CÓMO EJECUTAR

### Requisitos previos:

```bash
# 1. Tener Python 3.11+ instalado
# 2. Estar en la carpeta del proyecto
cd c:\Users\HP\Desktop\manim-project

# 3. Instalar dependencias
pip install -r requirements.txt
```

### Ejecutar la simulación:

```bash
manim main.py OvertakingSimulation -pql
```

**Parámetros:**

- `-p` → Play (abrir video automáticamente al terminar)
- `-q` → Quality = 480p (rápido, bueno para pruebas)
- `-l` → Low memory (si tienes problemas de RAM)

### Output:

```
media/
└── videos/
    └── main/
        └── 480p15/
            └── OvertakingSimulation.mp4  ← TU VIDEO AQUÍ
```

---

## 📊 FLUJO DE EJECUCIÓN

```
INICIO
  ↓
1. main.py carga
  ↓
2. construct() → _create_ui()
   - Dibuja título, panel de datos, ecuaciones, carretera
  ↓
3. construct() → _create_vehicles()
   - Instancia Truck y Car
   - Llama create_mobject() para cada uno
   - Los posiciona en pantalla
  ↓
4. construct() → _setup_updaters()
   - Conecta time_tracker con posiciones
   - Cada frame: recalcula posición y velocidad
  ↓
5. construct() → _run()
   - Anima time_tracker de 0 a 15.9 segundos
   - Los updaters se disparan automáticamente
   - Muestra mensaje final ✓
  ↓
FIN → Guarda video en media/videos/main/480p15/
```

---

## 🎓 CONCEPTOS CLAVE PARA EXPLICAR

### 1. **Separación de Responsabilidades**

- ❌ **MALO:** Todo en main.py (code smell - código "huele" mal)
- ✅ **BUENO:**
  - Física en `physics/`
  - Lógica en `controller.py`
  - Visualización en `main.py`
  - Vehículos en `classes/`

### 2. **Herencia de Clases (OOP)**

```
Vehicle (clase base)
├── Truck (hereda de Vehicle)
└── Car (hereda de Vehicle)
```

Ventaja: Si necesito agregar un "Moto", solo creo `Motorcycle(Vehicle)`

### 3. **Updaters en Manim**

Los updaters permiten **animación dinámica** sin precalcular todos los frames:

- En lugar de: "dibuja fotograma 1, fotograma 2, ..."
- Hacemos: "en cada fotograma, recalcula la posición"

### 4. **Escalado de Coordenadas**

```python
# Mundo real (metros):
truck_position = 400m

# Pantalla Manim (unidades):
screen_x = 400 * 0.02 = 8 unidades

# ¿Por qué? Manim usa coordenadas [-8, 8] horizontal
```

---

## 📈 RESULTADOS ESPERADOS

### Panel de Datos (en tiempo real):

```
DATOS
├── t: 0.0 s → 15.9 s (aumenta cada frame)
├── v_auto: 20.0 m/s → 29.5 m/s (acelera)
├── x_camión: 0.0 m → 318.0 m (constante)
└── Estado: Iniciando... → ✓ Rebase completado
```

### Visualización:

```
Pantalla inicial:
[Camión gris grande] ← Carril superior
                    [Auto azul pequeño] ← Carril inferior (atrás)

Pantalla final (15.9s):
[Camión gris] ← Carril superior (atrás)
[Auto azul]   ← Carril inferior (enfrente) ✓
```

---

## 💡 PUNTOS FUERTES DEL CÓDIGO

✅ **Arquitectura profesional:** Separación clara de responsabilidades
✅ **Reutilizable:** Fácil cambiar parámetros o agregar vehículos
✅ **Educativo:** Ideal para juniors: aprenden OOP, física, Manim
✅ **Mantenible:** Si hay error, sabes fácilmente dónde está
✅ **Extensible:** Listos para agregar gráficos, sliders, etc.

---

## 🎯 PREGUNTAS POTENCIALES Y RESPUESTAS

**P: ¿Por qué usar clases si solo hay Truck y Car?**
R: Porque si algún día necesitas Moto, Bus, etc., ya tienes estructura. Además, enseña buenas prácticas de OOP.

**P: ¿Por qué 0.02 como scale?**
R: Porque 21m (largo del camión) × 0.02 = 0.42 unidades, lo que se ve bien en pantalla.

**P: ¿Cómo sabe que el auto rebasó?**
R: `SimulationController.is_overtaking_complete(t)` compara:

- Posición frontal del auto > Posición trasera del camión

**P: ¿Los números (15.9s, 392.8m) son correctos?**
R: Sí, resuelven la ecuación:

```
x_auto(t) = x_camión(t)
20t + 0.3t² = 20t + 24
0.3t² = 24
t = √80 ≈ 8.94s (cuando el frontal del auto alcanza al trasero del camión)

Pero el rebase completo (auto totalmente adelante) es t ≈ 15.87s
```

---

## 📝 RESUMEN PARA LA PRESENTACIÓN

**Slide 1: Título**

- Simulación de Auto Rebasando Camión
- Python + Manim + Buenas Prácticas OOP

**Slide 2: El Problema Físico**

- Camión: 20 m/s constante, 21m de largo
- Auto: Comienza 20 m/s, acelera a 0.6 m/s², 4.5m largo
- Pregunta: ¿Cuánto tarda en rebasar?

**Slide 3: Arquitectura**

- (Mostrar el diagrama de carpetas)

**Slide 4: Tecnologías**

- Python 3.11+, Manim, OOP, Git

**Slide 5: Cómo Funciona**

- Updaters recalculan cada frame
- Física separada de visualización

**Slide 6: Resultados**

- Demostración del video
- 15.9 segundos, 392.8m, 29.5 m/s

**Slide 7: Puntos Fuertes**

- Profesional, mantenible, extensible
- Ideal para aprender

---

## 🚀 PRÓXIMOS PASOS

1. Agregar **gráficos** (x vs t, v vs t)
2. Agregar **sliders** para variar parámetros interactivamente
3. Tests unitarios para `physics/kinematics.py`
4. Documentación Sphinx (docstrings automáticos)
5. Versión interactiva con Jupyter notebook

---

**Creado:** Abril 2026  
**Autor:** [Tu nombre]  
**Tecnología:** Python 3.11+ | Manim 0.20.1 | OOP Architecture
