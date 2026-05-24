# Research: sources/multimedia/sof/tools/tune/common/sof_check_blob_header.m

Source group: `group-026227-f725592b9e77`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/sof/tools/tune/common/README.md`
- **Purpose:** High-level usage notes for common Octave scripts that convert SOF control byte blobs into formats consumable by `sof-ctl` or topology files.
- **Important symbols/configuration:** Requires GNU Octave `>=4.0.0` and `octave-signal`; shows `sof-ctl` usage with `-s` (CSV) and `-b set` (binary), and topology export naming (`{name}_priv`).
- **Dependencies:** External `sof-ctl` tool and Octave runtime/packages.
- **Integration role:** Entry-point documentation for tuning/export workflow; maps generated files to runtime control application paths.
- **Risks:** Function names in docs (`alsactl_write`, `blob_write`) differ from file function names (`sof_alsactl_write`, `sof_blob_write`), which can confuse invocation.
- **Study notes:** Treat this file as interface contract for outputs; verify examples against actual function names/scripts in this directory.

### `sources/multimedia/sof/tools/tune/common/sof_alsactl_write.m`
- **Purpose:** Export a byte blob (`blob8`) into CSV of 32-bit values for `sof-ctl` control writes.
- **Important symbols/configuration:** Calls `sof_check_blob_header`; pads blob to 4-byte boundary; packs little-endian 4-byte groups into `uint32`.
- **Dependencies:** `sof_check_blob_header`, `sof_check_create_dir`, Octave file I/O.
- **Integration role:** Produces text-form control payloads compatible with `sof-ctl -s`.
- **Risks:** Uses `fprintf(...,'%ld')` for `uint32` values, which may display signed interpretation on some setups.
- **Study notes:** Conversion logic (`k = 2.^[0 8 16 24]`) documents expected byte order.

### `sources/multimedia/sof/tools/tune/common/sof_blob_write.m`
- **Purpose:** Write raw `blob8` bytes as binary output and print a hex dump to stdout.
- **Important symbols/configuration:** Header validation via `sof_check_blob_header`; file opened in `'wb'`; line-oriented hex dump (16 bytes/line).
- **Dependencies:** `sof_check_blob_header`; intended directory helper.
- **Integration role:** Generates binary payload for `sof-ctl -b set`.
- **Risks:** Calls `check_create_dir(fn)` (missing `sof_` prefix) unlike other files; likely runtime failure unless alias exists.
- **Study notes:** Function behavior is nearly mirrored by `sof_ucm_blob_write`, indicating shared export pattern.

### `sources/multimedia/sof/tools/tune/common/sof_check_blob_header.m`
- **Purpose:** Validate TLV-like blob header before export operations.
- **Important symbols/configuration:** Expects first word `SOF_CTRL_CMD_BINARY = 3`; expects bytes 5–8 to encode payload size where `blob_bytes == header_bytes + 8`; helper `b2w` decodes 4-byte little-endian word.
- **Dependencies:** Pure local logic (`bitshift`, `int32`), no external tools.
- **Integration role:** Central guard function used by all blob writers to prevent malformed output propagation.
- **Risks:** Comment says input is `int8`; negative byte values could corrupt `b2w` math if not actually `uint8`.
- **Study notes:** Error text hints compatibility dependency on `sof-ctl` version (“Is installed sof-ctl up-to-date?”).

### `sources/multimedia/sof/tools/tune/common/sof_check_create_dir.m`
- **Purpose:** Ensure destination directory exists before writing files.
- **Important symbols/configuration:** `fileparts(fn)` + `exist(filepath, "dir")` + `mkdir(filepath)`.
- **Dependencies:** Octave filesystem primitives only.
- **Integration role:** Shared utility to avoid write failures on missing output directories.
- **Risks:** If `fn` has no directory component, `filepath` may be empty; behavior of `mkdir('')` can be problematic.
- **Study notes:** Header comment still references `check_create_dir(fn)` naming, while function is `sof_check_create_dir`.

### `sources/multimedia/sof/tools/tune/common/sof_get_abi.m`
- **Purpose:** Obtain ABI header bytes by invoking `sof-ctl` and reading generated binary.
- **Important symbols/configuration:** Defaults: `ipc_ver=3`, `type=0`, `param_id=0`; IPC3 command `sof-ctl -g %d -t %d -b -o`; IPC4 command `sof-ctl -i 4 -g %d -p %d -b -o`.
- **Dependencies:** External `sof-ctl`, shell `system()`, temp file I/O and `delete`.
- **Integration role:** Produces canonical ABI header bytes for subsequent blob construction/tuning scripts.
- **Risks:** Uses fixed temp filename `eq_get_abi.bin` (collision risk in concurrent runs); hard failure if `sof-ctl` missing.
- **Study notes:** Local helper `w32b()` is defined but unused in this file segment.

### `sources/multimedia/sof/tools/tune/common/sof_tplg2_write.m`
- **Purpose:** Export blob into topology v2-style config block (`Object.Base.data."<component>"`).
- **Important symbols/configuration:** Validates header then strips first 8 bytes; requires post-strip length multiple of 4; writes hex bytes in rows of 8.
- **Dependencies:** `sof_check_blob_header`, `sof_check_create_dir`, Octave date/file I/O.
- **Integration role:** Bridges runtime control blob format into topology-source embedding format for component data sections.
- **Risks:** Strict 4-byte multiple check aborts instead of padding; unusual character in error string suggests minor typo/encoding issue.
- **Study notes:** Supports optional `comment` and `howto` metadata lines for traceability in generated configs.

### `sources/multimedia/sof/tools/tune/common/sof_tplg_write.m`
- **Purpose:** Export blob into legacy `CONTROLBYTES_PRIV(<name>_priv, ...)` topology macro format.
- **Important symbols/configuration:** Validates header, strips 8-byte TLV header, pads to 4-byte boundary, emits backtick-continued `bytes` string in 8-byte rows.
- **Dependencies:** `sof_check_blob_header`, `sof_check_create_dir`, Octave file/date functions.
- **Integration role:** Produces include-ready topology fragments compatible with legacy control-bytes macro workflows.
- **Risks:** Output formatting is macro-syntax sensitive; any quoting/line-continuation change can break topology parsing.
- **Study notes:** Unlike `sof_tplg2_write`, this path pads incomplete final dword rather than erroring.

### `sources/multimedia/sof/tools/tune/common/sof_ucm_blob_write.m`
- **Purpose:** Export blob for UCM2 `cset-tlv` binary usage and print hex dump.
- **Important symbols/configuration:** Same core flow as binary writer: validate header, write raw `'uint8'`, print 16-byte-per-line hex.
- **Dependencies:** `sof_check_blob_header`, `sof_check_create_dir`.
- **Integration role:** Provides UCM2-oriented packaging of the same control blob structure.
- **Risks:** Functionally duplicated logic with `sof_blob_write`; duplication increases maintenance drift risk.
- **Study notes:** Copyright/update year (2024) suggests this is a newer specialization rather than core writer replacement.

