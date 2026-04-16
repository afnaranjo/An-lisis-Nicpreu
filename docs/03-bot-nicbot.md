# Bot NICBOT — Análisis Completo

## Identidad

- **Plataforma**: ChatApp (WACA - WhatsApp Cloud API)
- **Archivo fuente**: NICBOT.json (38 nodos, 41 edges)
- **Canal activo**: `34|ANK_CHATS_APP24_CA_WHATS_APP` (solo NicPreu WhatsApp)
- **NO activo en NicForce** (Wazzup no tiene ChatApp)

## Flujo operativo

```
START
  → element_search (busca deal por teléfono)
  → voice_analyzer
  → GPT-1 CLASIFICADOR (1=venta, 2=soporte)
  → Si venta: GPT-2 NEGOCIADOR (system prompt 19K chars)
  → Loop conversacional con reintentos por inactividad (60min, 10h, 40h)
  → Parsea output:
     - COMPLETADO|nombre|modalidad|acción|nivel|score
     - SIMULADORES_UTA/UCE/UNACH|nombre|apellido|cédula|correo
  → crm.deal.update + bizproc.workflow.start (template 1304)
```

## System prompt del negociador (puntos clave)

- **Precios**: Latacunga $490, Ambato $250, Online $89, Simuladores $20
- Detección graduado/colegio (paso D1)
- Sorteo como gancho de urgencia
- Separación de cupo $10
- Manejo de objeciones (precio, "voy a pensar", "tengo que consultar")
- Invitación a visitar sede

## Problemas identificados del bot

1. **NO escribe nivel** (graduado/colegio) en Bitrix → campo `UF_CRM_ESTADO_ACADEMICO` creado pero no se llena
2. **NO escribe score** en Bitrix → campo `UF_CRM_TEMPERATURA_LEAD` creado pero no se llena
3. **NO cambia etapa** del deal según avance de conversación
4. **OPPORTUNITY siempre $20** (template 1304 es de simuladores, no de curso)
5. **No hay escalación a humano** cuando GPT falla
6. **Bug de timeout**: 57,600 HORAS en lugar de segundos (¡6.5 años!)
7. **Tres webhooks distintos** que pueden romperse independientemente

## Mejoras pendientes

- [ ] Escribir temperatura/score en `UF_CRM_TEMPERATURA_LEAD`
- [ ] Escribir estado académico en `UF_CRM_ESTADO_ACADEMICO`
- [ ] Escribir monto real ($89/$250/$490) en OPPORTUNITY según modalidad detectada
- [ ] Cambiar etapa automáticamente según avance de conversación (ASIGNADO → EVALUACIÓN → INTERESADO)
- [ ] Agregar escalación a humano cuando GPT devuelve error o score<3
- [ ] Corregir timeout a unidad correcta (segundos)
- [ ] Incrementar contador `UF_CRM_INTENTOS_CONTACTO` en cada loop
- [ ] Marcar `UF_CRM_INTENTOS_AGOTADOS = Sí` tras el último reintento

## Hallazgo crítico (abril 2026)

Existe un flujo **paralelo al bot** que envía **blast de marketing masivo** por el mismo canal `34|ANK_CHATS_APP24_CA_WHATS_APP`. Mensajes tipo:

> "*Tu ex te dejó en visto*… y tú te quedaste ahí, viendo la pantalla, como si el mundo se hubiera pausado. Esa noche pensaste: '*¿y si la U también me deja fuera?*' 😶‍💨"

Estos blasts generan sesiones IMOPENLINES automáticas asignadas a Michelle. **El 100% de la PRÓXIMA COMPRA de Michelle son deals generados por estos blasts sin respuesta del cliente** — son basura que está inflando el pipeline artificialmente.

Investigar antes de ejecutar cierre masivo: ¿quién programa estos blasts? ¿es parte del bot o un flujo externo (Make.com/n8n)?

## Webhooks del bot (NO tocar sin coordinar con equipo técnico)

- `y4vlx7iifs9zj7cb` → lectura Bitrix
- `paankkjwz58u41yh` → escritura Bitrix
- `ifmnqg54bfisjl3w` → start workflow template 1304
