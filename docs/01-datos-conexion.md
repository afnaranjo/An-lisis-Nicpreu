# Datos de Conexión Bitrix24

## Webhooks

### Webhook lectura (all permissions)
```
https://nicpreu.bitrix24.es/rest/1/asshnrxadv8n38oi/profile.json
```
Base: `https://nicpreu.bitrix24.es/rest/1/asshnrxadv8n38oi/{método}`

### Webhook Silver ERP (entrada)
```
https://nicpreu.bitrix24.es/rest/1/ud3hw8wmhlblxjdr/crm.automation.trigger/?target=DEAL_{{ID}}&code=fg7tc
```

### Webhook Silver ERP (salida)
```
https://api.silver-erp.com/api/Bitrix/PlanSuscripcion?tk=30092024BTCFORSINV&id_d={{ID}}&id_ps={{ID PLAN}}&emp=CFOR
```

### Webhooks del bot NICBOT (no son los del OAuth)
- `y4vlx7iifs9zj7cb` → lectura
- `paankkjwz58u41yh` → escritura
- `ifmnqg54bfisjl3w` → workflow (template 1304)

## OAuth App "Claude Auditoria"

```
client_id:     local.69e035dec705c1.24830168
client_secret: dL34KGVC6HoCq5bmXCyOIh4XAV3tu5LiG9WRSyioD4cwSkKZO8
redirect_uri:  https://httpbin.org/get
```

### Flujo de renovación

El access_token dura 1 hora. El refresh_token cambia cada uso.

**Al iniciar cada sesión:**
```bash
python scripts/refresh_token.py
```

Si el refresh_token expiró (error `expired_token`), pedir a Alex que abra en incógnito:
```
https://nicpreu.bitrix24.es/oauth/authorize/?client_id=local.69e035dec705c1.24830168&response_type=code&redirect_uri=https://httpbin.org/get
```

Copiar el `code` de httpbin y canjearlo **inmediatamente** (expira en ~30 seg):
```python
import requests
r = requests.get('https://oauth.bitrix.info/oauth/token/', params={
    'grant_type': 'authorization_code',
    'client_id': 'local.69e035dec705c1.24830168',
    'client_secret': 'dL34KGVC6HoCq5bmXCyOIh4XAV3tu5LiG9WRSyioD4cwSkKZO8',
    'code': '<CODE_AQUI>',
    'redirect_uri': 'https://httpbin.org/get'
})
# Guardar resultado en oauth_tokens.json
```

## Formato oauth_tokens.json
```json
{
  "access_token": "...",
  "refresh_token": "...",
  "expires_in": 3600,
  "domain": "nicpreu.bitrix24.es",
  "member_id": "bbc1b7e284af68d38d95de79504b09cd",
  "server_endpoint": "https://oauth.bitrix.info/rest/"
}
```

## Métodos API confirmados FUNCIONANDO

- `crm.deal.list`, `crm.deal.get`, `crm.deal.update`
- `crm.dealcategory.stage.list`
- `crm.status.list` (fuentes)
- `crm.activity.list` — devuelve actividades por deal
- `crm.timeline.comment.list` — comentarios del timeline
- `voximplant.statistic.get` — stats de llamadas (duración, grabación)
- `imopenlines.session.history.get` — mensajes de chat de Canal Abierto
- `bizproc.workflow.template.list`
- `im.recent.list`, `im.chat.get`

## Métodos que NO funcionan (no intentarlos)

- `crm.automation.list` → ERROR_METHOD_NOT_FOUND
- `crm.deal.stage.list` → ERROR_METHOD_NOT_FOUND  
- `im.dialog.messages.get` → DIALOG_ID_EMPTY (requiere formato especial)
- `imopenlines.dialog.get` → ACCESS_ERROR
- `imconnector.get` → ERROR_METHOD_NOT_FOUND
- `crm.timeline.bindings.list` → error vacío

## Trucos importantes

1. Los IDs de sesión IMOPENLINES vienen en `ASSOCIATED_ENTITY_ID` de las activities con `PROVIDER_ID: 'IMOPENLINES_SESSION'`
2. En `imopenlines.session.history.get`, los mensajes con `authorId: null` son del sistema o templates automáticos. Los del cliente tienen `authorId < 0`. Los del asesor tienen `authorId > 0`.
3. Para llamadas efectivas filtrar `CALL_DURATION >= 30` (menos de 30s = no contestaron)
4. `CALL_TYPE`: 1=saliente, 2=entrante
5. Para filtrar deals abiertos usar `'STAGE_SEMANTIC_ID': 'P'` (no `'>STAGE_SEMANTIC_ID': 'P'` que trae ganados también)

## Zona horaria

- **America/Guayaquil** para todo el sistema
- Bitrix devuelve timestamps con offset `+03:00` (Moscow) — convertir al leer
