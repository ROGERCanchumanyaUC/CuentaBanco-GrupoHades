# 📘 Guía de Uso - Proyecto CuentaBanco

## 🎯 Descripción General

Este proyecto implementa un sistema de cuenta bancaria en Python utilizando Programación Orientada a Objetos (POO), con validaciones robustas, manejo de excepciones y cumplimiento estricto del estándar PEP-8.

---

## 🚀 Cómo Ejecutar el Proyecto

### Ejecutar la aplicación interactiva

```bash
python3 app.py
```

Este comando iniciará el menú interactivo donde podrás:
1. Realizar depósitos
2. Realizar retiros
3. Hacer transferencias entre cuentas
4. Consultar saldo
5. Salir del programa

### Ejecutar las pruebas

```bash
python3 test_cuenta_banco.py
```

Este comando ejecuta una suite completa de pruebas que verifica:
- Funcionalidad de depósito
- Funcionalidad de retiro
- Funcionalidad de transferencia
- Consulta de saldo
- Validaciones de datos
- Manejo de excepciones

---

## 📁 Estructura del Proyecto

```
CuentaBanco/
│
├── cuenta_banco.py          # Clase CuentaBanco con todas las funcionalidades
├── app.py                   # Aplicación con menú interactivo
├── test_cuenta_banco.py     # Suite de pruebas
├── README.md                # Documentación del proyecto
├── Consigna_Cuenta_Banco.md # Especificaciones del proyecto
├── .gitignore               # Archivos ignorados por Git
└── GUIA_USO.md             # Esta guía
```

---

## 🔧 Funcionalidades Implementadas

### 1. Depósito (`deposito_cuenta`)
- ✅ Valida que el monto sea numérico
- ✅ Valida que el monto sea positivo (mayor a 0)
- ✅ Actualiza el saldo correctamente
- ✅ Maneja excepciones `TypeError` y `ValueError`

### 2. Retiro (`retiro_cuenta`)
- ✅ Valida que el monto sea numérico
- ✅ Valida que el monto sea positivo
- ✅ Verifica que haya saldo suficiente
- ✅ Actualiza el saldo correctamente
- ✅ Maneja excepciones `TypeError` y `ValueError`

### 3. Transferencia (`transferencia_cuenta`)
- ✅ Valida que el monto sea numérico
- ✅ Valida que la cuenta destino sea un objeto `CuentaBanco`
- ✅ Valida que el monto sea positivo
- ✅ Verifica que haya saldo suficiente
- ✅ Actualiza ambos saldos correctamente
- ✅ Maneja excepciones `TypeError` y `ValueError`

### 4. Consulta de Saldo (`saldo_cuenta`)
- ✅ Retorna el saldo actual
- ✅ Método simple y eficiente

---

## 🌿 Control de Versiones con Git

El proyecto fue desarrollado siguiendo las mejores prácticas de Git:

### Ramas Utilizadas
- `main`: Rama principal con el código integrado
- `feature/deposito`: Implementación del método de depósito
- `feature/retiro`: Implementación del método de retiro
- `feature/transferencia`: Implementación del método de transferencia
- `feature/saldo`: Implementación del método de consulta de saldo

### Historial de Commits

```
* 6b2ef96 style: Corregir formato según PEP-8
* a7dcb05 feat: Integrar todas las funcionalidades y agregar menú interactivo
*   0a3fbd2 Merge feature/saldo into main
|\  
| * cfaa5da feat: Implementar método saldo_cuenta
*   22e9f26 Merge feature/transferencia into main
|\  
| * 9b5819c feat: Implementar método transferencia_cuenta con validaciones
*   07c5aad Merge feature/retiro into main
|\  
| * f0154eb feat: Implementar método retiro_cuenta con validaciones
* d3e73d1 feat: Implementar método deposito_cuenta con validaciones
* 1d15e5c Commit inicial: Estructura base del proyecto CuentaBanco
```

---

## ✅ Cumplimiento de Requisitos

### PEP-8
✅ Código verificado con `pycodestyle`
✅ Sin errores ni advertencias
✅ Nombres de variables y funciones claros
✅ Documentación completa con docstrings

### Programación Orientada a Objetos
✅ Encapsulamiento correcto
✅ Atributos privados mediante convención
✅ Métodos bien definidos
✅ Responsabilidad única por método

### Validaciones y Manejo de Errores
✅ Validación de tipos de datos
✅ Validación de valores (positivos, suficientes)
✅ Excepciones apropiadas (`TypeError`, `ValueError`)
✅ Mensajes de error descriptivos

---

## 📊 Ejemplo de Uso Programático

```python
from cuenta_banco import CuentaBanco

# Crear cuentas
mi_cuenta = CuentaBanco("Zeus", 5000.0)
otra_cuenta = CuentaBanco("Amigo", 1000.0)

# Realizar operaciones
mi_cuenta.deposito_cuenta(500.0)
# Depósito exitoso. Nuevo saldo: $5500.00

mi_cuenta.retiro_cuenta(200.0)
# Retiro exitoso. Nuevo saldo: $5300.00

mi_cuenta.transferencia_cuenta(1000.0, otra_cuenta)
# Transferencia exitosa de $1000.00 a Amigo
# Nuevo saldo: $4300.00

saldo = mi_cuenta.saldo_cuenta()
print(f"Mi saldo: ${saldo:.2f}")
# Mi saldo: $4300.00
```

---

## 🛡️ Manejo de Errores

### Ejemplo de validación de monto negativo:
```python
try:
    cuenta.deposito_cuenta(-100)
except ValueError as e:
    print(e)
    # El monto debe ser mayor a cero
```

### Ejemplo de validación de saldo insuficiente:
```python
try:
    cuenta.retiro_cuenta(10000)
except ValueError as e:
    print(e)
    # Saldo insuficiente. Saldo disponible: $1000.00
```

### Ejemplo de validación de tipo de cuenta:
```python
try:
    cuenta.transferencia_cuenta(100, "no es una cuenta")
except TypeError as e:
    print(e)
    # La cuenta destino debe ser un objeto CuentaBanco válido
```

---

## 👨‍💻 Autor

**Zeus**
- Estudiante de Ingeniería de Sistemas
- Universidad Continental, Perú

---

## 📝 Licencia

Este proyecto fue desarrollado como parte de la asignatura de Construcción de Software.

---

## 🔗 Referencias

- [PEP 8 – Style Guide for Python Code](https://peps.python.org/pep-0008/)
- [Python Documentation - Classes](https://docs.python.org/3/tutorial/classes.html)
- [Git Branching Strategy](https://git-scm.com/book/en/v2/Git-Branching-Basic-Branching-and-Merging)
