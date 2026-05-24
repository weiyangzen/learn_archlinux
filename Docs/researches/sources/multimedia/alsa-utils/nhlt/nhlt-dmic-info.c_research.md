# Research: sources/multimedia/alsa-utils/nhlt/nhlt-dmic-info.c

Source group: `group-023234-f380d38536d5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/alsa-utils/nhlt/Makefile.am`
- **Purpose**: Defines build/install metadata for the `nhlt` utility subdir in `alsa-utils`.
- **Important symbols/config**:
  - `AM_CPPFLAGS = -I$(top_srcdir)/include` injects project-wide headers.
  - `bin_PROGRAMS = nhlt-dmic-info` builds one executable.
  - `nhlt_dmic_info_SOURCES = nhlt-dmic-info.c` maps target to source.
  - `man_MANS` and `EXTRA_DIST` include/install `nhlt-dmic-info.1`.
- **Dependencies**: Automake conventions and top-level include directory; no extra libs declared here.
- **Integration role**: Wires this tool into normal `make`/`make install` and manpage packaging.
- **Risks**: If generated headers from `include/` change, this target inherits that coupling implicitly.
- **Study notes**: This file is minimal; most behavior and compatibility questions are in `nhlt-dmic-info.c`.

### `sources/multimedia/alsa-utils/nhlt/nhlt-dmic-info.1`
- **Purpose**: User-facing CLI manual for extracting DMIC array data from ACPI NHLT into JSON.
- **Important symbols/config**:
  - Default input path documented as `/sys/firmware/acpi/tables/NHLT`.
  - `-f/--file` input override, `-o/--output` output file, `-h/--help`.
- **Dependencies**: Assumes Linux ACPI table exposure and valid NHLT binary format.
- **Integration role**: Primary operator documentation matching installed binary name.
- **Risks**:
  - Manpage does not document `-v` (implemented in C) and does not mention debug behavior.
  - Keeps “None known” bugs section despite multiple runtime validation failure paths in code.
- **Study notes**: Compare this page against CLI parser in C; option coverage is not perfectly aligned.

### `sources/multimedia/alsa-utils/nhlt/nhlt-dmic-info.c`
- **Purpose**: Parses binary ACPI NHLT tables and emits DMIC microphone-array metadata as JSON.
- **Important symbols/config**:
  - Layout constants: `ACPI_HDR_SIZE`, `NHLT_EP_HDR_SIZE`, `VENDOR_MIC_CFG_SIZE`.
  - Default input: `NHLT_FILE` (`/sys/firmware/acpi/tables/NHLT`).
  - Parsing helpers: `get_u8`, `get_s16le`, `get_u32le` (manual little-endian decoding).
  - Main pipeline: `nhlt_to_json` -> `nhlt_table_to_json` -> `nhlt_dmic_ep_to_json` -> `nhlt_dmic_config`.
  - Endpoint filtering: only `link_type == 2` (PDM) and `config_type == 1` (mic array).
- **Dependencies**:
  - libc/POSIX I/O (`stat/open/read/fopen/getopt_long`), ACPI NHLT binary schema expectations.
  - Includes `aconfig.h` from project config path.
- **Integration role**: Standalone diagnostic/export utility in `alsa-utils` for firmware/driver/audio debugging workflows.
- **Risks**:
  - CLI inconsistencies: help title typo (`nhtl-dmic-json`), `case 'd'` exists but no `-d` option defined, manpage/code option drift (`-v` undocumented in manpage).
  - Rigid struct-size assumptions may fail on future/vendor NHLT variants.
  - JSON writing is stream-based and manual; partial output can occur before parse failure.
  - Returns mixed negative errno-style values and `EXIT_*` mapping; callers only see success/failure.
- **Study notes**:
  - Robustness checks are present: table-size match, ACPI checksum, endpoint bounds checks, short-read handling.
  - Output intentionally omits default/sentinel fields (angles ±180 special-case, zero-value suppression), so absent keys can mean “default/unknown,” not parse failure.
  - `debug` global is effectively unused in current option table path.

