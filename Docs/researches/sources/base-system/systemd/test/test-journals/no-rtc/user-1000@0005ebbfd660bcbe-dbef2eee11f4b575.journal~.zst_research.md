# Research: sources/base-system/systemd/test/test-journals/no-rtc/user-1000@0005ebbfd660bcbe-dbef2eee11f4b575.journal~.zst

Source group: `group-009133-e87d7986f1f2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/systemd/test/test-journals/no-rtc/user-1000.journal.zst`
- **Purpose:** Zstd-compressed user journal fixture representing an **active/online** user log (`user-1000.journal`) for no-RTC regression coverage.
- **Observed metadata (after `unzstd`):** Journal header shows `State: ONLINE`, `Boot ID: 35e8501129134edd9df5267c49f744a4`, `entries: 0x138` (312), `Incompatible flags: COMPRESSED-ZSTD KEYED-HASH`.
- **Important symbols/configuration:**
  - Consumed by the no-RTC block in [TEST-04-JOURNAL.journal.sh](/home/sansha/Github/learn_archlinux/sources/base-system/systemd/test/units/TEST-04-JOURNAL.journal.sh), which unpacks all `.zst` fixtures and validates `journalctl --list-boots`.
  - Journal enumeration accepts `.journal`/`.journal~` in [sd-journal.c](/home/sansha/Github/learn_archlinux/sources/base-system/systemd/src/libsystemd/sd-journal/sd-journal.c).
- **Dependencies:** `unzstd` for fixture unpacking; `journalctl`/`sd-journal` reader path; build/runtime zstd support (`HAVE_ZSTD`) in systemd compression stack.
- **Integration role:** Provides user-scope entries for one boot segment in `no-rtc`; with this file + its paired archived file, `--list-boots` yields two boot IDs (`bea6...`, `35e8...`) in local inspection.
- **Risks:** Binary fixture is opaque in review; recompression/regeneration can silently alter ordering/timestamps and break golden JSON diffs; depends on stable reader behavior for zstd+keyed-hash.
- **Study notes:** For future analysis, unpack then run `journalctl --file=<path> --header` first; it gives state/boot/timestamp bounds quickly without full event dump.

### FILE: `sources/base-system/systemd/test/test-journals/no-rtc/user-1000@0005ebbfd660bcbe-dbef2eee11f4b575.journal~.zst`
- **Purpose:** Zstd-compressed **archived/offline** user journal fixture (`.journal~`) used to model rotated/unclean-disposed journal history in no-RTC scenarios.
- **Observed metadata (after `unzstd`):** Header shows `State: OFFLINE`, `Boot ID: bea6864f21ad4c9594c04a99d89948b0`, `entries: 0x1f6` (502), same incompatible flags `COMPRESSED-ZSTD KEYED-HASH`.
- **Important symbols/configuration:**
  - `.journal~` semantics are documented as archived/corruption/unclean-stop suffix in [systemd-journald.service.xml](/home/sansha/Github/learn_archlinux/sources/base-system/systemd/man/systemd-journald.service.xml).
  - Disposal/rename behavior (`*.journal` → `*@...journal~`) is implemented in [journal-file.c](/home/sansha/Github/learn_archlinux/sources/base-system/systemd/src/libsystemd/sd-journal/journal-file.c).
  - Filename parsing tests explicitly treat archived user files differently in [test-journal-file.c](/home/sansha/Github/learn_archlinux/sources/base-system/systemd/src/libsystemd/sd-journal/test-journal-file.c).
- **Dependencies:** Same unpack/read path as above (`unzstd`, `journalctl`, zstd-enabled journal reader).
- **Integration role:** Supplies historical user boot data so `--list-boots` can cross offline + online files; this is central to the no-RTC regression path in [TEST-04-JOURNAL.journal.sh](/home/sansha/Github/learn_archlinux/sources/base-system/systemd/test/units/TEST-04-JOURNAL.journal.sh).
- **Risks:** High coupling to filename convention (`user-UID@...journal~`) and boot/timestamp continuity; small fixture edits can change boot boundary detection and fail deterministic expected output.
- **Study notes:** Treat as fixture data, not source-editable content; validate via `journalctl --header` and `journalctl --directory=<unpacked-dir> --list-boots` after any refresh/regeneration.

