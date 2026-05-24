# Research: sources/security/openssl/VMS/openssl_shutdown.com.in

Source group: `group-026790-53045b0333e5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/openssl/VMS/VMSify-conf.pl`
- **Purpose**: Filters OpenSSL config text from `STDIN` and rewrites Unix-like path assignments into VMS path/logical-name style for known config keys.
- **Important symbols/config**:
  - `@directory_vars`: `dir`, `certs`, `crl_dir`, `new_certs_dir`
  - `@file_vars`: `database`, `certificate`, `serial`, `crlnumber`, `crl`, `private_key`, `RANDFILE`
  - Regex-based transforms normalize `./...`, plain relative names, `$LOGICAL/...`, and nested slash segments into VMS bracket/dot syntax.
- **Dependencies**: Perl core (`strict`, `warnings`), line-oriented stdin/stdout use.
- **Integration role**: Build/install helper to adapt `openssl.cnf`-style values for VMS runtime expectations.
- **Risks**:
  - Regexes are tightly coupled to expected formatting; unusual whitespace/comments/path forms may be mis-converted.
  - Hardcoded key lists mean unknown config keys are untouched.
- **Study notes**: Read transforms in order; multiple `while` loops intentionally collapse repeated `/` hierarchy into VMS dotted directory notation.

---

### `sources/security/openssl/VMS/engine.opt`
- **Purpose**: VMS linker options file exporting engine entry points.
- **Important symbols/config**:
  - `CASE_SENSITIVE=YES`
  - `SYMBOL_VECTOR` exports `BIND_ENGINE`, `V_CHECK` and lowercase aliases (`bind_engine`, `v_check`) mapped to uppercase symbol names.
- **Dependencies**: VMS linker/IMAGE build conventions.
- **Integration role**: Ensures dynamically loadable engine module exposes expected callable symbols regardless of case usage.
- **Risks**: Symbol mismatches break engine loading at runtime.
- **Study notes**: Dual-case exports indicate compatibility for different loaders/callers.

---

### `sources/security/openssl/VMS/msg_install.com`
- **Purpose**: Post-install message script invoked by `descrip.mms`.
- **Important symbols/config**:
  - Inputs: `P1` startup script directory, `P2` major version suffix.
  - Prints commands for `openssl_startup` and `openssl_utils`.
- **Dependencies**: DCL `WRITE SYS$OUTPUT`; caller must pass proper args.
- **Integration role**: Operator guidance only; no state changes.
- **Risks**: Wrong `P1/P2` values produce misleading instructions.
- **Study notes**: Pure UX/operational messaging script.

---

### `sources/security/openssl/VMS/msg_staging.com`
- **Purpose**: Post-staging-install instruction script.
- **Important symbols/config**:
  - Inputs `P1..P6`: staging/final software+data dirs, startup dir, version.
  - Prints copy/move guidance and activation commands.
- **Dependencies**: DCL output; external packaging/deployment process.
- **Integration role**: Bridges staged artifacts to final deploy steps.
- **Risks**: Typo in comment (“statging”) is harmless; operational mistakes possible if displayed paths are misinterpreted.
- **Study notes**: Complements staged install workflow, not runtime behavior.

---

### `sources/security/openssl/VMS/openssl_ivp.com.in`
- **Purpose**: Template for IVP (Installation Verification Procedure) validating OpenSSL install consistency and basic execution.
- **Important symbols/config**:
  - Substituted values: `INSTALLTOP`, `OPENSSLDIR`, version `v`, pointer size `pz`.
  - Calls startup/util scripts, checks existence of logicals/files (`OSSL$LIBCRYPTO...`, headers, executable).
  - Executes smoke checks: `openssl version -a`, provider listings (`base`, `default`, `legacy`).
- **Dependencies**: DCL runtime, generated startup scripts, installed files/logicals, OpenSSL CLI.
- **Integration role**: Installation QA gate; detects missing files or activation failures.
- **Risks**:
  - Assumes specific provider availability and naming conventions.
  - Conditional shared-library checks depend on template-time `$disabled{shared}` toggles.
- **Study notes**: Good map of minimum “healthy install” contract on VMS.

---

### `sources/security/openssl/VMS/openssl_shutdown.com.in`
- **Purpose**: Template script to deassign OpenSSL logical names.
- **Important symbols/config**:
  - `P1`: qualifier for `DEASSIGN` scope (default intended `/PROCESS`).
  - `P2="NOALIASES"` skips alias deassigns.
  - Uses generated `sv` (shared-lib version suffix) and `pz` (pointer size).
- **Dependencies**: DCL, logical naming established by startup script, architecture detection via `F$GETSYI`.
- **Integration role**: Cleanup counterpart to startup; removes env bindings for current process/system scope.
- **Risks**:
  - Error labels `bailout`/`unknown_arch` are referenced but not visible in this snippet; behavior depends on full generated script.
  - Wrong scope qualifiers can deassign broader logicals than intended.
- **Study notes**: Mirrors startup namespace set; includes shared/non-shared conditional blocks.

---

### `sources/security/openssl/VMS/openssl_startup.com.in`
- **Purpose**: Template script defining VMS logical names for an OpenSSL installation.
- **Important symbols/config**:
  - Inputs: `P1` (`DEFINE` qualifier/scope), `P2` (`NOALIASES` optional).
  - Substitutions: `INSTALLTOP`, `OPENSSLDIR`, shared-lib version `sv`, pointer size `pz`.
  - Defines core logicals: `OSSL$INSTROOT`, `OSSL$DATAROOT`, `OSSL$INCLUDE`, `OSSL$LIB`, `OSSL$SHARE`, `OSSL$EXE`, versioned engine/module/library logicals, `OPENSSL`.
  - Optional aliases: unversioned `OSSL$ENGINES`, `OSSL$LIBCRYPTO_SHR`, `OSSL$LIBSSL_SHR`.
  - Performs preflight directory/file existence checks and architecture-specific layout validation.
- **Dependencies**: DCL lexical functions, expected install tree layout, architecture naming, template-time shared-library config.
- **Integration role**: Primary environment bootstrap for compiling/running/linking against installed OpenSSL on VMS.
- **Risks**:
  - Strong coupling to directory structure (`[LIB.<arch>]`, `[EXE.<arch>]`, config file location).
  - Mis-scoped `/SYSTEM` defines could impact whole host session behavior.
- **Study notes**: Most critical VMS integration artifact; read alongside shutdown/util/ivp for full lifecycle.

---

### `sources/security/openssl/VMS/openssl_utils.com.in`
- **Purpose**: Defines DCL symbols (commands) for invoking OpenSSL executable.
- **Important symbols/config**:
  - Computes version token `v`.
  - Defines `OPENSSL<v>` and `OPENSSL` as command symbols to `$OSSL$EXE:OPENSSL<v>`.
- **Dependencies**: `OSSL$EXE` logical from startup script.
- **Integration role**: User-facing command convenience and version pinning.
- **Risks**: If startup not run or `OSSL$EXE` invalid, command symbol resolves to non-working path.
- **Study notes**: Thin wrapper; depends entirely on startup correctness.

---

### `sources/security/openssl/VMS/test-includes.com`
- **Purpose**: Iteratively compiles tiny test programs including each OpenSSL header to validate include usability on VMS (with `VMS` macro undefined).
- **Important symbols/config**:
  - Walks `openssl:*.h`; for each header writes `foo.c`, compiles with `cc/STANDARD=ANSI89/NOLIST/PREFIX=ALL`.
  - Explicitly `#undef VMS` before include.
- **Dependencies**: VMS C compiler, include tree at `[-.include.openssl]`, logical `openssl`.
- **Integration role**: Developer diagnostic/regression check for header portability and standalone includability.
- **Risks**:
  - No explicit compile error handling/report aggregation; failures rely on command status/console output.
  - Reuses fixed temp names (`foo.c`) not safe for concurrent runs.
- **Study notes**: Useful when touching header guards or VMS-specific preprocessor paths.

---

### `sources/security/openssl/VMS/translatesyms.pl`
- **Purpose**: Rewrites `SYMBOL_VECTOR` entries using mappings from `CXX$DEMANGLER_DB` (for shortened symbol names generated by VMS compiler repository mode).
- **Important symbols/config**:
  - Requires demangler DB file path arg.
  - Builds `%translations` by splitting each DB record at `$`, storing `original -> shortened$`.
  - Processes stdin and regex-replaces `name=PROCEDURE|DATA` forms, handling optional `alias/real=...` pattern and case-sensitive alias behavior.
- **Dependencies**: Perl core; demangler DB text-readable via RMS; expected DB line format.
- **Integration role**: Build-time compatibility tool so exported symbol vectors match shortened linker-visible names.
- **Risks**:
  - Input format assumptions are strict; malformed DB or unexpected symbol-vector syntax may produce partial translations.
  - Split-on-`$` assumes single delimiter semantics described in comments.
- **Study notes**: Key for long symbol handling on VMS with `/NAMES=SHORTENED`; complements `engine.opt`/other option files.

