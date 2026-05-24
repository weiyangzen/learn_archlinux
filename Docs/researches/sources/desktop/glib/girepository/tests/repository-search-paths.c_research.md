# Research: sources/desktop/glib/girepository/tests/repository-search-paths.c

Source group: `group-009828-1c844ca4a0ad`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/glib/girepository/tests/autoptr.c`
- **Purpose:** Verifies `g_autoptr()` and `g_auto()` cleanup support for nearly all GIRepository info types plus `GIFunctionInvoker`.
- **Important symbols/config:** `test_autoptr_*` cases, `test_auto_*` stack-allocated cases, `ADD_REPOSITORY_TEST`, `typelib_load_spec_gio/glib`.
- **Dependencies:** `girepository.h`, `girffi.h`, GLib auto-cleanup macros, fixture helpers from `test-common.h`.
- **Integration role:** Guards ABI/API expectations that GI types expose proper cleanup funcs/macros and can be safely used in modern GLib style.
- **Risks:** Relies on specific symbols in GLib/GObject/Gio typelibs (`Resolver`, `ActionEntry`, etc.); semantic change in typelib ownership could break tests (notably explicit `gi_typelib_ref()` workaround).
- **Study notes:** Good reference for ownership patterns: heap info objects via `gi_base_info_unref`, stack-loaded structs via `gi_base_info_clear` through `g_auto`.

## `sources/desktop/glib/girepository/tests/callable-info.c`
- **Purpose:** Tests callable metadata behavior: async/sync/finish mapping, method classification, and libffi closure/native-address integration.
- **Important symbols/config:** `gi_callable_info_get_{async,sync,finish}_function`, `gi_callable_info_is_method`, `gi_callable_info_create_closure`, `gi_callable_info_get_closure_native_address`.
- **Dependencies:** Gio and GLib typelibs, `libffi` (`ffi_cif`, `ffi_closure`), `GList` sorting callback path.
- **Integration role:** Validates GI metadata used by bindings/runtimes to discover async families and generate callable trampolines.
- **Risks:** Platform/version sensitivity (`g-ir-scanner` static vfunc support; Unix-only `GioUnix` check). Closure correctness depends on exact FFI signature preparation.
- **Study notes:** This file is the key test for real callback interop (metadata -> closure -> C function pointer execution).

## `sources/desktop/glib/girepository/tests/cmph-bdz.c`
- **Purpose:** Verifies CMPH BDZ minimal perfect hash integration for build/search and packed-search paths.
- **Important symbols/config:** `cmph_config_set_algo(..., CMPH_BDZ)`, `cmph_search`, `cmph_search_packed`, uniqueness checker.
- **Dependencies:** External `cmph` library and GLib utilities.
- **Integration role:** Sanity-checks hashing backend used by introspection tooling/storage.
- **Risks:** Very small fixed dataset (`foo,bar,baz`); catches regressions but not distribution/scale behavior.
- **Study notes:** Compares unpacked and packed hash behavior symmetry.

## `sources/desktop/glib/girepository/tests/dump.c`
- **Purpose:** Tests `gi_repository_dump()` XML dump generation and error handling from input command files.
- **Important symbols/config:** Dummy exported GTypes (`TestObject`, `TestInterface`), `assert_dump`, `assert_dump_error`, temp file I/O.
- **Dependencies:** GLib filesystem APIs, `girepository.h`; requires binary export of symbols (see Meson `export_dynamic`).
- **Integration role:** Validates dumper’s symbol lookup (`get-type`, `error-quark`) and output stability.
- **Risks:** Exact string compare to XML output is formatting-sensitive; platform newline behavior must remain consistent.
- **Study notes:** Good minimal example of making local dummy types introspectable inside a test binary.

## `sources/desktop/glib/girepository/tests/field-info.c`
- **Purpose:** Exercises `GIFieldInfo` properties and read/write access for struct/union fields.
- **Important symbols/config:** `gi_field_info_get_flags/offset/type_info`, `gi_field_info_get_field`, `gi_field_info_set_field`.
- **Dependencies:** GLib typelibs (`DebugKey`, `DoubleIEEE754`) and GI argument ABI (`GIArgument`).
- **Integration role:** Ensures bindings can inspect and mutate native fields correctly via metadata.
- **Risks:** Assumes stable field order and offsets for selected test types (first-field offset guarantees are explicitly documented in comments).
- **Study notes:** Demonstrates practical conversion between introspection metadata and concrete C memory access.

## `sources/desktop/glib/girepository/tests/function-info.c`
- **Purpose:** Minimal test for preparing and clearing a `GIFunctionInvoker`.
- **Important symbols/config:** `gi_function_info_prep_invoker`, `gi_function_invoker_clear`.
- **Dependencies:** GIRepository + libffi-related invoker support.
- **Integration role:** Baseline guard that invoker preparation works on a real GLib function.
- **Risks:** Narrow coverage (single function); won’t catch signature edge cases.
- **Study notes:** Companion to richer invoker/closure coverage in `autoptr.c` and `callable-info.c`.

## `sources/desktop/glib/girepository/tests/gi-compile-repository.py`
- **Purpose:** Integration tests for `gi-compile-repository` CLI (failure modes and successful typelib generation).
- **Important symbols/config:** `TestProgramRunner`, `PROGRAM_NAME`, GIR path discovery via `glibconfig.GIR_XML_SEARCH_PATHS`.
- **Dependencies:** Python test harness modules (`taptestrunner`, `testprogramrunner`, `glibconfig`), built GIR files.
- **Integration role:** Verifies end-to-end compiler behavior for GLib/GObject/Gio inputs.
- **Risks:** Dependent on build env GIR availability and exact error text; path handling differs across systems.
- **Study notes:** `runTestProgram` override adds include dirs for non-GLib namespaces, showing expected compile invocation shape.

## `sources/desktop/glib/girepository/tests/gi-inspect-typelib.py`
- **Purpose:** Integration tests for `gi-inspect-typelib` CLI options and output semantics.
- **Important symbols/config:** `--help`, `--print-typelibs`, `--print-shlibs`, `--typelib-version`; platform soname suffix logic.
- **Dependencies:** Python harness, runtime typelibs, optional `G_TEST_BUILDDIR` -> `GI_TYPELIB_PATH` override.
- **Integration role:** Confirms inspection tool behavior for CLI UX and dependency/shared-library reporting.
- **Risks:** Output assertions are string-based and platform-specific; sensitive to CLI wording changes.
- **Study notes:** Class inheritance cleanly encodes namespace-specific expected dependency graphs.

## `sources/desktop/glib/girepository/tests/gthash.c`
- **Purpose:** Tests internal typelib hash builder/search implementation.
- **Important symbols/config:** `gi_typelib_hash_builder_*`, `gi_typelib_hash_search`.
- **Dependencies:** Internal header `gitypelib-internal.h` (not public API).
- **Integration role:** Validates packed hash table correctness used in typelib internals.
- **Risks:** Uses fixed lookup key lengths (`4`) and a tiny set; limited boundary testing.
- **Study notes:** Useful for understanding serialized hash-table lifecycle (build -> prepare -> pack -> query).

## `sources/desktop/glib/girepository/tests/ir-parser.c`
- **Purpose:** Unit tests for GIR IR parser type-string parsing validity.
- **Important symbols/config:** `gi_ir_parser_parse_string`, vectorized inputs (`GLib.Error`, generic forms, malformed generic).
- **Dependencies:** Private parser API (`girparser-private.h`), markup error domain checks.
- **Integration role:** Protects parser grammar handling for type expressions with generic-like syntax.
- **Risks:** Focused on one syntax family; parser regressions in other constructs are not covered here.
- **Study notes:** Clear pass/fail matrix pattern; good template for expanding parser negative tests.

## `sources/desktop/glib/girepository/tests/meson.build`
- **Purpose:** Defines build/test orchestration for C and Python girepository tests, including installed-tests metadata.
- **Important symbols/config:** `girepository_tests` map, `enable_gir` gating, per-test deps (`libffi_dep`, `cmph_dep`, internal deps), `ADD` of `autoptr-girepository` only when not MSVC.
- **Dependencies:** Meson test framework, generated GIR/typelib targets, environment setup (`G_TEST_SRCDIR`, `G_TEST_BUILDDIR`, `PYTHONPATH`).
- **Integration role:** Central integration contract tying source tests to generated introspection artifacts and test suites.
- **Risks:** Mis-specified `depends` or env causes nondeterministic failures; platform conditionals can hide test coverage gaps.
- **Study notes:** Key file for understanding why some tests are conditional or unavailable on certain toolchains.

## `sources/desktop/glib/girepository/tests/object-info.c`
- **Purpose:** Tests interface-aware lookup helpers on `GIObjectInfo`.
- **Important symbols/config:** `gi_object_info_find_method_using_interfaces`, `gi_object_info_find_vfunc_using_interfaces`, declarer out-param checks.
- **Dependencies:** Gio typelib (`DBusProxy`, `Application`, `Initable`).
- **Integration role:** Ensures lookup APIs return both callable and accurate declaring type metadata.
- **Risks:** Assumes current inheritance/interface wiring in Gio remains stable.
- **Study notes:** Demonstrates how to disambiguate where a found member originates.

## `sources/desktop/glib/girepository/tests/registered-type-info.c`
- **Purpose:** Validates boxed-type detection and related registered-type metadata across multiple type categories.
- **Important symbols/config:** Table-driven cases for `CClosure`, `TypeCValue`, `InitiallyUnownedClass`, `BookmarkFile`, `Closure`, `Object`; checks `gi_registered_type_info_is_boxed`.
- **Dependencies:** GObject typelib and `GIRegisteredTypeInfo`/`GIStructInfo` APIs.
- **Integration role:** Guards correctness of boxed vs non-boxed classification that language bindings rely on for memory semantics.
- **Risks:** Depends on current introspection classification of concrete GObject types.
- **Study notes:** Good map of edge distinctions: POD struct/union, GType struct, boxed struct, object type.

## `sources/desktop/glib/girepository/tests/repository-search-paths.c`
- **Purpose:** Tests default and prepended search/library paths in `GIRepository`.
- **Important symbols/config:** Platform-specific expected path helper, `gi_repository_get/prepend_search_path`, `gi_repository_get/prepend_library_path`.
- **Dependencies:** Compile-time `GOBJECT_INTROSPECTION_LIBDIR`, GLib test dirs, isolated env setup (`GI_TYPELIB_PATH`, `GI_GIR_PATH`).
- **Integration role:** Ensures deterministic path ordering and startup defaults in repository loader behavior.
- **Risks:** Path expectations are platform/build-layout sensitive; relies on environment isolation to avoid host contamination.
- **Study notes:** Explicitly validates order semantics (prepend is stack-like).

## `sources/desktop/glib/girepository/tests/repository.c`
- **Purpose:** Broad API regression suite for `GIRepository` and many info subtypes.
- **Important symbols/config:** Tests for versions/namespaces, lookup by name/gtype/error domain, callable/arg/type metadata, enum/flags identifiers, vfunc invokers, caching behavior, ownership transfer semantics.
- **Dependencies:** GLib/GObject/Gio (and platform GioUnix/GioWin32), fixture loading, conditional platform headers.
- **Integration role:** Core behavioral contract for public GIRepository API and metadata interpretation expected by bindings.
- **Risks:** High coupling to typelib contents and platform namespace differences; broad assertions may break with legitimate metadata evolution.
- **Study notes:** Most comprehensive file for understanding API semantics and expected invariants (including cache behavior for misses).

## `sources/desktop/glib/girepository/tests/struct-info.c`
- **Purpose:** Tests `GIStructInfo` field iteration/lookup, size reporting, argument pointer typing, and boxed detection.
- **Important symbols/config:** `gi_struct_info_get_n_fields/get_field/find_field/get_size/find_method`, `gi_type_info_is_pointer`.
- **Dependencies:** GObject and GLib typelibs (`ObjectClass`, `Value`, `Variant`, `BookmarkFile`).
- **Integration role:** Confirms struct metadata traversal and type interpretation used by low-level bindings.
- **Risks:** Assumes field names/layout stay stable in introspection data.
- **Study notes:** Combines metadata traversal and semantic checks in a compact form.

## `sources/desktop/glib/girepository/tests/test-common.c`
- **Purpose:** Shared fixture/bootstrap for repository-based tests.
- **Important symbols/config:** `repository_init`, `repository_setup`, `repository_teardown`; env isolation to `/dev/null`; prepend build introspection dir; optional eager `gi_repository_require`.
- **Dependencies:** GLib test framework and GIRepository API.
- **Integration role:** Enforces hermetic tests and consistent fixture creation across the suite.
- **Risks:** Hardcoded `/dev/null` assumes POSIX-like path semantics; test reliability depends on correct builddir introspection output.
- **Study notes:** Central place explaining why tests do not accidentally use system typelibs.

## `sources/desktop/glib/girepository/tests/test-common.h`
- **Purpose:** Declares shared fixture/spec structs and test registration macro.
- **Important symbols/config:** `RepositoryFixture`, `TypelibLoadSpec`, static specs for `GLib/GObject/Gio`, `ADD_REPOSITORY_TEST`.
- **Dependencies:** `girepository.h` and GLib test API usage pattern.
- **Integration role:** Standardizes per-test fixture wiring and namespace preload behavior.
- **Risks:** Static load specs encode fixed major versions (`2.0`), so future version strategy changes would need coordinated edits.
- **Study notes:** Macro hides `g_test_add` boilerplate and enforces consistent setup/teardown.

## `sources/desktop/glib/girepository/tests/throws.c`
- **Purpose:** Tests `GError`-throwing metadata and invocation behavior for functions, vfuncs, and callbacks.
- **Important symbols/config:** `gi_callable_info_can_throw_gerror`, `gi_function_info_invoke`, inspection of `AppInfo` launch paths.
- **Dependencies:** GLib and Gio typelibs; runtime invocation through GI.
- **Integration role:** Ensures bindings can trust throw-capability metadata and observe real error propagation.
- **Risks:** Direct invocation test depends on filesystem error behavior (`file_read_link` on missing path) and error domain/codes.
- **Study notes:** Valuable for mapping throw semantics across callable kinds, not just plain functions.

## `sources/desktop/glib/girepository/tests/union-info.c`
- **Purpose:** Tests `GIUnionInfo` properties, field access, discriminator metadata, size/alignment, copy/free hooks, and method lookup.
- **Important symbols/config:** `gi_union_info_get_*`, checks on `DoubleIEEE754` and `Mutex`.
- **Dependencies:** GLib typelib and union metadata APIs.
- **Integration role:** Validates union introspection semantics, including non-discriminated unions and union methods.
- **Risks:** Literal size expectation (`8`) and method count for `Mutex` depend on current typelib definitions.
- **Study notes:** Good checklist of union API surface in one place (fields, methods, discriminator, memory traits).

