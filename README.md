# 🤖 Taller: IA y Agentes de Programación
## Hackerspace Valencia

[![CI](https://github.com/ignacio-tech/taller-ia-agentes-hackerspace/actions/workflows/ci.yml/badge.svg)](https://github.com/ignacio-tech/taller-ia-agentes-hackerspace/actions)
[![Python 3.11+](https://img.shields.io/badge/python-3.11+-blue.svg)](https://www.python.org/downloads/)
[![Code style: black](https://img.shields.io/badge/code%20style-black-000000.svg)](https://github.com/psf/black)
[![Ruff](https://img.shields.io/endpoint?url=https://raw.githubusercontent.com/astral-sh/ruff/main/assets/badge/v2.json)](https://github.com/astral-sh/ruff)

Proyecto de ejemplo completo del taller sobre desarrollo con agentes de IA.

**Instructor**: Ignacio L. D. | [ignacio.tech](https://ignacio.tech)

---

## 🎯 Qué Demuestra Este Proyecto

Este proyecto es un **ejemplo real** de cómo combinar:

✅ **Agentes de IA** (Claude Code) para generar código
✅ **Testing automático** (pytest con cobertura)
✅ **Linting y formateo** (ruff, black)
✅ **Type checking** (mypy)
✅ **CI/CD** (GitHub Actions)
✅ **Seguridad** (Dependabot, pre-commit hooks)
✅ **Monitorización remota** (SSH + tmux + Tailscale)

> 💡 **Concepto clave**: Las herramientas que funcionan para equipos humanos también funcionan para supervisar código generado por IA.

---

## 📚 Contenido del Taller

### 1. Presentación
- 📊 **Slides**: `slides/` - 40 diapositivas en SVG
- 📝 **Guion**: `GUION-TALLER.md` - Guion completo de 2 horas

### 2. Material Teórico
- `01-Introduccion/` - Qué son los agentes de IA
- `02-Claude-Code/` - Intro a Claude Code
- `03-Metodologia/` - Mi workflow + SSH + tmux
- `05-Testing-Quality/` - Testing y calidad
- `06-CI-CD-Pipelines/` - Pipelines completos
- `07-Team-Tools/` - Dependabot, CodeQL, etc.

### 3. Proyecto de Ejemplo (este directorio)
API REST completa con todas las herramientas de calidad integradas.

---

## 🚀 Proyecto de Ejemplo: API de Tareas

API REST con FastAPI que demuestra un flujo completo de desarrollo con IA + herramientas de calidad.

### Características

- ✅ **CRUD completo** de tareas (Create, Read, Update, Delete)
- ✅ **FastAPI** con documentación OpenAPI automática
- ✅ **Pydantic** para validación de datos
- ✅ **SQLite** como base de datos
- ✅ **Type hints** completos
- ✅ **Tests** con pytest (>90% cobertura)
- ✅ **Linting** con ruff
- ✅ **Formateo** automático con ruff format
- ✅ **Type checking** con mypy
- ✅ **Pre-commit hooks** para calidad antes de commit
- ✅ **GitHub Actions** CI/CD
- ✅ **Dependabot** para actualizaciones automáticas

---

## 📦 Instalación

### Pre-requisitos

- Python 3.11+
- pip
- Git

### Setup

```bash
# Clonar repositorio
git clone https://github.com/ignacio-tech/taller-ia-agentes-hackerspace.git
cd taller-ia-agentes-hackerspace

# Crear entorno virtual
python -m venv venv
source venv/bin/activate  # En Windows: venv\Scripts\activate

# Instalar dependencias
pip install -r requirements.txt

# Instalar pre-commit hooks
pre-commit install
```

---

## 🏃 Uso

### Iniciar el servidor

```bash
uvicorn app.main:app --reload
```

La API estará disponible en: `http://localhost:8000`

Documentación interactiva: `http://localhost:8000/docs`

### Endpoints

```
GET    /tasks           - Listar todas las tareas
GET    /tasks/{id}      - Obtener tarea por ID
POST   /tasks           - Crear nueva tarea
PUT    /tasks/{id}      - Actualizar tarea
DELETE /tasks/{id}      - Eliminar tarea
```

### Ejemplo de uso

```bash
# Crear tarea
curl -X POST "http://localhost:8000/tasks" \
  -H "Content-Type: application/json" \
  -d '{"title": "Aprender IA", "description": "Asistir al taller del Hackerspace", "completed": false}'

# Listar tareas
curl "http://localhost:8000/tasks"

# Actualizar tarea
curl -X PUT "http://localhost:8000/tasks/1" \
  -H "Content-Type: application/json" \
  -d '{"completed": true}'

# Eliminar tarea
curl -X DELETE "http://localhost:8000/tasks/1"
```

---

## 🧪 Testing

```bash
# Ejecutar todos los tests
pytest

# Con cobertura
pytest --cov=app --cov-report=html

# Ver reporte de cobertura
open htmlcov/index.html
```

---

## 🔍 Linting y Formateo

```bash
# Linting
ruff check .

# Formateo
ruff format .

# Type checking
mypy app/
```

---

## 🛡️ Pre-commit Hooks

Los hooks se ejecutan automáticamente antes de cada commit:

```bash
# Ejecutar manualmente
pre-commit run --all-files
```

Hooks configurados:
- ✅ ruff (linting)
- ✅ ruff-format (formateo)
- ✅ mypy (type checking)
- ✅ trailing whitespace
- ✅ end of file fixer

---

## 🔄 CI/CD

GitHub Actions se ejecuta automáticamente en cada push/PR:

- ✅ Linting (ruff)
- ✅ Type checking (mypy)
- ✅ Tests (pytest)
- ✅ Code coverage
- ✅ Security scan (bandit)

Ver: `.github/workflows/ci.yml`

---

## 📊 Estructura del Proyecto

```
taller-ia-agentes-hackerspace/
│
├── app/
│   ├── __init__.py
│   ├── main.py              # FastAPI app
│   ├── models.py            # Modelos Pydantic
│   ├── database.py          # Configuración DB
│   └── crud.py              # Operaciones CRUD
│
├── tests/
│   ├── __init__.py
│   ├── test_main.py         # Tests de endpoints
│   └── test_crud.py         # Tests de lógica
│
├── .github/
│   ├── workflows/
│   │   └── ci.yml           # GitHub Actions
│   └── dependabot.yml       # Dependabot config
│
├── slides/                   # Diapositivas del taller
├── 01-Introduccion/         # Material teórico
├── 02-Claude-Code/
├── 03-Metodologia/
│
├── .pre-commit-config.yaml  # Pre-commit hooks
├── pyproject.toml           # Configuración herramientas
├── requirements.txt         # Dependencias
├── GUION-TALLER.md         # Guion completo 2h
└── README.md                # Este archivo
```

---

## 🎓 Contenido del Taller

### Temas Principales

1. **¿Qué son los Agentes de IA?**
   - Diferencia entre Chat y Agente
   - Arquitectura de un agente
   - Tool calling y function calling

2. **Mi Setup Personal**
   - Obsidian + Claude Code + Termux
   - SSH + tmux + Tailscale
   - Monitorización 24/7 desde móvil

3. **Seguridad: Prompt Injection**
   - Ejemplos reales de ataques
   - Cómo protegerse
   - Configuración de permisos

4. **Calidad de Código con IA**
   - Testing automático
   - Linters, formatters, type checking
   - System prompts personalizados
   - **Las herramientas de equipo funcionan para IA**

5. **CI/CD y Pipelines**
   - GitHub Actions
   - Pre-commit hooks
   - Dependabot
   - Code coverage

6. **Optimización de Costos**
   - Problema de tokens
   - Scripts para boilerplate
   - Templates reutilizables

7. **Temas Avanzados**
   - MCP (Model Context Protocol)
   - VPS 24/7
   - Notificaciones Telegram
   - Crear agentes propios

---

## 🔐 Seguridad

Este proyecto demuestra buenas prácticas de seguridad:

- ✅ No hay hardcoded secrets
- ✅ Comandos peligrosos bloqueados
- ✅ Pre-commit hooks validando código
- ✅ Dependabot actualizando dependencias
- ✅ Security scan con bandit en CI

---

## 📱 Monitorización Remota

Este proyecto se puede monitorizar remotamente usando SSH + tmux + Tailscale:

```bash
# En tu PC
tmux new -s api-dev
uvicorn app.main:app --reload

# Detach: Ctrl+a d

# Desde el móvil (Termux)
ssh usuario@100.x.x.x  # IP de Tailscale
tmux attach -s api-dev

# Ver logs en tiempo real
```

---

## 🤝 Contribuir

Este es un proyecto educativo. ¡Pull requests son bienvenidos!

1. Fork el proyecto
2. Crea una rama (`git checkout -b feature/mejora`)
3. Commit tus cambios (`git commit -m 'Añade nueva feature'`)
4. Push a la rama (`git push origin feature/mejora`)
5. Abre un Pull Request

---

## 📚 Recursos Adicionales

- [Claude Code Docs](https://docs.claude.com/claude-code)
- [Model Context Protocol](https://modelcontextprotocol.io)
- [FastAPI Documentation](https://fastapi.tiangolo.com/)
- [Tailscale](https://tailscale.com/)
- [Termux](https://termux.com/)

---

## 🎤 Sobre el Taller

**Fecha**: Por confirmar
**Lugar**: Hackerspace Valencia
**Duración**: 2 horas
**Formato**: Charla + Demos en vivo + Q&A

### Key Takeaways

1. **No necesitas ser experto** - Solo curiosidad
2. **Las herramientas de equipo sirven para IA** - Linters, tests, CI/CD
3. **No confíes ciegamente en la IA** - Revisa, testea, valida
4. **Seguridad primero** - Cuidado con prompt injection
5. **Itera y aprende** - La tecnología cambia rápido

---

## 📧 Contacto

**Ignacio L. D.**
- 🌐 Web: [ignacio.tech](https://ignacio.tech)
- 💼 Hackerspace Valencia: [hackerspacevalencia.org](https://hackerspacevalencia.org)

---

## 📄 Licencia

MIT License - Ver archivo `LICENSE` para más detalles.

---

**¡Gracias por asistir al taller! 🚀**

Si te ha gustado, ⭐ dale una estrella al repo.
