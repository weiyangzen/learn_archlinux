# Research: sources/base-system/sudo/plugins/python/regress/plugin_approval_test.py

Source group: `group-008316-b53199f9a7e6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/sudo/plugins/python/regress/check_python_examples.c`
- **Purpose**: Main regression runner for sudo’s Python plugin bridge. It dynamically loads `python_plugin.so`, executes a large matrix of plugin behavior tests (I/O, policy, group, audit, approval, debug/error paths), and compares outputs/logs with golden files.
- **Important symbols/config**:
  - `DECL_PLUGIN`, `SAVE_PYTHON_PLUGIN`, `RESTORE_PYTHON_PLUGIN`: snapshot/restore plugin vtables so each test starts from clean symbol state.
  - `python_plugin_so_path`, `python_plugin_handle`, plugin pointers (`python_io`, `python_policy`, `python_approval`, `python_audit`, `group_plugin`).
  - `init()/cleanup()`: per-test fixture setup/teardown, temp dirs, default argv/env/settings.
  - `create_*_plugin_options()`: builds `ModulePath=...`, `ClassName=...`, and optional per-test options.
  - `_init_symbols()` / `_unlink_symbols()`: DSO load/unload lifecycle; validates `Py_IsInitialized()` shutdown behavior.
  - `#ifndef FUZZING_BUILD_MODE_UNSAFE_FOR_PRODUCTION`: excludes debug-config/log assertions in fuzzing builds.
- **Dependencies**:
  - Internal test harness: `testhelpers.h`, `data` global, `VERIFY_*` macros, fake conversation/printf hooks.
  - Sudo/plugin APIs: `sudo_dso.h`, plugin structs/callback contracts, `sudo_conf_*`.
  - Python C API state checks (`Py_IsInitialized`, `PyRun_SimpleString` via helpers).
- **Integration role**: End-to-end contract test between C plugin ABI and Python-side plugin classes. Verifies callback optionality, error-string propagation, clone behavior, multi-instance isolation, and interpreter lifecycle/reset between suites.
- **Risks**:
  - Very coupled to exact text fixtures; Python version drift can still break outputs despite normalization.
  - Uses raw function pointers cloned/restored from DSOs; ABI mismatch could fail hard.
  - Global mutable `data` and shared plugin handle require strict init/cleanup order.
  - Runtime environment sensitivity (filesystem paths, permissions, interpreter availability).
- **Study notes**:
  - Read by test family: IO → Group → Load failures → Conversation → Policy → Audit → Approval → Debug.
  - Key invariants: `open`/callback return codes, `errstr` semantics, generated files/logs, plugin isolation, explicit unload/reload points.

---

### `sources/base-system/sudo/plugins/python/regress/iohelpers.c`
- **Purpose**: Small utility layer for regression tests (file IO, string appends/replacements, string-array formatting/counting).
- **Important symbols/config**:
  - `rmdir_recursive()`: shell-based recursive delete (`rm -rf`).
  - `fwriteall()`, `freadall()`: full write/read helpers with error checks.
  - `snprintf_append()`/`vsnprintf_append()`: append-formatted text into existing buffers.
  - `str_replaced()` / `str_replace_in_place()`: replace substring(s) with bounded destination handling.
  - `str_array_count()`, `str_array_snprint()`: array utilities for diagnostics/comparisons.
- **Dependencies**: libc stdio/stdlib/string/varargs + `sudo_warn_nodebug` logging.
- **Integration role**: Shared primitive layer used by `testhelpers.c` and indirectly all plugin regression tests.
- **Risks**:
  - `rmdir_recursive()` builds shell command; quoted path helps but still shell-dependent and not ideal for hostile input.
  - `str_replaced()` returns error text string on overflow rather than `NULL`, which can hide failure if caller assumes success.
  - `snprintf_append()` relies on existing output being NUL-terminated.
- **Study notes**:
  - Central to output normalization and fixture update/read flows.
  - Good candidate for hardening if tests are ever run in less-trusted environments.

---

### `sources/base-system/sudo/plugins/python/regress/iohelpers.h`
- **Purpose**: Public header for regression IO/string helper utilities.
- **Important symbols/config**:
  - `MAX_OUTPUT (2 << 16)` buffer size convention across test output/fixtures.
  - Declarations for file, string replacement, append-formatting, and array helpers.
  - Includes portability guards for `stdbool`.
- **Dependencies**: `config.h`, `sudo_compat.h`, standard C headers.
- **Integration role**: Shared contract used by test harness files; defines common buffer and helper API surface.
- **Risks**:
  - Fixed large buffer assumption (`MAX_OUTPUT`) can truncate unusually large outputs.
  - API contracts are implicit (e.g., caller must manage NUL-terminated buffers and ownership).
- **Study notes**:
  - Track `MAX_OUTPUT` usage alongside `freadall`/`verify_*` to understand truncation-related failures.

---

### `sources/base-system/sudo/plugins/python/regress/plugin_approval_test.py`
- **Purpose**: Test plugin class for approval-plugin multi-instance/argument logging scenarios.
- **Important symbols/config**:
  - `ApprovalTestPlugin(sudo.Plugin)` with `__init__`, `check`, `show_version`, `__del__`.
  - Reads `Id` from `plugin_options` via `sudo.options_as_dict`.
  - Logs full object state via `json.dumps(self.__dict__)`.
- **Dependencies**: Python `sudo` module exposed by plugin framework, `json`.
- **Integration role**: Exercised by `check_multiple_approval_plugin_and_arguments()` to validate per-instance identity, argument propagation, lifecycle logging.
- **Risks**:
  - Heavy reliance on destructor timing (`__del__`) for deterministic logs can be interpreter/GC-order sensitive.
- **Study notes**:
  - Useful template for understanding kwargs injected by C bridge into Python plugin constructors.

---

### `sources/base-system/sudo/plugins/python/regress/plugin_conflict.py`
- **Purpose**: Deliberately mutates `sys.path` to test cross-plugin isolation.
- **Important symbols/config**:
  - Global `sys.path = []` reset on import.
  - `ConflictPlugin.__init__` logs pre-state then sets `sys.path` from plugin option `Path`.
- **Dependencies**: `sudo`, `sys`.
- **Integration role**: Used by `check_python_plugins_do_not_affect_each_other()` to prove one plugin’s interpreter/module state changes do not leak into another plugin type/instance context.
- **Risks**:
  - Direct global `sys.path` mutation is intentionally hostile; if isolation fails, it can break unrelated imports.
- **Study notes**:
  - This file is a focused “state contamination” probe rather than functional plugin logic.

---

### `sources/base-system/sudo/plugins/python/regress/plugin_errorstr.py`
- **Purpose**: Controlled error-injection plugin classes for verifying error-message propagation from Python to C callbacks.
- **Important symbols/config**:
  - `ErrorMsgPlugin.__getattr__`: returns callable that always raises `sudo.PluginError("Something wrong in <method>")`.
  - `ConstructErrorPlugin.__init__`: always raises constructor `PluginError`.
- **Dependencies**: `sudo`.
- **Integration role**: Shared by IO/policy/audit tests that assert correct `errstr` values for constructor and callback failures.
- **Risks**:
  - Broad `__getattr__` trap means any unexpected attribute call becomes error path; great for tests, unsafe as real plugin base.
- **Study notes**:
  - Key for understanding expected `errstr` ownership/reset patterns in C tests.

---

### `sources/base-system/sudo/plugins/python/regress/testhelpers.c`
- **Purpose**: Core regression harness implementation: fixture path helpers, output normalization, fake sudo conversation/printf callbacks, fixture comparison/update, set comparisons, and Python datetime mocking hook.
- **Important symbols/config**:
  - Global `struct TestData data`.
  - `clean_output()` + `remove_underline()`: normalizes temp paths, source paths, and Python 3.11+ traceback underline lines.
  - `expected_path()`: builds golden-file paths under `TESTDATA_DIR`.
  - `create_str_array()`: allocates NULL-terminated string arrays used everywhere.
  - `is_update()` + `verify_content()`: `UPDATE_TESTDATA=1` switch for regenerating fixtures.
  - `fake_conversation()`, `fake_conversation_with_suspend()`, `fake_printf()`: test doubles for sudo callbacks.
  - `verify_log_lines()`: strips variable log prefixes/object addresses/version-specific formats before compare.
  - `mock_python_datetime_now()`: runtime monkeypatch of plugin module `datetime.now` via `PyRun_SimpleString`.
- **Dependencies**: `testhelpers.h`, Python C API, sudo conversation ABI, IO helpers.
- **Integration role**: Provides deterministic comparison layer across Python versions and runtime environments; all major assertions in `check_python_examples.c` depend on this stability logic.
- **Risks**:
  - Uses large fixed buffers and repeated string appends; overflow prevention depends on helper correctness.
  - `mock_python_datetime_now()` runs dynamically generated Python code; malformed module/date strings could break execution.
  - Normalization logic may mask genuine behavioral changes if too permissive.
- **Study notes**:
  - Start here to understand how outputs are canonicalized before fixture checks.
  - `verify_log_lines()` contains most cross-version compatibility handling.

---

### `sources/base-system/sudo/plugins/python/regress/testhelpers.h`
- **Purpose**: Test harness interface and assertion macro layer.
- **Important symbols/config**:
  - `TestData` shared fixture struct (`tmp_dir`, output buffers, argv/env/options arrays, fake conversation state).
  - Path/config macros: `SRC_DIR`, `TESTDATA_DIR`, `TEMP_PATH_TEMPLATE`.
  - `RUN_TEST(...)` macro: standardized lifecycle (`init` → testcase → `cleanup`) and error accounting.
  - Rich `VERIFY_*` assertion macros for ints/pointers/strings/content/files/log lines/set equality.
- **Dependencies**: `iohelpers.h`, `../pyhelpers.h`, `sudo_conf.h`.
- **Integration role**: Defines uniform assertion and reporting semantics used by the whole regression suite.
- **Risks**:
  - Macro-heavy flow can obscure control paths and side effects during debugging.
  - Several macros evaluate arguments directly; callers must avoid side-effect-heavy expressions.
- **Study notes**:
  - Understand macro behavior first; test failure messages and early returns are controlled here.
  - `VERIFY_STR_SET` creates and frees expected arrays inline, useful for unordered set checks.

