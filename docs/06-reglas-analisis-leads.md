# Reglas de Análisis de Leads

Árbol de decisión para clasificar y reubicar cada deal.

## Definición: ¿Es un "lead real"?

Un deal es **lead real** si cumple AL MENOS UNA de:

1. ≥1 llamada efectiva (`CALL_DURATION >= 30s`)
2. ≥1 mensaje de chat con `authorId < 0` (cliente respondió)
3. ≥1 comentario de timeline del asesor con evidencia concreta de contacto (ej: "habló conmigo", "va a venir el lunes", "dijo que sí")

Si NO cumple ninguna → **basura** (solo blast sin respuesta).

## Decisión por tipo

### LEADS REALES

Clasificar por señales de intención:

```
¿El cliente mencionó futuro?
  Sí (keywords: "junio", "agosto", "próximo ciclo", "cuando termine colegio", etc.)
    → Mover a PRÓXIMA COMPRA con nota de contexto
    → Asignar fecha tentativa en UF_CRM_PROXIMO_SEGUIMIENTO
    → Temperatura: Tibio
  
  No, pero preguntó info/precio/horarios
    → Mover a INTERESADO o SE DIO INFO según contenido
    → Si >3 intentos sin decisión: OBJECIONES
    → Temperatura: Caliente
  
  No mencionó futuro, conversación trivial/abandonada
    → Última actividad <45 días: mantener en etapa actual
    → Última actividad 45-90 días: INTENTOS_AGOTADOS=Sí, Temperatura: Frío
    → Última actividad >90 días: cerrado perdido, motivo "No decidió"
```

### BASURA (solo blast sin respuesta)

```
¿Antigüedad del deal?
  <30 días: mantener 1 intento más antes de cerrar
  30-60 días: cerrado perdido, motivo "No respondió a contacto inicial"
  >60 días: cerrado perdido directo, mismo motivo
```

## Excepciones obligatorias (NO cerrar nunca)

1. **Chicos de colegio que van a dar examen en junio 2026** — aunque no respondan ahora, mantener en seguimiento hasta mayo
2. **Graduados que mencionaron "cuando termine" o "me graduo"** — el examen graduados es en febrero, su ciclo de decisión es largo
3. **Deals con OPPORTUNITY > $400** — son de sedes Latacunga ($490); revisar uno por uno antes de cerrar
4. **Deals con actividad de Alex (ID:46892) o Robinson (ID:12)** — probablemente casos VIP

## Decisión por etapa actual

### POR ASIGNAR (5 deals)
Revisar individualmente — son recientes, probablemente pendiente de asignación.

### REG BOT INC/COMP (0 deals)
Eliminar etapa (bot ya no las usa).

### Nombre (16 deals de Michelle)
Son todos del 1 abril 2026. Probable lote manual. Revisar caso por caso.

### ASIGNADO (65 deals)
81% <30 días. Mantener. Aplicar cierre automático si pasan >45 días sin actividad.

### CONTACTAR (102 deals)
72% >30 días. Aplicar árbol de decisión. Los <30d con actividad mantener.

### SIN RESPUESTA (343 deals)
**La zona más delicada**. Delia tiene 190.
- Los >60 días sin actividad → cerrar (a menos que apliquen excepciones)
- **ESPECIAL**: identificar los de colegio que aplican a junio 2026 → preservar
- Revisar transcripción de llamadas grabadas para los 142 >60d

### EVALUACIÓN / INTERESADO / SE DIO INFO (215 deals)
Pipeline "caliente" con $67K. 62-91% son <30d. Preservar. Solo cerrar los >90d sin movimiento.

### CITA (50 deals)
100% <30 días. Preservar todos. Verificar que tengan fecha agendada real.

### NO ASISTIO (1 deal)
Revisar individual.

### OBJECIONES (15 deals)
Pipeline cercano al cierre. Revisar individualmente si hay actividad reciente.

### INSCRIBIR (20 deals)
100% <30 días. Preservar. Son los más cercanos a ganar.

### PRÓXIMA COMPRA (205 deals)
- **73 zombies de Michelle**: cerrar todos (confirmado basura)
- **101 blast sin respuesta** de otros vendedores: cerrar
- **31 sin_sesiones**: verificar si tienen llamadas efectivas antes de decidir
- Los restantes con conversación real: mantener con fecha tentativa

### ANALIZAR FALLA (166 deals)
**David tiene 150**. Revisar caso por caso:
- Con conversación real → reubicar a etapa correspondiente
- Sin actividad → cerrar con motivo adecuado
- Duplicados → eliminar uno

## Cerrados perdidos 90 días — criterios de recuperación

Solo recuperar si cumple TODOS:

1. Última conversación mostró interés real (preguntó precio, pidió info detallada, acordó cita)
2. Cierre fue por motivo recuperable ("no contestó", "no decidió", "fecha pasó") — NO por "no le interesa", "sin dinero", "estudia en otro lado"
3. Aplica a cohorte actual o próxima:
   - Graduado → examen feb 2027 (inscripción agosto-enero)
   - Colegio → examen junio 2026 (inscripción activa)
4. No marca de spam/duplicado/número erróneo

Si recupera → **PRÓXIMA COMPRA** con nota de contexto, asignado al vendedor original.

## Campos a llenar en cada decisión

Al mover un deal, actualizar:
- `UF_CRM_MOTIVO_CIERRE_V2` (si se cierra)
- `UF_CRM_ESTADO_ACADEMICO` (si se identifica)
- `UF_CRM_TEMPERATURA_LEAD` (Frío/Tibio/Caliente/Muy caliente)
- `UF_CRM_INTENTOS_CONTACTO` (1/2/3/Más de 3)
- `UF_CRM_INTENTOS_AGOTADOS` (Sí/No)
- `COMMENTS` → agregar nota con razón de la decisión

## Criterio de ejecución

Cambios de hasta **20 deals a la vez** → Claude ejecuta directo con reglas acordadas.
Cambios masivos (>20) → mostrar muestra de 10 deals a Alex y pedir OK.
Siempre guardar log de cambios en `analisis/log_YYYY-MM-DD.json`.
