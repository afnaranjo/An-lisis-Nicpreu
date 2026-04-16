# Pipeline 24 — Estructura Actual y Campos

## 20 Etapas actuales

| ID Stage | Sort | Nombre | Estado |
|----------|------|--------|--------|
| C24:UC_Q35NXI | 10 | POR ASIGNAR | Activa (5 deals) |
| C24:UC_4XJAJT | 20 | REGISTRO BOT INCOMPLETO | Vacía (bot ya no la usa) |
| C24:UC_V96427 | 30 | Nombre | 16 deals Michelle (1 abril) |
| C24:UC_F2HX34 | 40 | REGISTRO BOT COMPLETO | Vacía |
| C24:UC_ZBTBY5 | 50 | ASIGNADO | 65 deals |
| C24:NEW | 60 | CONTACTAR | 102 deals |
| C24:UC_R5HSAU | 70 | SIN RESPUESTA | 343 deals |
| C24:EXECUTING | 80 | EVALUACIÓN DEL CLIENTE | 66 deals |
| C24:UC_FLYPM3 | 90 | INTERESADO | 70 deals |
| C24:UC_ZNNC20 | 100 | SE DIO TODA LA INFORMACIÓN | 79 deals |
| C24:PREPARATION | 110 | CITA | 50 deals |
| C24:UC_8VJKKI | 120 | NO ASISTIO A LA CITA | 1 deal |
| C24:UC_06GZFK | 130 | TRABAJANDO CON OBJECIONES | 15 deals |
| C24:UC_JEI6IV | 140 | INSCRIBIR | 20 deals |
| C24:UC_S7YTJ8 | 150 | PROXIMA COMPRA | 205 deals |
| C24:FINAL_INVOICE | 160 | FACTURA FINAL | Vacía |
| C24:UC_EUPHYA | 170 | FACEBOOK O INSTAGRAM | Vacía (ya limpiada) |
| C24:WON | 180 | Cerrado Ganado | 3,799 |
| C24:LOSE | 190 | Cerrado Perdido | 22,854 |
| C24:APOLOGY | 200 | Analizar la falla | 166 (David: 150) |

## Campos nuevos creados en abril 2026

| Campo (FIELD_ID) | Nombre visible | Tipo |
|------------------|----------------|------|
| UF_CRM_MOTIVO_CIERRE_V2 (2912) | [P24] Motivo de cierre | enum 12 opciones |
| UF_CRM_ESTADO_ACADEMICO (2914) | [P24] Ya se graduó o está en colegio | enum 4 opc |
| UF_CRM_PROXIMO_SEGUIMIENTO (2916) | — | date (fuera de vista) |
| UF_CRM_TEMPERATURA_LEAD (2918) | [P24] Temperatura del lead | enum 4 opc |
| UF_CRM_INTENTOS_CONTACTO (2920) | [P24] Intentos de contacto | enum 5 opc |
| UF_CRM_INTENTOS_AGOTADOS (2922) | [P24] Se agotaron los intentos | enum Sí/No |

## Campos históricos (sin prefijo, fuera de vista pero activos)

| FIELD_ID | Campo |
|----------|-------|
| UF_CRM_1726147677242 | Motivo perdida (histórico texto libre) |
| UF_CRM_1773373409873 | Calificación de lead (histórico) |
| UF_CRM_1773373498211 | NIC Nivel (histórico) |
| UF_CRM_1727557895585 | Veces que llamó (histórico) |
| UF_CRM_1727557944786 | Intento llamar +3 veces (histórico) |

## Campos activos con prefijo [P24]

| FIELD_ID | Nombre |
|----------|--------|
| UF_CRM_1725315658652 | [P24] Quién escribe (padre o estudiante) |
| UF_CRM_1725316234322 | [P24] Qué servicio busca |
| UF_CRM_1725316103756 | [P24] Ciudad del estudiante |
| UF_CRM_1732926145957 | [P24] Modalidad (presencial/virtual) |
| UF_CRM_1733434105948 | [P24] Por qué campaña llegó |

## Campos [P24-NF] (solo NicForce)

| FIELD_ID | Nombre |
|----------|--------|
| UF_CRM_1756240713492 | Fecha visita oficina NicForce |
| UF_CRM_1756248385156 | Hora visita agendada por bot |
| UF_CRM_1756248506964 | Nombre del interesado NicForce |
| UF_CRM_1756248539982 | Colegio del interesado NicForce |

## Fuentes (SOURCE_ID) relevantes

### NicPreu (con bot NICBOT)
- `34|ANK_CHATS_APP24_CA_WHATS_APP` — WhatsApp NicPreu (5,486 deals, 5.8% conv)
- `UC_RX55RC` — Instagram NicPreu
- `UC_WXUHUB` — FB comentarios NicPreu
- `UC_M984EP` — FB mensajes NicPreu
- `UC_RZA2Z7` — WhatsApp NicPreu (alt)

### NicForce (Wazzup, sin bot)
- `12|WZ_WHATSAPP_CBBC1B7E284AF68D38D95DE79504B09CD` — WA NicForce línea 1 (2,340 deals, 3.6% conv)
- `2|WZ_WHATSAPP_CBBC1B7E284AF68D38D95DE79504B09CD` — WA NicForce línea 2 (6,400 deals, 3.3% conv)
- `12|FACEBOOK` — FB NicForce
- `12|FBINSTAGRAMDIRECT` — IG NicForce

### Genéricos
- `UC_9ZO1M0` — Referidos (45.9% conv)
- `CALL` — Llamadas (36.2% conv)
- `WEBFORM` — Formulario CRM

## Propuesta nueva estructura (13 etapas)

```
1. Nuevo lead                    ← reemplaza POR ASIGNAR + Nombre
2. Asignado                      ← ASIGNADO
3. Primer contacto               ← CONTACTAR
4. Sin respuesta                 ← SIN RESPUESTA (con cierre auto >60d)
5. Calificado                    ← fusiona EVALUACIÓN + parte de INTERESADO
6. Interesado con info           ← fusiona INTERESADO + SE DIO INFO
7. Cita agendada                 ← CITA
8. No asistió a cita             ← NO ASISTIO
9. Negociando objeciones         ← OBJECIONES
10. Listo para inscribir         ← INSCRIBIR
11. Próxima cohorte              ← PRÓXIMA COMPRA (solo con evidencia de interés real)
12. Cerrado ganado               ← WON (inmutable, no tocar los 3,799)
13. Cerrado perdido              ← LOSE + APOLOGY fusionadas, motivo obligatorio

Se eliminan: REG BOT INC/COMP (vacías, bot ya no las usa), FACTURA FINAL (vacía), FB/IG (vacía), Analizar Falla (se convierte en motivo de cierre, no etapa)
```
