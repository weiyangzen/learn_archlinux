# Research: sources/base-system/systemd/src/udev/dmi_memory_id/dmi_memory_id.c

Source group: `group-008873-8e9f84ab577d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/systemd/src/udev/dmi_memory_id/dmi_memory_id.c`

### Purpose
Parses SMBIOS/DMI tables and emits memory-related key/value attributes (to stdout) for udev consumption, focused on:
- Physical Memory Array (Type 16)
- Memory Device (Type 17)

It supports reading from live sysfs DMI tables or a binary dump (`--from-dump`).

### Important symbols and configuration
- `SYS_ENTRY_FILE` = `/sys/firmware/dmi/tables/smbios_entry_point`
- `SYS_TABLE_FILE` = `/sys/firmware/dmi/tables/DMI`
- `SUPPORTED_SMBIOS_VER` is defined but not enforced in this file.
- Endianness helpers: `WORD`, `DWORD`, `QWORD` via unaligned little-endian reads.
- Entry decoding paths:
1. `smbios3_decode()` for `_SM3_`
2. `smbios_decode()` for `_SM_`
3. `legacy_decode()` for `_DMI_`
- Core table walker: `dmi_table_decode()`
- Type-specific emitter: `dmi_decode()`
- Per-field emitters normalize values and print variables like:
  - `MEMORY_ARRAY_*`
  - `MEMORY_DEVICE_<slot>_*`
  - `MEMORY_ARRAY_NUM_DEVICES`

### Dependencies
Internal systemd utilities:
- I/O/logging/options: `fileio.h`, `options.h`, `help-util.h`, `main-func.h`, `udev-util.h`
- parsing/safety helpers: `string-util.h`, `utf8.h`, `unaligned.h`, `alloc-util.h`
- output/help formatting: `format-table.h`
- misc build/runtime glue: `build.h`

### Integration role
This is a small systemd userspace probe tool in the udev stack: it converts firmware SMBIOS binary structures into stable text properties that udev rules or higher-level components can consume for hardware identification/inventory.

### Risks / edge cases
- Parsing is defensive but “best effort”: malformed structures cause early break from iteration.
- Unknown/out-of-spec enum values are surfaced as `"<OUT OF SPEC>"` rather than dropped.
- String indices may produce `"<BAD INDEX>"`; invalid UTF-8/control-char strings are filtered.
- Slot numbering increments per Type 17 record encountered; sparse/malformed tables can affect perceived device indexing.
- `SUPPORTED_SMBIOS_VER` not checked may allow newer fields without explicit version gating.
- Some types noted untested in comment (37, 42), though this file only decodes 16/17.

### Study notes
- Good reference example of SMBIOS variable-length structure walking (`formatted section + string-set terminator`).
- Clear pattern of length-gated field decoding (`if (h->length < X) break`) to avoid OOB reads.
- Output contract is simple stdout env-style lines, making behavior easy to test with dump fixtures.
- Useful to compare against SMBIOS spec sections 7.17/7.18 when extending enums or field handling.

