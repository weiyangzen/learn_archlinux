# Research: sources/base-system/networkmanager/src/libnm-glib-aux/nm-test-utils.h

Source group: `group-004039-c3111b974b51`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/networkmanager/src/libnm-glib-aux/nm-test-utils.h`

- **Purpose**
  - Header-only test framework layer used across NetworkManager tests (`make check`), combining test init, logging policy, assertion helpers, randomization helpers, GLib main-loop helpers, file/process helpers, and NM object-specific test assertions.
  - Centralizes test behavior switches via environment (`NMTST_DEBUG`, `NMTST_SEED_RAND`, optional sudo re-exec).

- **Important symbols / configuration**
  - Global test state: `struct __nmtst_internal`, `NMTST_DEFINE()`, `nmtst_init()/__nmtst_init()`, `nmtst_free()`.
  - Debug/logging controls: parsing of `NMTST_DEBUG`, `no-expect-message`, `log-level=`, `log-domains=`, `sudo-cmd=`, `slow|quick|thorough`, `p=`/`s=`.
  - Assertion macros: `nmtst_assert_error`, `nmtst_assert_cmpmem`, `nmtst_assert_strv`, `NMTST_WAIT/_ASSERT`, IP/HW addr assertions, variant assertions, connection/setting verify-equals helpers.
  - Test registration/data lifecycle: `nmtst_add_test_func[_full]`, `NmtstTestData`, internal tracked free list (`_nmtst_testdata_track_*`).
  - Random helpers: `nmtst_get_rand*`, deterministic/stable generator (`nmtst_stable_rand`), random permutations/selectors.
  - Event-loop helpers: `nmtst_main_loop_run`, iterate-until macros, context busy watcher.
  - Conditional API blocks enabled by prior includes (`__NETWORKMANAGER_LOGGING_H__`, `NM_SETTING_IP_CONFIG_H`, `__NM_CONNECTION_H__`, etc.).

- **Dependencies**
  - Heavy GLib/GObject/GTest usage (`GError`, `GVariant`, `GMainLoop`, `g_test_*`, `g_spawn_sync`, `GArray`, `GPtrArray`).
  - NetworkManager internal utility/logging macros and APIs (`nm_logging_setup`, `nm_utils_*`, connection/setting/IP/keyfile internals), enabled conditionally by compile/include context.
  - POSIX bits (`execvp`, `unlink`, `inet_pton/ntop`).

- **Integration role**
  - Provides a single include for test ergonomics and consistent behavior across modules.
  - Bridges generic GLib testing and NM-specific object validation/normalization workflows.
  - Acts as policy layer for reproducibility and diagnostics (seed printing, controlled fatal logging behavior).

- **Risks**
  - Include-order sensitive by design (“include last”); feature surface changes based on previous headers.
  - Extensive macro metaprogramming can hide control flow and cause side-effect pitfalls.
  - Global mutable state is process-wide; tests may interfere if initialization or logging assumptions diverge.
  - Some helpers rely on thread-local static buffers (`nmtst_inet*_from_string_p`, `nmtst_static_*`) and are overwrite-prone.
  - `nmtst_reexec_sudo()` and env var mutation (`PATH`, `G_MESSAGES_DEBUG`) can surprise test harnesses.

- **Study notes**
  - Read `__nmtst_init()` first; it defines most runtime policy.
  - Track `assert_logging` vs `no_expect_message` branches to understand message fatality and expected-message semantics.
  - For NM object tests, map helpers to lifecycle: create/normalize/verify/compare/diff.

---

## FILE: `sources/base-system/networkmanager/src/libnm-glib-aux/nm-time-utils.c`

- **Purpose**
  - Implements monotonic timestamp utilities with a stable positive offset abstraction over `CLOCK_BOOTTIME` (fallback `CLOCK_MONOTONIC`), plus conversion/mapping helpers.

- **Important symbols / configuration**
  - Global clock state: `GlobalState { offset_sec, clk_id }`, `p_global_state`, `_t_init_global_state()`.
  - Access macros: `_t_get_global_state()`, `_t_clock_gettime_eval`, `_t_clock_gettime`.
  - Timestamp getters: `nm_utils_get_monotonic_timestamp_{nsec,usec,msec,sec}`.
  - Conversion between NM monotonic timestamps and boottime:  
    `nm_utils_monotonic_timestamp_as_boottime()`, `nm_utils_monotonic_timestamp_from_boottime()`.
  - Raw clock helpers with NM error convention: `nm_utils_clock_gettime_{nsec,usec,msec}` returning negative errno on failure.
  - Cross-clock mapping: `nm_time_map_clock()` (overflow-safe arithmetic).

- **Dependencies**
  - POSIX `clock_gettime`, `clockid_t`, `timespec`.
  - GLib atomics and one-time init.
  - NM constants/macros (`NM_UTILS_NSEC_PER_SEC`, `NM_ERRNO_NATIVE`, `nm_assert`).
  - Forward logging hook `_nm_utils_monotonic_timestamp_initialized(...)`.

- **Integration role**
  - Common low-level time source for libnm auxiliary code and any component needing monotonic timestamps in multiple granularities.
  - Supports translating internal timestamps to kernel clock domain for interoperability.

- **Risks**
  - Assumes clock_gettime success except specific `CLOCK_BOOTTIME` unsupported case; asserts can abort on unusual runtime failures.
  - Offset math intentionally shifts timestamps positive; misuse of scale args (`timestamp_nsec_per_tick`) can return `-1`.
  - Initialization ordering expectation in `as_boottime()` (`p_global_state` should exist) is assert-guarded.

- **Study notes**
  - The core design is “positive monotonic timestamp = raw clock + fixed offset”.
  - `nm_time_map_clock()` is a generic safe delta-transfer utility worth reusing for clock-domain translation.

---

## FILE: `sources/base-system/networkmanager/src/libnm-glib-aux/nm-time-utils.h`

- **Purpose**
  - Public declarations and inline helpers for timespec scaling, monotonic timestamp retrieval/caching, and clock mapping.

- **Important symbols / configuration**
  - Core converter: `_nm_utils_timespec_to_xsec()` with overflow/negative guards (saturates to `G_MAXINT64`).
  - Typed wrappers: `nm_utils_timespec_to_{nsec,usec,msec}`.
  - Timestamp APIs and cached variants: `nm_utils_get_monotonic_timestamp_*` and `*_cached`.
  - Boottime conversions and raw clock helpers declarations.
  - `nm_time_map_clock()` declaration.

- **Dependencies**
  - `<time.h>`, GLib integer types, NM constants/macros (`NM_UTILS_*_PER_SEC`, `nm_assert`).

- **Integration role**
  - Header contract for `nm-time-utils.c`; inline helpers reduce call overhead for simple conversions and cached “read once per operation” patterns.

- **Risks**
  - Cached helpers use `0` as “unset”; valid timestamp `0` is not expected by design but this is an implicit contract.
  - Parameter naming mismatch in declaration (`timestamp_ticks_per_nsec`) vs implementation terminology (`timestamp_nsec_per_tick`) can confuse readers.

- **Study notes**
  - Treat `_nm_utils_timespec_to_xsec()` as the numeric safety boundary for all timespec-to-integer conversions.

---

## FILE: `sources/base-system/networkmanager/src/libnm-glib-aux/nm-uuid.c`

- **Purpose**
  - Implements UUID parsing, formatting, validation (strict + legacy NM-compatible), random generation (v4), and deterministic hash-based generation (legacy/ v3/ v5).

- **Important symbols / configuration**
  - Namespace constants: `nm_uuid_ns_zero`, `nm_uuid_ns_1`.
  - Parse/format: `nm_uuid_unparse_case()`, `nm_uuid_parse_full()`.
  - Validation: `nm_uuid_is_valid_nmlegacy()`, `nm_uuid_is_valid_nm()`, `nm_uuid_is_null()`.
  - Random UUID: `nm_uuid_generate_random()`, `nm_uuid_generate_random_str()`.
  - Deterministic UUID: `nm_uuid_generate_from_string()`, `_str()`, `_strings_strv()`.
  - UUID type handling: `NM_UUID_TYPE_LEGACY`(MD5 no version/variant rewrite), `VERSION3`(MD5), `VERSION5`(SHA1).

- **Dependencies**
  - GLib checksum API (`GChecksum`).
  - NM random source (`nm_random_get_bytes`) and string buffer utility (`NMStrBuf`).
  - NM assert/output macros (`NM_SET_OUT`, `nm_assert`, `g_return_val_if_fail`).

- **Integration role**
  - Provides canonical UUID behavior for connection IDs and normalization of historically accepted legacy formats.
  - Ensures deterministic ID derivation for structured string inputs where needed.

- **Risks**
  - Legacy acceptance intentionally broad (e.g., non-RFC strings with hex/dash constraints); normalization path is compatibility-focused, not strict UUID semantics.
  - Hash-based UUID generation depends on exact byte encoding decisions (notably NUL-terminated concatenation rules in `_strings_strv()`); callers must preserve contract for stable results.
  - MD5 is used for legacy/v3 compatibility, not cryptographic security.

- **Study notes**
  - Distinguish “valid strict UUID” from “valid NM legacy identifier”.
  - `_strings_strv()` has careful edge-case encoding (`NULL` vs empty vs embedded NULL entries) to avoid collisions.

---

## FILE: `sources/base-system/networkmanager/src/libnm-glib-aux/nm-uuid.h`

- **Purpose**
  - Declares UUID type, constants, utility macros, and public API for parse/format/validate/generate workflows.

- **Important symbols / configuration**
  - Data type: `typedef struct _NMUuid { guint8 uuid[16]; }`.
  - Construction macros: `NM_UUID_INIT_ZERO()`, `NM_UUID_INIT(...)`.
  - Inline convenience: `nm_uuid_unparse()`, `nm_uuid_parse()`, `nm_uuid_is_valid()`, `nm_uuid_is_normalized()`.
  - Validation APIs including NM compatibility path.
  - Generation helpers: random string stack/heap/array wrappers; deterministic generation from string/strv.
  - Namespace exports and textual constants: `nm_uuid_ns_zero`, `nm_uuid_ns_1`, `NM_UUID_NS_ZERO`, `NM_UUID_NS_1`.
  - Type enum: `NMUuidType`.

- **Dependencies**
  - GLib/NM macro ecosystem (`G_STATIC_ASSERT`, `NM_MAKE_STRV`, `NM_NARG`, assert macros).

- **Integration role**
  - Stable interface consumed by libnm and related components for UUID handling with both strict and backwards-compatible behavior.

- **Risks**
  - Macro-heavy convenience APIs (variadic generation, stack allocation helpers) are ergonomic but can obscure ownership/lifetime expectations if misused.
  - `nm_uuid_generate_from_strings_old()` is intentionally legacy; using it in new code propagates historical namespace behavior.

- **Study notes**
  - Prefer `NM_UUID_TYPE_VERSION5` paths unless compatibility dictates otherwise.
  - Be explicit about normalized-output flags when calling `nm_uuid_is_valid_nm()`.

---

## FILE: `sources/base-system/networkmanager/src/libnm-glib-aux/nm-value-type.h`

- **Purpose**
  - Defines a compact value-type enum and (optionally, when `NM_VALUE_TYPE_DEFINE_FUNCTIONS` is set) inline generic operations for compare/copy/variant conversion.

- **Important symbols / configuration**
  - `NMValueType` enum: scalar numeric types, `STRING`, plus `BYTES`/`STRV` placeholders.
  - Optional union helpers: `NMValueTypUnion`, `NMValueTypUnioMaybe`, setter macros.
  - Generic ops (conditional compilation):
    - `nm_value_type_cmp()`, `nm_value_type_equal()`
    - `nm_value_type_copy()`
    - `nm_value_type_get_from_variant()`
    - `nm_value_type_to_variant()`
    - `nm_value_type_get_variant_type()`

- **Dependencies**
  - GLib `GVariant` API and NM comparison/assert macros (`NM_CMP_DIRECT`, `nm_assert_not_reached`, `nm_strcmp0`).

- **Integration role**
  - Shared utility for typed property/value plumbing where metadata-driven handling is needed (especially variant serialization/deserialization for supported scalar/string types).

- **Risks**
  - `BYTES` and `STRV` are declared but intentionally not implemented in several functions (“implementation defined representation”); calling those paths triggers assertions.
  - `INT/UINT/ENUM/FLAGS` lack universal variant mapping in this layer; misuse in variant conversion functions asserts.
  - `nm_value_type_copy()` string branch duplicates but doesn’t free previous value in-place here (commented-out `old`), so ownership expectations must be handled by caller/containing pattern.

- **Study notes**
  - Treat this as a partial generic framework: only a subset of `NMValueType` is safe for each helper.
  - Callers should gate operations by type capability before invoking variant/copy utilities.

