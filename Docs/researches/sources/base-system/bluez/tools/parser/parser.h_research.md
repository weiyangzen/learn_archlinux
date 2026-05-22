# Research: `sources/base-system/bluez/tools/parser/parser.h`

## Purpose
Defines the parser framework contract: frame structure, dump/filter flags, runtime state, inline frame readers, indentation/timestamp formatting, and function prototypes for all protocol decoders.

## Important Symbols / Config
- `struct frame`: mutable decode cursor (`ptr`,`len`) plus transport metadata (`handle`,`cid`,`dlci`,`channel`,`ts`, etc.).
- Parser dump flags: `DUMP_ASCII`, `DUMP_HEX`, `DUMP_EXT`, `DUMP_RAW`, `DUMP_VERBOSE`, `DUMP_TSTAMP`, etc.
- Filter flags: `FILT_LMP`, `FILT_RFCOMM`, `FILT_SDP`, `FILT_PPP`, `FILT_SAP`, `FILT_OBEX`, etc.
- `struct parser_t`: global runtime configuration object (`flags`, `filter`, defaults, output fds).
- Inline primitives:
  - `p_filter(...)` (filter check)
  - `p_indent(...)` (prefix/timestamp/indent state machine)
  - `p_get_u8/u16/u32/u64/u128` (cursor advance + byte-order handling)
  - `parse(...)` (top-level packet routing to raw or HCI dump)

## Dependencies
- System networking/time types (`sys/time.h`, `netinet/in.h`).
- Bluetooth and util headers: `bluetooth/bluetooth.h`, `src/shared/util.h`.

## Integration Role
- Core ABI for all files in `tools/parser/`; every decoder consumes `struct frame` and these helpers.
- Declares inter-module state APIs used for protocol association and fragmented stream handling.

## Risks / Edge Cases
- Inline getters do not validate remaining length before advancing; callers must guard.
- Global parser state (`extern struct parser_t parser`) implies non-reentrant decode path.
- One filter constant is unusual: `FILT_CSR` is `0x1000000a` (non-single-bit), so bitmask semantics differ from others.

## Study Notes
- Timestamp rendering has two modes: epoch-style and full local datetime when verbose.
- `p_ba2str` supports anonymized vendor suppression through `DUMP_NOVENDOR`.
