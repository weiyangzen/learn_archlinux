# Research: sources/graphics/wayland/tests/data/small-private-code.c

Source group: `group-022266-d173fdac7f9d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/wayland/tests/data/example.xml`
- Purpose: Canonical, large Wayland core protocol XML fixture used to test XML parsing/scanner/codegen behavior against realistic protocol complexity.
- Important symbols/configuration: Defines `protocol name="wayland"` with many core interfaces (`wl_display`, `wl_registry`, `wl_surface`, `wl_seat`, `wl_pointer`, `wl_keyboard`, `wl_touch`, `wl_output`, `wl_subcompositor`, etc.), versioned requests/events (`since`), destructors, enums (including bitfields), nullable args, FD passing, and role/error semantics.
- Dependencies: Consumed by Wayland scanner tooling; semantically tied to Wayland runtime types and conventions (`new_id`, `object`, `fd`, `fixed`, interface-version negotiation).
- Integration role: Serves as a high-coverage golden input for tests validating generated client/server stubs, enum/version metadata, and documentation extraction.
- Risks: Very large fixture; brittle tests if generator output format changes; easy to miss regressions in rare paths (deprecated events, mixed coordinate spaces, role constraints, buffer lifecycle).
- Study notes: Use it as a reference map for protocol mechanics (double-buffered state, object lifetime, sync barriers, DnD negotiation, seat capability evolution) and for edge-case generation checks.

### `sources/graphics/wayland/tests/data/small-client-core.h`
- Purpose: Generated-style minimal client header fixture using `wayland-client-core.h` API surface.
- Important symbols/configuration: `intf_A_interface`; enums `intf_A_foo` and bitfield `intf_A_bar`; since/deprecated macros; listener struct with `hey`/`yo`; opcode macros (`INTF_A_RQ1`, `INTF_A_RQ2`, `INTF_A_DESTROY`); inline marshaling wrappers (`intf_A_rq1`, `intf_A_rq2`, `intf_A_destroy`).
- Dependencies: `wayland-client-core.h`, `wl_proxy_*`, external `intf_not_here_interface`, forward-declared `another_intf`.
- Integration role: Tests scanner output for client-core mode, including typed/untyped `new_id`, mixed arg signatures, and docs annotations.
- Risks: References to `intf_not_here_interface` intentionally unresolved here; misuse in standalone builds can fail linking.
- Study notes: Compare with `small-client.h` to isolate “core” vs full client header include differences.

### `sources/graphics/wayland/tests/data/small-client.h`
- Purpose: Same protocol fixture as above but targeting full `wayland-client.h`.
- Important symbols/configuration: Nearly identical API surface and inline helpers as `small-client-core.h`; only include/runtime surface differs.
- Dependencies: `wayland-client.h` plus same extern interface symbols and proxy marshaling helpers.
- Integration role: Verifies scanner emits correct full-client header variant while preserving ABI-level request/event mapping.
- Risks: Duplication with core header can hide divergence bugs unless both variants are asserted in tests.
- Study notes: Treat as parity fixture; diff with `small-client-core.h` should mostly be include-level/API baseline differences.

### `sources/graphics/wayland/tests/data/small-code-core.c`
- Purpose: Generated protocol metadata C fixture for core build path.
- Important symbols/configuration: `small_test_types[]` type table; `intf_A_requests[]` signatures (`"sun"`, `"nsiufho"`, `""`); `intf_A_events[]` (`"hey"`, `"yo"` with since marker `"2"`); exported `intf_A_interface` version `3`.
- Dependencies: `wayland-util.h`; extern `another_intf_interface`, `intf_not_here_interface`.
- Integration role: Runtime metadata backing client/server marshaling; used in tests for argument signature encoding and interface table wiring.
- Risks: Signature strings are compact/opaque and easy to regress if scanner encoding rules change.
- Study notes: Good file to learn scanner ABI encoding conventions (type table offsets + signature strings).

### `sources/graphics/wayland/tests/data/small-code.c`
- Purpose: Non-core variant of the same generated protocol metadata as `small-code-core.c`.
- Important symbols/configuration: Same interface/type/message tables and exported `intf_A_interface`.
- Dependencies: Same as core code file.
- Integration role: Confirms equivalent metadata generation path in non-core mode.
- Risks: High duplication; accidental drift between core/non-core outputs can pass unnoticed without strict diff-based tests.
- Study notes: Expected to be functionally identical; useful as a regression comparator.

### `sources/graphics/wayland/tests/data/small-private-code.c`
- Purpose: Private-visibility variant of generated protocol metadata.
- Important symbols/configuration: `WL_PRIVATE` macro resolved via `__has_attribute(visibility)`/GCC check; `intf_A_interface` emitted with hidden visibility instead of `WL_EXPORT`.
- Dependencies: Compiler attribute support, `wayland-util.h`, same extern interfaces.
- Integration role: Tests scanner/codegen support for symbol visibility control (internal linkage behavior at shared-library boundary).
- Risks: Toolchain-dependent visibility behavior; portability edge cases on non-GCC/Clang compilers.
- Study notes: Focus area for ABI hygiene tests where protocol symbols must not be publicly exported.

### `sources/graphics/wayland/tests/data/small-server-core.h`
- Purpose: Generated-style minimal server header fixture using `wayland-server-core.h`.
- Important symbols/configuration: Server-side `struct intf_A_interface` request handlers (`rq1`, `rq2`, `destroy`); enum validators `intf_A_foo_is_valid`, `intf_A_bar_is_valid`; event senders `intf_A_send_hey/yo`; since macros and opcodes.
- Dependencies: `wayland-server-core.h`, `wl_client`, `wl_resource`, `wl_resource_post_event`.
- Integration role: Validates scanner server-core output, especially enum validation codegen and server dispatch signatures.
- Risks: Validator semantics depend on protocol version checks; wrong handling can cause false accepts/rejects.
- Study notes: Good reference for generated server API contract and how `new_id` maps to handler params (`uint32_t` id slots).

### `sources/graphics/wayland/tests/data/small-server.h`
- Purpose: Full-server header counterpart to `small-server-core.h`.
- Important symbols/configuration: Same server interface struct, enum validators, and event sender helpers; includes `wayland-server.h`.
- Dependencies: Full server API include and same resource/client primitives.
- Integration role: Ensures full-server mode generation parity with core-server mode.
- Risks: Duplication-driven maintenance risk; tests should enforce parity except intended include/API surface differences.
- Study notes: Compare against core version to confirm no unexpected API delta in generated declarations.

### `sources/graphics/wayland/tests/data/small.xml`
- Purpose: Source protocol XML for the “small_test” fixture that drives generated client/server/code files above.
- Important symbols/configuration: Single interface `intf_A` version `3`; requests `rq1` (untyped `new_id`), `rq2` (typed `new_id` + mixed args), `destroy`; events `hey`, `yo` (`since="2"`, `deprecated-since="3"`); enums `foo` (includes negative + deprecated entry) and bitfield `bar`.
- Dependencies: Wayland scanner XML schema conventions and generator logic for docs/since/deprecated/bitfield handling.
- Integration role: Minimal but intentionally tricky fixture for exercising scanner edge cases in type mapping and version metadata propagation.
- Risks: Small changes here fan out to all generated fixtures; test expectations must update in lockstep.
- Study notes: This is the primary “authoritative” input; generated headers/C files should be reviewed as deterministic projections of this schema.

