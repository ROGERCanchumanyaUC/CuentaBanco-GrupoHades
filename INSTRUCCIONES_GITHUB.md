# 🚀 Instrucciones para Subir el Proyecto a GitHub

## 📋 Pasos para Entregar el Proyecto

### Paso 1: Crear un Fork del Repositorio Original

1. Ve al repositorio original proporcionado por el docente en GitHub
2. Haz clic en el botón **"Fork"** (arriba a la derecha)
3. Esto creará una copia del repositorio en tu cuenta de GitHub

---

### Paso 2: Clonar tu Fork Localmente

```bash
# Reemplaza 'tu-usuario' con tu nombre de usuario de GitHub
git clone https://github.com/tu-usuario/CuentaBanco.git
cd CuentaBanco
```

---

### Paso 3: Copiar los Archivos del Proyecto

Copia todos los archivos de la carpeta `CuentaBanco` que descargaste a la carpeta clonada:

- cuenta_banco.py
- app.py
- test_cuenta_banco.py
- README.md
- GUIA_USO.md
- .gitignore

---

### Paso 4: Configurar Git (si no lo has hecho antes)

```bash
git config --global user.name "Tu Nombre"
git config --global user.email "tu-email@ejemplo.com"
```

---

### Paso 5: Trabajar con las Ramas Feature

#### Opción A: Si el repositorio original está vacío

```bash
# Inicializar Git (si es necesario)
git init
git branch -m main

# Crear commit inicial
git add .gitignore README.md GUIA_USO.md
git commit -m "Commit inicial: Estructura base del proyecto"

# Crear y trabajar en cada rama feature
# Feature: Depósito
git checkout -b feature/deposito
# Copiar implementación de deposito_cuenta
git add cuenta_banco.py
git commit -m "feat: Implementar método deposito_cuenta con validaciones"

# Volver a main y fusionar
git checkout main
git merge feature/deposito

# Feature: Retiro
git checkout -b feature/retiro
# Copiar implementación de retiro_cuenta
git add cuenta_banco.py
git commit -m "feat: Implementar método retiro_cuenta con validaciones"
git checkout main
git merge feature/retiro

# Feature: Transferencia
git checkout -b feature/transferencia
# Copiar implementación de transferencia_cuenta
git add cuenta_banco.py
git commit -m "feat: Implementar método transferencia_cuenta con validaciones"
git checkout main
git merge feature/transferencia

# Feature: Saldo
git checkout -b feature/saldo
# Copiar implementación de saldo_cuenta
git add cuenta_banco.py
git commit -m "feat: Implementar método saldo_cuenta"
git checkout main
git merge feature/saldo

# Agregar app.py completo
git add app.py
git commit -m "feat: Agregar menú interactivo completo"

# Agregar pruebas y documentación
git add test_cuenta_banco.py
git commit -m "docs: Agregar suite de pruebas"
```

#### Opción B: Si ya tienes el historial de Git completo

```bash
# Simplemente copia la carpeta .git del proyecto completado
# O bien, agrega el repositorio remoto y push

git remote add origin https://github.com/tu-usuario/CuentaBanco.git
git push -u origin main

# Subir todas las ramas
git push origin feature/deposito
git push origin feature/retiro
git push origin feature/transferencia
git push origin feature/saldo
```

---

### Paso 6: Subir los Cambios a GitHub

```bash
# Asegúrate de estar en la rama main
git checkout main

# Agregar el repositorio remoto (si no existe)
git remote add origin https://github.com/tu-usuario/CuentaBanco.git

# Subir la rama main
git push -u origin main

# Subir todas las ramas feature
git push origin feature/deposito
git push origin feature/retiro
git push origin feature/transferencia
git push origin feature/saldo
```

---

### Paso 7: Verificar en GitHub

1. Ve a tu repositorio en GitHub: `https://github.com/tu-usuario/CuentaBanco`
2. Verifica que todos los archivos estén presentes
3. Verifica que todas las ramas estén subidas
4. Verifica que el historial de commits sea correcto

---

### Paso 8: Entregar el Enlace

Copia el enlace de tu repositorio:

```
https://github.com/tu-usuario/CuentaBanco
```

Y entrégalo según las indicaciones de tu docente.

---

## 🔍 Verificación Final

Antes de entregar, verifica que:

- ✅ Todos los archivos estén en el repositorio
- ✅ El código ejecute correctamente
- ✅ Las 4 ramas feature estén visibles
- ✅ El historial de commits sea claro
- ✅ El README.md se vea correctamente
- ✅ Las pruebas pasen exitosamente

---

## 📝 Comandos Útiles de Git

### Ver el estado actual

```bash
git status
```

### Ver el historial de commits

```bash
git log --oneline --graph --all
```

### Ver las ramas

```bash
git branch -a
```

### Cambiar de rama

```bash
git checkout nombre-rama
```

### Crear una nueva rama

```bash
git checkout -b nombre-nueva-rama
```

---

## ⚠️ Problemas Comunes y Soluciones

### Problema: "Permission denied (publickey)"

**Solución:** Configura una clave SSH o usa HTTPS

```bash
# Usar HTTPS en lugar de SSH
git remote set-url origin https://github.com/tu-usuario/CuentaBanco.git
```

### Problema: "Already up to date" al hacer merge

**Solución:** Esto es normal si ya fusionaste los cambios

### Problema: Conflictos al hacer merge

**Solución:**
```bash
# Resolver conflictos manualmente en los archivos
# Luego:
git add .
git commit -m "Resolver conflictos de merge"
```

---

## 💡 Consejos Adicionales

1. **Commits frecuentes:** Haz commits pequeños y frecuentes
2. **Mensajes claros:** Usa mensajes descriptivos en los commits
3. **Probar antes de subir:** Ejecuta las pruebas antes de hacer push
4. **Revisar antes de entregar:** Revisa el repositorio en GitHub antes de entregar

---

## 🎓 Recursos Adicionales

- [Guía de Git - Atlassian](https://www.atlassian.com/git/tutorials)
- [GitHub Docs](https://docs.github.com/)
- [Pro Git Book](https://git-scm.com/book/es/v2)

---

**¡Éxito con tu entrega!** 🎉

