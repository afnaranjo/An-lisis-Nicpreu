# Aprendizajes de la Sesión Abril 2026

## Hallazgos críticos

### 1. Los 73 zombies de Michelle en PRÓXIMA COMPRA son basura 100%

Análisis completo de los 73 deals >45d sin contacto de Michelle en PC:
- **0** clientes con mensaje mencionando interés futuro
- **0** clientes con cualquier tipo de respuesta
- **73/73** son solo blast de marketing automático del 27 enero 2026
- Cero llamadas efectivas (≥30s)
- Ticket promedio: $130

**Decisión**: Cerrar todos con motivo "No respondió a contacto inicial".

### 2. El problema no es Michelle, es un flujo de marketing automático

Los 132 PC restantes (no-Michelle) también son en su mayoría blasts sin respuesta:
- 101 → solo_marketing_blast (cliente nunca respondió en chat)
- 31 → sin_sesiones de chat

Hay que **desactivar o investigar** el flujo que envía mensajes tipo "Tu ex te dejó en visto" porque está creando deals fantasma.

### 3. Próxima Compra no está totalmente muerta

Narcisa sí llama activamente leads en PC (hasta las 22:00-23:00). Tiene 44 deals ahí, de los cuales:
- Una porción con llamadas efectivas reales (hay que verificar cuántos)
- Algunos con conversación real en chat

**Regla confirmada**: NO cerrar masivamente Próxima Compra — filtrar por evidencia real primero.

### 4. Analizar Falla es la carpeta personal de David

David tiene 150 de 166 deals en Analizar Falla (90%). Es su limbo cuando no sabe qué hacer con el deal. Requiere análisis caso-por-caso antes de decidir si:
- Son leads reales mal clasificados → mover a etapa correcta
- Son basura → cerrar
- Requieren intervención de Alex/jefa

### 5. El filtro STAGE_SEMANTIC_ID

`>STAGE_SEMANTIC_ID: 'P'` trae **también** los ganados (semantic 'S'). Usar `STAGE_SEMANTIC_ID: 'P'` (filtro exacto) para solo abiertos.

### 6. Sesiones IMOPENLINES y el authorId

- `authorId: null` → mensaje de sistema o template automático
- `authorId < 0` → **cliente** (número negativo = usuario externo)
- `authorId > 0` → asesor interno

Para medir "respuesta real del cliente" buscar mensajes con `authorId < 0`.

### 7. Llamadas efectivas

Filtrar `CALL_DURATION >= 30` para diferenciar contacto real vs colgadas/no-contestaron. Debajo de 30s es ruido.

### 8. Calendario del negocio (confirmar con Alex)

- **Abril 2026**: cohorte graduados que tomó examen feb ya cerró
- **Junio 2026**: examen colegios → leads de colegios DEBEN estar en seguimiento activo
- **Agosto-enero 2026-2027**: inscripción para cohorte graduados examen feb 2027
- Los chicos en "Sin Respuesta" que son de colegio y aplican a junio son los **más valiosos** — NO cerrar

## Métricas confirmadas

| Métrica | Valor |
|---------|-------|
| Deals abiertos P24 (post-limpieza 1,696 zombies) | 1,037 |
| Deals en Analizar Falla | 166 |
| Cerrados perdidos últimos 90d | 4,835 |
| Cerrados ganados 2026 | 401 |
| Revenue 2026 | $126,037 |
| Ticket promedio 2026 | $316 |
| Tickets por vendedor | Narcisa 162, Delia 143, David 48, Michelle 35, Carolina 13 |

## Performance de ventas 2026

- **Mejor**: Narcisa (162 tickets). David es el mejor en conversión histórica (21.4%) pero vende menos volumen.
- **Peor**: Michelle (7% conv histórica, 35 tickets 2026). Caso aparte porque solo vende NicForce.

## Decisiones ya ejecutadas (no rehacer)

- 1,696 zombies >120 días cerrados con motivo "Limpieza masiva"
- 2 deals de Delia protegidos (ID:124872 y 126910, $680 y $580)
- Campos nuevos creados (ver docs/02)
- Vista P24 limpia aplicada
- Zona horaria corregida: 10 usuarios → America/Guayaquil
