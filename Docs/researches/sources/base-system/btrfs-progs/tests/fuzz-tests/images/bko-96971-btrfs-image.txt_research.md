# Research: bko-96971-btrfs-image.txt

## Purpose
Summarize bug 96971: crafted image causing SIGFPE in `btrfs check` and severe kernel instability upon mount/access.

## Important Symbols / Config
- Reporter context: btrfs-progs `v3.19.1` (also reproducible in then-latest git at report time).
- Userland fault: `count_csum_range()` in `cmds-check.c`.
- Root cause: `root->fs_info->super_copy->csum_size == 0`, later used in division.
- GDB evidence includes exact frame and variable dump (`csum_size = 0`).
- Side effect claim: kernel freezes once mounted and file accessed.

## Dependencies
- btrfs-progs check path (`cmds-check.c`) and checksum metadata assumptions.
- Companion crafted image: `bko-96971-btrfs-image.raw.xz`.

## Integration Role
- Historic fuzz/crash provenance for checksum-size validation hardening.
- Basis for tests ensuring superblock-derived `csum_size` is validated before arithmetic.

## Risks
- Arithmetic exception in userspace checker (availability).
- Potential kernel reliability impact when invalid checksum geometry reaches runtime paths.

## Study Notes
- The report is concise but high-signal: one invalid field leads directly to divide-by-zero.
- Good candidate for defensive checks at image-open/superblock-parse boundaries.
