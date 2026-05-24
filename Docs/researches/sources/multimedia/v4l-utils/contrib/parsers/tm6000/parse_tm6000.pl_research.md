# Research: sources/multimedia/v4l-utils/contrib/parsers/tm6000/parse_tm6000.pl

Source group: `group-026263-96651595c1ce`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/v4l-utils/contrib/parsers/tm6000/parse_tm6000.pl`

**Purpose**
- Offline log parser for tm6000/tm6010 USB control-transfer debug dumps.
- Converts raw transfer lines into C-like helper calls (`tm6000_read`, `tm6000_write`, GPIO/IR helpers) so developers can replay or reason about device register traffic.

**Important symbols / configuration**
- CLI flags via `Getopt::Long`:
  - `--show_other_lines`: keep non-matching input lines.
  - `--show_timestamp`: prepend captured timestamp text.
  - `--show_all`: enables both.
- `add_hex_mark($data)`:
  - Converts `"aa bb cc"` payload text into `{0xaa, 0xbb, 0xcc}`.
  - Returns `NULL` on empty payload; special text if payload contains “ERROR”.
- `%regs`:
  - Large req+register-name map (primarily `REQ_05`, `REQ_07`, `REQ_08`) to symbolic constants.
- `%gpio`:
  - Maps GPIO selector values to `GPIO_n` symbolic names.
- Main parser regex:
  - Extracts timestamp, `bmRequestType`, `bRequest`, `wValue`, `wIndex`, `wLength`, direction arrows, payload.

**Dependencies**
- Perl core + `strict` + `Getopt::Long`.
- No external modules or build integration; reads from `STDIN`/files (`<>`).

**Integration role**
- Lives under `contrib/parsers`, so it is a developer utility, not runtime library code.
- Bridges kernel/driver debug output and human-readable/register-symbolic interpretation for V4L/tm6000 bring-up/debug workflows.

**Risks / correctness concerns**
- `add_hex_mark` validation loop appears broken:
  - `for (my $i = 0; $i++; $i < length($data))` uses `$i++` as condition, so loop never executes from zero; syntax validation is effectively disabled.
- `%regs` includes duplicate keys (e.g., several `0x07d8`… entries); Perl hash keeps only the last one, silently dropping earlier aliases (TM6000 vs TM6010 name collisions).
- At least one `printf` call passes extra args (`tm6000_write_gpio` branch with `$wlen`) that are ignored; harmless at runtime but misleading for maintainers.
- Comments mention em28xx/az6007 lineage; file is tm6000-specific now, so historical comment drift may confuse readers.

**Study notes**
- Request dispatch is primarily by `bRequest` (`$req`) and direction (`$reqtype >= 0x80` for device-to-host reads).
- For `REQ_05/07/08` with small `wValue`, script synthesizes `register = ($req << 8) | $wValue` and resolves symbol via `%regs`.
- Unknown patterns fall back to generic `tm6000_read/write` prints, preserving decode coverage even when maps are incomplete.

