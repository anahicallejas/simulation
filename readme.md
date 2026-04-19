# 🚀 Instalación de Manim en Windows (Paso a Paso)

Este documento resume los pasos necesarios para instalar **Manim** correctamente en un entorno local usando Windows, evitando errores comunes.

---

# 🧱 1. Requisitos previos

## ✅ Python

- Instalar **Python 3.11** (NO usar 3.13+ o 3.14)
- Descargar desde: [https://www.python.org/downloads/](https://www.python.org/downloads/)
- Marcar la opción: **Add Python to PATH**

---

# 🎬 2. Instalar FFmpeg

## Opción recomendada (winget)

```bash
winget install ffmpeg
```

## Verificar instalación

```bash
ffmpeg -version
```

---

# 📐 3. Instalar LaTeX (MiKTeX)

## Instalación

```bash
winget install MiKTeX.MiKTeX
```

## Configuración importante

1. Abrir **MiKTeX Console**
2. Ir a Settings
3. Activar:
   - Install missing packages on-the-fly → YES

## Verificar

```bash
latex --version
```

---

# 🐍 4. Crear proyecto y entorno virtual

```bash
mkdir manim-project
cd manim-project
```

## Crear entorno con Python 3.11

```bash
py -3.11 -m venv venv
```

## Activar entorno

### Git Bash

```bash
source venv/Scripts/activate
```

### PowerShell

```bash
venv\Scripts\activate
```

## Verificar versión

```bash
python --version
```

Debe mostrar: **Python 3.11.x**

---

# 📦 5. Instalar Manim

## Actualizar herramientas

```bash
python -m pip install --upgrade pip setuptools wheel
```

## Limpiar cache (opcional pero recomendado)

```bash
pip cache purge
```

## Instalar Manim (versión estable)

```bash
pip install manim==0.18.1
```

---

# 🧪 6. Verificar instalación

```bash
manim --version
```

---

# 🎬 7. Test básico

## Crear archivo `main.py`

```python
from manim import *

class Test(Scene):
    def construct(self):
        text = Text("Manim funcionando 🚀")
        self.play(Write(text))
        self.wait()
```

## Ejecutar

```bash
manim -pql main.py Test
```

---

# 📐 8. Test con fórmula (LaTeX)

```python
from manim import *

class Formula(Scene):
    def construct(self):
        eq = MathTex(r"E = mc^2")
        self.play(Write(eq))
        self.wait()
```

```bash
manim -pql main.py Formula
```

---

# ⚠️ Problemas comunes y soluciones

## ❌ Error: Microsoft Visual C++ required

- Causa: Python incompatible (3.13+)
- Solución: usar Python 3.11

## ❌ Error: moderngl / glcontext

- Causa: compilación fallida
- Solución: usar wheels (Python 3.11)

## ❌ ffmpeg not found

- Solución: reinstalar o agregar a PATH

## ❌ latex not found

- Solución: verificar MiKTeX y reiniciar terminal

## ❌ conflictos de dependencias

- Ejecutar:

```bash
pip cache purge
python -m pip install --upgrade pip
```

---

# 🎯 Resultado final

Si todo funciona:

- ✅ Manim instalado
- ✅ FFmpeg funcionando
- ✅ LaTeX funcionando
- ✅ Render de videos correcto

---

# 🚀 Próximo paso

Crear animaciones útiles:

- Gráficas de Machine Learning
- Simulaciones
- Visualizaciones de datos

---

💡 Recomendación: siempre usar entornos virtuales y evitar versiones muy nuevas de Python para librerías gráficas.

manim main.py OvertakingSimulation -pql
