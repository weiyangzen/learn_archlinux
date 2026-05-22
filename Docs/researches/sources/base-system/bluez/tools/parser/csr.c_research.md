# Research: sources/base-system/bluez/tools/parser/csr.c

## Purpose
`csr.c` decodes CSR-specific vendor channels, especially BCCMD/PSKEY traffic and selected debug/LMP relay formats.

## Important symbols and config
- Access macros: `CSR_U8/U16/U32/S16`.
- Generic value dump helpers: `bool_dump`, `int16_dump`, `uint32_dump`, `features_dump`, etc.
- PSKEY-specific decoder: `pskey_dump` with many known key IDs.
- BCCMD parser: `bccmd_dump` maps `varid` to specialized/value-less/complex handlers.
- Channel parsers: `cid2str`, `frag2str`, main dispatch in `csr_dump`.

## Dependencies
- `parser.h` primitives and `lmp_dump` for debug tunneled LMP packets.
- Invoked from `hci.c` for CSR manufacturer command/event paths.

## Integration role
Provides deep vendor insight for CSR stacks, including low-level parameter store interactions and firmware variables.

## Risks
- Extensive hard-coded key/varid mappings may lag new firmware revisions.
- Some paths consume fixed offsets from raw buffers (debug type handling), sensitive to packet shape.

## Study notes
- Channel `cid==2` maps to BCCMD.
- Channel `cid==20` contains debug variants; specific types (`0x0f`, `0x10`, `0x12`) bridge to `lmp_dump`.
