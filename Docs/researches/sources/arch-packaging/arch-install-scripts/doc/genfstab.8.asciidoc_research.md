# Research: `genfstab.8.asciidoc`

## Source Metadata
- Path: `sources/arch-packaging/arch-install-scripts/doc/genfstab.8.asciidoc`
- Size: 994 bytes
- Type: text (Asciidoc man page source)

## Purpose
Documents `genfstab(8)`, which detects mounts under a root mountpoint and outputs `fstab`-compatible lines for persistence of a manually prepared filesystem layout.

## Important Symbols / Config
- Command contract: `genfstab [options] root`
- Core options:
  - `-f <filter>`: include only mountpoints matching prefix.
  - `-L`: source IDs by `LABEL` (shortcut for `-t LABEL`).
  - `-p`: exclude pseudo-filesystems (default).
  - `-P`: include pseudo-filesystems.
  - `-t <tag>`: one of `LABEL`, `UUID`, `PARTLABEL`, `PARTUUID`.
  - `-U`: source IDs by `UUID` (shortcut for `-t UUID`).
  - `-h`: help output.

## Dependencies
- Depends on accurate system mount state as runtime input.
- Cross-references use `linkman:` macro and local Asciidoc config.
- Links to `pacman(8)` as related documentation context.

## Integration Role
- Sits in the install pipeline after mounting target filesystems, before finalizing target `/etc/fstab`.
- Produces machine-usable output that is typically redirected/appended into target config files.

## Risks / Caveats
- Wrong `root` input or stale mount state can produce invalid/incomplete `fstab` entries.
- `-P` can include pseudo-filesystems that are not meant for persistent `fstab` use.
- Identifier mode choice (`LABEL`/`UUID`/`PARTUUID`) affects portability and boot resilience.

## Study Notes
- Output should be reviewed before persistence in scripted installs.
- Option interactions (`-p` default vs `-P`) are concise but operationally important.
