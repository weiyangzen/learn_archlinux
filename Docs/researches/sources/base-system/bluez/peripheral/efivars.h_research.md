# sources/base-system/bluez/peripheral/efivars.h

- Purpose: EFI variable flags and read/write API contract for peripheral init code.
- Important symbols/config:
  - Attribute flags: `EFIVARS_NON_VOLATILE`, `EFIVARS_BOOTSERVICE_ACCESS`, `EFIVARS_RUNTIME_ACCESS`, `EFIVARS_HARDWARE_ERROR_RECORD`, `EFIVARS_AUTHENTICATED_WRITE_ACCESS`.
  - APIs: `efivars_read(...)`, `efivars_write(...)`.
- Dependencies:
  - Requires caller visibility of `uint32_t`/`size_t` types via surrounding includes.
- Integration role:
  - Used by `main.c` to persist BLE static address with NV + boot/runtime accessibility bits.
- Risks:
  - Header does not include `<stdint.h>`/`<stddef.h>` directly, so include-order assumptions can cause portability issues.
- Study notes:
  - Flag definitions match conventional UEFI variable attribute bit layout.
