# 🚀 Quick Start Guide

Guía rápida para empezar con el proyecto en **5 minutos**.

---

## 📦 Instalación Rápida

```bash
# 1. Clonar repo
git clone https://github.com/ignacio-tech/taller-ia-agentes-hackerspace.git
cd taller-ia-agentes-hackerspace

# 2. Crear entorno virtual
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# 3. Instalar dependencias
make install
# O manualmente: pip install -r requirements.txt

# 4. Instalar pre-commit hooks
make dev
# O manualmente: pre-commit install
```

---

## ▶️ Ejecutar la API

```bash
# Opción 1: Con make
make run

# Opción 2: Directamente con uvicorn
uvicorn app.main:app --reload
```

La API estará en: http://localhost:8000

Documentación interactiva: http://localhost:8000/docs

---

## 🧪 Ejecutar Tests

```bash
# Tests simples
make test

# Tests con cobertura
make test-cov

# Ver reporte HTML
open htmlcov/index.html
```

---

## 🔍 Quality Checks

```bash
# Linting
make lint

# Formateo
make format

# Type checking
make type-check

# Todos los checks
make check-all

# Pre-commit hooks (recomendado antes de commit)
make pre-commit
```

---

## 🐳 Docker (Opcional)

```bash
# Build
make docker-build

# Run
make docker-run
```

La API estará en: http://localhost:8000

---

## 📝 Primeros Pasos con la API

### Crear tarea

```bash
curl -X POST "http://localhost:8000/tasks" \
  -H "Content-Type: application/json" \
  -d '{"title": "Mi primera tarea", "completed": false}'
```

### Listar tareas

```bash
curl "http://localhost:8000/tasks"
```

### Actualizar tarea

```bash
curl -X PUT "http://localhost:8000/tasks/1" \
  -H "Content-Type: application/json" \
  -d '{"completed": true}'
```

### Eliminar tarea

```bash
curl -X DELETE "http://localhost:8000/tasks/1"
```

---

## 🎯 Workflow Recomendado

1. **Hacer cambios** en el código
2. **Formatear**: `make format`
3. **Lint**: `make lint`
4. **Tests**: `make test`
5. **Pre-commit** (opcional): `make pre-commit`
6. **Commit**: `git commit -m "mensaje"`
7. **Push**: `git push`

El CI de GitHub Actions se ejecutará automáticamente.

---

## ❓ Ayuda

```bash
# Ver todos los comandos disponibles
make help
```

---

## 🚨 Troubleshooting

### Error: "ModuleNotFoundError"
```bash
# Asegúrate de estar en el venv
source venv/bin/activate
pip install -r requirements.txt
```

### Error: "Port 8000 already in use"
```bash
# Matar proceso en puerto 8000
# Linux/Mac:
lsof -ti:8000 | xargs kill -9

# Windows:
netstat -ano | findstr :8000
taskkill /PID <PID> /F
```

### Tests fallan
```bash
# Limpiar archivos generados
make clean

# Reinstalar dependencias
pip install -r requirements.txt

# Ejecutar tests de nuevo
make test
```

---

**¡Listo! Ya tienes la API corriendo 🎉**

Para más detalles, ver [README.md](README.md)
