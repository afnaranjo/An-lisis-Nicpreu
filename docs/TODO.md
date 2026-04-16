# TODO — Estado del Proyecto

Última actualización: 16 abril 2026 (sesión claude.ai)

## En progreso

- [ ] Enriquecer 1,203 deals abiertos + Analizar Falla con actividad real
  - Hecho: 50/1,203 en sesión claude.ai
  - Siguiente: correr `python scripts/enrich_parallel.py` (reanuda automáticamente)
  - Versión mejorada ahora incluye: llamadas + chat + timeline comments + tareas

## Pendiente inmediato (Prioridad 1)

- [ ] Fase 1: Clasificar Próxima Compra (205 deals)
  - Base: 73 zombies Michelle ya confirmados como basura
  - Siguiente: verificar 132 restantes con nuevo enriquecedor
- [ ] Fase 2: Revisar Analizar Falla (166 deals)
  - David tiene 150 de 166 — entender su patrón
- [ ] Fase 3: Sin Respuesta (343 deals)
  - Delia tiene 190 — filtrar por próxima cohorte antes de cerrar
- [ ] Fase 4: Cerrados perdidos 90 días (4,835)
  - Recuperar solo los que muestren interés real no resuelto

## Pendiente medio plazo

- [ ] Reestructurar etapas P24 de 20 a 13
- [ ] Migrar deals abiertos a estructura nueva
- [ ] Mejorar bot NICBOT (escribir datos en campos nuevos)
- [ ] Cierre automático >60d en etapas tempranas
- [ ] Limpiar automatizaciones (quitar Domenica)
- [ ] Organizar Pipeline 40 con misma lógica

## Pendiente largo plazo

- [ ] Permisos CRM y estructura empresa (departamentos desactualizados)
- [ ] Desactivar/investigar blasts de marketing "Tu ex te dejó en visto"
- [ ] Dashboard web en EC2 con IA (Prioridad 8)
  - Datos en tiempo real
  - Panel admin + jefa de ventas
  - Precios editables que el bot lea dinámicamente
  - Reportes diarios generados por IA

## Completado

- [x] Diagnóstico inicial: 27,846 deals P24 + 2,793 P40
- [x] Cerrados 1,696 zombies >120 días
- [x] Campo UF_CRM_MOTIVO_CIERRE_V2 creado (12 opciones)
- [x] Campos nuevos creados: Estado Académico, Temperatura, Intentos Contacto, Intentos Agotados
- [x] Vista P24 limpia (14 campos activos + 5 históricos)
- [x] Timezone corregido a America/Guayaquil
- [x] 35 automatizaciones decodificadas
- [x] Bot NICBOT analizado (flujo completo)
- [x] OAuth configurado con acceso total
- [x] Entregable Excel + PDF ejecutivo generado
- [x] Confirmado: 73 zombies Michelle en PC son basura 100% (blast sin respuesta)
- [x] Migración a Claude Code (setup)
