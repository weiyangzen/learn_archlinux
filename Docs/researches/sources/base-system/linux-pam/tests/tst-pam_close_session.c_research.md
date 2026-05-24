# Research: sources/base-system/linux-pam/tests/tst-pam_close_session.c

Source group: `group-003769-7a28b66aa8e8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/linux-pam/tests/confdir`
- Purpose: Minimal PAM service file fixture for `tst-pam_start_confdir`.
- Important symbols/configuration: File is intentionally empty; existence/path is the key variable.
- Dependencies: Used indirectly by `pam_start_confdir(..., confdir, ...)`.
- Integration role: Provides a known service name (`confdir`) in the test source directory (`srcdir` env).
- Risks: Empty service semantics may vary if parser behavior changes; success here relies on current linux-pam handling.
- Study notes: Track this fixture together with `tst-pam_start_confdir.c` and Meson `srcdir` env wiring.

### `sources/base-system/linux-pam/tests/meson.build`
- Purpose: Defines and registers the linux-pam test executables for core API calls.
- Important symbols/configuration: `foreach name` list drives test matrix; `-DLIBPAM_COMPILE`; `include_directories: [libpam_private_inc]`; `env` exports `MESON_BUILD_SUBDIR` and `srcdir`.
- Dependencies: `libpam_internal_dep`, `libpam_dep`; `libdl` only for `dlopen`.
- Integration role: Central harness glue; creates `tst-*` binaries and Meson `test()` entries with controlled cwd/env.
- Risks: Tight coupling to exact source naming (`tst-<name>.c`); changing list or file names can silently drop coverage.
- Study notes: This file is the authoritative map of which C test sources are active.

### `sources/base-system/linux-pam/tests/tst-dlopen.c`
- Purpose: Smoke-test runtime loadability of passed shared objects via `dlopen`.
- Important symbols/configuration: `RTLD_NOW`; fallback to `"./<arg>"`; `PATH_MAX` fallback; returns nonzero on first failure.
- Dependencies: `<dlfcn.h>`, `<sys/stat.h>`, libc I/O.
- Integration role: Verifies dynamic loader/path assumptions required by PAM modules/tests.
- Risks: No `dlclose()` (acceptable in short-lived test), and fallback behavior depends on cwd.
- Study notes: Useful as preflight when module-loading tests fail unexpectedly.

### `sources/base-system/linux-pam/tests/tst-pam_acct_mgmt.c`
- Purpose: Validates `pam_acct_mgmt(NULL, 0)` does not succeed.
- Important symbols/configuration: Single assertion pattern via manual `retval` check.
- Dependencies: `pam_appl.h`.
- Integration role: Null-handle negative test for account-management API.
- Risks: Only tests one invalid-input path, not flag semantics or module stack behavior.
- Study notes: Part of a broader “NULL pamh must fail” contract suite.

### `sources/base-system/linux-pam/tests/tst-pam_authenticate.c`
- Purpose: Validates `pam_authenticate(NULL, 0)` rejects NULL handle.
- Important symbols/configuration: Same minimal pattern as other NULL-handle tests.
- Dependencies: `pam_appl.h`.
- Integration role: Guards basic input validation for auth entrypoint.
- Risks: No coverage of conversation callback paths or auth flags.
- Study notes: Primarily regression protection against accidental success on invalid handle.

### `sources/base-system/linux-pam/tests/tst-pam_chauthtok.c`
- Purpose: Validates `pam_chauthtok(NULL, 0)` does not return success.
- Important symbols/configuration: Single-case negative call.
- Dependencies: `pam_appl.h`.
- Integration role: Input-validation test for password-change API.
- Risks: No token-change workflow coverage (old/new token handling absent).
- Study notes: Keep paired with richer tests elsewhere for end-to-end password change behavior.

### `sources/base-system/linux-pam/tests/tst-pam_close_session.c`
- Purpose: Ensures `pam_close_session(NULL, 0)` fails.
- Important symbols/configuration: One null-handle check.
- Dependencies: `pam_appl.h`.
- Integration role: Negative-path coverage for session close API.
- Risks: No session lifecycle setup/teardown sequencing tested.
- Study notes: Complements `tst-pam_open_session.c` for symmetric NULL checks.

### `sources/base-system/linux-pam/tests/tst-pam_end.c`
- Purpose: Tests both valid and NULL-handle behavior of `pam_end`.
- Important symbols/configuration: Creates handle via `pam_start("dummy","root",&conv,&pamh)` then ends it; expects NULL-handle failure.
- Dependencies: `pam_appl.h`.
- Integration role: Verifies cleanup entrypoint accepts real handles and rejects invalid ones.
- Risks: Uses `conv = {NULL,NULL}`; relies on service fixture behavior not requiring interaction.
- Study notes: Baseline lifecycle test; good reference for minimal valid `pam_start`/`pam_end` flow.

### `sources/base-system/linux-pam/tests/tst-pam_fail_delay.c`
- Purpose: Verifies `pam_fail_delay` success on valid handle and failure on NULL handle.
- Important symbols/configuration: Uses delay value `60`; starts/ends a PAM transaction around call.
- Dependencies: `pam_appl.h`.
- Integration role: Checks API contract for fail-delay setter.
- Risks: Does not validate actual timing/delay effects, only return codes.
- Study notes: Treat as interface-contract test, not behavioral timing validation.

### `sources/base-system/linux-pam/tests/tst-pam_get_authtok.c`
- Purpose: Asserts authtok helper APIs return `PAM_SYSTEM_ERR` on NULL handle.
- Important symbols/configuration: `ASSERT_EQ`; calls `pam_get_authtok_verify` and `pam_get_authtok`.
- Dependencies: `test_assert.h`, `security/pam_ext.h`.
- Integration role: Extends NULL-handle contract checks to extension/helper APIs.
- Risks: No conversation path coverage; prompt handling not exercised beyond argument passing.
- Study notes: Distinguishes strict expected error code (`PAM_SYSTEM_ERR`), not just non-success.

### `sources/base-system/linux-pam/tests/tst-pam_get_data.c`
- Purpose: Tests `pam_get_data` semantics, module/app context gating, replacement behavior, and missing-key behavior.
- Important symbols/configuration: `__PAM_TO_MODULE`/`__PAM_TO_APP`; `tst_str_data_cleanup`; keys `tst-pam_get_data-*`; checks `PAM_SYSTEM_ERR`, `PAM_NO_MODULE_DATA`.
- Dependencies: `test_assert.h`, `pam_appl.h`, `pam_modules.h`, `pam_private.h`, `strdup/free/strcmp`.
- Integration role: Deep contract test for module private data channel in PAM handle.
- Risks: Depends on internal/private macros (`pam_private.h`) and context model; brittle to internal refactors.
- Study notes: Key file for understanding module-only data access and cleanup-on-replace behavior.

### `sources/base-system/linux-pam/tests/tst-pam_get_item.c`
- Purpose: Validates `pam_get_item` across item types, bad item IDs, and NULL output pointer handling.
- Important symbols/configuration: `items[]` mapping with expected codes; `PAM_ARRAY_SIZE`; checks `PAM_BAD_ITEM` and `PAM_PERM_DENIED`.
- Dependencies: `pam_appl.h`, local `pam_inline.h`.
- Integration role: Item retrieval contract regression test across multiple standard item IDs.
- Risks: Some expected values use literal `0` (implicitly `PAM_SUCCESS`), which can obscure intent.
- Study notes: Good matrix-style template for adding coverage of new item types.

### `sources/base-system/linux-pam/tests/tst-pam_get_user.c`
- Purpose: Tests `pam_get_user` with invalid arguments, pre-set user retrieval, and conversation-driven prompt retrieval.
- Important symbols/configuration: `login_conv` handles `PAM_PROMPT_ECHO_ON`; prompt constant `myprompt:`; user constant `itsme`.
- Dependencies: `pam_appl.h`, `pam_modules.h`, string/stdlib functions.
- Integration role: Validates app conversation callback integration and user resolution behavior.
- Risks: Conversation callback calls `exit(1)` on unexpected inputs, making failures abrupt/harder to isolate.
- Study notes: Important for understanding when PAM uses initial `pam_start` user vs prompting through conv.

### `sources/base-system/linux-pam/tests/tst-pam_getenvlist.c`
- Purpose: Verifies `pam_getenvlist` on NULL handle, empty environment, and populated environment.
- Important symbols/configuration: `envvals[] = {"VAL1=1","VAL2=2","VAL3=3"}`; uses `pam_putenv` then checks returned list contents.
- Dependencies: `pam_appl.h`, stdlib/string.
- Integration role: Confirms environment snapshot/export behavior from PAM handle.
- Risks: Assumes returned ordering matches insertion order; if implementation changes ordering, test may break.
- Study notes: Demonstrates expected ownership: free each returned string and then the list pointer.

### `sources/base-system/linux-pam/tests/tst-pam_mkargv.c`
- Purpose: Tests internal `_pam_mkargv` tokenization and returned size accounting.
- Important symbols/configuration: Includes `pam_misc.c` directly; Unicode-containing input string (`...userα...`); expected 4 tokens.
- Dependencies: `pam_misc.c` internals, libc string/stdlib.
- Integration role: Regression test for parser used by PAM misc argument splitting.
- Risks: Directly including `.c` and testing internals increases coupling to implementation details.
- Study notes: Useful for parser edge cases (escaping and non-ASCII bytes) rather than public API behavior.

### `sources/base-system/linux-pam/tests/tst-pam_open_session.c`
- Purpose: Ensures `pam_open_session(NULL, 0)` does not succeed.
- Important symbols/configuration: Single null-handle negative assertion.
- Dependencies: `pam_appl.h`.
- Integration role: Null-input guard test for session-open API.
- Risks: No positive-path coverage with configured session modules.
- Study notes: Paired with close-session null test for minimal session API contract checks.

### `sources/base-system/linux-pam/tests/tst-pam_set_data.c`
- Purpose: Comprehensive test for `pam_set_data` permissions, input validation, overwrite semantics, and cleanup callback flags/error propagation.
- Important symbols/configuration: Multiple cleanup callbacks (`tst_cleanup_*`), global status flags, `PAM_DATA_REPLACE`/`PAM_DATA_SILENT`, `__PAM_TO_MODULE`/`__PAM_TO_APP`, final `pam_end(..., 987)` propagation check.
- Dependencies: `pam_private.h`, `pam_appl.h`, `pam_modules.h`, libc alloc/string.
- Integration role: Core behavioral test for module-owned opaque data lifecycle attached to `pam_handle_t`.
- Risks: Heavy reliance on internals and global mutable state; brittle if cleanup flag semantics change.
- Study notes: Most detailed contract reference in this group for module-data cleanup ordering and flags.

### `sources/base-system/linux-pam/tests/tst-pam_set_item.c`
- Purpose: Validates `pam_set_item` for invalid handles/items, protected fields, and set-then-get consistency across item types.
- Important symbols/configuration: `items[]` matrix with expected return codes and `new_value`; explicit check that `PAM_CONV` cannot be set to NULL.
- Dependencies: `pam_appl.h`, `pam_inline.h`, string functions.
- Integration role: Complements `tst-pam_get_item.c` by validating mutability and retrieval round-trip.
- Risks: Treats all mutable values as strings, which may mask type-specific semantics for some item IDs.
- Study notes: Strong regression coverage for item write guards and immediate readback behavior.

### `sources/base-system/linux-pam/tests/tst-pam_setcred.c`
- Purpose: Ensures `pam_setcred(NULL, 0)` rejects NULL handle.
- Important symbols/configuration: One-call negative test.
- Dependencies: `pam_appl.h`.
- Integration role: Credential API null-input contract check.
- Risks: No credential flag/path coverage (establish/delete/refresh).
- Study notes: Minimal safeguard only; functional credential behavior needs separate module-driven tests.

### `sources/base-system/linux-pam/tests/tst-pam_start.c`
- Purpose: Validates `pam_start` argument contract for valid call and several NULL argument cases.
- Important symbols/configuration: Service `dummy`, user `root`, `conv={NULL,NULL}`; expects user NULL to be allowed, service/conv/pamh NULL to fail.
- Dependencies: `pam_appl.h`.
- Integration role: Foundational constructor test for PAM transactions.
- Risks: Assumes availability/behavior of `dummy` service in test environment.
- Study notes: Baseline for expected permissiveness: NULL user allowed, NULL service/conversation/output handle disallowed.

### `sources/base-system/linux-pam/tests/tst-pam_start_confdir.c`
- Purpose: Tests `pam_start_confdir` with valid confdir, invalid service, and invalid confdir.
- Important symbols/configuration: Uses `srcdir` env for `confdir`; service `confdir`; invalid service `nonexistent-service`; invalid path `/nonexistent-confdir`.
- Dependencies: `pam_appl.h`, `getenv`.
- Integration role: Validates alternate entrypoint that loads service config from explicit directory.
- Risks: Calls `pam_end(pamh, retval)` after failed starts; behavior depends on whether `pamh` is set/valid on failure.
- Study notes: Tightly coupled with `tests/confdir` fixture and Meson-provided `srcdir` environment.

