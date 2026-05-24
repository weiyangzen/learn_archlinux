## CHUNK Notes — `sources/base-system/procps/po-man/uk.po` (bytes 524288–786432)

### Purpose
This chunk is Ukrainian localization data (`msgid`/`msgstr`) for procps manpages, mainly:
- `top(1)` interactive help/reference sections (`4a`–`8`, plus `9/10` headers),
- `procps(3)`, `procps_misc(3)`, and `procps_pids(3)` API docs.

It documents both end-user runtime behavior (`top` keybindings, modes, filters, rcfiles) and developer-facing libproc2 APIs.

### Important symbols/configuration in this chunk
- GNU gettext PO structure: `msgid`, `msgstr`, source refs (`#: ../man/top.1:...`), `#, no-wrap`.
- Heavy troff/man escapes and placeholders that must remain intact:
  - `\*(We`, `\*(CW`, `\*(SA`, `\*(TA`, etc.
  - `E<lt>...E<gt>`, `B<...>`, `I<...>`, `\[oq]...\[cq]`.
- Interactive command mappings in `top(1)` are dense and safety-critical for correctness (`k`, `r`, `=`, `A`, `^E`, `^R`, `O/o`, `L/&`, etc.).
- Config semantics described in text:
  - personal rcfile path logic (`$XDG_CONFIG_HOME` vs `$HOME/.config`),
  - system files (`/etc/topdefaultrc`, `/etc/toprc`),
  - env var `LIBPROC_HIDE_KERNEL`,
  - inspect entry format (`file|pipe`, tab-separated, `%d` PID substitution).

### Dependencies
- Depends on upstream English man sources referenced in comments (`../man/top.1`, `../man/procps*.3`).
- Depends on man/troff markup compatibility and PO processing pipeline (gettext-style tooling in build/release flow).

### Integration role
This file is part of the localization layer for generated/man-installed Ukrainian docs. It does not implement runtime logic, but it directly affects operator/developer understanding of procps behavior and API contracts.

### Risks observed in this chunk
- **Semantic drift risk in key docs:** any mismatch of command letters or mode states can mislead users (notably dense `top` command tables).
- **Markup fragility:** altered escapes/placeholders can break rendering or substitute wrong tokens.
- **Stale/deprecated content mixed in:** many `#~` obsolete entries at the end increase maintenance noise and potential confusion.
- **Terminology consistency risk:** same concepts repeated across sections (`current window`, filters, scaling, sort behavior) need consistent translation to avoid contradictory interpretation.

### Study notes
- Validate command-letter fidelity (`msgid` vs `msgstr`) first, especially in no-wrap command blocks.
- Run lint/checks focused on placeholder parity and troff escapes.
- Review `#~` obsolete entries separately from active strings during maintenance to avoid accidental resurrection or regression.
