# Research: sources/arch-packaging/archiso/configs/releng/airootfs/etc/passwd

## Purpose
Defines the root account entry for the ArchISO live filesystem.

## Important Symbols / Config
- Entry: `root:x:0:0:root:/root:/usr/bin/zsh`
- Username/UID/GID: `root` / `0` / `0`
- Home: `/root`
- Login shell: `/usr/bin/zsh`
- Password field placeholder: `x` (shadow-backed)
- File type: ASCII text
- Size: 35 bytes

## Dependencies
- Paired with `/etc/shadow` for authentication data.
- Depends on `/usr/bin/zsh` existing in image.
- Consumed by NSS/account lookup across system utilities.

## Integration Role
Establishes privileged interactive account defaults in the live installer environment.

## Risks
- If shell path is missing or changed, root login shell resolution fails.
- Single-account minimal passwd is intentional but reduces multi-user flexibility in live session.

## Study Notes
- Minimal, purpose-built passwd content for ephemeral ISO usage.
- Root-centric design matches installation-focused operational model.
