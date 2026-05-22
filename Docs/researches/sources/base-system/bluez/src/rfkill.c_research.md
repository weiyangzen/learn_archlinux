# Research: sources/base-system/bluez/src/rfkill.c

## Purpose
Monitors `/dev/rfkill` and synchronizes adapter power-block state with kernel RFKill events.

## Important symbols/config
- Kernel event layout: `struct rfkill_event`, `RFKILL_EVENT_SIZE_V1`.
- Device mapping helper: `get_adapter_id_for_rfkill()` reads `/sys/class/rfkill/rfkillX/name` and parses `hciN`.
- Public APIs: `rfkill_get_blocked`, `rfkill_init`, `rfkill_exit`.
- Event callback: `rfkill_event` responds to `RFKILL_OP_CHANGE` for bluetooth/all types.

## Dependencies
- GLib main loop (`GIOChannel`, watches).
- Adapter control: `adapter_find_by_id`, `btd_adapter_set_blocked`, `btd_adapter_restore_powered`.

## Integration role
Provides runtime guardrail so adapter state tracks external airplane/rfkill toggles.

## Risks
- Depends on sysfs naming assumptions (`hci*`) and readable rfkill interfaces.
- Event filtering ignores non-`CHANGE` operations; behavior relies on kernel sending relevant changes.

## Study notes
- `rfkill_get_blocked()` does a linear scan of current events; useful as point-in-time query, not subscription.
- Error handling is intentionally soft (logs and continues) to tolerate missing rfkill support.
