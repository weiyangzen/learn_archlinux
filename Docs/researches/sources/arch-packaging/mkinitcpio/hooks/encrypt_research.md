# Research: sources/arch-packaging/mkinitcpio/hooks/encrypt

## Purpose
Handles early-boot block-device decryption in initramfs, supporting LUKS and legacy plain dm-crypt flows, with optional keyfile retrieval and passphrase fallback.

## Important Symbols and Config
- `run_hook()`: primary decrypt orchestration.
- Kernel/init args consumed:
  - `cryptdevice=<dev>:<name>:<opts>` (preferred).
  - `root=<encrypted-dev>` (deprecated fallback mode).
  - `cryptkey=<device>:...` for keyfile retrieval.
  - `crypto=hash:cipher:keysize:offset:skip` for non-LUKS plain mapping.
  - `rootdelay`, `quiet`.
- Key state variables:
  - `ckeyfile` defaults to `/crypto_keyfile.bin`.
  - `cryptdev`, `cryptname`, `cryptoptions`, `cryptargs`, `DEPRECATED_CRYPT`.
- Functions/paths of note:
  - `resolve_device`, `getarg`, `msg`, `err` (mkinitcpio runtime helpers).
  - `/dev/mapper/<cryptname>` mapping existence guard.
  - `cryptsetup open ...` commands, sometimes via `eval`.

## Dependencies
- Tools/modules: `modprobe dm-crypt`, `cryptsetup`, `dd`, `mount`, `umount`, `awk`, optionally `plymouth`.
- Kernel/device stack: dm-crypt and device mapper support available in initramfs.
- Optional filesystem/key media support when reading external keyfile source.

## Integration Role
- Critical boot gate for encrypted-root setups.
- Usually runs after device discovery (`udev`) and before mounting root.
- Can mutate `root` to `/dev/mapper/root` in deprecated mode to keep downstream mount logic functional.

## Risks
- Uses `eval` while composing command strings from boot parameters; quoting is partially handled but still sensitive to malformed input.
- Misconfigured `cryptdevice`/`cryptkey`/`crypto` causes boot-time unlock failure.
- Temporary key material copied into `/crypto_keyfile.bin`; script removes it at end, but exposure window exists during initramfs runtime.
- Non-LUKS path is legacy/complex and easier to misconfigure.

## Study Notes
- The hook prioritizes LUKS auto-detection (`cryptsetup isLuks`) and graceful fallback to interactive passphrase.
- Includes explicit deprecation messaging to transition users toward `cryptdevice=... root=/dev/mapper/...` pattern.
- Logic is robust against pre-existing mapper devices (supports third-party hooks doing setup first).
