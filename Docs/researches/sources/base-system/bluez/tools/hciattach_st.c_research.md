# Research: sources/base-system/bluez/tools/hciattach_st.c

## Purpose
ST-specific helper module for STLC2500/BGB2xx initialization and firmware/settings file transfer.

## Important Symbols / Config
- `do_command()`: generic command transport and response parser for command-complete packets.
- `load_file()`: scans firmware directory for versioned `STLC2500_R<ver>_*.ptc/.ssf` files and streams chunks via vendor OCF `0x002e` with sequence checks.
- `stlc2500_init()`:
- Reads revision/version.
- Loads patch (`.ptc`) and static settings (`.ssf`) when available.
- Writes BDADDR via vendor command and resets to apply.
- `bgb2xx_init()` performs similar shorter path for BGB2xx.

## Dependencies
- BlueZ BDADDR helpers and shared attach transport.
- Firmware filesystem under `/lib/firmware` fallback `.`.

## Integration Role
- Vendor extension backend used by `hciattach` for `stlc2500` and `bgb2xx` types.

## Risks
- Firmware discovery uses filename heuristics and suffix matching; naming mismatches silently skip files.
- Packet-level response checks are relatively shallow for complex transfer failures.

## Study Notes
- The module preserves operation even when optional patch/settings files are missing (`-ENOENT` paths print warnings).
