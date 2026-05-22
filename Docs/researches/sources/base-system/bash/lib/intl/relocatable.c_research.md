# Research: sources/base-system/bash/lib/intl/relocatable.c

## Purpose
Implements runtime path relocation for relocatable installations, rewriting paths from original install prefix to current prefix.

## Important Symbols / Config
- Prefix state: `orig_prefix/orig_prefix_len`, `curr_prefix/curr_prefix_len`.
- Public APIs: `set_relocation_prefix`, `relocate`, `relocate2`, `compute_curr_prefix`.
- Platform path macros (`ISSLASH`, `HAS_DEVICE`, `FILE_SYSTEM_PREFIX_LEN`) and OS-specific code paths (Windows/EMX/Unix).
- Optional shared-library self-location logic (`DllMain`, `/proc/self/maps`) for costly relocatable mode.

## Dependencies
- `relocatable.h`, `config.h`, memory helpers (`xalloc.h` or `malloc`), optional dependent libraries (`libcharset`, `iconv`, `libintl`).

## Integration Role
Infrastructure utility used by gettext/libintl components to resolve runtime resource paths after install-tree moves.

## Risks / Edge Cases
- Prefix mismatch or unknown shared-library pathname can disable relocation silently (fallback to original path).
- Several platform branches are complex and lightly exercised on uncommon targets.
- `relocate` may allocate; caller ownership handling is critical.

## Study Notes
- `relocate2` is safer for explicit ownership tracking.
- `ENABLE_COSTLY_RELOCATABLE` materially changes runtime behavior and startup overhead.
