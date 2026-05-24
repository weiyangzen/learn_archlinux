# Research: sources/gaming/dxvk-nvapi/inc/trompeloeil/catch2/trompeloeil.hpp

Source group: `group-017772-0ef3dec0c9f9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/dxvk-nvapi/inc/trompeloeil/catch2/trompeloeil.hpp`

### Purpose
Catch2 adapter for Trompeloeil’s reporter specialization. It routes Trompeloeil assertion/report events into Catch2 failure/check macros so mock expectation failures appear as normal Catch2 test failures.

### Important symbols / configuration
- Include guard: `TROMPELOEIL_CATCH2_HPP_`.
- Preprocessor contract check:
  - Requires Catch2 assertion macros to already be visible.
  - Supports both prefixed (`CATCH_CONFIG_PREFIX_ALL` + `CATCH_CHECK`) and unprefixed (`CHECK`) macro styles.
  - Emits `#error` if Catch2 macros are not defined before include.
- Specializations:
  - `reporter<specialized>::send(severity s, const char* file, unsigned long line, const char* msg)`
    - Builds formatted failure text (`file:line` + message).
    - `severity::fatal` -> `FAIL` / `CATCH_FAIL`.
    - non-fatal -> captures message and checks `failure.empty()` via `CHECK` / `CATCH_CHECK` to mark failure.
  - `reporter<specialized>::sendOk(const char*)`
    - Uses `REQUIRE` / `CATCH_REQUIRE` on non-null success token (`trompeloeil_mock_calls_done_correctly != 0`).

### Dependencies
- Direct include: `../trompeloeil.hpp` (core framework definitions: `reporter`, `specialized`, `severity`).
- Implicit dependency on Catch2 macro API being included first (`FAIL`, `CHECK`, `REQUIRE`, `CAPTURE` variants).
- Uses `std::ostringstream` from upstream Trompeloeil include chain (not included here directly).

### Integration role
- Acts as the glue layer between Trompeloeil and Catch2 in this repo vendor tree (`dxvk-nvapi` dependency area).
- Ensures mock verification diagnostics are surfaced through the active test framework rather than custom output paths.
- Handles both Catch2 macro namespace modes, improving compatibility across project test configurations.

### Risks / edge cases
- Include-order fragile by design: including this before Catch2 headers hard-fails compilation.
- Relies on Catch2 macro names remaining stable; macro/API drift across Catch2 versions could break this bridge.
- Non-fatal path intentionally fails via `CHECK(failure.empty())`; behavior depends on Catch2’s assertion formatting semantics.
- `file`/`line` formatting only emitted when `line != 0`; incomplete location data possible if caller passes zero.

### Study notes
- This header is intentionally tiny and specialization-only: most behavior originates in core Trompeloeil reporter flow.
- When troubleshooting test failure rendering, inspect:
  1. whether `CATCH_CONFIG_PREFIX_ALL` is set consistently,
  2. include order (Catch2 first, then this adapter),
  3. which severity (`fatal` vs non-fatal) Trompeloeil emits.

