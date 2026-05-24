# Research: sources/graphics/xserver/test/pyxtest/proto/screensaver.py

Source group: `group-022526-4f6a90689c1f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/xserver/test/pyxtest/proto/__init__.py`
- **Purpose:** Package marker and scope note for protocol request builders used in X server testing.
- **Important symbols/config:** None beyond module doc comment.
- **Dependencies:** None.
- **Integration role:** Declares this directory as a Python package (`proto`) so test code can import per-extension builders.
- **Risks:** No functional risk here; risk is only organizational (missing exports if callers expect re-exports from `__init__.py`).
- **Study notes:** Treat this as package metadata, not behavior.

### `sources/graphics/xserver/test/pyxtest/proto/bigrequests.py`
- **Purpose:** Builds BIG-REQUESTS extension wire request(s), currently `Enable`.
- **Important symbols/config:** `BigRequestsEnable=0`, `BigRequestsEnableRequest.to_bytes()` packs `opcode, subopcode, length=1`.
- **Dependencies:** Python `struct`, `dataclasses`; caller must provide negotiated extension major opcode.
- **Integration role:** Minimal extension handshake primitive likely used before large-request-path tests.
- **Risks:** No validation on opcode/range; incorrect caller-provided opcode or byte order yields invalid wire data.
- **Study notes:** Very small module; good baseline for extension header pattern (`BBH`).

### `sources/graphics/xserver/test/pyxtest/proto/present.py`
- **Purpose:** Present extension request builders, especially for byte-swap coverage with mixed-size fields.
- **Important symbols/config:** Minor opcodes constants; request dataclasses (`QueryVersionRequest`, `SelectInputRequest`, `QueryCapabilitiesRequest`, `PixmapRequest`, `NotifyMSCRequest`), plus `PresentNotify` payload struct.
- **Dependencies:** `struct`, `dataclasses`; dynamic payload sizing and manual padding.
- **Integration role:** Provides both simple and complex Present requests; `PixmapRequest` stresses parsing/swapping across `CARD32`, `INT16`, padding, and `CARD64`.
- **Risks:**  
  - `PixmapRequest` length depends on notify bytes; malformed `notifies` list can intentionally/accidentally desync semantic vs declared content.  
  - No bounds/type checks for signed/unsigned fields (`x_off/y_off` vs unsigned IDs).
- **Study notes:** `base_size=72` and `length=total_size//4` are critical for understanding request framing.

### `sources/graphics/xserver/test/pyxtest/proto/randr.py`
- **Purpose:** RandR extension request builders across version query, property ops, resources, provider info, and leasing.
- **Important symbols/config:** Extensive minor opcode constants, default `RR_MAJOR=1/RR_MINOR=6`, property mode constants, dataclasses for several requests including variable-length `ChangeOutputPropertyRequest` and `CreateLeaseRequest`.
- **Dependencies:** `struct`, `dataclasses`; caller-owned atoms/output/provider IDs.
- **Integration role:** Supplies coverage for fixed-size and variable-size RandR requests, including optional length override for malformed-frame testing.
- **Risks:**  
  - `ChangeOutputPropertyRequest` can decouple `num_items`/`length_override` from `data`, useful for fuzzing but easy to misuse.  
  - Little runtime validation for format-width consistency (`format` vs `data` bytes).
- **Study notes:** Good reference for pattern: compute payload, pad to 4-byte boundary, then optionally override computed length.

### `sources/graphics/xserver/test/pyxtest/proto/record.py`
- **Purpose:** RECORD extension builders (`QueryVersion`, `CreateContext`) with variable client/range payload support.
- **Important symbols/config:** `RECORD_MAJOR/MINOR`, `CreateContextRequest` with `n_clients_override`, `n_ranges_override`, `ranges_data` raw bytes.
- **Dependencies:** `struct`, `dataclasses.field` for list defaults.
- **Integration role:** Enables tests for normal and intentionally inconsistent RECORD context construction.
- **Risks:** Override fields can produce mismatched counts vs payload; `ranges_data` assumed to be multiples of 32 bytes when auto-counting.
- **Study notes:** Header packing includes explicit padding bytes; count/payload mismatch is likely intentional test surface.

### `sources/graphics/xserver/test/pyxtest/proto/render.py`
- **Purpose:** Render extension request builders, including glyph composition and filter-setting variable payloads.
- **Important symbols/config:** Minor opcodes constants; `_CompositeGlyphsRequestBase` subclassed by 8/16/32-bit glyph variants; `SetPictureFilterRequest` string+params payload handling.
- **Dependencies:** `struct`, `dataclasses`; ASCII encoding for filter names.
- **Integration role:** Exercises multiple Render request families and variable body sizes for parser/byteswap paths.
- **Risks:**  
  - Raw `glyph_elts` is caller-provided; no internal structure validation.  
  - `filter_name` forced ASCII, so non-ASCII names raise encoding errors.
- **Study notes:** Subclassed minor opcode pattern is clean and reusable for same-layout/multi-opcode requests.

### `sources/graphics/xserver/test/pyxtest/proto/screensaver.py`
- **Purpose:** ScreenSaver extension builder for `Suspend` request.
- **Important symbols/config:** `ScreenSaverSuspend=5`, `SuspendRequest.length_override`.
- **Dependencies:** `struct`, `dataclasses`.
- **Integration role:** Simple fixed-layout request with optional malformed-length injection.
- **Risks:** Length override can intentionally break framing; `suspend` is unvalidated integer, not strict bool.
- **Study notes:** Minimal module mainly for targeted protocol edge-case tests.

### `sources/graphics/xserver/test/pyxtest/proto/shm.py`
- **Purpose:** MIT-SHM request builders (`QueryVersion`, `CreateSegment`) for byte-swap tests.
- **Important symbols/config:** SHM minor opcode constants, `CreateSegmentRequest` with `read_only` flag packing.
- **Dependencies:** `struct`, `dataclasses`.
- **Integration role:** Covers both tiny request and FD-related segment creation path setup.
- **Risks:** No validation for `size` range/overflow semantics; relies on server-side checks.
- **Study notes:** `ShmCreateSegment` uses compact fixed 16-byte request with explicit padding (`Bxxx`).

### `sources/graphics/xserver/test/pyxtest/proto/vidmode.py`
- **Purpose:** XFree86 VidMode builders including legacy/new mode-line request variants.
- **Important symbols/config:** Many minor opcode constants; key dataclasses: `SwitchToModeRequest` (v2, 52B), `OldSwitchToModeRequest` (v0, 36B), `ValidateModeLineRequest` sharing v2 layout.
- **Dependencies:** `struct`, `dataclasses`.
- **Integration role:** Critical for compatibility testing across protocol-era formats and many scalar fields.
- **Risks:**  
  - Large field sets with mixed widths are error-prone; no bounds checking.  
  - `privsize`/length consistency not validated against extra private data (none emitted here).
- **Study notes:** Comments document wire layouts in detail; use them as authoritative mapping from fields to packed format.

### `sources/graphics/xserver/test/pyxtest/proto/x11.py`
- **Purpose:** Core X11 request builders (`CreateWindow`, `CreatePixmap`, `InternAtom`, `QueryExtension`) plus alignment helper.
- **Important symbols/config:** Core opcodes constants; `_pad()` utility; variable-length name handling in atom/extension queries.
- **Dependencies:** `struct`, `dataclasses`; ASCII string encoding.
- **Integration role:** Foundation primitives likely used before extension-specific tests (resource creation and extension discovery).
- **Risks:**  
  - `CreateWindowRequest` hardcodes `value_mask` default for override-redirect; semantic mismatch possible if caller forgets to align mask/value intent.  
  - ASCII-only names can fail on non-ASCII input.
- **Study notes:** `_pad` and request-length calculation (`(8+len(padded))//4`) are canonical X11 string-request patterns.

### `sources/graphics/xserver/test/pyxtest/proto/xi.py`
- **Purpose:** XI/XI2 request builders spanning version query, passive grabs, property ops, and device control.
- **Important symbols/config:** XI/XI2 minor opcodes, constants for grab types/modes/devices, dataclasses for XI2 and XI v1 requests, `DeviceResolutionCtl` helper struct.
- **Dependencies:** `struct`, `dataclasses`; variable payload and modifier arrays.
- **Integration role:** Broad input-stack coverage, including old/new protocol variants and nested control payloads.
- **Risks:**  
  - Multiple override-like behaviors via raw `data`/`control_data` can create malformed but syntactically framed requests.  
  - `num_valuators` vs `resolutions` length in `DeviceResolutionCtl` is not enforced.
- **Study notes:** Good file to study extension evolution (XI v1 and XI2 coexist with different wire layouts).

### `sources/graphics/xserver/test/pyxtest/proto/xinerama.py`
- **Purpose:** Xinerama/PanoramiX request builders for version/state/screen queries.
- **Important symbols/config:** Minor opcode constants; dataclasses for `QueryVersion`, `GetState`, `GetScreenCount`, `GetScreenSize`, `IsActive`.
- **Dependencies:** `struct`, `dataclasses`.
- **Integration role:** Lightweight extension probes for multi-screen-related code paths.
- **Risks:** Minimal local logic; primary risk is caller passing invalid window/screen IDs.
- **Study notes:** Straightforward fixed-size builders; useful as sanity references.

### `sources/graphics/xserver/test/pyxtest/proto/xkb.py`
- **Purpose:** Large XKB builder suite designed for both valid and intentionally malformed request generation.
- **Important symbols/config:**  
  - Extensive minor opcode and bitmask constants (`XkbSetMap*`, `XkbSetNames*`, event masks, etc.).  
  - Many variable-length request classes with `length_override` and raw `payload` fields (`SetMapRequest`, `SetCompatMapRequest`, `SetGeometryRequest`, `SetNamesRequest`, `SetDeviceInfoRequest`, `SelectEventsRequest`, `GetKbdByNameRequest`).  
  - Helper wire structs/utilities (`KeyTypeWire`, `SymInterpretWire`, `CountedString`, `ShapeWire`, `SectionWire`, `OverlayWire`, `build_counted_string`).
- **Dependencies:** `struct`, `dataclasses`; heavy reliance on caller-crafted payload blobs.
- **Integration role:** Core fuzz/negative-testing surface for complex XKB parser paths and byte-swapping behavior.
- **Risks:**  
  - High mismatch potential between header counters/flags and payload content (by design).  
  - No semantic validation of keycode ranges, counts, or mask coherence.
- **Study notes:** Central file for security-oriented protocol crafting; comments explicitly state malformed-input intent.

### `sources/graphics/xserver/test/pyxtest/proto/xres.py`
- **Purpose:** X-Resource extension builders for version/client queries, especially `QueryClientIds` with variable specs.
- **Important symbols/config:** XRes minor opcodes; `QueryClientIdsRequest.specs` list and `num_specs_override`.
- **Dependencies:** `struct`, `dataclasses.field`.
- **Integration role:** Supports resource-accounting query paths and count/payload mismatch testing.
- **Risks:** Override count may diverge from encoded spec tuples; no tuple/value validation.
- **Study notes:** Similar variable-list pattern as other modules: build entries, pad, compute words, optional count override.

