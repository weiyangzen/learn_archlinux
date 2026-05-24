# Research: sources/security/gnutls/lib/crau/UNLICENSE

Source group: `group-026652-70aa8bb89adc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/gnutls/lib/crau/LICENSE`
- **Purpose**: Provides MIT licensing terms for `crau`, explicitly granting broad rights to use/modify/distribute/sublicense/sell.
- **Important symbols/configuration**: None (legal text only).
- **Dependencies**: None.
- **Integration role**: Defines one of the dual-license options referenced by code headers (`MIT OR Unlicense`), relevant for downstream compliance.
- **Risks**: Consumers must preserve copyright/permission notices in substantial copies.
- **Study notes**: Copyright line attributes 2025 to Daiki Ueno.

### `sources/security/gnutls/lib/crau/README.md`
- **Purpose**: Usage guide for the header-only crypto-auditing helper API.
- **Important symbols/configuration**:
  - Build/feature gate: `ENABLE_CRYPTO_AUDITING=1`.
  - Include/impl pattern: include `<crau/crau.h>`; define `CRAU_IMPLEMENTATION` in one C translation unit.
  - Optional tuning: `CRAU_CONTEXT_STACK_DEPTH` and other macros in `crau.h`.
  - API examples: `crau_new_context_with_data`, `crau_data`, `crau_pop_context`.
  - Low-level macro path: direct `CRAU_*` macros from `macros.h` without context management.
- **Dependencies**: Requires `<sys/sdt.h>` with `DTRACE_PROBE*` compatibility macros for active probing.
- **Integration role**: Developer-facing onboarding for instrumenting cryptographic operations with structured context/data events.
- **Risks**:
  - Forgetting `crau_pop_context` can leave incorrect context state.
  - Low-level macro usage can break parent/child context tracking if caller does not manage context explicitly.
- **Study notes**: README states license as “MIT or Unlicense,” matching source headers.

### `sources/security/gnutls/lib/crau/UNLICENSE`
- **Purpose**: Public-domain dedication alternative license text.
- **Important symbols/configuration**: None.
- **Dependencies**: None.
- **Integration role**: Second half of dual-license model, allowing permissive reuse where public-domain style licensing is preferred.
- **Risks**: Public-domain treatment varies by jurisdiction; projects may still choose MIT path for consistency.
- **Study notes**: Includes canonical Unlicense warranty/liability disclaimer and reference URL.

### `sources/security/gnutls/lib/crau/crau.h`
- **Purpose**: High-level header-only API for crypto-auditing probes with optional context-stack management and varargs data emission.
- **Important symbols/configuration**:
  - Feature gate: `ENABLE_CRYPTO_AUDITING` (otherwise all APIs become no-op or sentinel-returning stubs).
  - Header-only implementation gate: `CRAU_IMPLEMENTATION`.
  - Context constants: `CRAU_AUTO_CONTEXT`, `CRAU_ORPHANED_CONTEXT`.
  - Stack tuning: `CRAU_CONTEXT_STACK_DEPTH` (default 3), `struct crau_context_stack_st`.
  - Data typing: `enum crau_data_type_t` (`CRAU_WORD`, `CRAU_STRING`, `CRAU_BLOB`).
  - Core API: `crau_push_context`, `crau_pop_context`, `crau_current_context`, `crau_*_with_data`, `crau_data`.
  - Internals: `crau_accumulate_datav` packs varargs into `struct crypto_auditing_data` arrays.
- **Dependencies**:
  - C std headers (`stdarg.h`, `stddef.h`, `stdint.h`).
  - `macros.h` for probe transport types/macros.
  - Compiler intrinsics for return address (`__builtin_return_address`, `__return_address`) when auto-contexting.
- **Integration role**: Ergonomic layer above low-level probes; central place where callers get context lifecycle + event serialization behavior.
- **Risks**:
  - Varargs contract is strict (`key, type, value ... NULL`); malformed calls can cause undefined behavior.
  - Stack behavior uses ring-like overwrite on push (`top++ % depth`) but pop/index logic is linear; if depth is exceeded, historical parent chain semantics can become non-intuitive.
  - `CRAU_MAX_DATA_ELEMS` cap silently truncates extra key/value pairs.
  - In no-op mode, API calls compile but do nothing, which can mask missing instrumentation enablement.
- **Study notes**:
  - Undefines `CRAU_WORD/STRING/BLOB` macro names after including `macros.h` to avoid enum-name collision.
  - No-op branch uses `CRAU_MAYBE_UNUSED` auto-detection for warning suppression portability.

### `sources/security/gnutls/lib/crau/macros.h`
- **Purpose**: Low-level DTrace/SystemTap-style probe macros and data structure definitions.
- **Important symbols/configuration**:
  - Feature gate: `ENABLE_CRYPTO_AUDITING`.
  - Probe primitives: `CRAU_NEW_CONTEXT`, `CRAU_WORD_DATA`, `CRAU_STRING_DATA`, `CRAU_BLOB_DATA`, `CRAU_DATA`, `CRAU_NEW_CONTEXT_WITH_DATA`.
  - Vararg convenience macros building local arrays: `CRAU_DATAV`, `CRAU_NEW_CONTEXT_WITH_DATAV`.
  - Data model: `struct crypto_auditing_data { key_ptr, value_ptr, value_size }`.
  - Type encoding in `value_size`: `-2` word, `-1` string, nonnegative blob size.
  - Limit: `CRAU_MAX_DATA_ELEMS` = 16 (used by high-level layer).
- **Dependencies**:
  - `<sys/sdt.h>` and defined `DTRACE_PROBE*` macros; hard compile-time error if missing when auditing is enabled.
  - Uses `intptr_t` cast in helper initializers (implicitly needs integer pointer compatibility from including context; currently supplied via higher-level includes when used there).
- **Integration role**: Transport binding between application/library instrumentation points and runtime tracing backend (`crypto_auditing` provider events).
- **Risks**:
  - `CRAU_DATAV`/`CRAU_NEW_CONTEXT_WITH_DATAV` use statement-expression syntax `({ ... })`, which is a GNU extension and may reduce portability.
  - Disabled mode replaces macros with empty expansions, which can hide missing audit coverage in builds/tests.
  - Raw macro interface has no automatic context stack discipline.
- **Study notes**: This file is the canonical low-level contract that `crau.h` wraps for safer/easier use.

