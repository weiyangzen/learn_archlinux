# Research: sources/base-system/bluez/src/shared/rap.h

## Purpose
Public RAP/RAS API and Channel Sounding event structure definitions.

## Important symbols/config
- CS role/mode constants and max bounds (`CS_MAX_ANT_PATHS`, `CS_MAX_STEPS`, etc.).
- Event payload structs for config/security/procedure complete and subevent results.
- RAP object API: `bt_rap_new/ref/unref`, attach/detach, debug/user data, ready/session registration.
- HCI callback declarations and handle-mapping helpers.

## Dependencies
- `io.h`, `hci.h`, `bluetooth/mgmt.h`, GATT forward declarations.

## Integration role
Shared contract used by RAP implementation and external components wiring raw HCI CS streams into profile logic.

## Risks
- Large wire-struct surface tightly couples API to controller event formatting; mismatches can cause parse errors.

## Study notes
- Header captures both GATT profile API and raw-HCI integration points.
