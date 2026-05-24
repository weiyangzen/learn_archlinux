# Research: sources/gaming/wine/dlls/credui/tests/Makefile.in

Source group: `group-018561-6427697d10a5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/credui/tests/Makefile.in`
- **Purpose**: Declares the Wine test module for `credui` and which test source file is compiled.
- **Important symbols/configuration**:
  - `TESTDLL = credui.dll`: this test binary targets the `credui` DLL test suite.
  - `IMPORTS = credui`: links/imports against `credui` APIs under test.
  - `SOURCES = credui.c`: single test implementation unit.
- **Dependencies**: Wine build/test infrastructure (`make test` style harness), plus `credui` import library.
- **Integration role**: Minimal wiring file that registers this test set into Wine’s DLL test tree.
- **Risks**:
  - Very little local risk; failures usually come from runtime behavior differences in `credui`, not build config.
- **Study notes**:
  - Start here to confirm test scope/files before deep-diving into behavior checks in `credui.c`.

### `sources/gaming/wine/dlls/credui/tests/credui.c`
- **Purpose**: Validates `credui` credential-prompt and confirmation API behavior, including parameter validation, flag handling, and optional SSPI credential prompt flow.
- **Important symbols/configuration**:
  - Dynamic function pointers:
    - `pSspiPromptForCredentialsW` (from `credui.dll`)
    - `pSspiEncodeAuthIdentityAsStrings`, `pSspiFreeAuthIdentity` (from `secur32.dll`)
  - Test entry points:
    - `test_CredUIPromptForCredentials()`
    - `test_SspiPromptForCredentials()`
    - `START_TEST(credui)` for setup/dispatch/teardown.
  - Interactive gating via `winetest_interactive` for UI-dependent prompts.
  - Validates error codes for invalid parameter/flag combinations (`ERROR_INVALID_PARAMETER`, `ERROR_INVALID_FLAGS`, `ERROR_NOT_FOUND`, etc.).
- **Dependencies**:
  - Win32 headers/APIs: `windef.h`, `winbase.h`, `wincred.h`, `sspi.h`.
  - Wine test harness: `wine/test.h` (`ok`, `win_skip`, `START_TEST`).
  - Runtime DLL loading via `GetModuleHandleA`, `LoadLibraryA`, `GetProcAddress`.
- **Integration role**:
  - Acts as compatibility/spec regression coverage for Wine’s `credui` implementation vs Windows behavior (including XP/2003 differences explicitly tolerated in one assertion).
  - Also checks cross-DLL interplay: `credui` prompt output consumed by SSPI identity encoding/freeing helpers in `secur32`.
- **Risks**:
  - UI-interactive portions are nondeterministic by user action (`ERROR_SUCCESS` or `ERROR_CANCELLED` both accepted).
  - OS/version behavioral variance can affect expected codes; one case already handles divergence.
  - Dynamic symbol lookup means partial environments may skip SSPI portions, reducing coverage silently (`win_skip`).
  - Potential credential-handling sensitivity: test stores username/password buffers; not explicitly scrubbed after use.
- **Study notes**:
  - Separate **non-interactive contract checks** (stable CI value) from **interactive UX checks** (manual/interactive runs).
  - The `save` flag assertions under `CREDUI_FLAGS_DO_NOT_PERSIST`/`CREDUI_FLAGS_PERSIST` are key behavioral nuances.
  - `SspiEncodeAuthIdentityAsStrings` expectations (`domain == NULL` in this scenario) are useful for understanding output normalization.

