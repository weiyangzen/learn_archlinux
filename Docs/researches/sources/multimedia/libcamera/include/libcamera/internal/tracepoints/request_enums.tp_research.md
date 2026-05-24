# Research: sources/multimedia/libcamera/include/libcamera/internal/tracepoints/request_enums.tp

Source group: `group-025364-36cdd17c8d91`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/libcamera/include/libcamera/internal/tracepoints/buffer_enums.tp`

- **Purpose:** Defines trace enum mapping for framebuffer completion status so traces show readable names instead of raw ints.
- **Key symbols/config:** `TRACEPOINT_ENUM(libcamera, buffer_status, ...)` with values `FrameSuccess=0`, `FrameError=1`, `FrameCancelled=2`.
- **Dependencies:** LTTng/Ust-style tracepoint macros (`TRACEPOINT_ENUM`, `ctf_enum_value`); logically tied to `FrameBuffer::metadata().status` usage in request tracepoints.
- **Integration role:** Provides enum type consumed by `ctf_enum(... buffer_status ...)` in `request.tp`.
- **Risks:** Numeric values must stay aligned with the real `FrameMetadata::Status` constants; drift would silently mislabel traces.
- **Study notes:** Treat this file as schema for trace decoding, not business logic.

## `sources/multimedia/libcamera/include/libcamera/internal/tracepoints/meson.build`

- **Purpose:** Declares tracepoint source list for build generation.
- **Key symbols/config:** `tracepoint_files` with explicit ordering; comment says enum files must go first.
- **Dependencies:** Meson `files([...])` list consumed by tracepoint generation/build rules elsewhere.
- **Integration role:** Ensures enum definitions (`buffer_enums.tp`, `request_enums.tp`) are available before event files (`pipeline.tp`, `request.tp`) that reference them.
- **Risks:** Reordering can break generation/compile if `ctf_enum` references unresolved enum types.
- **Study notes:** Ordering constraint is intentional and central for maintainers adding new `.tp` files.

## `sources/multimedia/libcamera/include/libcamera/internal/tracepoints/pipeline.tp`

- **Purpose:** Adds tracing around IPA pipeline function calls.
- **Key symbols/config:** Two events: `ipa_call_begin` and `ipa_call_end`; both log `pipeline_name` and `function_name` via `ctf_string`.
- **Dependencies:** Tracepoint macro framework; caller must provide `const char *pipe` and `const char *func`.
- **Integration role:** Enables latency/timeline analysis by pairing begin/end events for IPA-related calls.
- **Risks:** Correctness depends on consistent begin/end emission by call sites; unmatched pairs reduce observability quality.
- **Study notes:** Minimal payload by design; good for low-overhead timing correlation.

## `sources/multimedia/libcamera/include/libcamera/internal/tracepoints/request.tp`

- **Purpose:** Defines lifecycle and buffer-completion tracepoints for request handling.
- **Key symbols/config:**
  - Event class `request` captures `request` pointer (hex), `cookie`, and `request_status` enum.
  - Instances: `request_construct`, `request_destroy`, `request_reuse`, `request_queue`, `request_device_queue`, `request_complete`, `request_cancel`.
  - Separate event `request_complete_buffer` logs request info plus buffer pointer and `buffer_status` enum.
- **Dependencies:**
  - Includes `<libcamera/framebuffer.h>` and internal `"libcamera/internal/request.h"`.
  - Uses enums from `request_enums.tp` and `buffer_enums.tp`.
  - Uses private-object helper `req->_o<libcamera::Request>()` for owner access in private-context events.
- **Integration role:** Central trace instrumentation for request state transitions and per-buffer completion outcomes.
- **Risks:**
  - Mixed use of `Request *` vs `Request::Private *` across instances/events is subtle and should be validated against generated tracepoint signatures.
  - Pointer logging is useful for correlation but increases sensitivity to ABI/layout assumptions if internals change.
- **Study notes:** `request_complete_buffer` is the richest event for debugging end-to-end request + buffer result correlation.

## `sources/multimedia/libcamera/include/libcamera/internal/tracepoints/request_enums.tp`

- **Purpose:** Defines trace enum mapping for request status.
- **Key symbols/config:** `TRACEPOINT_ENUM(libcamera, request_status, ...)` with `RequestPending=0`, `RequestComplete=1`, `RequestCancelled=2`.
- **Dependencies:** Tracepoint enum macros; logically tied to `Request::status()` values used in `request.tp`.
- **Integration role:** Supplies human-readable request status in lifecycle events.
- **Risks:** Must remain synchronized with actual request status enum values to avoid misleading trace output.
- **Study notes:** Small but foundational: trace readability and post-processing correctness depend on this mapping.

