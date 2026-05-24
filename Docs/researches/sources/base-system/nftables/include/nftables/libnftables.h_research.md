# Research: sources/base-system/nftables/include/nftables/libnftables.h

Source group: `group-004174-2f3d5b4cb103`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/nftables/include/nftables/libnftables.h`

### Purpose
Public C API header for `libnftables` context-based usage. It exposes lifecycle, I/O, parsing/execution entry points, and behavior flags needed to run nftables commands from applications (buffer or file) instead of only via CLI.

### Important symbols and configuration
- `struct nft_ctx` is opaque; all operations are context-driven.
- Lifecycle:
  - `nft_ctx_new(uint32_t flags)` with `NFT_CTX_DEFAULT`
  - `nft_ctx_free(...)`
- Execution control:
  - Dry-run toggles: `nft_ctx_get_dry_run`, `nft_ctx_set_dry_run`
  - Optimization flags via `nft_ctx_get_optimize` / `nft_ctx_set_optimize`, currently `NFT_OPTIMIZE_ENABLED`
- Input flags:
  - `NFT_CTX_INPUT_NO_DNS`, `NFT_CTX_INPUT_JSON`
  - `nft_ctx_input_get_flags`, `nft_ctx_input_set_flags`
- Output flags:
  - Reverse DNS/service resolution, stateless/handle/json/echo/guid, numeric formatting controls, terse mode
  - Aggregated `NFT_CTX_OUTPUT_NUMERIC_ALL`
  - `nft_ctx_output_get_flags`, `nft_ctx_output_set_flags`
- Debug mask:
  - `enum nft_debug_level` (scanner/parser/evaluation/netlink/mnl/proto_ctx/segtree)
  - `nft_ctx_output_get_debug`, `nft_ctx_output_set_debug`
- Output/error stream and buffering APIs:
  - `nft_ctx_set_output`, `nft_ctx_buffer_output`, `nft_ctx_unbuffer_output`, `nft_ctx_get_output_buffer`
  - Same pattern for error stream
- Context environment:
  - Include paths: `nft_ctx_add_include_path`, `nft_ctx_clear_include_paths`
  - Variables: `nft_ctx_add_var`, `nft_ctx_clear_vars`
- Command entry points:
  - `nft_run_cmd_from_buffer`
  - `nft_run_cmd_from_filename`

### Dependencies
- Standard headers only in this file: `<stdint.h>`, `<stdio.h>`, `<stdbool.h>`.
- Runtime coupling is implied to nftables internals/netlink stack, but not defined here.

### Integration role
This is the embedding boundary for external consumers. Callers configure one `nft_ctx`, set I/O/debug/format behavior, then submit commands. It likely underpins both library users and parts of CLI behavior through shared parsing/evaluation machinery.

### Risks and cautions
- Flag APIs are raw bitmasks; invalid/combined values are not validated at type level.
- `FILE *` ownership/lifetime semantics are not documented here; misuse can cause stream issues.
- Buffered output/error retrieval returns `const char *`; lifetime and invalidation rules are unspecified in header.
- Return-code meanings (`int`) are undocumented here; callers need implementation/docs for robust error handling.
- Thread-safety/reentrancy guarantees are not stated; assume context isolation is required.

### Study notes
- Follow-up should inspect implementation/docs to confirm:
  - Exact meaning of each return code.
  - Memory/ownership rules for stream setters and buffer getters.
  - Whether debug/output/input flags are orthogonal or have precedence interactions.
  - Whether JSON input/output flags alter parser/executor behavior or only formatting.

