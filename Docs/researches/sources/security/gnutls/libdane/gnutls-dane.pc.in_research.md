# Research: sources/security/gnutls/libdane/gnutls-dane.pc.in

Source group: `group-026684-506b700106ec`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/gnutls/libdane/Makefile.am`
- **Purpose**: Automake recipe to build/install `libgnutls-dane` as a shared libtool library, export headers via `includes/`, and install pkg-config metadata.
- **Important symbols/config**:
  - `lib_LTLIBRARIES = libgnutls-dane.la`
  - Sources: `dane.c dane-params.c errors.c libdane.map`
  - Versioning: `-version-info $(LT_DANE_CURRENT):$(LT_DANE_REVISION):$(LT_DANE_AGE)`
  - Symbol export control:
    - Preferred: `-Wl,--version-script=$(srcdir)/libdane.map`
    - Fallback: `-export-symbols-regex '^(dane).*'`
  - Optional Windows `.def` emission via `HAVE_LD_OUTPUT_DEF`.
- **Dependencies**:
  - Internal: `../lib/libgnutls.la`, `../gl/libgnu.la`
  - External link flags: `$(UNBOUND_LIBS)`, `$(LIBSOCKET)`
  - Include paths tie to GnuTLS core and bundled gnulib/minitasn1 directories.
- **Integration role**: Build-system bridge between libdane sources and the larger GnuTLS tree, including ABI policy and install-time metadata (`gnutls-dane.pc`).
- **Risks**:
  - Fallback regex export may unintentionally expose/omit symbols if API naming changes.
  - ABI/version-info correctness is manual; mistakes can break downstream compatibility.
  - Platform-conditional linker behavior (`version-script`, `.def`) can diverge across toolchains.
- **Study notes**:
  - Track `LT_DANE_*` definitions in parent configure files for ABI evolution.
  - Compare generated exports against `libdane.map` during release audits.

### `sources/security/gnutls/libdane/dane-params.c`
- **Purpose**: Stringification helpers for DANE enums (`cert type`, `match type`, `cert usage`).
- **Important symbols/config**:
  - Lookup tables: `dane_cert_types[]`, `dane_match_types[]`, `dane_cert_usages[]`
  - API functions:
    - `dane_cert_type_name()`
    - `dane_match_type_name()`
    - `dane_cert_usage_name()`
- **Dependencies**:
  - Public API types from `<gnutls/dane.h>`
  - File includes several headers, but functionally relies mainly on enum definitions.
- **Integration role**: Human-readable names for diagnostics/UI/logging around DANE verification results.
- **Risks**:
  - New enum values require table updates; otherwise API returns `NULL`.
  - No localization here (plain English labels only).
- **Study notes**:
  - Low complexity; verify enum coverage against current `gnutls/dane.h`.

### `sources/security/gnutls/libdane/dane.c`
- **Purpose**: Core libdane implementation: resolver state management, TLSA querying/parsing, raw TLSA handling, certificate/DANE verification, and status formatting.
- **Important symbols/config**:
  - Internal structs:
    - `dane_state_st` (`ub_ctx`, flags)
    - `dane_query_st` (raw `ub_result`, parsed TLSA entries, status flags)
  - Core APIs:
    - State/query lifecycle: `dane_state_init/deinit`, `dane_query_tlsa`, `dane_query_deinit`
    - Data access/transform: `dane_query_data`, `dane_query_to_raw_tlsa`, `dane_raw_tlsa`
    - Verification: `dane_verify_crt_raw`, `dane_verify_crt`, `dane_verify_session_crt`
    - Reporting: `dane_verification_status_print`
  - Key internals:
    - `matches()` (exact/SHA-256/SHA-512 matching)
    - `crt_to_pubkey()` (extract SPKI DER)
    - `verify_ca()` / `verify_ee()` logic for TLSA usage modes
  - Limits: `MAX_DATA_ENTRIES 100`
- **Dependencies**:
  - DNS resolver: `libunbound` (`ub_ctx_*`, `ub_resolve`, `ub_result`)
  - GnuTLS subsystems: X.509, pubkey, hashing, session credential APIs, internal buffer utilities (`gnutls_int.h`)
  - Compile-time config: `UNBOUND_ROOT_KEY_FILE`, DANE flags/enums from public headers.
- **Integration role**:
  - Converts DNS TLSA records into structured DANE data and evaluates TLS cert chains against DANE policy.
  - Supports both “bring your own TLSA data” and “resolve+verify” workflows.
  - Designed as supplemental validation alongside PKIX unless caller selects EE-only semantics.
- **Risks**:
  - `dane_raw_tlsa()` can return early on corrupt input without freeing allocated `*r` (leak path).
  - `dane_state_init()` unconditionally calls `ub_ctx_debugout(ctx, stderr)`; potential noisy logging/perf impact in production.
  - Fixed `MAX_DATA_ENTRIES` truncates processing if more records are supplied.
  - Error/status semantics are nuanced (`ret` vs `verify` bitmask); caller misuse risk.
  - Verification text uses “constrains” typo (cosmetic but user-visible).
- **Study notes**:
  - Understand DANE usage split (`CA/LOCAL_CA` vs `EE/LOCAL_EE`) and `vflags` gates.
  - Review memory ownership rules around `dane_query_to_raw_tlsa()` and query lifetime.
  - Map `status` flags (`DNSSEC_VERIFIED`, `BOGUS`, `NO_DNSSEC`) to policy decisions in callers.

### `sources/security/gnutls/libdane/errors.c`
- **Purpose**: Maps libdane error codes to translatable human-readable messages.
- **Important symbols/config**:
  - Table `error_algorithms[]` (code/name/description tuples)
  - API: `dane_strerror(int error)`
  - i18n macros via `gettext.h`: `_`, `N_`
- **Dependencies**:
  - Error constants from `<gnutls/dane.h>`
  - gettext runtime/domain (`PACKAGE`)
- **Integration role**: Shared error presentation layer used by applications/libraries consuming libdane return codes.
- **Risks**:
  - Manual table maintenance; new codes may fall through to `"(unknown error code)"`.
  - Assumes negative-code convention but performs direct equality lookup.
- **Study notes**:
  - Verify message coverage whenever DANE error enum changes.

### `sources/security/gnutls/libdane/gnutls-dane.pc.in`
- **Purpose**: Template for generated pkg-config file `gnutls-dane.pc`.
- **Important symbols/config**:
  - Public link flags: `Libs: -L${libdir} -lgnutls-dane`
  - Private deps: `Libs.private: @UNBOUND_LIBS@`, `Requires.private: gnutls`
  - Include flags: `Cflags: -I${includedir}`
- **Dependencies**:
  - Autoconf substitutions: `@prefix@`, `@libdir@`, `@VERSION@`, `@UNBOUND_LIBS@`, etc.
- **Integration role**: Downstream build integration point for consumers using `pkg-config`.
- **Risks**:
  - Mis-resolved `@UNBOUND_LIBS@` can break static linking.
  - Minimal `Cflags` may be insufficient if headers layout changes.
- **Study notes**:
  - Check generated `.pc` in install artifacts for correctness in static/shared scenarios.

### `sources/security/gnutls/libdane/libdane.map`
- **Purpose**: Linker version script controlling exported ABI symbols under version node `DANE_0_0`.
- **Important symbols/config**:
  - Explicit global API list (e.g., `dane_state_init`, `dane_query_tlsa`, `dane_verify_crt`, etc.)
  - `local: *;` hides all other symbols.
- **Dependencies**:
  - Consumed by linker when `HAVE_LD_VERSION_SCRIPT` is enabled in `Makefile.am`.
- **Integration role**: ABI surface governance; prevents accidental symbol leakage and stabilizes public interface.
- **Risks**:
  - Omission of new intended public symbols causes link/runtime issues for consumers.
  - Version node remains `DANE_0_0`; ABI evolution requires disciplined version-script updates.
- **Study notes**:
  - Keep map synchronized with headers and release ABI policy; diff export list per release.

