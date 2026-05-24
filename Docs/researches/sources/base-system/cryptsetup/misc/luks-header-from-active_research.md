# Research: sources/base-system/cryptsetup/misc/luks-header-from-active

Source group: `group-001265-6f7f79ee74b4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/cryptsetup/misc/11-dm-crypt.rules`

**Purpose**
- Legacy udev rule fragment for `dm-crypt`/device-mapper events.
- Only acts on `add|change` actions and when `DM_UDEV_RULES_VSN` is set.
- Detects temporary crypt mappings and disables downstream udev rule processing for them.

**Important symbols / configuration**
- `ACTION!="add|change"` and missing `ENV{DM_UDEV_RULES_VSN}` short-circuit to `crypt_end`.
- Match conditions for temporary mappings:
  - `ENV{DM_UUID}=="CRYPT-TEMP-?*"`
  - or no UUID + `ENV{DM_NAME}=="temporary-cryptsetup-?*"`
- Disable flags set under `crypt_disable`:
  - `DM_UDEV_DISABLE_SUBSYSTEM_RULES_FLAG=1`
  - `DM_UDEV_DISABLE_DISK_RULES_FLAG=1`
  - `DM_UDEV_DISABLE_OTHER_RULES_FLAG=1`

**Dependencies**
- udev environment variables supplied by device-mapper/cryptsetup stack.
- Label/GOTO flow in standard udev rules syntax.

**Integration role**
- Acts as a compatibility/guard rule to prevent normal udev processing for transient crypt devices.
- Comments indicate modern code paths already set equivalent flags internally; this file is for unusual/legacy setups.

**Risks**
- If installed unnecessarily, could suppress expected udev behavior for matched temporary mappings.
- Rule effectiveness depends on exact env naming conventions (`DM_UUID`, `DM_NAME`) staying consistent.

**Study notes**
- Key behavior is “opt-out” of other udev handlers for temp crypt maps.
- Minimal logic; mostly historical safety net rather than primary mechanism.

---

## `sources/base-system/cryptsetup/misc/luks-header-from-active`

**Purpose**
- Bash helper intended to reconstruct LUKS1 formatting parameters (including master key) from an active `dm-crypt` mapping.
- Explicitly marked as **no longer compatible with current cryptsetup & dm-crypt**.

**Important symbols / configuration**
- `umask 0077`: protects generated key file permissions.
- Helper functions:
  - `field()`: parses `dmsetup table --target crypt --showkeys`.
  - `field_uuid()`: reads dm UUID via `dmsetup info`.
  - `field_device()`: resolves `/sys/dev/block/...` to `/dev/mapper/*` or `/dev/*`.
- Extracted parameters:
  - `CIPHER` from table field 4
  - `KEY` from field 5
  - `SYS_DEVICE` field 7 -> `REAL_DEVICE`
  - `OFFSET` field 8
  - `SYS_UUID` -> formatted `UUID`
- Compatibility gates:
  - Requires `CRYPT-LUKS1-` UUID prefix.
  - Rejects small offsets (`<= 383`) and missing critical fields.
- Output:
  - Writes binary master key via `xxd -r -p` to provided file.
  - Prints a suggested `cryptsetup luksFormat ... --master-key-file ...` command.

**Dependencies**
- External tools: `dmsetup`, `readlink` (coreutils), `xxd` (vim), `sed`, `cut`, shell arithmetic/string slicing.
- Linux sysfs paths under `/sys/dev/block` and `/sys/block/*/dm/name`.

**Integration role**
- Standalone recovery/migration utility for old environments where active mapping metadata could be reused to recreate LUKS setup.
- Not part of normal modern cryptsetup workflow due to incompatibility warning.

**Risks**
- High security sensitivity: exposes and stores raw master key material on disk.
- Obsolete assumptions about dm-crypt table format and UUID layout can produce invalid output.
- Potential command-injection/robustness issues from unquoted variable expansions.
- Could mislead operators if used on modern setups despite warning.

**Study notes**
- Historically valuable for understanding old LUKS1/dmsetup table conventions.
- Treat as archival/forensics script; do not assume operational correctness on current systems.

