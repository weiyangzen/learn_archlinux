# Research: sources/gaming/wine/dlls/ntdll/unix/loadorder.c

Source group: `group-019259-a9e802c58fe6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/ntdll/unix/loader.c`

- **Purpose**
  - Core Unix-side loader/runtime bootstrap for Wine `ntdll`: path discovery, load-order-driven builtin/native module loading, cross-arch loader selection, `ntdll` export wiring, process startup handoff (`__wine_main`).
- **Important symbols/configuration**
  - Global path/runtime state: `bin_dir`, `dll_dir`, `ntdll_dir`, `build_dir`, `alt_build_dir`, `dll_paths`, `system_dll_paths`, `wineloader`, `main_image_info`.
  - Env vars: `WINEDLLPATH`, `SYSTEMDLLPATH` (macro), `WINEPREFIX`, `WINEARCH`, `WINESERVER`, `WINELOADERNOEXEC`, `WINEPRELOADRESERVE`, `WINESERVERSOCKET`.
  - Arch helpers: `get_so_dir()`, `get_pe_dir()`, `get_alt_machine()`, WOW64/arm64ec routing.
  - Loader entrypoints: `load_builtin()`, `find_builtin_dll()`, `load_main_exe()`, `load_start_exe()`, `exec_wineloader()`, `start_server()`, `__wine_main()`.
  - `SO_DLLS_SUPPORTED` block maps Wine builtin `.so` to PE-like in-memory image via `map_so_dll()` and RVA fixups.
  - Unix call dispatch tables: `unix_call_funcs[]` (+ `unix_call_wow64_funcs[]` on `_WIN64`), injected into `ntdll` exports.
- **Dependencies**
  - Heavy use of Unix APIs (`dlopen/dlsym`, `posix_spawn`, `execv`, `mmap`, `rlimit`, signals).
  - Wine internals from `unix_private.h` and virtual/server layers (`virtual_map_*`, `server_init_process*`, `get_load_order()`, unix call stubs).
  - Platform-specific branches for Linux/BSD/macOS/Android (CoreFoundation run loop, JNI init, Mach/ELF checks).
- **Integration role**
  - Early bootstrap bridge between Unix host process and Windows process model.
  - Resolves whether to load native PE vs Wine builtin PE/.so based on load order and machine type.
  - Finalizes `ntdll` function pointers (`pKiUserExceptionDispatcher`, etc.) and syscall/unixcall dispatcher hookups before thread start.
- **Risks**
  - High complexity around multi-arch fallback and arm64ec redirection; subtle wrong-machine outcomes can degrade to `STATUS_NOT_SUPPORTED` / image mismatch loops.
  - Extensive env/path-driven behavior (`WINEDLLPATH`, `WINEARCH`, `WINEPREFIX`) makes startup sensitive to malformed values.
  - Manual RVA/resource/import fixups in `map_so_dll()` are correctness-critical; regressions here can corrupt module metadata.
  - Many platform `#ifdef` paths are lightly shared; cross-platform drift risk is high.
- **Study notes**
  - Trace startup in order: `__wine_main()` → `init_paths()` → `check_command_line()/reexec_loader()` → `virtual_init()/init_environment()` → `start_main_thread()` → `load_ntdll()/load_apiset_dll()`.
  - For module resolution issues, focus on `find_builtin_dll()` path construction and `load_builtin()` loadorder decision logic.
  - For dispatch failures, inspect `load_ntdll_functions()` and export lookup (`find_named_export`).

---

## `sources/gaming/wine/dlls/ntdll/unix/loadorder.c`

- **Purpose**
  - Implements DLL load-order policy resolution (`native` vs `builtin`) from environment, registry, and version-resource heuristics.
- **Important symbols/configuration**
  - `enum loadorder` parsing via `parse_load_order()` (`n`, `b`, `n,b`, `b,n`).
  - Override sources:
    - `WINEDLLOVERRIDES` parsed into sorted `env_list`.
    - Registry keys:
      - `HKCU\Software\Wine\DllOverrides` (`std_key`)
      - `HKCU\Software\Wine\AppDefaults\<app>\DllOverrides` (`app_key`).
  - Core API: `get_load_order(const UNICODE_STRING *nt_name, BOOL is_system_dir, const struct pe_mapping_info *pe_mapping)`.
  - Heuristic fallback: `version_heuristics()` examines version resource `CompanyName`.
- **Dependencies**
  - Registry helpers (`open_hkcu_key`, `NtOpenKey`, `NtQueryValueKey`), Unicode/string helpers, PE mapping metadata (`pe_mapping->version_res`).
- **Integration role**
  - Central policy oracle used by loader paths (`load_builtin`, `.so` loading logic) to decide native/builtin precedence.
  - App-scoped behavior enabled by `set_load_order_app_name()` once main exe is known.
- **Risks**
  - Heuristic defaulting (`LO_NATIVE_BUILTIN` for non-Microsoft/unknown vendor) can surprise users when override config is absent.
  - Parsing stores pointers into one allocated buffer intentionally; later refactors could accidentally free underlying storage.
  - Registry/env precedence is strict; debugging incorrect override behavior requires understanding exact lookup chain.
- **Study notes**
  - Key decision order: exact module path/name → wildcard `*basename` → basename (for explicit paths) → main-exe special case → version heuristic → hardcoded default.
  - Confirm `is_system_dir` influence: system-path lookups intentionally normalize to basename in some branches.

---

## `sources/gaming/wine/dlls/ntdll/unix/process.c`

- **Purpose**
  - Unix-side implementation of NT process lifecycle and many `Nt*Process*` APIs: create/spawn, query/set process information, debug attach/continue, suspend/resume.
- **Important symbols/configuration**
  - Creation path:
    - `NtCreateUserProcess()` orchestrates file probing, server `new_process/new_thread`, socket handoff, and child spawn.
    - `get_pe_file_info()` + `get_non_pe_file_info()` classify PE/ELF/Mach-O/NE and machine type.
    - `spawn_process()` executes Wine loader for PE targets; `fork_and_exec()` handles non-PE Unix executables.
  - Command-line/env helpers: `build_argv()`, `get_env_size()`, `get_unix_curdir()`.
  - Process query/set: large switch in `NtQueryInformationProcess()` / `NtSetInformationProcess()`.
  - Globals: `execute_flags`, `process_error_mode`, `process_cookie`.
- **Dependencies**
  - Tight coupling to wineserver protocol (`new_process`, `get_process_info`, debug/process control requests).
  - Unix primitives (`fork`, `exec*`, `pipe`, `socketpair`, `waitpid`, `times`, `/proc` or platform VM counters).
  - Loader integration via `exec_wineloader()`.
- **Integration role**
  - Critical boundary where Windows process semantics are projected onto Unix process model.
  - Provides compatibility behavior for many info classes while delegating authoritative state to wineserver.
- **Risks**
  - Double-fork/background spawn and fd inheritance logic are subtle; regressions can leak descriptors or break console/session behavior.
  - Multiple partially implemented info classes return stubs/FIXMEs; applications relying on strict NT semantics may misbehave.
  - Cross-arch handling (WOW64/arm64ec) and machine coercion logic can fail in edge cases.
- **Study notes**
  - Follow happy path in `NtCreateUserProcess()` first, then error paths (`STATUS_INVALID_IMAGE_*`, non-PE fallback).
  - Audit info classes used by target apps; many branches intentionally return limited data.
  - Pay attention to server round-trips around `process_info` wait; startup success depends on that handshake.

---

## `sources/gaming/wine/dlls/ntdll/unix/registry.c`

- **Purpose**
  - Implements NT registry syscalls on Unix side by marshalling to wineserver and shaping return buffers to Windows ABI.
- **Important symbols/configuration**
  - User hive helper: `open_hkcu_key()` builds `\Registry\User\S-...` path from current token SID.
  - Core APIs: `NtCreateKey`, `NtOpenKey(Ex)`, `NtDeleteKey`, `NtRenameKey`, `NtEnumerateKey`, `NtQueryKey`, `Nt(Query|Set|Delete)ValueKey`, notify/flush/load/unload/save.
  - Buffer formatting helpers: `enumerate_key()`, `copy_key_value_info()`.
  - Value name guard: `MAX_VALUE_LENGTH`.
- **Dependencies**
  - wineserver key operations (`create_key`, `open_key`, `enum_key`, `get_key_value`, `set_key_value`, etc.).
  - Object/path translation helpers (`alloc_object_attributes`, `get_nt_and_unix_names`, `open_unix_file`) for hive load paths.
- **Integration role**
  - ABI adapter layer between Windows registry API contracts and wineserver storage/operations.
  - Used indirectly by loadorder code and broad system initialization/config.
- **Risks**
  - Several APIs are stubs or partial (`NtCreateKeyTransacted`, `NtSetInformationKey`, `NtQueryMultipleValueKey`, `NtRestoreKey`, `NtReplaceKey`), potential app compatibility gaps.
  - Length/overflow semantics are delicate; wrong `STATUS_BUFFER_*` behavior can break callers expecting exact Windows rules.
  - `NtLoadKeyEx` logs many unsupported parameters; security/transaction semantics are incomplete.
- **Study notes**
  - Validate fixed-size vs variable-size buffer handling in `enumerate_key()` and `NtQueryValueKey()` when debugging caller crashes.
  - For HKCU issues, inspect token SID path construction in `open_hkcu_key()` first.

---

## `sources/gaming/wine/dlls/ntdll/unix/security.c`

- **Purpose**
  - Implements token/security descriptor related NT APIs, mostly through wineserver-backed token objects and security checks.
- **Important symbols/configuration**
  - Token creation/dup/open: `NtCreateToken`, `NtDuplicateToken`, `NtOpenProcessToken(Ex)`, `NtOpenThreadToken(Ex)`.
  - Token query/set core: `NtQueryInformationToken`, `NtSetInformationToken`.
  - Privilege/filter/check: `NtAdjustPrivilegesToken`, `NtFilterToken`, `NtPrivilegeCheck`.
  - Object security: `NtQuerySecurityObject`, `NtSetSecurityObject`, `NtAccessCheck`.
  - Utility: `is_equal_sid()` for primary group validation.
- **Dependencies**
  - Strong dependence on wineserver security/token RPCs (`create_token`, `get_token_info`, `access_check`, `set_security_object`, etc.).
  - Reuses object attribute SD marshalling (`alloc_object_attributes`) to serialize descriptors.
- **Integration role**
  - Security compatibility layer enabling Windows ACL/token behavior over Wine server-managed identities and ACL data.
- **Risks**
  - Many classes are stubbed/semi-stubbed (`TokenUIAccess`, `TokenIntegrityLevel` fixed high SID, lowbox token, auditing APIs), which may weaken fidelity or security-sensitive app behavior.
  - Buffer-size and variable SID/group packing logic is complex and easy to regress.
  - `NtCreateToken` enforces primary group present in groups list; malformed caller data fails with `STATUS_INVALID_PRIMARY_GROUP`.
- **Study notes**
  - For token query bugs, inspect per-class output layout logic in `NtQueryInformationToken()` before server assumptions.
  - Security descriptor roundtrip (`NtQuerySecurityObject`/`NtSetSecurityObject`) is a key area for interoperability and should be tested with varied owner/group/DACL/SACL combinations.

