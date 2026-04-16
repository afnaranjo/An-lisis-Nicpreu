# Proyecto NicPreu / NicForce — Limpieza y Reestructuración Bitrix24

## Contexto del negocio

Corp Fourier es un holding en Latacunga, Ecuador. Trabajamos **solo** en dos marcas:

- **NicPreu**: preuniversitario. Prepara para admisión universitaria en Ecuador. Sedes Latacunga $490, Ambato $250, Online $89. Simuladores $20. Separación de cupo $10. Calendario: inscripción sept-enero → cohorte graduados examen feb → cohorte colegio examen junio.
- **NicForce**: preparación para escuelas militares/policiales. Precios variables, a veces mensualizado. Fechas dependen de cada escuela.

**NO TOCAR** estas marcas ni sus pipelines: Autonic, Holdnic, Algorithmics, Orientación Vocacional, UMA, Psicología.

El usuario es **Alex Naranjo** (ID:46892), Gerente General.

## Equipo comercial

- Alex Naranjo (46892) — Gerente General
- Wendalhina Liger (4) — Administradora Principal
- Robinson Chicaiza (12) — Director Académico General + Socio
- **Delia Ayala (50436)** — Jefa Ventas NicPreu (Latacunga)
- **Narcisa Guiarlec (98)** — Vendedora NicPreu (Latacunga) — 51% carga histórica, 12.7% conv
- **David Naranjo (252)** — Vendedor Ambato + Algorithmics — 21.4% conv (mejor)
- **Carolina Nuñez (54666)** — Ventas + Admin Algorithmics Ambato
- **Michelle Mera (40724)** — Admin y Ventas NicForce — 7% conv (peor)
- Domenica (54650) — **YA NO TRABAJA** pero sigue en automatizaciones

## Reglas críticas (INMUTABLES)

1. **NO BORRAR DATOS** — solo mover, cerrar, etiquetar
2. **NO TOCAR** pipelines de otras empresas del holding
3. **NO ejecutar cambios masivos sin aprobación explícita de Alex**
4. Los campos P24 son **compartidos** entre todas las empresas — cuidado al modificar
5. Silver ERP tiene integración activa con P40 — no romper webhooks
6. Make.com crea/elimina usuarios Moodle — no romper
7. El bot NICBOT usa 3 webhooks propios distintos del OAuth
8. Decisiones **basadas en datos, no en intuición**
9. Cada cambio debe ser profesional y pensado
10. **Chicos que recién van a ser clientes del próximo periodo NO se cierran** aunque estén en Sin Respuesta

## Pipelines que SÍ tocamos

- **Cat 24**: NicPreu-NicForce captación compartida
- **Cat 40**: Lista estudiantes NicPreu
- **Cat 56**: Lista estudiantes NicForce
- Cat 50, 22, 82: menores, consultar antes

## Arquitectura del repo

```
/CLAUDE.md                    # Este archivo (contexto permanente)
/docs/
  01-datos-conexion.md        # Webhooks, OAuth, tokens
  02-pipeline-24-estructura.md # Etapas actuales + campos
  03-bot-nicbot.md            # Análisis completo del bot
  04-automatizaciones.md      # 35 BPTs decodificadas
  05-aprendizajes-abril-2026.md # Hallazgos críticos sesión abril
  06-reglas-analisis-leads.md # Criterios de decisión para leads
/scripts/
  bitrix_api.py               # Helper OAuth + webhook
  refresh_token.py            # Renueva access_token
  enrich_parallel.py          # Enriquece deals con actividad
  descarga_maestra.py         # Descarga inicial de deals
/analisis/                    # Datos procesados (JSON)
  maestro.json                # Descarga completa
  enriched_all.json           # Deals con actividad real
/oauth_tokens.json            # Tokens OAuth (NO commitear)
```

## Flujo de trabajo estándar

1. **Primer paso siempre**: `python scripts/refresh_token.py` — renovar access_token
2. **Antes de leer**: consultar el archivo relevante en `docs/`
3. **Antes de escribir datos en Bitrix**: pedir confirmación a Alex con muestra
4. **Después de cambios**: guardar decisión tomada en `docs/05-aprendizajes-...md`
5. **Al terminar sesión**: actualizar `docs/TODO.md` con estado

## Cómo tomar decisiones sobre leads

Ver `@docs/06-reglas-analisis-leads.md` para el árbol de decisión completo.

Principio base: un deal solo se considera **"lead real"** si cumple AL MENOS UNA de:
- Tiene ≥1 llamada efectiva (duración ≥30 segundos)
- Tiene ≥1 mensaje de chat con `authorId < 0` (respuesta del cliente)
- Tiene comentario de timeline del asesor indicando contacto real

Si solo hay blast de marketing sin respuesta, es **basura** — cerrar.

## Pendientes en orden de prioridad

- [ ] Completar enriquecimiento de 1,203 deals abiertos + Analizar Falla (50/1203 hecho)
- [ ] Clasificar Próxima Compra (205 deals) por señales reales
- [ ] Revisar Analizar Falla (166 deals, David tiene 150 → patrón a entender)
- [ ] Revisar Sin Respuesta (343 deals, especial cuidado con próxima cohorte)
- [ ] Analizar cerrados perdidos últimos 90 días (4,835) para recuperación
- [ ] Reestructurar etapas P24: de 20 a 13 etapas
- [ ] Migrar deals abiertos a etapas nuevas
- [ ] Mejorar bot NICBOT (escribir datos en campos nuevos)
- [ ] Cierre automático >60 días en etapas tempranas
- [ ] Limpiar automatizaciones (quitar Domenica)
- [ ] Organizar Pipeline 40 con misma lógica
- [ ] Permisos CRM y estructura empresa
- [ ] Dashboard web EC2 con IA

## Convenciones de código

- Python 3.11+ con requests
- Todos los scripts con `try/except` y persistencia incremental (guardar cada 50 items)
- Paralelización con `ThreadPoolExecutor(max_workers=8)` para llamadas a Bitrix
- Timestamps siempre en America/Guayaquil
- Logs en español, código en inglés
- No comentarios excesivos — el código debe ser autoexplicativo
- NO crear archivos nuevos sin necesidad — preferir editar existentes

## Cosas que Claude NO debe hacer

- No asumir que el refresh_token previo sigue vivo — siempre ejecutar `refresh_token.py` primero
- No hacer cambios masivos (>20 deals) sin mostrar muestra y pedir OK
- No escribir en campos de otras empresas
- No recomendar soluciones genéricas — este negocio tiene particularidades (cohortes por fecha, bot en WACA no Wazzup, ERP Silver integrado)
- No inventar IDs de usuarios, pipelines, campos — siempre verificar primero
- No usar `crm.automation.list` — devuelve ERROR_METHOD_NOT_FOUND en este plan
- No asumir que `>STAGE_SEMANTIC_ID: 'P'` filtra abiertos — usar `STAGE_SEMANTIC_ID: 'P'` (filtro exacto)
