# Research: sources/multimedia/alsa-utils/topology/nhlt/nhlt-processor.c

Source group: `group-023254-939c73eba4bf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/alsa-utils/topology/nhlt/Makefile.am`

- **Purpose**: Builds the NHLT topology preprocessor plugin as a loadable ALSA topology module (`libalsatplg_module_nhlt.la`).
- **Important symbols/configuration**:
  - `alsatplg_module_nhlt_LTLIBRARIES`: declares plugin target.
  - `alsatplg_module_nhltdir = @ALSA_TOPOLOGY_PLUGIN_DIR@`: install location controlled by configure substitution.
  - `AM_CFLAGS`: strict warnings, hidden symbols, includes for shared headers.
  - `AM_LDFLAGS`: module/no-version/no-undefined style plugin linkage.
  - `libalsatplg_module_nhlt_la_SOURCES`: main processor + Intel DMIC/SSP helpers.
  - `noinst_HEADERS`: internal protocol/layout headers (not installed).
  - `libalsatplg_module_nhlt_la_LIBADD = @ALSA_LIBS@`: ALSA dependency linkage.
- **Dependencies**: Autotools/libtool, ALSA dev/libs, internal topology include tree.
- **Integration role**: Registers as an ALSA topology plugin artifact under plugin directory for runtime pre-processing.
- **Risks**: `-no-undefined` can break builds if platform/configure misses symbols; tight coupling to Intel-specific NHLT sources.
- **Study notes**: Good entry point to understand composition and where platform-specific parsing lives (`intel/dmic*`, `intel/ssp*`).

## `sources/multimedia/alsa-utils/topology/nhlt/nhlt-processor.c`

- **Purpose**: Implements the NHLT topology plugin pipeline: collect DAI params (DMIC/SSP), build NHLT ACPI-like blob, wrap with SOF manifest TLV, and merge into topology `SectionData`.
- **Important symbols/configuration**:
  - Constants: `MAX_ENDPOINT_COUNT`, `ALSA_BYTE_CHARS`, `SOF_ABI_CHARS`, `SOF_MANIFEST_DATA_TYPE_NHLT`.
  - Data structs: `sof_manifest_tlv`, `sof_manifest`.
  - Core flow:
    - `SND_TOPOLOGY_PLUGIN_DEFINE_FUNC(nhlt)` entrypoint.
    - `nhlt_ssp_init_params` / `nhlt_dmic_init_params`, then per-DAI `*_set_params`.
    - `do_nhlt()` -> `nhlt_create()` + `manifest_create()` + `merge_manifest_data()`.
  - Optional debug/binary outputs:
    - `debug_print_nhlt()` gated by `NHLT_DEBUG`.
    - `save_nhlt_binary()` gated by config key `Define.NHLT_BIN`.
- **Dependencies**:
  - ALSA config APIs: `snd_config_search`, `snd_config_get_string`, `snd_config_merge`, iterators.
  - Intel NHLT builders: `intel/intel-nhlt.h`, `intel/dmic-nhlt.h`, `intel/ssp-nhlt.h`.
  - NHLT layout definitions from `nhlt.h`.
- **Integration role**: Final pre-processing stage that injects NHLT payload bytes into existing SOF ABI section (`SectionData` → `"SOF ABI"` → `"bytes"`), enabling firmware/topology consumers to receive NHLT data.
- **Risks**:
  - `MAX_ENDPOINT_COUNT` fixed at 20; no explicit bound checks when appending SSP/duplex endpoints.
  - `manifest_create()` writes count low byte + `count >> 2`; likely suspicious for a 16-bit field split (could be intended `>> 8`).
  - Plugin returns `0` even after `do_nhlt()` error (logs only), potentially masking failures.
  - `merge_manifest_data()` uses `new_bytes` without explicit NULL init before error path.
  - Signature assignment via `*((uint32_t *)sig)` depends on endianness/alignment assumptions.
- **Study notes**:
  - Trace exact expected `"SOF ABI"` bytes string format to validate `SOF_ABI_CHARS == 29` and parsing offsets.
  - Inspect DMIC/SSP helper implementations to confirm endpoint length correctness and ownership/lifetime expectations.

## `sources/multimedia/alsa-utils/topology/nhlt/nhlt.h`

- **Purpose**: Defines NHLT constants and packed binary layout structs used to serialize ACPI NHLT-style tables and endpoint payloads.
- **Important symbols/configuration**:
  - Link/device/direction enums-like macros (`NHLT_LINK_TYPE_*`, `NHLT_DEVICE_ID_*`, `NHLT_ENDPOINT_DIRECTION_*`).
  - Mic array and microphone geometry/config macros.
  - Packed structs for variable-length encoding:
    - `specific_config`, `format_config`, `formats_config`.
    - `endpoint_descriptor`.
    - ACPI header `efi_acpi_description_header`.
    - Top-level `nhlt`.
- **Dependencies**: Standard `<stdint.h>` only; used by processor and Intel backend sources.
- **Integration role**: Canonical ABI contract between plugin logic and binary output format; defines exact byte layout for merged NHLT payload.
- **Risks**:
  - Heavy reliance on `__attribute__((packed))` and flexible arrays; easy to misuse size/offset calculations.
  - Endianness is implicit (host writes fields directly), so portability assumptions should be reviewed.
  - Macro set is constant-based (not enum), so invalid values are possible without additional validation.
- **Study notes**:
  - Compare these layouts with the referenced NHLT/ACPI specs to validate field ordering and width.
  - Focus on how `endpoint_descriptor.length` and trailing flexible payloads are constructed in Intel-specific builders.

