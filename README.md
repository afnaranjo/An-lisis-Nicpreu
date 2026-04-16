# NicPreu Bitrix24 — Limpieza y Reestructuración

Proyecto para auditar, reestructurar y optimizar el CRM Bitrix24 de Corp Fourier (NicPreu/NicForce).

## Setup inicial

### 1. Requisitos

- Python 3.11+
- Claude Code: `npm install -g @anthropic-ai/claude-code`
- Cuenta Anthropic con créditos

### 2. Instalar dependencias

```bash
pip install requests
```

### 3. Crear oauth_tokens.json

Si es la primera vez:

1. Abrir en incógnito:
   ```
   https://nicpreu.bitrix24.es/oauth/authorize/?client_id=local.69e035dec705c1.24830168&response_type=code&redirect_uri=https://httpbin.org/get
   ```
2. Copiar el `code` de la URL de httpbin (expira en ~30s).
3. Ejecutar inmediatamente:
   ```bash
   python scripts/exchange_code.py <CODE>
   ```

### 4. Iniciar Claude Code

```bash
cd /ruta/al/proyecto
claude
```

Claude leerá automáticamente `CLAUDE.md` y tendrá todo el contexto.

## Comandos típicos

```bash
# Renovar token (al iniciar cada sesión)
python scripts/refresh_token.py

# Descargar deals frescos
python scripts/descarga_maestra.py

# Enriquecer con actividad real (resume si se corta)
python scripts/enrich_parallel.py
```

## Estructura del proyecto

```
CLAUDE.md              # Contexto permanente que Claude lee al iniciar
docs/                  # Documentación detallada (se carga bajo demanda)
  01-datos-conexion.md
  02-pipeline-24-estructura.md
  03-bot-nicbot.md
  04-automatizaciones.md
  05-aprendizajes-abril-2026.md
  06-reglas-analisis-leads.md
  TODO.md
scripts/               # Código ejecutable
  refresh_token.py
  exchange_code.py
  bitrix_api.py
  descarga_maestra.py
  enrich_parallel.py
analisis/              # Datos procesados (gitignored)
oauth_tokens.json      # Tokens OAuth (gitignored)
.gitignore
```

## Flujo de trabajo recomendado

1. Al inicio de cada sesión: `python scripts/refresh_token.py`
2. Le decís a Claude Code qué querés hacer (ej: "sigamos con Fase 2, Analizar Falla")
3. Claude lee `CLAUDE.md` + el archivo `docs/` relevante
4. Ejecuta análisis o cambios, guardando logs en `analisis/`
5. Al terminar, actualiza `docs/TODO.md` con el estado

## Reglas críticas

Están en `CLAUDE.md`. Las principales:

- **NO borrar datos** — solo mover, cerrar, etiquetar
- **NO tocar** pipelines de otras empresas del holding
- Cambios >20 deals requieren aprobación explícita
- Decisiones basadas en datos, no en intuición
- Chicos de próxima cohorte NO se cierran
