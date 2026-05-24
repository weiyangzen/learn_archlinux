# Research: sources/gaming/dxvk-nvapi/inc/trompeloeil/trompeloeil.hpp

Source group: `group-017771-fccfab867e5e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/gaming/dxvk-nvapi/inc/trompeloeil/trompeloeil.hpp`

**Purpose**
- Top-level aggregation header for the Trompeloeil C++ mocking framework.
- Provides a single include point that pulls in core mocking, matchers, sequencing, lifetime tracking, and tracing features.

**Important symbols / configuration**
- Include guard: `TROMPELOEIL_HPP_`.
- Feature gating via `TROMPELOEIL_CPLUSPLUS`:
  - `>= 201402L` enables extra matchers (`member_is.hpp`, `range.hpp`).
- Coroutine support is gated by `__cpp_impl_coroutine` and conditionally includes `trompeloeil/coro.hpp`.
- Header comment states explicit limitation: mocking function templates is not supported.

**Dependencies**
- Internal Trompeloeil headers:
  - Core: `mock.hpp`, `lifetime.hpp`, `sequence.hpp`, `stream_tracer.hpp`
  - Matcher system: `matcher.hpp`, plus matcher modules (`any`, `compare`, `deref`, `not`, `re`, `set_predicate`, and conditionally `member_is`, `range`)
  - Optional coroutine module: `coro.hpp`
- No direct third-party includes shown in this file; dependency fan-out happens through these Trompeloeil headers.

**Integration role in repo**
- Acts as the public-facing convenience include under `inc/trompeloeil/` for code that uses vendored Trompeloeil in this tree (`dxvk-nvapi` source bundle).
- Centralizes compile-time feature selection based on language level/coroutine availability, reducing per-callsite include complexity.

**Risks / caveats**
- Build behavior differs by compiler standard level and coroutine macro availability; this can create feature drift across toolchains.
- Since it is an umbrella header, include cost may be higher than targeted includes.
- Stated framework limitation (no function-template mocking) can affect test design.

**Study notes**
- For API surface mapping, inspect `mock.hpp` and `matcher.hpp` first, then individual matcher modules.
- For toolchain-compat questions, trace where `TROMPELOEIL_CPLUSPLUS` is defined and how it maps to compiler flags.
- If coroutine-related test behavior differs, verify whether `__cpp_impl_coroutine` is defined in the build configuration.

