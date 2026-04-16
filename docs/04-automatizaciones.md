# Automatizaciones (35 BPTs decodificados)

## Pipeline 24 — Templates por etapa

| Template ID | Etapa | Propósito |
|-------------|-------|-----------|
| 170 | POR ASIGNAR | Asignación NicForce vs NicPreu por SOURCE_ID + mensaje canal |
| 1240 | REG BOT INC | Webhook bot + reasignación |
| 1242 | REG BOT COMP | Bot completo |
| 624 | ASIGNADO | Mensaje chat + modifica TITLE |
| 112 | CONTACTAR | ChatApp follow-up + pausa |
| 206 | SIN RESPUESTA | Follow-up programado |
| 118 | EVALUACIÓN | Seguimiento |
| 312 | INTERESADO | Envío info detallada |
| 1244 | SE DIO INFO | Recordatorio seguimiento |
| 114 | CITA | Confirmación + recordatorio |
| 1246 | NO ASISTIÓ CITA | Re-agendar automático |
| 554 | OBJECIONES | Argumentario |
| 556 | INSCRIBIR | Proceso inscripción |
| 1046 | PRÓXIMA COMPRA | Follow-up próximo ciclo |
| 120 | FACTURA FINAL | Emisión factura |
| 122 | CERRADO GANADO | Email + **copia deal a Pipeline 40** (C40:NEW) |
| 1304 | SIMULADORES | Bot NICBOT usa este (valor $20) |

## Etapas SIN automatización

- Nombre
- FB/IG (FACEBOOK O INSTAGRAM)
- Cerrado Perdido
- Analizar Falla

## Patrón dominante: round-robin por comercial

Todas las etapas tienen 6 ramas paralelas con condición `ASSIGNED_BY_ID`:
- Delia (50436)
- Narcisa (98)
- David (252)
- Carolina (54666)
- Michelle (40724)
- **Domenica (54650)** ← **QUITAR, ya no trabaja**

## Pipeline 40 — Templates

| Template ID | Etapa | Integración |
|-------------|-------|-------------|
| 264 | Ingreso | — |
| 282 | Creación Contrato | Make.com → crea usuario Moodle |
| 1064 | Envío Facturación | APPNIC webhook |
| 1070 | Revisar | APPNIC webhook |
| 1014 | Generar | **Silver ERP** → plan suscripción |
| 506/574/576/508/578 | 1ra-5ta cuota | ChatApp → template message cobro |
| 1016 | Totalidad | — |
| 1028 | Totalidad sin ID | — |
| 1058 | Vencido | ChatApp recordatorio |
| 900 | Desertores | Make.com → elimina Moodle |
| 276 | Cerrado Perdido | Make.com → elimina Moodle |
| 278 | Analizar Falla | — |
| 1066 | Envío asistencia | — |
| 1352 | Grupos | — |
| 1198 | Desactivar | — |

## Integraciones activas (no romper)

- **Silver ERP**: etapa Generar envía plan suscripción, Silver mueve cuotas en Bitrix
- **Make.com**: Creación contrato crea usuario Moodle; Desertores/Perdido lo elimina
- **ChatApp (WACA)**: cuotas envían template message de cobro; Vencido envía recordatorio
- **APPNIC**: webhooks en Facturación y Revisar

## Tareas de limpieza pendientes

- [ ] Quitar a **Domenica** de las 16 ramas round-robin del P24
- [ ] Limpiar opciones de "Ciudad de ingreso" (tiene nombres de asesores mezclados)
- [ ] Reconfigurar round-robin actualizado (definir % de carga por vendedor)
- [ ] Revisar template 1304 — por qué siempre pone OPPORTUNITY=$20
