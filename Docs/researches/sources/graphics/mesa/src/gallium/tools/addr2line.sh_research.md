# Research: sources/graphics/mesa/src/gallium/tools/addr2line.sh

Source group: `group-021348-9c5e604d5a2b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/gallium/tools/addr2line.sh`

### Purpose
Post-processes Gallium/glibc-style symbol traces from a text file and rewrites raw `binary(+0xADDR)` entries into human-readable function names using `addr2line`.

### Important symbols and configuration
- `input="$1"`: input trace file path.
- `dir="$(mktemp -d)"`: temp workspace for grouped address lists.
- `lastbin`, `i`: track current binary and index temp files per binary.
- First `sed`:
  - Extracts `BIN ADDR` from lines matching `.../path(+0x...)`.
  - Pattern: `s|([^ ]*/[^ ]*)\(\+0x([^)]*).*|\1 \2|p`
- `sort | uniq`: deduplicates `(binary,address)` pairs before resolution.
- Per-binary temp files:
  - `N.addrs.bin`: binary path
  - `N.addrs`: list of hex offsets
- `addr2line -p -e "$bin" -a -f`:
  - resolves each address to function/location text.
- Second `sed` builds rewrite rules:
  - turns `0xADDR: SYMBOL` into `s|BIN(+0xADDR)|SYMBOL|g`
- Final `sed -f - "$input"` applies all generated substitutions to original input.

### Dependencies
- Runtime tools: `bash`, `mktemp`, `sed` (extended regex), `sort`, `uniq`, `addr2line`, `rm`, `rmdir`.
- Relies on GNU-style `addr2line` output format (specifically lines like `0x...: ...`).

### Integration role
Utility tool in Gallium’s tooling pipeline for turning noisy crash/debug symbol dumps into readable stack/function text, likely used during local debugging or log triage rather than build-time.

### Risks / edge cases
- Parsing assumes no spaces in binary paths (`read bin addr` split on whitespace).
- Regex is tied to a specific symbol text shape; unexpected trace formats are ignored.
- Generated `sed` script only rewrites where text exactly matches `BIN(+0xADDR)` form.
- If interrupted early, temp directory cleanup may be incomplete (no trap handler).
- Potentially expensive for very large inputs due to full sort/uniq pass.

### Study notes
- The script intentionally batches by binary to minimize repeated `addr2line` invocations.
- It uses a two-phase approach: extract/dedup addresses, then synthesize a rewrite program.
- Good candidate for hardening with `trap` cleanup and safer input handling if paths with spaces are possible.

