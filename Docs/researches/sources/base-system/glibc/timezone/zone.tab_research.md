# Research: sources/base-system/glibc/timezone/zone.tab

Source group: `group-003277-4c05efc487ee`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/glibc/timezone/zic.c`

- **Purpose**: Compiles textual TZ database inputs (`Rule`, `Zone`, `Link`, `Leap`, `Expires`) into TZif binary files, plus optional alias links like `localtime` and `posixrules`.
- **Important symbols/config**: Core models are `struct rule`, `struct zone`, `struct link`; transition/type state uses `attypes`, `utoffs`, `isdsts`, `desigidx`, `ttisstds`, `ttisuts`, `leap`. Key runtime options include `-b slim|fat`, `-d`, `-D`, `-l`, `-L`, `-m`, `-p`, `-r`, `-R`, `-t`, `-u`, `-v`.
- **Parsing and validation path**: `infile` -> `getfields` -> dispatch (`inrule`, `inzone`, `inlink`, `inleap`, `inexpires`), then `associate` binds rules to zones, `outzone` computes transitions, `writezone` emits TZif (32/64-bit passes, v2/v3/v4 selection).
- **Safety/robustness mechanisms**: Extensive checked arithmetic (`oadd`, `omul`, `tadd`, size overflow guards), strict diagnostics (`error`, `warning`, file/line tracking), signal-safe interruption (`catch_signals`/`check_for_signal`), atomic-ish output via temp files + `rename`.
- **Dependencies/integration**: Relies on tzcode headers (`private.h`, `tzfile.h`, `tzdir.h`, `version.h`) and libc/OS syscalls (`open`, `linkat`, `symlink`, `fchmod`, `fchown`, `mkdir`, `getrandom`). Integrates as the timezone build tool that materializes installed zoneinfo files under `TZDIR` (or `-d`).
- **Risk areas**: Compatibility complexity (slim/fat, old-client warnings), link-resolution edge cases (cycles, cross-device fallback to symlink/copy), leap-second truncation/expiry behavior (TZif v4 nuances), and many subtle boundary conditions around cutoff ranges (`-r`, `-R`) and pre/post-2038 handling.
- **Study notes**: Best reading order is `main` -> option handlers -> `infile` family -> `associate` -> `outzone` -> `writezone`; then inspect helpers (`rulesub`, `rpytime`, `limitrange`, `dolink`) for correctness-critical logic.

## `sources/base-system/glibc/timezone/zone.tab`

- **Purpose**: Tab-separated reference table mapping ISO 3166 country code + representative coordinates to canonical TZ database zone names, with comments when a country has multiple zones.
- **Important structure**: Columns are `country-code`, `coordinates` (ISO 6709 compact form), `TZ zone name`, optional `comments`; comment lines (`#`) document sorting and formatting conventions.
- **Dependencies/integration**: Consumed by timezone-selection tooling and UIs as metadata for presenting/selecting zone IDs; not the transition-rule source itself (those come from zone source files compiled by `zic`).
- **Integration role in repo flow**: Complements compiled TZif outputs by giving human-oriented lookup metadata (country/geo hints) for selecting the right zone identifier.
- **Risk areas**: Data is static and legacy-sensitive (historical names/codes, coordinate precision differences, geopolitical naming drift), so downstream consumers should treat it as reference metadata and validate assumptions against canonical zone IDs.
- **Study notes**: Verify parser expectations: strict tab separators, optional 4th column only, and comment/header lines ignored; ensure consumers do not infer DST rules from this file alone.

