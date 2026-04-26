# 🧮 Calculadora de Fracciones

Una aplicación de escritorio desarrollada en **Python** con **Tkinter**, diseñada para realizar operaciones con fracciones de forma sencilla, rápida y visual.

Permite sumar, restar, multiplicar, dividir, comparar y ordenar fracciones, mostrando los resultados de manera simplificada.

---

## ✨ Descripción

La **Calculadora de Fracciones** es un proyecto académico enfocado en el manejo de números racionales.

La aplicación permite ingresar fracciones en formato:

```txt
numerador/denominador
```

Ejemplos válidos:

```txt
1/2
3/4
-5/6
8
```

También simplifica automáticamente los resultados y muestra información adicional como número mixto y valor decimal.

---

## 🚀 Funcionalidades

### 🧮 Operaciones básicas

La aplicación permite realizar:

```txt
Suma
Resta
Multiplicación
División
```

Ejemplos:

```txt
1/2 + 3/4 = 5/4
5/6 - 1/3 = 1/2
2/5 * 4/7 = 8/35
8/9 / 2/3 = 4/3
```

---

### 🔍 Comparación de fracciones

Permite comparar dos fracciones y determinar cuál es mayor, menor o si ambas son equivalentes.

Ejemplo:

```txt
1/2 y 3/4
```

Resultado:

```txt
1/2 es menor que 3/4
```

---

### 📊 Ordenamiento de fracciones

Permite ingresar varias fracciones separadas por comas y ordenarlas.

Ejemplo:

```txt
3/4, 1/2, 5/6, 2/3
```

Orden de menor a mayor:

```txt
1/2, 2/3, 3/4, 5/6
```

Orden de mayor a menor:

```txt
5/6, 3/4, 2/3, 1/2
```

---

### 🧾 Historial de operaciones

La aplicación incluye un historial donde se guardan las operaciones realizadas durante la ejecución.

Esto permite visualizar rápidamente los cálculos anteriores sin perderlos al realizar nuevas operaciones.

---

## 🖥️ Vista general de la aplicación

La interfaz incluye:

```txt
Entradas para fracciones
Botones de operaciones
Comparador de fracciones
Ordenador de fracciones
Resultado simplificado
Número mixto
Resultado decimal
Historial de operaciones
Botones para limpiar datos
```

---

## 📌 Formato de entrada

La aplicación acepta fracciones en el siguiente formato:

```txt
numerador/denominador
```

También acepta números enteros.

Ejemplos válidos:

```txt
1/2
3/4
-5/6
8
0/3
```

Ejemplos inválidos:

```txt
1//2
abc
5/
/2
4/0
```

---

## ⚠️ Manejo de errores

La aplicación controla errores comunes, por ejemplo:

```txt
Denominador igual a cero
División entre cero
Formato inválido
Entrada vacía
```

Ejemplos:

```txt
5/0
```

Resultado:

```txt
Error: El denominador no puede ser cero.
```

---

```txt
1/2 / 0/3
```

Resultado:

```txt
Error: No se puede dividir entre cero.
```

---

```txt
abc
```

Resultado:

```txt
Error: Formato de fracción inválido.
```

---

## 🛠️ Tecnologías utilizadas

Este proyecto fue desarrollado con:

```txt
Python 3
Tkinter
Unittest
```

No se utilizan librerías externas instaladas con `pip`.

---

---

## 📥 Descargar el proyecto

Puedes obtener el proyecto de dos formas:

### Opción 1: Descargar ZIP

En GitHub:

```txt
Code → Download ZIP
```

Luego descomprime el archivo y entra a la carpeta del proyecto.

---

### Opción 2: Clonar con Git

Ejecuta en la terminal:

```bash
git clone URL_DEL_REPOSITORIO
```

Luego entra a la carpeta:

```bash
cd fraction-calculator
```

Ejemplo:

```bash
git clone https://github.com/tu-usuario/fraction-calculator.git
cd fraction-calculator
```

> Cambia `tu-usuario` por tu usuario real de GitHub.

# 🐧 Ejecución en Linux

Esta sección aplica para sistemas como:

```txt
Ubuntu
Lubuntu
Linux Mint
Debian
```

---

## 1. Verificar Python en Linux

Ejecuta en la terminal:

```bash
python3 --version
```

Deberías ver algo similar a:

```txt
Python 3.10.12
```

Si Python no está instalado, puedes instalarlo con:

```bash
sudo apt update
sudo apt install python3
```

---

## 2. Instalar Tkinter en Linux

En algunas distribuciones de Linux, Tkinter no viene instalado por defecto.

Para instalarlo, ejecuta:

```bash
sudo apt update
sudo apt install python3-tk
```

Para comprobar que Tkinter funciona correctamente:

```bash
python3 -m tkinter
```

Si todo está bien, debería abrirse una pequeña ventana de prueba.

---

## 3. Entrar a la carpeta del proyecto en Linux

Desde la terminal, entra a la carpeta del proyecto:

```bash
cd fraction-calculator
```

---

## 4. Ejecutar la aplicación en Linux

Ejecuta:

```bash
python3 main.py
```

Se abrirá la ventana principal de la calculadora.

---

## 5. Ejecutar las pruebas en Linux

Desde la carpeta principal del proyecto:

```bash
python3 -m unittest discover -s tests
```

Si todo funciona correctamente, deberías ver algo parecido a:

```txt
.....................
----------------------------------------------------------------------
Ran 21 tests in 0.002s

OK
```

---

# 🪟 Ejecución en Windows

Esta sección aplica para:

```txt
Windows 10
Windows 11
```

---

## 1. Verificar Python en Windows

Abre PowerShell o CMD y ejecuta:

```bash
python --version
```

Deberías ver algo similar a:

```txt
Python 3.12.0
```

Si no aparece la versión de Python, debes instalarlo desde la página oficial de Python.

Durante la instalación, es importante activar esta opción:

```txt
Add Python to PATH
```

---

## 2. Verificar Tkinter en Windows

Normalmente, Tkinter ya viene incluido con Python en Windows.

Para comprobarlo:

```bash
python -m tkinter
```

Si todo está correcto, se abrirá una ventana pequeña de prueba.

Si no funciona, se recomienda reinstalar Python y dejar activadas las opciones predeterminadas de instalación.

---

## 3. Entrar a la carpeta del proyecto en Windows

Desde PowerShell o CMD, entra a la carpeta del proyecto.

Ejemplo:

```bash
cd fraction-calculator
```

Si el proyecto está en el escritorio, puede ser:

```bash
cd Desktop\fraction-calculator
```

---

## 4. Ejecutar la aplicación en Windows

Ejecuta:

```bash
python main.py
```

Se abrirá la ventana principal de la calculadora.

---

## 5. Ejecutar las pruebas en Windows

Desde la carpeta principal del proyecto:

```bash
python -m unittest discover -s tests
```

Si todo funciona correctamente, deberías ver algo parecido a:

```txt
.....................
----------------------------------------------------------------------
Ran 21 tests in 0.002s

OK
```

---

## 🧩 Diferencias entre Linux y Windows

La principal diferencia está en el comando usado para ejecutar Python.

| Acción | Linux | Windows |
|---|---|---|
| Ver versión de Python | `python3 --version` | `python --version` |
| Probar Tkinter | `python3 -m tkinter` | `python -m tkinter` |
| Ejecutar aplicación | `python3 main.py` | `python main.py` |
| Ejecutar pruebas | `python3 -m unittest discover -s tests` | `python -m unittest discover -s tests` |
| Instalar Tkinter | `sudo apt install python3-tk` | Normalmente no es necesario |

---

## 📚 Ejemplos de uso

### Suma

Entrada:

```txt
Primera fracción: 1/2
Segunda fracción: 3/4
Operación: +
```

Resultado:

```txt
Resultado: 5/4
Número mixto: 1 1/4
Decimal: 1.25
```

---

### Resta

Entrada:

```txt
Primera fracción: 5/6
Segunda fracción: 1/3
Operación: -
```

Resultado:

```txt
Resultado: 1/2
Número mixto: 1/2
Decimal: 0.5
```

---

### Multiplicación

Entrada:

```txt
Primera fracción: 2/5
Segunda fracción: 4/7
Operación: *
```

Resultado:

```txt
Resultado: 8/35
Número mixto: 8/35
Decimal: 0.22857142857142856
```

---

### División

Entrada:

```txt
Primera fracción: 8/9
Segunda fracción: 2/3
Operación: /
```

Resultado:

```txt
Resultado: 4/3
Número mixto: 1 1/3
Decimal: 1.3333333333333333
```

---

### Comparación

Entrada:

```txt
Primera fracción: 1/2
Segunda fracción: 3/4
```

Resultado:

```txt
Comparación: 1/2 es menor que 3/4
```

---

### Ordenamiento

Entrada:

```txt
3/4, 1/2, 5/6, 2/3
```

Resultado de menor a mayor:

```txt
1/2, 2/3, 3/4, 5/6
```

Resultado de mayor a menor:

```txt
5/6, 3/4, 2/3, 1/2
```

---

## 🧪 Pruebas unitarias

El proyecto incluye pruebas para comprobar que las operaciones funcionan correctamente.

Las pruebas verifican:

```txt
Simplificación de fracciones
Suma
Resta
Multiplicación
División
División entre cero
Formato inválido
Comparación de fracciones
Ordenamiento ascendente
Ordenamiento descendente
```

Para ejecutar las pruebas:

Linux:

```bash
python3 -m unittest discover -s tests
```

Windows:

```bash
python -m unittest discover -s tests
```

---

## 📦 requirements.txt

El archivo `requirements.txt` indica que el proyecto no necesita librerías externas.

Contenido recomendado:

```txt
# This project does not require external Python packages.
# It uses only standard Python libraries:
# - tkinter
# - unittest
#
# Note:
# On some Linux distributions, Tkinter must be installed with:
# sudo apt install python3-tk
```

---

## 🎯 Objetivo del proyecto

El objetivo principal de este proyecto es aplicar operaciones con fracciones usando programación en Python.

También permite practicar:

```txt
Programación orientada a objetos
Validación de datos
Manejo de errores
Interfaz gráfica
Pruebas unitarias
Aritmética racional
Simplificación de fracciones
Comparación de números racionales
```

---

## 👨‍💻 Autor

Proyecto desarrollado como práctica académica de programación en Python.

---

## ✅ Estado del proyecto

```txt
Proyecto funcional
Interfaz gráfica implementada
Operaciones con fracciones completadas
Comparador implementado
Ordenador implementado
Pruebas unitarias agregadas
```

---

## 🌟 Conclusión

La Calculadora de Fracciones permite trabajar con números racionales de manera sencilla y ordenada.

El proyecto cumple con operaciones básicas, comparación, ordenamiento, simplificación y validación de errores, ofreciendo una experiencia clara para el usuario final.
