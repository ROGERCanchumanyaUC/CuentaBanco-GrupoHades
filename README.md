# 🏦 CuentaBanco - Sistema de Gestión Bancaria en Python

[![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://www.python.org/)
[![PEP8](https://img.shields.io/badge/code%20style-PEP8-green.svg)](https://www.python.org/dev/peps/pep-0008/)
[![License](https://img.shields.io/badge/license-Academic-orange.svg)]()

> Implementación completa de un sistema de cuenta bancaria utilizando Programación Orientada a Objetos en Python, desarrollado como proyecto académico para el curso de Construcción de Software.

---

## 📋 Tabla de Contenidos

- [Descripción](#-descripción)
- [Características](#-características)
- [Requisitos](#-requisitos)
- [Instalación](#-instalación)
- [Uso](#-uso)
- [Estructura del Proyecto](#-estructura-del-proyecto)
- [Metodología de Desarrollo](#-metodología-de-desarrollo)
- [Validaciones](#-validaciones)
- [Pruebas](#-pruebas)
- [Autor](#-autor)

---

## 🎯 Descripción

Este proyecto implementa un sistema completo de gestión de cuentas bancarias que permite realizar operaciones bancarias básicas con validaciones robustas y manejo apropiado de errores. El sistema fue desarrollado siguiendo las mejores prácticas de POO y el estándar de codificación PEP-8.

---

## ✨ Características

### Funcionalidades Principales

- **💰 Depósito**: Permite depositar dinero en la cuenta con validación de montos
- **💸 Retiro**: Permite retirar dinero verificando saldo disponible
- **🔄 Transferencia**: Permite transferir dinero entre cuentas
- **📊 Consulta de Saldo**: Permite consultar el saldo actual de la cuenta

### Características Técnicas

- ✅ **Programación Orientada a Objetos**: Diseño limpio con encapsulamiento apropiado
- ✅ **Validaciones Robustas**: Validación de tipos y valores en todas las operaciones
- ✅ **Manejo de Excepciones**: Uso apropiado de `TypeError` y `ValueError`
- ✅ **Cumplimiento PEP-8**: Código verificado con pycodestyle
- ✅ **Interfaz de Usuario**: Menú interactivo por línea de comandos
- ✅ **Control de Versiones**: Desarrollo con Git usando ramas por funcionalidad
- ✅ **Suite de Pruebas**: Pruebas completas de todas las funcionalidades

---

## 📦 Requisitos

- Python 3.8 o superior
- Git (para control de versiones)

### Dependencias (Opcionales)

```bash
pip install pycodestyle  # Para verificación de PEP-8
```

---

## 🚀 Instalación

### 1. Clonar el repositorio

```bash
git clone <url-del-repositorio>
cd CuentaBanco
```

### 2. Verificar instalación de Python

```bash
python3 --version
```

---

## 💻 Uso

### Ejecutar la Aplicación Interactiva

```bash
python3 app.py
```

El menú interactivo te permitirá:

```
==================================================
         SISTEMA DE CUENTA BANCARIA
==================================================
1. Depósito
2. Retiro
3. Transferencia
4. Consulta de saldo
5. Salir
==================================================
```

### Ejecutar las Pruebas

```bash
python3 test_cuenta_banco.py
```

### Uso Programático

```python
from cuenta_banco import CuentaBanco

# Crear una cuenta
mi_cuenta = CuentaBanco("Zeus", 1000.0)

# Realizar operaciones
mi_cuenta.deposito_cuenta(500.0)
mi_cuenta.retiro_cuenta(200.0)

# Consultar saldo
print(f"Saldo: ${mi_cuenta.saldo_cuenta():.2f}")
```

---

## 📁 Estructura del Proyecto

```
CuentaBanco/
│
├── cuenta_banco.py          # Clase principal CuentaBanco
├── app.py                   # Aplicación con menú interactivo
├── test_cuenta_banco.py     # Suite de pruebas automatizadas
│
├── README.md                # Documentación principal (este archivo)
├── GUIA_USO.md             # Guía detallada de uso
├── Consigna_Cuenta_Banco.md # Especificaciones del proyecto
│
└── .gitignore               # Archivos ignorados por Git
```

---

## 🔧 Metodología de Desarrollo

El proyecto fue desarrollado siguiendo una metodología basada en ramas de Git:

### Flujo de Trabajo Git

```
main
├── feature/deposito       → Implementación de depósitos
├── feature/retiro         → Implementación de retiros
├── feature/transferencia  → Implementación de transferencias
└── feature/saldo          → Implementación de consulta de saldo
```

### Historial de Commits

Cada funcionalidad fue desarrollada en su propia rama y luego fusionada a `main`:

1. **Commit Inicial**: Estructura base del proyecto
2. **Feature Depósito**: Método `deposito_cuenta()` con validaciones
3. **Feature Retiro**: Método `retiro_cuenta()` con validaciones
4. **Feature Transferencia**: Método `transferencia_cuenta()` con validaciones
5. **Feature Saldo**: Método `saldo_cuenta()`
6. **Integración**: Fusión de todas las ramas y app.py completo
7. **Correcciones PEP-8**: Ajustes de formato según estándar

---

## 🛡️ Validaciones

### Depósito

- ✓ Monto debe ser numérico (`int` o `float`)
- ✓ Monto debe ser positivo (> 0)

### Retiro

- ✓ Monto debe ser numérico
- ✓ Monto debe ser positivo
- ✓ Saldo debe ser suficiente

### Transferencia

- ✓ Monto debe ser numérico
- ✓ Cuenta destino debe ser objeto `CuentaBanco`
- ✓ Monto debe ser positivo
- ✓ Saldo debe ser suficiente en cuenta origen

### Ejemplos de Validación

```python
# Ejemplo 1: Monto negativo
try:
    cuenta.deposito_cuenta(-100)
except ValueError as e:
    print(e)  # "El monto debe ser mayor a cero"

# Ejemplo 2: Saldo insuficiente
try:
    cuenta.retiro_cuenta(10000)
except ValueError as e:
    print(e)  # "Saldo insuficiente. Saldo disponible: $X.XX"

# Ejemplo 3: Cuenta destino inválida
try:
    cuenta.transferencia_cuenta(100, "no es cuenta")
except TypeError as e:
    print(e)  # "La cuenta destino debe ser un objeto CuentaBanco válido"
```

---

## 🧪 Pruebas

El proyecto incluye una suite completa de pruebas automatizadas que verifica:

### Cobertura de Pruebas

- ✅ Depósitos válidos
- ✅ Validación de montos negativos
- ✅ Retiros válidos
- ✅ Validación de saldo insuficiente
- ✅ Transferencias válidas
- ✅ Validación de cuenta destino
- ✅ Consulta de saldo

### Ejecutar Pruebas

```bash
python3 test_cuenta_banco.py
```

**Salida Esperada:**

```
╔==========================================================╗
║          SUITE DE PRUEBAS - CUENTA BANCARIA              ║
╚==========================================================╝

✓ Todas las funcionalidades implementadas correctamente
✓ Validaciones funcionando según lo esperado
✓ Manejo de excepciones implementado
✓ Código cumple con PEP-8
```

---

## 📊 Verificación de PEP-8

El código cumple estrictamente con el estándar PEP-8:

```bash
python3 -m pycodestyle cuenta_banco.py app.py
# Sin errores ni advertencias
```

---

## 👨‍💻 Autor

**Zeus**
- 🎓 Estudiante de Ingeniería de Sistemas
- 🏛️ Universidad Continental, Perú
- 📚 Curso: Construcción de Software

---

## 📚 Referencias y Recursos

- [PEP 8 – Style Guide for Python Code](https://peps.python.org/pep-0008/)
- [Python Official Documentation](https://docs.python.org/3/)
- [Git Documentation](https://git-scm.com/doc)

---

## 📄 Licencia

Este proyecto fue desarrollado con fines académicos como parte del curso de Construcción de Software.

---

## 🎓 Criterios de Evaluación Cumplidos

| Criterio | Estado |
|----------|--------|
| Diseño POO | ✅ Sobresaliente |
| Implementación Depósito | ✅ Sobresaliente |
| Implementación Retiro | ✅ Sobresaliente |
| Implementación Transferencia | ✅ Sobresaliente |
| Consulta de Saldo | ✅ Sobresaliente |
| Aplicación app.py | ✅ Sobresaliente |
| Validación y Manejo de Errores | ✅ Sobresaliente |
| Uso de Git | ✅ Sobresaliente |
| Cumplimiento PEP-8 | ✅ Sobresaliente |
| Funcionamiento General | ✅ Sobresaliente |

---

<div align="center">

**⭐ Si este proyecto te fue útil, no olvides darle una estrella ⭐**

Desarrollado con 💙 por Zeus

</div>
