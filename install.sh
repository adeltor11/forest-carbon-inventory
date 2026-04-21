#!/bin/bash

# Forest Carbon Inventory Skills - Script de Instalación
# Instala todas las skills en Claude Code/Chat

set -e

echo "🌳 Forest Carbon Inventory - Instalador de Skills"
echo "=================================================="
echo ""

# Detectar sistema operativo
OS="$(uname -s)"
case "$OS" in
    Darwin*)
        SKILLS_DIR="$HOME/.claude/skills"
        ;;
    Linux*)
        SKILLS_DIR="$HOME/.claude/skills"
        ;;
    MINGW*|MSYS*|CYGWIN*)
        SKILLS_DIR="$APPDATA/Claude/skills"
        ;;
    *)
        echo "⚠️ Sistema operativo no reconocido"
        echo "Instalación manual requerida"
        exit 1
        ;;
esac

echo "📍 Sistema detectado: $OS"
echo "📁 Directorio de skills: $SKILLS_DIR"
echo ""

# Crear directorio si no existe
if [ ! -d "$SKILLS_DIR" ]; then
    echo "📦 Creando directorio de skills..."
    mkdir -p "$SKILLS_DIR"
fi

# Instalación de skills
echo "🔧 Instalando skills..."
echo ""

SKILLS=("inventory-forestry-carbon" "forest-change-detection" "articulos-cientificos-latex")

for skill in "${SKILLS[@]}"; do
    if [ -d "$skill" ]; then
        echo "  ✓ Instalando $skill..."
        cp -r "$skill" "$SKILLS_DIR/"
        echo "    ✅ $skill instalada correctamente"
    else
        echo "  ⚠️ $skill no encontrada (saltando)"
    fi
done

echo ""
echo "📦 Instalando dependencias Python..."

# Verificar si Python está disponible
if command -v python3 &> /dev/null; then
    PYTHON="python3"
elif command -v python &> /dev/null; then
    PYTHON="python"
else
    echo "⚠️ Python no encontrado"
    echo "Por favor, instala Python 3.9+ y ejecuta:"
    echo "  pip install -r requirements.txt"
    echo ""
fi

if [ ! -z "$PYTHON" ]; then
    echo "  Usando: $PYTHON"

    # Preguntar si instalar dependencias
    read -p "¿Instalar dependencias Python? (s/n) " -n 1 -r
    echo
    if [[ $REPLY =~ ^[Ss]$ ]]; then
        $PYTHON -m pip install -q -r requirements.txt 2>/dev/null || {
            echo "  ⚠️ Algunas dependencias no pudieron instalarse"
            echo "  Intenta: pip install -r requirements.txt"
        }
        echo "  ✅ Dependencias instaladas"
    fi
fi

echo ""
echo "=================================================="
echo "✅ ¡Instalación completada!"
echo "=================================================="
echo ""
echo "📝 Próximos pasos:"
echo "  1. Reinicia Claude Code"
echo "  2. Las skills estarán disponibles automáticamente"
echo "  3. Usa cualquiera de estas palabras clave:"
echo "     - 'carbono' o 'biomasa' → inventory-forestry-carbon"
echo "     - 'deforestación' o 'cambios' → forest-change-detection"
echo "     - 'artículo científico' o 'LaTeX' → articulos-cientificos-latex"
echo ""
echo "📚 Documentación:"
echo "  - Lee SISTEMA_COMPLETO_SKILLS_FORESTALES.md"
echo "  - Consulta cada SKILL.md para detalles"
echo ""
echo "🎯 ¿Necesitas ayuda? Ver:"
echo "  - INSTALACION_Y_USO_RAPIDO.md"
echo "  - GUIA_RAPIDA.md"
echo ""
