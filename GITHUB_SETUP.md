# 🚀 Configuración de GitHub - Instrucciones para Publicar

Este documento contiene los pasos para publicar el repositorio en GitHub.

---

## ✅ Paso 1: Generar Token de Acceso Personal en GitHub

1. Ve a https://github.com/settings/tokens
2. Click en **"Generate new token"** → **"Generate new token (classic)"**
3. **Nombre del token:** `forest-carbon-inventory-push`
4. **Vencimiento:** 90 días (o más si prefieres)
5. **Permisos requeridos:**
   - ✅ `repo` (acceso completo a repositorios)
   - ✅ `workflow` (para GitHub Actions si lo usas)

6. **Copiar el token** (aparece una sola vez)
   - Guárdalo en un lugar seguro
   - Lo necesitarás para el siguiente paso

---

## ✅ Paso 2: Conectar el Repositorio Local a GitHub

### Opción A: Desde PowerShell (Windows - Recomendado)

```powershell
cd "C:\Users\Adrián\repos\forest-carbon-inventory"

# Agregar origen remoto
git remote add origin https://github.com/adeltor11/forest-carbon-inventory.git

# Establecer rama principal como "main"
git branch -M main

# Hacer push (pedirá usuario y contraseña)
git push -u origin main

# Cuando pida:
# - Username: adeltor11
# - Password: [Pega aquí tu token de GitHub]
```

### Opción B: Desde Bash (WSL, macOS, Linux)

```bash
cd ~/repos/forest-carbon-inventory

# Agregar origen remoto
git remote add origin https://github.com/adeltor11/forest-carbon-inventory.git

# Establecer rama principal como "main"
git branch -M main

# Hacer push
git push -u origin main
```

---

## ✅ Paso 3: Hacer el Repositorio Público

1. Ve a https://github.com/adeltor11/forest-carbon-inventory
2. Click en **Settings** (engranaje)
3. Desplázate a **"Danger Zone"** (zona roja abajo)
4. Verifica que sea **"Public"** (no "Private")
   - Si está en Private, click en **"Change visibility"**
   - Selecciona **Public**
   - Confirma

---

## ✅ Paso 4: Agregar Descripción en GitHub

1. En la página principal del repositorio
2. Click en el icono **⚙️ (Settings)** a la derecha del nombre
3. Completa:
   - **Description:** `Sistema completo de 4 skills especializadas para análisis SIG forestal, estimación de carbono y detección de cambios`
   - **Website:** (opcional) tu sitio web
   - **Topics:** Agrega: `gis`, `forest`, `carbon`, `remote-sensing`, `claude-ai`, `skills`

---

## 📊 Comandos Git Útiles Después

### Verificar estado
```bash
git status
```

### Ver el commit creado
```bash
git log
```

### Ver remotos configurados
```bash
git remote -v
```

### Próximos cambios
```bash
git add .
git commit -m "Descripción del cambio"
git push origin main
```

---

## 🔐 Seguridad

- **No guardes el token en archivos**
- **No lo compartas** en Slack, email, etc.
- **Si lo expones accidentalmente:**
  1. Ve a https://github.com/settings/tokens
  2. Click en "Delete" al lado del token
  3. Genera uno nuevo

---

## ✅ Verificación Final

Después de hacer push, verifica:

- ✅ Repositorio visible en https://github.com/adeltor11/forest-carbon-inventory
- ✅ Todos los archivos están presentes
- ✅ README.md se ve correctamente
- ✅ Repositorio marcado como **Public**
- ✅ Topics agregados
- ✅ Descripción visible

---

## 🎯 ¡Listo para Usar!

Una vez completado:

1. El repositorio será público y visible para todos
2. Otros pueden clonar: `git clone https://github.com/adeltor11/forest-carbon-inventory.git`
3. Las skills pueden ser instaladas desde: https://github.com/adeltor11/forest-carbon-inventory

---

## 📝 Notas

- Este repositorio será usado para:
  - Versionado de código
  - Colaboración con otros investigadores
  - Reproducibilidad de análisis
  - Citación científica en artículos

- **No olvides hacer pull antes de hacer nuevos cambios:**
  ```bash
  git pull origin main
  ```

---

**¿Preguntas?** Revisa la documentación en README.md o SISTEMA_COMPLETO_SKILLS_FORESTALES.md
