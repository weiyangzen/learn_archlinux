# Research: sources/desktop/qtbase/util/wasm/preload/wasm_binary_tools.py

Source group: `group-017503-b6084f03858e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/util/wasm/preload/wasm_binary_tools.py`

### Purpose
Parses a WebAssembly shared object (`.wasm`) to extract dynamic library dependencies listed in the `dylink.0` custom section, then prints them when run as a CLI tool.

### Important symbols / configuration
- `class WasmBinary`
  - `__init__(filepath)`: loads full binary into memory, validates preamble, parses subsections.
  - `get_dependencies()`: returns collected dependency names.
  - `_get_leb()`: decodes unsigned LEB128 integers (used for wasm lengths/counts).
  - `_get_string()`: reads wasm length-prefixed UTF-8 strings.
  - `_check_preamble()`:
    - Verifies magic (`0x6d736100` via little-endian unpack).
    - Asserts `self._binary[8] == 0` (expects first section to be custom/dylink).
    - Reads section size/name and asserts custom section name is `"dylink.0"`.
  - `_parse_subsections()`:
    - Iterates dylink subsections until section end.
    - Handles `WASM_DYLINK_NEEDED = 0x2` to collect `needed` dynamic libs.
    - Skips all other subsection types by size.
- CLI entrypoint (`__main__`):
  - Usage: `python wasm_binary_tools.py <shared_object>`
  - Prints one dependency per line.

### Dependencies
- Standard library only: `sys`, `struct`.
- Implicit format dependency: Emscripten dylink metadata layout (`dylink.0`, subsection type `0x2`).

### Integration role
Likely used in Qt’s WASM preload/deployment flow to discover transitive runtime `.wasm` shared-library requirements and feed packaging/loading logic.

### Risks / limitations
- Uses `assert` for format validation; running Python with optimizations (`-O`) disables asserts and weakens checks.
- No explicit bounds/error handling for malformed/truncated binaries (can raise `IndexError`/decode errors).
- Assumes `dylink` custom section is first (`self._binary[8] == 0`), which may fail for valid but differently ordered binaries.
- Reads entire file into memory; fine for typical wasm sizes but not streaming-safe.

### Study notes
- Core parsing pattern is “cursor + LEB128 + length-prefixed strings”.
- `self._end` limits parsing scope to the `dylink.0` section, preventing accidental reads into later sections.
- Good candidate for hardening: replace asserts with explicit exceptions and add defensive bounds checks.

