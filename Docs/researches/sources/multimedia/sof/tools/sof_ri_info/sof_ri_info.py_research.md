# Research: sources/multimedia/sof/tools/sof_ri_info/sof_ri_info.py

Source group: `group-026166-f1702d017f9e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/sof/tools/sof_ri_info/sof_ri_info.py`

### Purpose
Parses SOF firmware `.ri` binaries and prints structured metadata for:
- Extended manifest (`$AE1` / `XMan`)
- CSE/CPD manifest (`$CPD`) and nested CSS manifests
- ADSP manifest (`$AM1`) and module entries (`$AME`)
- Optional DSP memory utilization view (platform layout + `.lmap`)
- Optional “erase variable fields” output for reproducible hash comparison

### Important symbols and configuration
- `KNOWN_KEYS`: maps RSA modulus byte arrays to named Intel/community keys for CSS manifest key identification.
- CLI (`parse_params()`):
  - Visibility: `--verbose`, `--headers`, `--no_headers`, `--no_modules`, `--full_bytes`, `--no_colors`
  - Parsing control: `--no_cse`, `--no_memory`
  - Reproducibility path: `--erase_vars <output>`
- Parsing pipeline:
  - `parse_fw_bin()` orchestrates parse order and fixed ADSP offset jump (`ext_mft_length + 0x2000`).
  - `parse_extended_manifest*`, `parse_cse_manifest()`, `parse_css_manifest_4()`, `parse_mft_extension()`, `parse_adsp_manifest*()`.
- Data model:
  - `Attribute` subclasses (`Auint`, `Abytes`, `Amodulus`, etc.) control formatting/output semantics.
  - `Component` tree (`cdir`/`adir`) is the in-memory parsed representation.
- Memory mapping:
  - `DSP_MEM_SPACE_EXT` maps platform tags (`apl`, `tgl`, `adl-s`, etc.) to top-level DSP memory regions.
  - `FwBin.populate_mem_map()` fills with module segments from parsed ADSP entries.
- Erasure helpers:
  - `Erase*()` and `EraseVariables()` replace variable binary regions with deterministic padding and emit SHA-256.

### Dependencies
- Standard library only: `sys`, `argparse`, `struct`, `io`, `pathlib`, `hashlib`.
- No external package/runtime dependency beyond Python 3.6+ (`assert sys.version_info >= (3, 6)`).
- Relies on SOF binary format invariants and naming conventions (file path used for platform detection).

### Integration role
- Tooling endpoint for firmware inspection/debugging in SOF build/sign workflows.
- Bridges raw binary layout to human-readable diagnostics and module/memory accounting.
- Supports binary comparison workflows by neutralizing variable signed regions.

### Risks and limitations
- Strong format assumptions:
  - Many `assert` and fixed offsets (`+0x2000`, extension lengths) can hard-fail on variant/updated formats.
- Endianness is implicit/native in `struct.unpack('I'/'H'/'B')`; likely works on little-endian hosts but not explicitly enforced (`'<I'` etc. mostly not used).
- Key matching is exact-bytes only; unknown/new keys show as “Unknown key” until hardcoded.
- Platform memory map heuristic is filename/path substring-based; misnaming leads to wrong/unknown memory layout.
- `EraseVariables()` currently always takes the “massive erasure” branch (`if True`), so finer-grained path is dead code.
- Error handling is mixed (exceptions/asserts/prints), making automation less robust for malformed inputs.

### Study notes
- Start reading at `main()` -> `parse_fw_bin()` to understand parse flow.
- Treat `Component` + `Attribute` as the central abstraction; all parsers populate this tree, all output comes from `dump_info()`.
- For format evolution, primary extension point is `parse_mft_extension()` and `KNOWN_KEYS`.
- For portability/hardening, first targets are explicit little-endian unpacking and replacing asserts with structured validation errors.

