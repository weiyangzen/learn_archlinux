# Research: sources/arch-packaging/archinstall/archinstall/lib/disk/encryption_menu.py

## Purpose
Interactive encryption configuration menu. Collects encryption type, passphrase, KDF iteration time, selected encryption targets (partitions or LVM volumes), and optional FIDO2 HSM device.

## Important Symbols / Config
- `DiskEncryptionMenu(AbstractSubMenu[DiskEncryption])` is the main stateful controller.
- Encryption mode selection in `select_encryption_type()`:
  - Non-LVM flow: `LUKS`
  - LVM flow: `LVM_ON_LUKS` or `LUKS_ON_LVM`
- Target selectors:
  - `select_partitions_to_encrypt()` excludes `/boot`, swap, and existing non-wipe partitions.
  - `select_lvm_vols_to_encrypt()` for per-LV encryption.
- Iteration control: `select_iteration_time()` validates 100..120000 ms (default from `DEFAULT_ITER_TIME`).

## Dependencies
- FIDO2 device discovery via `Fido2.get_cryptenroll_devices()` (`fido.py`).
- Device and LVM model types (`PartitionModification`, `LvmVolume`, `DiskEncryption`, `EncryptionType`).
- TUI helpers (`Input`, `Selection`, `Table`) and table renderer (`as_table`).

## Integration Role
- Produces a normalized `DiskEncryption` object consumed by provisioning logic in `filesystem.py` and `device_handler.py`.
- Encodes consistency constraints: partition-level and volume-level encryption are mutually switched based on mode.
- Provides user-facing previews that summarize final encryption decisions before commit.

## Risks
- If user selects encryption mode but no targets/password, output resolves to `None`, which can surprise users expecting partial state persistence.
- HSM detection relies on system command availability and parsing assumptions inherited from `fido.py`.
- Selection header text for partition/LVM tables is generic (“Select disks for the installation”), potentially ambiguous.

## Study Notes
- Dependency callbacks strongly shape UX and avoid invalid combinations early.
- Menu returns a config only when all mandatory components exist (mode + password + targets).
- Good separation between value collection helpers and assembly logic in `show()`.
