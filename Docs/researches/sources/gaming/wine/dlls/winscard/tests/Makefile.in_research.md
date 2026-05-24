# Research: sources/gaming/wine/dlls/winscard/tests/Makefile.in

Source group: `group-019791-f1542b806b1d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/gaming/wine/dlls/winscard/tests/Makefile.in`

**Purpose**
- Declares a Wine test module for `winscard.dll` and wires test source compilation.

**Important symbols / configuration**
- `TESTDLL = winscard.dll`: associates this test with the `winscard` DLL test target.
- `IMPORTS = winscard`: links test code against the `winscard` import library.
- `SOURCES = winscard.c`: single test translation unit.

**Dependencies**
- Wine build/test infrastructure that consumes `Makefile.in` variables.
- `winscard` DLL availability in the build/runtime environment.

**Integration role**
- Minimal build glue that registers and builds the smart-card API conformance test binary.

**Risks**
- No per-platform guards here; runtime assumptions (service/card presence) must be handled in test code.
- Single-source setup means failures in `winscard.c` block the entire winscard test target.

**Study notes**
- This file is declarative; behavior and coverage are entirely in `winscard.c`.


### FILE: `sources/gaming/wine/dlls/winscard/tests/winscard.c`

**Purpose**
- End-to-end API behavior test for Wine’s `winscard` implementation, validating success/error contracts for context, reader enumeration, card connection, status, transactions, transmit/control, and teardown paths.

**Important symbols / configuration**
- `test_SCardEstablishContext()` is the main scenario (despite name, it covers most winscard APIs).
- `START_TEST(winscard)` runs the scenario.
- Uses Wine test macros: `ok`, `skip`, `trace`, `todo_wine`.
- APDU command fixture: `cmd = {0x00, 0xca, 0x01, 0x86, 0x00}`.
- Reader state polling uses `SCARD_READERSTATEA states[2]` with `"\\\\?PnP?\\Notification"` plus first discovered reader.
- Protocol assumptions are asserted as `SCARD_PROTOCOL_T1` after connect/reconnect.
- `todo_wine` marks known behavior gaps for `SCardControl`.

**Dependencies**
- Windows smart-card API surface (`winscard.h`), Wine test harness (`wine/test.h`), C runtime allocation/string APIs.
- External runtime services/devices: PC/SC daemon (`pcscd`) and a connected smart-card reader/card for deep coverage.
- Behavior depends on host smart-card stack and hardware state.

**Integration role**
- Acts as conformance/regression coverage for `winscard.dll` in Wine CI/manual runs.
- Exercises ANSI/Unicode variants (`A`/`W`) and null/size probing semantics important for API compatibility.

**Risks**
- Environment-sensitive: many paths skip if service/reader unavailable, reducing effective coverage.
- Hardware/protocol specificity: hard assertions on `SCARD_PROTOCOL_T1` may fail with different reader/card/protocol negotiation behavior.
- First-reader selection only; multi-reader edge cases are not deeply explored.
- Limited negative testing around malformed buffers beyond key invalid-parameter checks.

**Study notes**
- Good reference for expected return codes (`SCARD_E_INVALID_PARAMETER`, `SCARD_E_INSUFFICIENT_BUFFER`, `ERROR_INVALID_HANDLE`, etc.).
- Shows common WinSCard usage pattern: size query -> allocate -> fetch, plus `SCARD_AUTOALLOCATE` with `SCardFreeMemory`.
- `todo_wine` sections indicate known divergence points worth checking when modifying `SCardControl` implementation.

