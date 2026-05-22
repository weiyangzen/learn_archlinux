# Research: sources/base-system/bluez/profiles/audio/tmap.c

## Purpose
Implements BlueZ plugin/profile support for TMAP (Telephony and Media Audio Profile), covering both adapter-side server DB setup and per-service client attach/detach.

## Important Symbols / Config
- UUID constant: `TMAS_UUID_STR` (`00001855-0000-1000-8000-00805f9b34fb`).
- `tmap_profile` config:
  - `name = "tmap"`, medium priority, `remote_uuid = TMAS_UUID_STR`.
  - device callbacks: `tmap_probe`, `tmap_remove`, `accept`, `disconnect`.
  - adapter callbacks: `tmap_adapter_probe`, `tmap_adapter_remove`.
  - `experimental = true`.
- Service attachment:
  - `add_service()` attaches `bt_tmap` to device GATT client and stores it in `btd_service` user data.
  - `service_ready()` signals successful service connect completion.

## Dependencies
- Shared TMAP/GATT client+server layers (`src/shared/tmap.h`, `gatt-client.h`, `gatt-server.h`).
- BlueZ profile/service/adapter infrastructure.

## Integration Role
- Adds/removes TMAP server objects in adapter GATT DB.
- Provides client attach path on service accept and clean unref path on disconnect/remove.

## Risks / Edge Cases
- `tmap_adapter_remove` assumes `bt_tmap_find()` returns valid object before `bt_tmap_unref`; null-safety depends on shared implementation contract.
- Accept path relies on successful attach to complete connection; failure returns `-EINVAL` with minimal recovery.

## Study Notes
- This module is intentionally compact compared with `micp.c`; most protocol complexity lives in shared `bt_tmap` code.
- Experimental flag in profile struct is the key deployment gate.
