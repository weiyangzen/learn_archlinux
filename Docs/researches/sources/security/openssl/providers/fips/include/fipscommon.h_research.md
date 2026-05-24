# Research: sources/security/openssl/providers/fips/include/fipscommon.h

Source group: `group-027038-91cab30f375c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/security/openssl/providers/fips/include/fipscommon.h`

### Purpose
Shared FIPS-provider internal header that exposes FIPS config parameter declarations and a config entrypoint, but only when building the FIPS module.

### Important symbols / configuration
- Include guard: `OSSL_PROVIDERS_FIPS_INCLUDE_FIPSCOMMON_H`.
- Build gate: `#ifdef FIPS_MODULE`  
  - All useful declarations are hidden unless `FIPS_MODULE` is defined.
- Macro-controlled include:
  - Defines `FIPSPARAMS_AS_HEADER` before including `providers/fips/fipsparams.inc`.
  - Undefines it immediately after include.
  - Indicates `fipsparams.inc` is multi-mode (likely emits declarations when this macro is set).
- Function declaration:
  - `int ossl_fips_config(OSSL_LIB_CTX *libctx, enum fips_config_id id);`
  - Depends on `enum fips_config_id` from the included `.inc`.

### Dependencies
- `<openssl/types.h>` for `OSSL_LIB_CTX`.
- `providers/fips/fipsparams.inc` for FIPS parameter IDs/types (via macro mode).

### Integration role
- Acts as a thin internal contract between FIPS provider code and shared config parameter definitions.
- Centralizes how `fipsparams.inc` is interpreted as header declarations.
- Exposes the FIPS config API used by module-internal code paths.

### Risks / caveats
- `ossl_fips_config` and related enum are unavailable outside `FIPS_MODULE`, which can cause missing-symbol/compile surprises if included from non-FIPS builds.
- Reliance on macro state (`FIPSPARAMS_AS_HEADER`) makes include ordering and macro hygiene important.
- Tight coupling to `fipsparams.inc` structure; changes there can silently affect this API surface.

### Study notes
- Inspect `providers/fips/fipsparams.inc` to map actual `fips_config_id` values and generated declarations.
- Find implementation of `ossl_fips_config` to understand return conventions and config side effects.
- Trace where `FIPS_MODULE` is defined in the build system to understand compilation boundaries.

