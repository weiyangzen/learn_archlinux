# sources/base-system/bluez/peripheral/efivars.c

- Purpose: Read/write helper for persistent EFI variables under `efivarfs`, used to store Bluetooth static address.
- Important symbols/config:
  - `SYSFS_EFIVARS` fixed to `/sys/firmware/efi/efivars`.
  - Vendor namespace GUID (`VENDOR_GUID`) baked into variable filename construction.
  - `efivars_read()` reads attribute dword + payload via `readv`.
  - `efivars_write()` writes attributes prefix + payload into efivar entry.
- Dependencies:
  - Linux `efivarfs` semantics, `open/readv/write`, `PATH_MAX`, `struct iovec`.
  - Public constants/prototypes from `peripheral/efivars.h`.
- Integration role:
  - Called by `main.c` in init mode to load or initialize `BluetoothStaticAddress` and persist across boots.
- Risks:
  - Error mapping collapses to `-EIO` in many paths, losing exact errno context.
  - `write` path only checks `written < 0`, not short writes.
  - Uses GNU-style pointer arithmetic on `void *` (`buf + sizeof(...)`), compiler-extension dependent.
- Study notes:
  - Filename format is `name-GUID`; attributes are stored as leading 32-bit value as required by efivarfs ABI.
