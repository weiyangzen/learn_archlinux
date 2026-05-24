# Research: sources/graphics/mesa/src/gallium/drivers/ethosu/mlw_codec/include/mlw_decode.h

Source group: `group-021029-06fc587c9e51`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/gallium/drivers/ethosu/mlw_codec/include/mlw_decode.h`

**Purpose**
- Public C API for decoding Ethos-U compressed weight streams into signed 16-bit weight elements.
- Defines the decode result container and lifecycle (`decode` + `free`).

**Important symbols / configuration**
- `ml_decode_result_t`
  - `int16_t *decoded_data`: output weights.
  - `int32_t decoded_length`: number of decoded elements.
  - `int32_t section_count`, `int32_t *section_sizes`: section metadata from stream.
- `ml_decode_ethosu_stream(ml_decode_result_t *result, const uint8_t *buffer, int size_bytes)`
  - Main decode entrypoint from raw byte buffer.
- `mld_free(ml_decode_result_t *result)`
  - Cleanup API for allocations associated with decode result.
- C/C++ interop via `extern "C"` guards.
- Header guards plus `#pragma once`.

**Dependencies**
- Direct: `<stdint.h>`.
- Implicit: implementation must provide memory ownership contract matching `mld_free`.

**Integration role**
- Consumer-side companion to the encoder API: reads codec bitstream and reconstructs model weights/sections for Ethos-U execution pipeline.
- Likely used where weights are loaded/validated before NPU submission.

**Risks / caveats**
- No explicit error code in function signature; error signaling is likely via fields/state, which can be easy to misuse.
- Ownership rules are implicit; callers must consistently use `mld_free` to avoid leaks.
- Uses `int` for byte size (`size_bytes`), potential size-limit/overflow concerns on very large buffers.

**Study notes**
- Confirm in implementation how decode failures are represented (null pointers, negative lengths, etc.).
- Verify whether `section_sizes` always has `section_count` entries and whether zero sections are valid.
- Check thread-safety/reentrancy guarantees (header is silent).

---

## `sources/graphics/mesa/src/gallium/drivers/ethosu/mlw_codec/include/mlw_encode.h`

**Purpose**
- Public C API for encoding weight data into Ethos-U codec bitstreams, with both direct-buffer and callback-driven streaming paths.
- Exposes encoder context management, flags, allocation hooks, and section metadata.

**Important symbols / configuration**
- Core types:
  - `ml_ethosu_encode_params_t`: buffering hint, encoder flags, custom realloc hook.
  - `ml_encode_section_t`: per-section `offset/size/zeroes/group_start`.
  - `ml_encode_result_t`: encoded buffer, lengths, section array/count.
  - `ml_source_state_t`: iterator state (`new_dim_mask`, `end_dim_mask`, `eos`).
  - `ml_weight_source_fn`: callback signature for streamed source input.
  - `mle_context_t`: opaque internal encoder context.
- Context API:
  - `mle_create_context(int syntax)`, `mle_destroy_context(...)`.
  - Query helpers: `mle_context_query_zeroes`, `mle_context_query_weights_used`.
  - Allocator injection: `mle_context_set_allocator`.
- Encode API:
  - `mle_encode(...)`: direct in-memory encode.
  - `ml_encode_ethosu_stream(...)`: callback-based streaming encode, optional `ctx_out`.
  - `mle_free(...)`: free encode result allocations.
- Key flags/macros:
  - Behavior flags (`MLW_ENCODE_NO_BITSTREAM`, `...NO_PADDING`, `...NO_ZERO_RUNS`, etc.).
  - Syntax selection (`MLW_ENCODE_SYNTAX_ETHOSU`, `_ETHOSU_FWD`).
  - Allocation purpose IDs (`MLW_ENCODE_ALLOC_*`) for custom allocator routing.
  - Packed-struct portability macros (`MLW_CODEC_PACKED`, pragma marker).

**Dependencies**
- Direct: `<stdint.h>`, `<stddef.h>`.
- Uses `bool` in `ml_source_state_t` but does not include `<stdbool.h>` in this header.

**Integration role**
- Main producer-side interface for building compressed weight streams expected by Ethos-U runtime/components.
- Supports incremental data feeding (source callback), enabling integration with large models or non-contiguous storage.
- Section metadata and palette/zero-run controls suggest tight coupling to downstream hardware decoder efficiency.

**Risks / caveats**
- `bool` type dependency may break pure C translation units unless included elsewhere first.
- Many flags are combinable; invalid/contradictory combinations are not constrained at type level.
- Allocation ownership is nontrivial (context allocator + result free); mismatch can cause leaks or allocator ABI issues.
- `mle_context_query_weights_used(...[512/64])` encodes fixed-size contract that callers must honor exactly.
- `ctx_out` lifecycle in streaming API needs careful handling to avoid double-destroy or leaks.

**Study notes**
- Validate exact ownership/lifetime rules for `encoded_data`, `section_info`, and `ctx_out`.
- Review implementation for flag interaction precedence (e.g., no-bitstream with palette operations).
- Check whether APIs are thread-safe per-context and whether global/shared palette state exists.


