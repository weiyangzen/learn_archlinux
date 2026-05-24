# Research: sources/multimedia/v4l-utils/contrib/parsers/az6007/parse_az6007.pl

Source group: `group-026255-f3c93d3c812a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/v4l-utils/contrib/parsers/az6007/parse_az6007.pl`

- **Purpose**
  - Offline Perl parser for az6007 USB/I2C debug dumps (from em28xx-era logs), converting raw transfer lines into readable pseudo-driver calls (`az6007_*`, `mt2063_*`, `drxk_*`, generic `i2c_master_*`).
  - Focuses on two chips behind az6007 I2C bridge: DRX-K demod (`0x52`) and MT2063 tuner (`0xc0`).

- **Important symbols/configuration**
  - CLI flags via `Getopt::Long`: `--show_drxk`, `--show_mt2063`, `--show_other_reqs`, `--show_other_xfer`, `--show_other_lines`, `--show_timestamp`, `--show_all`, `--force_wrt_blocks`.
  - `add_hex_mark($data)`: formats `"aa bb cc"` payload strings into C-array-ish `{0xaa, 0xbb, ...}`.
  - `%mt2063_map`: register-name map for MT2063 single-byte register space.
  - `%drxk_map`: very large DRX-K 32-bit register map (comment says generated from `drxk_map.h`).
  - `parse_mt2063_addr(...)`: decodes MT2063 read/write ops and prints high-level calls.
  - `parse_drxk_addr(...)`: DRX-K decoder with short/long header handling, flag decoding, block-vs-scalar transfer logic, and fallback parse-error path.
  - `i2c_decode(...)`: normalizes az6007 control-transfer payload into I2C address/data/read-write semantics.
  - `%req_map`: guessed map for FX2/az6007 vendor requests for non-I2C control traffic.
  - Main loop regex-parses each log line into setup bytes + direction + payload.

- **Dependencies**
  - Perl modules: `strict`, `Getopt::Long`, `Switch`.
  - `Switch` is imported but not used in this file; it is non-core/deprecated in many Perl setups, so it can be an avoidable runtime dependency.

- **Integration role**
  - Sits in `contrib/parsers`: analysis tooling, not runtime media stack code.
  - Bridges raw USB control/I2C logs to driver-like traces to help reverse/debug az6007 + DRX-K/MT2063 behavior and firmware interactions.
  - `--force_wrt_blocks` suggests use in firmware/microcode dump analysis where symbolic register decoding is less useful.

- **Risks / correctness concerns**
  - `add_hex_mark` validation loop appears malformed: `for (my $i = 0; $i++; $i < length($data))` (condition/update likely swapped), so syntax checks may never execute as intended.
  - Same function uses regex `/0-9A-Fa-f/` (missing `[]`), likely not doing intended hex-digit validation.
  - Multiple `printf` format/argument mismatches in DRX-K non-flag paths (placeholder count vs args), so emitted pseudo-calls can be wrong/misaligned.
  - DRX-K short-format register assembly uses expressions like `($r1 & 0x0f << 16)`; precedence/parenthesization is ambiguous and likely wrong for intended bit placement.
  - `%drxk_map` includes duplicate keys; later entries overwrite earlier ones silently (Perl hash behavior), which may hide intended symbolic names.
  - Parser is highly format-coupled to expected dump lines; slight log format drift will drop into generic/unparsed paths.

- **Study notes**
  - Treat outputs as investigative hints, not ground truth source reconstruction.
  - For DRX-K analysis, verify generated calls against raw bytes when flags/long-format headers are involved.
  - If using in modern environments, first harden formatting/parsing bugs above to improve trustworthiness before large-scale trace studies.

