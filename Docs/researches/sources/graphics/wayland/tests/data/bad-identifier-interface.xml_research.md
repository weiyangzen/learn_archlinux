# Research: sources/graphics/wayland/tests/data/bad-identifier-interface.xml

Source group: `group-022264-118e548c2603`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/wayland/tests/data/README.md`
- **Purpose:** Maintainer note for regenerating scanner golden test artifacts.
- **Important config:** `ninja -C build/ gen-scanner-test`.
- **Dependencies:** Existing configured `build/` directory and Ninja target wiring.
- **Integration role:** Defines the canonical refresh path for all generated files in this folder.
- **Risks:** Golden files can drift from generator behavior if this step is skipped.
- **Study notes:** Treat this directory as mostly generated fixtures, not hand-maintained APIs.

### `sources/graphics/wayland/tests/data/bad-identifier-arg.xml`
- **Purpose:** Negative parser/validator fixture.
- **Important symbols/config:** `<arg name="" type="uint"/>` (empty identifier).
- **Dependencies:** Wayland XML protocol scanner identifier validation rules.
- **Integration role:** Ensures invalid argument names are rejected with deterministic diagnostics.
- **Risks:** If validator weakens, this test may silently pass invalid schemas.
- **Study notes:** Good anchor case for “missing identifier” branch.

### `sources/graphics/wayland/tests/data/bad-identifier-entry.xml`
- **Purpose:** Negative fixture for enum/entry identifier validation.
- **Important symbols/config:** Enum `name="4the_enum"`; entries `name="60_seconds"` and `name="invalid entry"`.
- **Dependencies:** Scanner’s C-identifier compatibility checks.
- **Integration role:** Verifies rejection of leading-digit and whitespace identifiers.
- **Risks:** Ambiguity if rules differ between protocol-level names and generated C symbol names.
- **Study notes:** Covers multiple invalid forms in one file.

### `sources/graphics/wayland/tests/data/bad-identifier-enum.xml`
- **Purpose:** Negative enum-name syntax test.
- **Important symbols/config:** `<enum name="the-enum">` (hyphenated).
- **Dependencies:** Identifier sanitizer/validator.
- **Integration role:** Guards against acceptance of punctuation not allowed in generated symbols.
- **Risks:** Some toolchains allow transformed names; this test asserts strict rejection.
- **Study notes:** Minimal repro for invalid enum tokenization.

### `sources/graphics/wayland/tests/data/bad-identifier-event.xml`
- **Purpose:** Negative event-name encoding/identifier test.
- **Important symbols/config:** `<event name="theΔevent"/>` (non-ASCII identifier char).
- **Dependencies:** Scanner character class policy (ASCII-oriented identifier rules).
- **Integration role:** Prevents Unicode names from slipping into C API generation.
- **Risks:** If UTF-8 identifiers become supported intentionally, this fixture must be revised.
- **Study notes:** Distinguishes XML encoding validity from identifier validity.

### `sources/graphics/wayland/tests/data/bad-identifier-interface.xml`
- **Purpose:** Negative interface-name syntax test.
- **Important symbols/config:** `<interface name="inter face" ...>` (contains space).
- **Dependencies:** Interface identifier validation.
- **Integration role:** Ensures top-level generated type names are safe/valid.
- **Risks:** Weak normalization could map multiple invalid names to same generated symbol.
- **Study notes:** Important because interface names fan out into many generated identifiers.

### `sources/graphics/wayland/tests/data/bad-identifier-protocol.xml`
- **Purpose:** Negative protocol-name validation test.
- **Important symbols/config:** `<protocol name="1badprotocol">` (leading digit).
- **Dependencies:** Protocol name rules used in doc/page/symbol generation.
- **Integration role:** Catches invalid root protocol identifiers early.
- **Risks:** If root name is only used for docs, regressions may go unnoticed without this fixture.
- **Study notes:** Helps confirm validation is applied uniformly at all schema levels.

### `sources/graphics/wayland/tests/data/bad-identifier-request.xml`
- **Purpose:** Negative request-name syntax test.
- **Important symbols/config:** `<request name="req-west">` (hyphen).
- **Dependencies:** Request method-name validation for generated inline wrappers/opcodes.
- **Integration role:** Prevents invalid request names from producing broken C function names.
- **Risks:** Auto-rewrite behavior could hide schema mistakes if accepted.
- **Study notes:** Useful contrast with valid snake_case request naming in other fixtures.

### `sources/graphics/wayland/tests/data/empty-client.h`
- **Purpose:** Golden generated client header for minimal protocol `empty`.
- **Important symbols/config:** `struct empty`, `empty_interface`, opcode macro `EMPTY_EMPTY`, inline wrappers (`empty_destroy`, `empty_empty`, user-data helpers), `_SINCE_VERSION` macros.
- **Dependencies:** `wayland-client.h`, `wl_proxy_*` client marshalling APIs.
- **Integration role:** Baseline expected output for scanner client-header generation.
- **Risks:** Header/API drift if marshalling flags/opcode constants change in generator.
- **Study notes:** Smallest complete client-side output pattern.

### `sources/graphics/wayland/tests/data/empty-code.c`
- **Purpose:** Golden generated wire metadata for minimal protocol.
- **Important symbols/config:** `empty_types[]`, `empty_requests[]`, exported `empty_interface` with request/event counts.
- **Dependencies:** `wayland-util.h` definitions of `wl_interface` and `wl_message`.
- **Integration role:** Confirms generator emits correct runtime introspection tables.
- **Risks:** Even one incorrect message signature/count breaks runtime marshalling.
- **Study notes:** Good file to learn how XML maps into `wl_message` signature strings.

### `sources/graphics/wayland/tests/data/empty-server.h`
- **Purpose:** Golden generated server header for minimal protocol.
- **Important symbols/config:** `struct empty_interface` function pointer table for requests; `EMPTY_EMPTY_SINCE_VERSION`.
- **Dependencies:** `wayland-server.h`, `wl_client`, `wl_resource`.
- **Integration role:** Verifies server-side stub generation and callback ABI.
- **Risks:** Callback signature mismatches cause runtime dispatch issues.
- **Study notes:** Mirrors client header but request handling is callback-based.

### `sources/graphics/wayland/tests/data/empty.xml`
- **Purpose:** Minimal source protocol schema.
- **Important symbols/config:** Protocol `empty`, interface `empty`, single request `empty`.
- **Dependencies:** Wayland scanner XML parser.
- **Integration role:** Seed input for all `empty-*` generated artifacts.
- **Risks:** Too simple to cover versioning/typing edge cases.
- **Study notes:** Smoke-test input for end-to-end generation pipeline.

### `sources/graphics/wayland/tests/data/example-client.h`
- **Purpose:** Large golden generated client API for core Wayland protocol.
- **Important symbols/config:** 
  - Forward declarations for all core interfaces.
  - `extern const struct wl_interface ..._interface` declarations.
  - Per-interface listeners, request opcodes, `*_SINCE_VERSION`, enum blocks, and inline marshalling wrappers.
  - `wl_proxy_marshal_flags` usage patterns encode creation, destroy semantics, optional args, and versioned requests.
- **Dependencies:** `wayland-client.h`, C std headers, protocol schema semantics.
- **Integration role:** Primary regression oracle for scanner output shape, docs blocks, naming, versions, and ABI surface.
- **Risks:** Very high drift surface; small generator changes create large diff noise. Version gates and destroy semantics are especially sensitive.
- **Study notes:** Use as reference for mapping protocol concepts to ergonomic client API (listeners + inline request wrappers).

### `sources/graphics/wayland/tests/data/example-code.c`
- **Purpose:** Large golden generated runtime metadata (`wl_interface`/`wl_message`) for core protocol.
- **Important symbols/config:** 
  - `wayland_types[]` pointer table used by message signatures.
  - Per-interface `wl_*_requests/events` arrays with compact signature strings (e.g., `n`, `o`, `?o`, `u`, `i`, `f`, `s`, `h`, `a`, and version prefixes like `3u`).
  - Exported `WL_EXPORT const struct wl_interface ...`.
- **Dependencies:** `wayland-util.h` ABI structs; cross-interface symbol declarations.
- **Integration role:** Backend data consumed by libwayland marshalling/introspection; paired with generated headers.
- **Risks:** Index-based coupling in `wayland_types[]` is brittle; wrong offsets/signatures can compile but fail at runtime/protocol boundaries.
- **Study notes:** Best file for understanding scanner wire-format encoding and version-annotated argument signatures.

### `sources/graphics/wayland/tests/data/example-enum.h`
- **Purpose:** Golden generated enum-only header extracted from protocol definitions.
- **Important symbols/config:** Guarded enum blocks for protocol errors, flags, transforms, key states, formats, etc., plus selective `*_SINCE_VERSION` defines.
- **Dependencies:** Pure C header semantics (no client/server runtime headers required).
- **Integration role:** Validates scanner mode/path that emits only constants/enums for lightweight consumers.
- **Risks:** Duplication risk versus full client header enums; drift can break consumers relying on numeric stability.
- **Study notes:** Useful when auditing protocol constant evolution without scanning full API wrapper output.

