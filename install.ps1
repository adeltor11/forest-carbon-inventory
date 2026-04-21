# Forest Carbon Inventory Skills - Script de Instalación para Windows PowerShell
# Instala todas las skills en Claude Code/Chat

Write-Host "🌳 Forest Carbon Inventory - Instalador de Skills (Windows)" -ForegroundColor Green
Write-Host "=============================================================" -ForegroundColor Green
Write-Host ""

# Detectar ruta de Claude
$SkillsDir = if ($env:APPDATA) {
    Join-Path $env:APPDATA "Claude\skills"
} else {
    Join-Path $env:HOME ".claude\skills"
}

Write-Host "📍 Sistema: Windows" -ForegroundColor Cyan
Write-Host "📁 Directorio de skills: $SkillsDir" -ForegroundColor Cyan
Write-Host ""

# Crear directorio si no existe
if (!(Test-Path $SkillsDir)) {
    Write-Host "📦 Creando directorio de skills..."
    New-Item -ItemType Directory -Force -Path $SkillsDir | Out-Null
}

# Instalación de skills
Write-Host "🔧 Instalando skills..." -ForegroundColor Yellow
Write-Host ""

$Skills = @("inventory-forestry-carbon", "forest-change-detection", "articulos-cientificos-latex")

foreach ($skill in $Skills) {
    if (Test-Path $skill) {
        Write-Host "  ✓ Instalando $skill..." -ForegroundColor Cyan
        Copy-Item -Path $skill -Destination $SkillsDir -Recurse -Force
        Write-Host "    ✅ $skill instalada correctamente" -ForegroundColor Green
    } else {
        Write-Host "  ⚠️ $skill no encontrada (saltando)" -ForegroundColor Yellow
    }
}

Write-Host ""
Write-Host "📦 Instalando dependencias Python..." -ForegroundColor Yellow

# Verificar si Python está disponible
$Python = if (Get-Command python3 -ErrorAction SilentlyContinue) {
    "python3"
} elseif (Get-Command python -ErrorAction SilentlyContinue) {
    "python"
} else {
    $null
}

if ($Python) {
    Write-Host "  Usando: $Python" -ForegroundColor Cyan

    # Preguntar si instalar dependencias
    $Install = Read-Host "¿Instalar dependencias Python? (s/n)"

    if ($Install -eq "s" -or $Install -eq "S") {
        Write-Host "  Instalando dependencias..." -ForegroundColor Yellow
        & $Python -m pip install -q -r requirements.txt 2>$null
        if ($LASTEXITCODE -eq 0) {
            Write-Host "  ✅ Dependencias instaladas" -ForegroundColor Green
        } else {
            Write-Host "  ⚠️ Algunas dependencias no pudieron instalarse" -ForegroundColor Yellow
            Write-Host "  Intenta: pip install -r requirements.txt"
        }
    }
} else {
    Write-Host "  ⚠️ Python no encontrado" -ForegroundColor Yellow
    Write-Host "  Por favor, instala Python 3.9+ y ejecuta:" -ForegroundColor Yellow
    Write-Host "    pip install -r requirements.txt" -ForegroundColor Yellow
}

Write-Host ""
Write-Host "=============================================================" -ForegroundColor Green
Write-Host "✅ ¡Instalación completada!" -ForegroundColor Green
Write-Host "=============================================================" -ForegroundColor Green
Write-Host ""

Write-Host "📝 Próximos pasos:" -ForegroundColor Cyan
Write-Host "  1. Reinicia Claude Code" -ForegroundColor White
Write-Host "  2. Las skills estarán disponibles automáticamente" -ForegroundColor White
Write-Host "  3. Usa cualquiera de estas palabras clave:" -ForegroundColor White
Write-Host "     - 'carbono' o 'biomasa' → inventory-forestry-carbon" -ForegroundColor Gray
Write-Host "     - 'deforestación' o 'cambios' → forest-change-detection" -ForegroundColor Gray
Write-Host "     - 'artículo científico' o 'LaTeX' → articulos-cientificos-latex" -ForegroundColor Gray
Write-Host ""

Write-Host "📚 Documentación:" -ForegroundColor Cyan
Write-Host "  - Lee SISTEMA_COMPLETO_SKILLS_FORESTALES.md" -ForegroundColor White
Write-Host "  - Consulta cada SKILL.md para detalles" -ForegroundColor White
Write-Host ""

Write-Host "🎯 ¿Necesitas ayuda? Ver:" -ForegroundColor Cyan
Write-Host "  - INSTALACION_Y_USO_RAPIDO.md" -ForegroundColor White
Write-Host "  - GUIA_RAPIDA.md" -ForegroundColor White
Write-Host ""
