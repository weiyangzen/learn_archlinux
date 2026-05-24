# Research: sources/base-system/sudo/plugins/python/python_plugin_approval_multi.inc

Source group: `group-008315-e9b7e50e54cd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/sudo/plugins/python/Makefile.in`
- Purpose: Autoconf-generated build/install/test recipe for the sudo Python plugin shared object (`python_plugin.so`) and its regression examples.
- Important symbols/configuration: `LIBPYTHONPLUGIN=python_plugin.la`, `OBJS` list for all C units, `CPPFLAGS` includes `PLUGIN_DIR` and `SRC_DIR`, hardening flags (`ASAN_*`, `PIE_*`, `HARDENING_*`), export map generation from `python_plugin.exp`.
- Dependencies: sudo utility libtool archive (`libsudo_util.la`), Python headers/libs (`@PYTHON_INCLUDE@`, `@PYTHON_LIBS@`), libtool, static analyzers (`cppcheck`, `splint`, `pvs-studio`).
- Integration role: Produces the loadable plugin for sudo, installs sample Python modules into `exampledir`, and runs `check_python_examples` against built `.libs/python_plugin.so`.
- Risks: Cross-compile check skips tests; runtime tests depend on locale probing and allocator/LSAN environment; symbol export map must stay aligned with actual public plugin entrypoints.
- Study notes: Good map of module boundaries via dependency rules; inspect `check_python_examples` for behavior contracts.

### `sources/base-system/sudo/plugins/python/example_approval_plugin.py`
- Purpose: Minimal approval plugin example that rejects commands outside weekday/business-hour windows.
- Important symbols/configuration: `BusinessHoursApprovalPlugin.check(...)`; raises `sudo.PluginReject` with logged message.
- Dependencies: `sudo` Python module API and `datetime.now()`.
- Integration role: Demonstrates approval callback semantics (`check`) and reject path signaling.
- Risks: Uses local system time without timezone/holiday policy; second condition overwrites weekend message.
- Study notes: Useful as the smallest pattern for implementing approval logic and rejection UX.

### `sources/base-system/sudo/plugins/python/example_audit_plugin.py`
- Purpose: Example audit plugin logging command lifecycle and final execution status.
- Important symbols/configuration: `SudoAuditPlugin` callbacks `open/accept/reject/error/close/show_version`; optional `Id` plugin option prefixes logs.
- Dependencies: `sudo` API enums (`EXIT_REASON`, `PLUGIN_TYPE`), `os.WIF*` wait-status helpers.
- Integration role: Shows how audit plugins receive decisions from policy/IO/approval and correlate them with command/env context.
- Risks: Logs full environment (`run_envp`) and command details, potentially leaking secrets; destructor-based finish log timing is GC-dependent.
- Study notes: Good reference for status-kind branching and plugin-type decoding.

### `sources/base-system/sudo/plugins/python/example_conversation.py`
- Purpose: Demonstrates interactive prompts via `sudo.conv` and suspend/resume callbacks.
- Important symbols/configuration: `sudo.ConvMessage`, `sudo.CONV.*`, `ConversationInterrupted`, `on_conversation_suspend/on_conversation_resume`.
- Dependencies: `sudo` module conversation bridge, `signal`, filesystem writes.
- Integration role: Example IO-style plugin behavior collecting user-provided rationale before command execution.
- Risks: Writes sensitive “reason” text (including masked prompt response) to `/tmp` by default; no file permission hardening.
- Study notes: Key example for multi-message conversation API and callback wiring.

### `sources/base-system/sudo/plugins/python/example_debugging.py`
- Purpose: Demonstrates debug output paths using `sudo.debug` and Python `logging`.
- Important symbols/configuration: `DebugDemoPlugin.__init__`, debug subsystem hints for `plugin`, `py_calls`, `c_calls`, etc.
- Dependencies: `sudo` debug API, Python root logger.
- Integration role: Teaches operators how `sudo.conf` debug config maps to plugin/module visibility.
- Risks: Potentially verbose logging in production if debug flags are broad.
- Study notes: Cross-check with `sudo_python_debug.c` and `python_loghandler.c` for backend behavior.

### `sources/base-system/sudo/plugins/python/example_group_plugin.py`
- Purpose: Tiny group plugin example answering user-in-group queries.
- Important symbols/configuration: `SudoGroupPlugin.query(user, group, user_pwd)` returns `sudo.RC.ACCEPT/REJECT`.
- Dependencies: Only `sudo` module.
- Integration role: Shows required group-plugin callback surface and return conventions.
- Risks: Hardcoded mapping is demo-only; no NSS/system group resolution.
- Study notes: Useful skeleton for real directory/NSS-backed group decisions.

### `sources/base-system/sudo/plugins/python/example_io_plugin.py`
- Purpose: Full-feature IO plugin example covering open, stream logging, resize/suspend, close, version.
- Important symbols/configuration: `SudoIOPlugin` methods, `VERSION`, `LogPath` option, `_signal_name` compatibility branch.
- Dependencies: `sudo`, `json`, `errno`, `signal`, file IO.
- Integration role: Demonstrates mapping of C IO callbacks to Python methods and accepted return codes.
- Risks: Logs raw stdin/stdout/stderr and command metadata; default `/tmp/sudo.log` may be sensitive/insecure.
- Study notes: Good behavioral contract reference for optional IO callbacks.

### `sources/base-system/sudo/plugins/python/example_policy_plugin.py`
- Purpose: Example policy plugin implementing allowlist, runas resolution, env shaping, and list/version callbacks.
- Important symbols/configuration: `_allowed_commands`, `check_policy` returns `(rc, command_info_out, argv, user_env_out)`, `init_session`.
- Dependencies: `sudo`, `pwd`, `grp`, `shutil.which`, `os.path`.
- Integration role: Canonical example of mandatory policy callback (`check_policy`) plus optional lifecycle functions.
- Risks: Demo allowlist is simplistic; helper `_safe_password` is unused; environment passthrough may permit unsafe vars.
- Study notes: Important reference for tuple return structure expected by C wrapper.

### `sources/base-system/sudo/plugins/python/lsan_suppr.txt`
- Purpose: LeakSanitizer suppression file used during tests.
- Important symbols/configuration: `leak:libpython`.
- Dependencies: LSAN runtime with `LSAN_OPTIONS=suppressions=...`.
- Integration role: Prevents known Python runtime leak reports from failing plugin test runs.
- Risks: May hide real leaks if patterns are too broad.
- Study notes: Keep narrow; revisit when Python/leak behavior changes.

### `sources/base-system/sudo/plugins/python/pyhelpers.c`
- Purpose: Core C/Python bridge utilities for conversion, error formatting, debug tracing, conversation wrapper, and context reset.
- Important symbols/configuration: Global `py_ctx`; conversion helpers (`py_str_array_*`, `py_from_passwd`), error/report helpers (`py_log_last_error`, traceback formatter), debug helpers (`py_debug_python_call/result`), `py_sudo_conv`.
- Dependencies: CPython C API, sudo debug/log APIs, POSIX signal/tty/path APIs.
- Integration role: Shared substrate used by all plugin-type wrappers and by `sudo` Python module internals.
- Risks: Complex refcount/error-path handling; global mutable context and interpreter state make lifecycle correctness critical.
- Study notes: High-value file for memory/error-flow auditing; especially `py_create_string_rep`, tuple conversions, and callback frame introspection.

### `sources/base-system/sudo/plugins/python/pyhelpers.h`
- Purpose: Public helper header for Python plugin bridge layer.
- Important symbols/configuration: `PythonContext`, RC enum (`SUDO_RC_*`), `INTERPRETER_MAX=32`, `py_sudo_log` macro, helper prototypes.
- Dependencies: Python headers, sudo plugin headers, cpychecker attribute macros, debug header.
- Integration role: Defines common ABI/contracts across wrapper C files.
- Risks: Global context design implies careful synchronization/ownership discipline.
- Study notes: Start here to understand shared types before reading plugin-specific wrappers.

### `sources/base-system/sudo/plugins/python/pyhelpers_cpychecker.h`
- Purpose: Conditional attribute macros for static checking with GCC Python cpychecker.
- Important symbols/configuration: `CPYCHECKER_RETURNS_BORROWED_REF`, `CPYCHECKER_NEGATIVE_RESULT_SETS_EXCEPTION`, `CPYCHECKER_STEALS_REFERENCE_TO_ARG`.
- Dependencies: Build-time feature macros from configure.
- Integration role: Annotates APIs to improve static analysis precision without affecting normal builds.
- Risks: Mismatch between annotations and actual ownership semantics can mask/introduce analysis noise.
- Study notes: Useful when validating refcount contracts in headers.

### `sources/base-system/sudo/plugins/python/python_baseplugin.c`
- Purpose: Implements and registers base Python class `sudo.Plugin`.
- Important symbols/configuration: `_sudo_Plugin__Init` copies kwargs to instance attributes; `sudo_module_register_baseplugin`; global `sudo_type_Plugin`.
- Dependencies: CPython API, shared module/class creator utilities.
- Integration role: Foundation class all user plugin classes must subclass.
- Risks: Constructor relies on kwargs traversal; misuse of init signature in user plugins can fail dynamically.
- Study notes: Confirms why plugin examples can access constructor kwargs as attributes.

### `sources/base-system/sudo/plugins/python/python_convmessage.c`
- Purpose: Implements `sudo.ConvMessage` class and C conversion helpers for conversation messages.
- Important symbols/configuration: `_sudo_ConvMessage__Init`, `sudo_module_ConvMessage_to_c`, `sudo_module_ConvMessages_to_c`.
- Dependencies: CPython parsing/building APIs, `py_object_get_optional_attr_*`, sudo conversation structs.
- Integration role: Bridge type used by `sudo.conv(...)` between Python objects and C `sudo_conv_message`.
- Risks: Attribute type/shape errors surface at runtime; partial conversion failures require careful cleanup.
- Study notes: Pair with `python_sudo_conversation` in `sudo_python_module.c`.

### `sources/base-system/sudo/plugins/python/python_loghandler.c`
- Purpose: Adds `sudo.LogHandler` and routes Python logging records into sudo debug infrastructure.
- Important symbols/configuration: `python_sudo_debug`, `_sudo_LogHandler__emit`, `sudo_module_set_default_loghandler`, level mapper `_sudo_log_level_from_python`.
- Dependencies: CPython API, Python `logging` module, helper frame introspection for source location.
- Integration role: Ensures regular Python `logging` calls appear in sudo debug logs alongside plugin debug output.
- Risks: Root logger mutation affects all module logging within interpreter; potential noisy logs/perf overhead.
- Study notes: Explains why example_debugging’s `logging.getLogger()` emits through sudo.

### `sources/base-system/sudo/plugins/python/python_plugin.exp`
- Purpose: Export-list source for shared object symbol visibility.
- Important symbols/configuration: Exports `group_plugin`, `python_policy`, `python_io`, `python_audit`, `python_approval`, and clone symbols.
- Dependencies: Consumed by Makefile to produce linker map/options.
- Integration role: Defines externally visible entrypoints that sudo loader resolves.
- Risks: Missing or stale entries break runtime plugin loading.
- Study notes: Keep synchronized with actual `sudo_dso_public` symbols.

### `sources/base-system/sudo/plugins/python/python_plugin_approval.c`
- Purpose: Approval plugin wrapper from sudo C callbacks to Python instance methods.
- Important symbols/configuration: `ApprovalPluginContext`, open/check/show_version/close wrappers, `python_approval_clone`, max extra clone array of 7.
- Dependencies: `python_plugin_common.*`, pyhelpers conversion helpers, generated `python_plugin_approval_multi.inc`.
- Integration role: Implements sudo approval-plugin ABI while delegating policy logic to Python class.
- Risks: Fixed clone capacity; exceeding emits runtime error and returns NULL; callback error propagation depends on API version and `errstr`.
- Study notes: Compare with IO/audit wrappers for common lifecycle pattern.

### `sources/base-system/sudo/plugins/python/python_plugin_approval_multi.inc`
- Purpose: Macro-generated duplicate approval plugin symbols with isolated static contexts.
- Important symbols/configuration: `APPROVAL_SYMBOL_NAME`, per-symbol static `ApprovalPluginContext`, callback trampolines.
- Dependencies: Included multiple times by `python_plugin_approval.c` with different symbol macro definitions.
- Integration role: Enables loading multiple independent approval plugin instances from one shared object.
- Risks: Macro-heavy code is fragile to signature drift; comment has minor copy wording issue (“I/O plugin context”).
- Study notes: Pattern reused by audit/io multi-loader files.

### `sources/base-system/sudo/plugins/python/python_plugin_audit.c`
- Purpose: Audit plugin wrapper bridging sudo audit callbacks to Python methods.
- Important symbols/configuration: Optional callback marking (`accept/reject/error`), `_call_plugin_open`, `python_audit_clone`.
- Dependencies: Shared plugin context helpers, conversion helpers, macro include for multi-instance symbols.
- Integration role: Connects sudo decisions/events to Python audit hooks with error-string handoff.
- Risks: Optional callbacks nullified at runtime; clone limit fixed; mistakes in status/arg conversion can silently downgrade audit coverage.
- Study notes: Good example of selectively optional API callbacks.

### `sources/base-system/sudo/plugins/python/python_plugin_audit_multi.inc`
- Purpose: Generates multiple `audit_plugin` symbol variants and per-instance trampoline callbacks.
- Important symbols/configuration: `AUDIT_SYMBOL_NAME`, static `AuditPluginContext`, full audit vtable wiring.
- Dependencies: Included repeatedly from `python_plugin_audit.c`.
- Integration role: Supports multiple concurrent audit plugin entries from same binary.
- Risks: Macro expansion complexity; ABI changes require synchronized edits.
- Study notes: Use as template when reasoning about clone symbol behavior.

### `sources/base-system/sudo/plugins/python/python_plugin_common.c`
- Purpose: Central runtime manager for Python plugin loading, interpreter lifecycle, class discovery, callback invocation, and teardown.
- Important symbols/configuration: `_python_plugin_register_plugin_in_py_ctx`, `_import_module`, `_python_plugin_get_class`, `python_plugin_api_call`, `python_plugin_unlink` destructor, callback-error mapping for `PluginError/PluginReject`.
- Dependencies: CPython runtime APIs (including subinterpreters), sudo config/debug APIs, helpers and module registration functions.
- Integration role: Shared engine behind policy/io/audit/approval/group wrappers.
- Risks: Global interpreter state and subinterpreter retention policy are complex; module-path import conflict checks are safety-critical; finalization on unload is delicate.
- Study notes: Most critical file for understanding security/isolation choices (isolated Python init, env suppression, module path controls).

### `sources/base-system/sudo/plugins/python/python_plugin_common.h`
- Purpose: Declares shared plugin context and common wrapper API.
- Important symbols/configuration: `struct PluginContext`, lifecycle/call helpers, `CALLBACK_SET_ERROR` macro gated on API `>=1.15`.
- Dependencies: `pyhelpers.h` and cpychecker annotations.
- Integration role: Contract layer used by all plugin-type bridge units.
- Risks: `callback_error` lifetime and ownership must remain consistent across callbacks/audit consumption.
- Study notes: `CALLBACK_SET_ERROR` gate explains why older plugin API versions lose detailed error strings.

### `sources/base-system/sudo/plugins/python/python_plugin_group.c`
- Purpose: Group-plugin bridge for sudoers group queries into Python plugin code.
- Important symbols/configuration: static `plugin_ctx`, callbacks `init/cleanup/query`, exposed symbol `group_plugin`.
- Dependencies: common plugin engine and passwd conversion helper `py_from_passwd`.
- Integration role: Implements group plugin ABI (`GROUP_API_VERSION`) with Python class `query`.
- Risks: Logging registration receives minimal settings in group mode; version floor enforcement is strict (>=1.0).
- Study notes: Simpler than policy/io/audit; useful for baseline callback flow.

### `sources/base-system/sudo/plugins/python/python_plugin_io.c`
- Purpose: IO-plugin bridge handling open/close/stream callbacks and optional hook pruning.
- Important symbols/configuration: `IOPluginContext`, `_call_plugin_open`, optional callbacks (`log_*`, `change_winsize`, `log_suspend`), `python_io_clone`.
- Dependencies: common engine, tuple conversion helpers, macro-generated multi-instance definitions.
- Integration role: Converts sudo IO callback streams into Python method calls with `errstr` propagation.
- Risks: Requires plugin API >=1.2; call-close flag logic must track open success; clone capacity limited.
- Study notes: Observe per-callback `PyThreadState_Swap` discipline and `s#` byte-string argument passing.

### `sources/base-system/sudo/plugins/python/python_plugin_io_multi.inc`
- Purpose: Macro template to generate multiple `io_plugin` symbol instances with separate contexts.
- Important symbols/configuration: `IO_SYMBOL_NAME`, wrapper functions for every IO vtable callback.
- Dependencies: Included repeatedly by `python_plugin_io.c`.
- Integration role: Allows multiple Python IO plugins loaded simultaneously.
- Risks: Signature mismatches in one place can break all generated symbols.
- Study notes: Mirrors approval/audit multi-instance strategy.

### `sources/base-system/sudo/plugins/python/python_plugin_policy.c`
- Purpose: Policy-plugin bridge implementing mandatory policy ABI through Python callbacks.
- Important symbols/configuration: `python_plugin_policy_open/check/list/validate/invalidate/init_session/close/version`; tuple-unpacking of `check_policy` and `init_session` results.
- Dependencies: common engine, array<->tuple converters, passwd tuple adapter.
- Integration role: Main authorization path: obtains command decision and transformed command/env from Python plugin.
- Risks: Output array allocation and cleanup paths are sensitive; `check_policy` result shape errors become runtime failures.
- Study notes: Highest-impact wrapper for execution security; audit return parsing and env mutation carefully.

### `sources/base-system/sudo/plugins/python/sudo_python_debug.c`
- Purpose: Registers/deregisters sudo debug subsystems for Python plugin integration.
- Important symbols/configuration: subsystem names (`py_calls`, `c_calls`, `load`, `sudo_cb`, `internal`, `plugin`), `python_subsystem_ids[]`, refcounted instance management.
- Dependencies: sudo debug/conf/queue APIs.
- Integration role: Provides dynamic debug channel setup used by wrappers and module code.
- Risks: Refcount/instance misuse could leak debug registrations or disable expected logging.
- Study notes: Clarifies mapping between sudo.conf debug flags and internal subsystem IDs.

### `sources/base-system/sudo/plugins/python/sudo_python_debug.h`
- Purpose: Debug subsystem header and convenience macros for Python plugin code.
- Important symbols/configuration: `PYTHON_DEBUG_*` macros map to `python_subsystem_ids`, `debug_return_ptr_pynone`.
- Dependencies: sudo debug API and Python object macros via includes.
- Integration role: Common debug instrumentation interface across all C units.
- Risks: Assumes subsystem registration happened before use; otherwise IDs may be uninitialized/default.
- Study notes: Reference when reading `debug_decl/debug_return` traces in source.

### `sources/base-system/sudo/plugins/python/sudo_python_module.c`
- Purpose: Defines embedded Python module `sudo` exposed to user plugin scripts.
- Important symbols/configuration: Exceptions (`SudoException`, `PluginError`, `PluginReject`, `ConversationInterrupted`), enums (`RC`, `CONV`, `DEBUG`, `EXIT_REASON`, `PLUGIN_TYPE`), functions (`log_info`, `log_error`, `conv`, `options_as_dict`, `options_from_dict`, `debug`), class registration (`Plugin`, `ConvMessage`).
- Dependencies: pyhelpers, module/class registration helpers, conversation conversion helpers, Python `enum` module.
- Integration role: Public Python API surface consumed by all plugin scripts/examples.
- Risks: Argument parsing and conversion errors are runtime; `options_as_dict` assumes `key=value` entries; conversation callback exceptions propagate as interruption/errors.
- Study notes: Core ABI spec for Python plugin authors; read alongside examples for idiomatic usage.

### `sources/base-system/sudo/plugins/python/sudo_python_module.h`
- Purpose: Header exposing `sudo` module internals, exceptions, types, and helper entrypoints.
- Important symbols/configuration: extern exception/type handles, class/register/convert function prototypes, module init prototype.
- Dependencies: pyhelpers and cpychecker attribute macros.
- Integration role: Shared declaration boundary between module implementation and wrapper/common code.
- Risks: Global extern symbols require disciplined initialization/teardown ordering.
- Study notes: Good index of module-level callable bridges and conversion APIs.

