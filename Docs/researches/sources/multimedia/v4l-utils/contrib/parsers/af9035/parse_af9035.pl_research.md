# Research: sources/multimedia/v4l-utils/contrib/parsers/af9035/parse_af9035.pl

Source group: `group-026253-bf1f515108f6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/v4l-utils/contrib/parsers/af9035/parse_af9035.pl`

**Purpose**
- Perl log parser for AF9035-family USB control traffic.
- Consumes text dumps from stdin, pairs control-out (`EP 0x02`) with response-in (`EP 0x81`), and emits decoded, C-like helper calls (`af9035_rd_reg`, `af9035_wr_regs`, `i2c_master_send/recv`, firmware/IR control messages).

**Important symbols/configuration**
- `GetOptions(...)` flags control output filtering: `--hide-*`, `--show_timestamp`, `--debug`, `--hide-errors`.
- `$ctrl_ep = 0x02`, `$resp_ep = 0x81` define the only endpoints processed.
- `%cmd_map` translates numeric firmware protocol opcodes to symbolic names (`CMD_MEM_RD`, `CMD_I2C_WR`, `CMD_FW_DL`, etc.).
- `@stack` stores parsed SEND frames until matching RECV arrives.
- `print_send_recv(...)` is the core decoder/pretty-printer and contains per-command formatting branches (generic I2C, normal I2C, memory RD/WR, firmware, IR, fallback raw).

**Dependencies and input contract**
- Runtime deps: core Perl + `Getopt::Long`.
- Input must match the expected regex line format with timestamps, `EP=<hex>`, and hex byte payload.
- Script parses checksum bytes but does not validate them.

**Integration role**
- Lives under `contrib/parsers`: tooling support, not runtime driver logic.
- Bridges low-level USB dumps to human-readable pseudo-driver operations, useful for debugging, reverse-tracing register/I2C access, and comparing behavior against driver code paths.

**Risks / quirks**
- `GetOptions` appears to have a typo/alias collision: `'hide_wr|hide-rw' => \$hide_rw` (reuses `hide_wr` name); likely intended `hide_rw|hide-rw`.
- SEND/RECV correlation uses `pop @stack` (LIFO). If multiple outstanding commands occur, pairing can misalign (sequence check catches some cases but still noisy).
- `CMD_FW_DL` print path emits `af9015_wr_fw_block(...)` (chip-name mismatch) and formatting looks malformed (missing closing `)` before `;`).
- Parsing is regex-fragile: format drift in upstream logs/analyzers will silently skip lines.
- Error handling is print-based only; no strict validation of lengths/checksum consistency.

**Study notes**
- Fast way to understand behavior: read `print_send_recv` top-to-bottom by command family (generic I2C, I2C, MEM, FW/IR, fallback).
- For reliability improvements, likely first targets are option alias fix, checksum/length validation, and queue-based correlation keyed by sequence.

