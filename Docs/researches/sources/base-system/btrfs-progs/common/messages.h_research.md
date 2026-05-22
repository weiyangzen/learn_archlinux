# Research: sources/base-system/btrfs-progs/common/messages.h

- Purpose: Logging/assertion macro framework with debug/trace toggles and common error abstractions.
- Important symbols/config: prefixes, `error`/`warning`/`internal_error` macros, `UASSERT` (with optional backtrace), verbosity levels `LOG_*`, `%pV` compatibility macros (`DECLARE_PV`, `PV_FMT`, etc.), `enum common_error`.
- Dependencies: `kerncompat.h`, stdio/errno, optional `printf.h` features, external `print_trace` and `btrfs_util_strerror` in broader codebase.
- Integration role: Standard diagnostics and invariant enforcement surface for all modules.
- Risks: Macro side effects (abort/trace behavior) vary by compile flags (`DEBUG_ABORT_ON_ERROR`, `BTRFS_DISABLE_BACKTRACE`) and can change failure modes.
- Study notes: Contains swapped text for READ/WRITE common error strings in `messages.c` table, worth double-checking if user-facing wording matters.
