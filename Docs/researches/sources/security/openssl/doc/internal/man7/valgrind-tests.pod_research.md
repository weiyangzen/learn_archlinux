# Research: sources/security/openssl/doc/internal/man7/valgrind-tests.pod

Source group: `group-026981-a30f76e8eb42`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/openssl/doc/internal/man7/DERlib.pod`
- **Purpose:** Internal contributor guide for OpenSSL’s small DER builder API (`ossl_DER_w_*`) used as lower-level blocks instead of public `i2d/d2i`.
- **Important symbols/config:** `DER_w_something(WPACKET *pkt, int tag, ...)`, `DER_NO_CONTEXT`, wrapper pairs like `ossl_DER_w_begin_sequence()` / `ossl_DER_w_end_sequence()`, reverse-order write rule.
- **Dependencies:** `WPACKET(3)`, `WPACKET_init_der(3)`, `WPACKET_init_null_der(3)`, DER writer manpages (`ossl_DER_w_bn(3)`, etc.), ASN.1/RFC structures.
- **Integration role:** Defines how internal encoders should compose DER for complex ASN.1 objects (example: DSA signature, RSASSA-PSS AlgorithmIdentifier).
- **Risks:** Easy misuse from reverse write ordering and context tagging; docs currently writer-only (reader API marked TBA); minor example inconsistency (`pkg` vs `pkt`) could confuse copy/paste.
- **Study notes:** Treat begin/end constructed wrappers as framing ops, then emit children in reverse; use `tag=-1`/`DER_NO_CONTEXT` unless explicit context tag exists.

### `sources/security/openssl/doc/internal/man7/EVP_PKEY.pod`
- **Purpose:** Internal model of `EVP_PKEY` architecture in OpenSSL 3.x (legacy-origin vs provider-native-origin keys).
- **Important symbols/config:** `EVP_PKEY`, `EVP_PKEY_ASN1_METHOD`, `EVP_KEYMGMT(3)`, dirty count, operation/export cache, `EVP_PKEY_set_params(3)`, `EVP_PKEY_set1_encoded_public_key(3)`.
- **Dependencies:** Provider keymgmt contract (`provider-keymgmt(7)`), `OSSL_PARAM(3)`, keymgmt import/export functions (`OSSL_FUNC_keymgmt_export/import`), algorithm-specific EVP_PKEY docs.
- **Integration role:** Explains cross-provider operation enablement via cached exports while preserving fixed key origin semantics.
- **Risks:** Cached legacy/provider copies can diverge; mutations on cached legacy copies do not flow back; correctness depends on dirty-count implementation for legacy methods.
- **Study notes:** Origin never changes; cache invalidation hinges on dirty-count checks; when debugging provider interop, inspect export path + cache-hit conditions first.

### `sources/security/openssl/doc/internal/man7/VERSION.pod`
- **Purpose:** Defines `VERSION` metadata file format used by configure/build logic for OpenSSL version strings and macros.
- **Important symbols/config:** `MAJOR`, `MINOR`, `PATCH`, `PRE_RELEASE_TAG`, `BUILD_METADATA`, `RELEASE_DATE`, `SHLIB_VERSION`; derived `%config` fields like `version`, `full_version`.
- **Dependencies:** `configdata.pm`, generated C macros (`OPENSSL_VERSION_*`), release tooling.
- **Integration role:** Single source for project version composition and shared-library version config validation.
- **Risks:** Mandatory fields missing => configuration stop; terminology inconsistencies in text (`PRERELEASE` vs `PRE_RELEASE_TAG`, typo `OPENSSL_VERSION_PACTH`) may mislead maintainers.
- **Study notes:** `full_version = version + prerelease + build_metadata`; empty values are treated unassigned; release date defaults to placeholder when unset.

### `sources/security/openssl/doc/internal/man7/build.info.pod`
- **Purpose:** Full internal spec for OpenSSL `build.info` DSL (what to build, source/dependency modeling, conditionals, variables, template nuggets).
- **Important symbols/config:** Plain statements (`PROGRAMS`, `LIBS`, `MODULES`, `SCRIPTS`, `SUBDIRS`), indexed statements (`SOURCE[]`, `DEPEND[]`, `GENERATE[]`, `SHARED_SOURCE[]`, `DEFINE[]`, `INCLUDE[]`), attributes (`noinst`, `weak`, `misc`), `IF/ELSIF/ELSE/ENDIF`, `$VAR`.
- **Dependencies:** Build file generators, `OpenSSL::Template`, `Text::Template`, Perl nugget evaluation (`{- ... -}`).
- **Integration role:** Core metadata contract consumed by generators to produce platform build files and resolve global build graph.
- **Risks:** Variable expansion before tokenization can create subtle parsing bugs; `DEPEND` + `GENERATE` interactions are nontrivial; attribute accumulation across files can surprise.
- **Study notes:** Keep platform-neutral names in `build.info`; use `dir|module` syntax when generator include-path/module-path separation is needed; scope is global except variables and `SUBDIRS`.

### `sources/security/openssl/doc/internal/man7/deprecation.pod`
- **Purpose:** Internal policy for deprecating public API symbols and simulating removal by version.
- **Important symbols/config:** `OSSL_DEPRECATEDIN_<ver>`, `OPENSSL_NO_DEPRECATED_<ver>`, `OPENSSL_SUPPRESS_DEPRECATED`, `internal/deprecated.h`, related `--api` / `no-deprecated` controls.
- **Dependencies:** Public headers (`<openssl/*.h>`), `<openssl/macros.h>`, `OPENSSL_API_COMPAT(7)`, `OPENSSL_NO_DEPRECATED(7)`, user macros docs.
- **Integration role:** Standardizes how declarations, implementations, and internal-use cases remain coherent across staged API retirement.
- **Risks:** Missing guards can break `no-deprecated` builds; wrong include ordering (internal header not early) can hide needed declarations; version macro naming must match scheme.
- **Study notes:** Separate two tracks: “planned removal” (guard + suppress warnings) vs “kept internally” (move usage to internal header strategy).

### `sources/security/openssl/doc/internal/man7/removal.pod`
- **Purpose:** Procedure for actually removing already-deprecated public APIs.
- **Important symbols/config:** Requires deprecation precedent; requires replacement/migration guidance; mandates entry in `ossl-removed-api(7)`.
- **Dependencies:** `deprecation(7)`, `ossl-guide-migration(7)`, `ossl-removed-api(7)`, prior-version docs.
- **Integration role:** Release-governance checklist to keep API removals predictable and documented for users.
- **Risks:** Removing without strong migration path increases upgrade breakage; inadequate `ossl-removed-api` entry harms discoverability.
- **Study notes:** Keep removed-list entries short with replacement pointer; complex replacements should point to migration guide or prior-version docs.

### `sources/security/openssl/doc/internal/man7/valgrind-tests.pod`
- **Purpose:** Explains CI strategy for validating OpenSSL valgrind suppression behavior under full leak checking.
- **Important symbols/config:** `OSSL_USE_VALGRIND` env var, `RUNNING_ON_VALGRIND`, conditional skip of `OPENSSL_cleanup()` when truly under valgrind.
- **Dependencies:** `<valgrind/valgrind.h>` availability during build, instrumented app/test mains, CI valgrind jobs.
- **Integration role:** Ensures intentional “global-at-exit” allocations are visible to valgrind in CI so suppression files are continuously verified.
- **Risks:** If env/macro gating is wrong, CI may miss suppression regressions or produce noisy false signals; doc has `==head1 ENVIRONMENT` typo that may affect rendering/tooling.
- **Study notes:** Behavior is deliberately opposite of normal runtime cleanup semantics, but only in valgrind-detected + env-enabled test runs.

