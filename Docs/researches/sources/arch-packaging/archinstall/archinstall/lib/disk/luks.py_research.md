# Research: sources/arch-packaging/archinstall/archinstall/lib/disk/luks.py

## Purpose
LUKS2 lifecycle abstraction for encrypting devices/volumes, opening/closing mappers, managing keyfiles, and writing `crypttab` entries for boot-time unlock behavior.

## Important Symbols / Config
- `Luks2` dataclass fields: `luks_dev_path`, `mapper_name`, `password`, `key_file`, `auto_unmount`.
- Encryption path: `encrypt()` uses `cryptsetup luksFormat` with `argon2id`, configurable `--iter-time`, `--key-size`.
- Unlock/lock path: `unlock()`, `lock()`, `is_unlocked()`.
- Key management: `create_keyfile()`, `_add_key()`, `_crypttab()`, plus `create_crypttab_entry()` for passphrase-only prompt.
- Helper function: `unlock_luks2_dev()`.

## Dependencies
- Command wrappers: `run`, `SysCommand`, `SysCommandWorker`.
- Device introspection/unmount: `get_lsblk_info`, `umount` from `disk.utils`.
- Error and model types: `DiskError`, `Password`, `DEFAULT_ITER_TIME`.

## Integration Role
- Used by `device_handler` and `filesystem` to implement both partition-level and LVM-volume-level encryption strategies.
- Encapsulates cryptsetup command construction and error translation into installer-level exceptions.
- Supplies boot integration artifacts (`/etc/cryptsetup-keys.d/*`, `/etc/crypttab`) for installed system.

## Risks
- `lock()` depends on `lsblk` child topology and mountpoint completeness; unusual mapper trees could leave residual mappings.
- Writes plaintext key material to disk (`create_keyfile`) before permissions hardening; requires secure environment assumptions.
- Exception handling in `encrypt()` only captures `CalledProcessError` from `run`; other runtime errors can propagate unexpectedly.

## Study Notes
- Good command logging (`shlex.join`) improves debuggability.
- Context-manager support (`__enter__`/`__exit__`) exists but returns `None` from `__enter__`; usage style must account for it.
- Dual unlock mechanisms supported (passphrase or key file) via `_get_passphrase_args()`.
