# Research: sources/base-system/systemd/test/fuzz/fuzz-journald-kmsg/crash-ident-with-spaces

Source group: `group-008920-97b069fd9714`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/systemd/test/fuzz/fuzz-journald-kmsg/basic`
- **Purpose:** Minimal valid-ish kmsg record seed for `dev_kmsg_record()` parsing path (`priority,seq,timestamp,flags;message`).
- **Important symbols/config:** Exercises `safe_atoi` priority range check (`0..999`), `safe_atou64` seqnum parse, `safe_atollu` boottime parse, message extraction after `;`, and syslog identifier/pid parsing from `systemd[1]: ...`.
- **Dependencies touched:** `src/journal/fuzz-journald-kmsg.c` harness (`LLVMFuzzerTestOneInput`), `dummy_manager_new()` setup, `src/journal/journald-kmsg.c`.
- **Integration role:** Baseline corpus seed to keep core non-device parsing reachable and stable across refactors.
- **Risks:** If grammar handling changes, this can silently stop reaching deeper paths (reduced fuzz coverage).
- **Study notes:** Good “control” sample when triaging crashes from more complex seeds.

### `sources/base-system/systemd/test/fuzz/fuzz-journald-kmsg/crash-ident-with-spaces`
- **Purpose:** Stress malformed identifier/message parsing with CRs, odd spacing, escapes, NUL-ish bytes, and truncated structure.
- **Important symbols/config:** Targets transition around `syslog_parse_identifier()`, `pl` length adjustments, and `cunescape_length_with_prefix(..., "MESSAGE=")` behavior under non-clean text.
- **Dependencies touched:** Same harness + `dev_kmsg_record()` string slicing (`memchr`/in-place `*e=0`) and post-identifier handling.
- **Integration role:** Regression seed for a prior crash class (implied by filename) in identifier parsing under hostile formatting.
- **Risks:** Mixed control chars may trigger edge conditions in parser assumptions (delimiter placement, length bookkeeping).
- **Study notes:** Compare behavior with ASan/UBSan builds to catch out-of-bounds or bad pointer arithmetic regressions.

### `sources/base-system/systemd/test/fuzz/fuzz-journald-kmsg/dev-null`
- **Purpose:** Reach `_KERNEL_DEVICE` enrichment path using a device id that maps to `/dev/null` (`c1:3`).
- **Important symbols/config:** Metadata line `" DEVICE=..."` is converted via `cunescape_length_with_prefix(..., "_KERNEL_")`; `startswith("_KERNEL_DEVICE=")` then triggers `sd_device_new_from_device_id()`.
- **Dependencies touched:** `sd-device` APIs (`sd_device_new_from_device_id`, `sd_device_get_devname`, `sd_device_get_sysname`, devlink iteration).
- **Integration role:** Ensures parser->udev integration path is fuzzed, not just header/message parsing.
- **Risks:** Device lookup path can introduce allocation and cleanup complexity beyond pure string parsing.
- **Study notes:** Useful for verifying `_UDEV_*` field generation limits (`N_IOVEC_UDEV_FIELDS`).

### `sources/base-system/systemd/test/fuzz/fuzz-journald-kmsg/leak-missing-cleanup`
- **Purpose:** Regression seed for memory cleanup issues in repeated/long metadata processing (filename indicates prior leak).
- **Important symbols/config:** Repeated `DEVICE=` lines plus huge trailing binary/NUL payload stress loop/early-exit paths and `finish:` cleanup (`for (j = 0; j < z; j++) free(...)`).
- **Dependencies touched:** `dev_kmsg_record()` metadata import loop (`N_IOVEC_KERNEL_FIELDS` cap), sd-device enrichment, and cleanup accounting (`z`).
- **Integration role:** Guards against leak reintroduction in abnormal termination paths (`break`, `goto finish`, parse truncation).
- **Risks:** Large malformed tails can cause partial parsing and complex ownership states; cleanup counter drift is the key hazard.
- **Study notes:** Best validated with LSan; track allocations from both `_KERNEL_*` and `_UDEV_*` field creation.

### `sources/base-system/systemd/test/fuzz/fuzz-journald-kmsg/loopback`
- **Purpose:** Exercise device-id parsing with short/compact id form (`n1`), likely net device-number style.
- **Important symbols/config:** Same `_KERNEL_DEVICE` extraction path, but with non-`/dev/*`-style id value; probes alternative `sd_device_new_from_device_id()` interpretation.
- **Dependencies touched:** `journald-kmsg` metadata logic + `sd-device` parser for device-id formats.
- **Integration role:** Broadens corpus coverage across accepted device-id syntaxes.
- **Risks:** Parser/lookup divergence between id formats can leave one branch under-tested without seeds like this.
- **Study notes:** Pair with `subsystem-loopback` to compare behavior of numeric/device vs subsystem-prefixed ids.

### `sources/base-system/systemd/test/fuzz/fuzz-journald-kmsg/subsystem-loopback`
- **Purpose:** Exercise subsystem-qualified device-id parsing (`+net:lo`).
- **Important symbols/config:** Hits `_KERNEL_DEVICE` flow, then subsystem-based resolution in `sd_device_new_from_device_id()` for loopback interface naming.
- **Dependencies touched:** `dev_kmsg_record()` metadata ingestion + `sd-device` subsystem/device-name resolver.
- **Integration role:** Ensures kmsg->udev enrichment remains robust for subsystem-addressed device ids, not only char/block majors.
- **Risks:** Subsystem ids may resolve differently across environments; parser must fail safely when unresolved.
- **Study notes:** Good seed for portability checks; expected behavior may vary by host device namespace, but fuzz harness should remain crash/leak-free.

