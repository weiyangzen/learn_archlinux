# Research: sources/base-system/e2fsprogs/lib/et/test_cases/continuation.et

Source group: `group-001530-0353a2e120e5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/e2fsprogs/lib/et/test_cases/continuation.c`
- **Purpose:** Generated C error-table implementation for table `ovk`; validates multiline/continued message handling from `.et`.
- **Important symbols/config:** `text[]` contains one long wrapped message; `et_ovk_error_table = { text, 43787520L, 1 }`; init entrypoints `initialize_ovk_error_table()` and `_r`.
- **Dependencies:** `<stdlib.h>` for `malloc`; external global `_et_list`; local `struct error_table`/`struct et_list` layout must match com_err runtime expectations.
- **Integration role:** Registers this table into the process-global error table list so `com_err`-style lookups can resolve code `43787520L`.
- **Risks/study notes:** Duplicate registration guard is pointer-based (`msgs == text`), not name/base based; fallback static `link` handles OOM once.

### `sources/base-system/e2fsprogs/lib/et/test_cases/continuation.et`
- **Purpose:** Source specification for `ovk` error table with one continued string literal over multiple lines.
- **Important symbols/config:** `error_table ovk`; `error_code CHPASS_UTIL_PASSWORD_IN_DICTIONARY`; uses `\n\` continuation style.
- **Dependencies:** Input grammar for `compile_et`/et compiler.
- **Integration role:** Canonical source that drives generated `.c/.h`; tests parser handling of wrapped strings.
- **Risks/study notes:** Whitespace and continuation escapes are parser-sensitive; accidental formatting edits can alter generated message text.

### `sources/base-system/e2fsprogs/lib/et/test_cases/continuation.h`
- **Purpose:** Generated header exposing `ovk` numeric code and init APIs.
- **Important symbols/config:** `CHPASS_UTIL_PASSWORD_IN_DICTIONARY (43787520L)`; `ERROR_TABLE_BASE_ovk`; compatibility aliases `init_ovk_err_tbl`, `ovk_err_base`.
- **Dependencies:** `<et/com_err.h>` and `struct et_list` declaration compatibility.
- **Integration role:** Consumer-facing constants for compile-time use; links to runtime table registration.
- **Risks/study notes:** Numeric base collisions are possible across unrelated tables; compatibility macros preserve legacy caller expectations.

### `sources/base-system/e2fsprogs/lib/et/test_cases/heimdal.c`
- **Purpose:** Generated Kerberos-style error table (`krb`) with sparse legacy code-space represented as dense message array including “Reserved” slots.
- **Important symbols/config:** `et_krb_error_table = { text, 39525376L, 82 }`; many message constants implied by index; init functions for Heimdal compatibility.
- **Dependencies:** `malloc`, external `_et_list`, com_err registration conventions.
- **Integration role:** Regression fixture for Heimdal-like `.et` constructs (prefix + index gaps) and resulting code offsets.
- **Risks/study notes:** Reserved placeholders preserve numbering; removing/reordering messages would break ABI/code mapping.

### `sources/base-system/e2fsprogs/lib/et/test_cases/heimdal.et`
- **Purpose:** Heimdal-flavored `.et` source for `krb` table, including `prefix`, `index` jumps, and legacy metadata.
- **Important symbols/config:** `error_table krb`; `prefix KRBET`; multiple `index` directives (20, 26, 31, 51, etc.) to skip code ranges.
- **Dependencies:** et compiler support for Heimdal syntax extensions and index control.
- **Integration role:** Drives generated numeric layout in `heimdal.h` and message placement in `heimdal.c`.
- **Risks/study notes:** `index` misuse silently remaps numbers; this file is key for testing sparse code generation fidelity.

### `sources/base-system/e2fsprogs/lib/et/test_cases/heimdal.h`
- **Purpose:** Generated Kerberos header exposing prefixed constants (`KRBET_*`) and table init APIs.
- **Important symbols/config:** Base `39525376L`; non-contiguous macro values reflect `index` jumps from source `.et`.
- **Dependencies:** `com_err.h` declarations and runtime table loader.
- **Integration role:** Validates that generated macro names and values match Heimdal naming/numbering expectations.
- **Risks/study notes:** Downstream code may rely on exact numeric constants; any regeneration with changed source grammar affects compatibility.

### `sources/base-system/e2fsprogs/lib/et/test_cases/heimdal2.c`
- **Purpose:** Generated `kadm` admin error table with mixed operational and password-quality errors.
- **Important symbols/config:** `et_kadm_error_table = { text, -1783126272L, 68 }`; includes first entry as RCS ID string; init functions same registration pattern.
- **Dependencies:** `malloc`, `_et_list`, com_err list ABI.
- **Integration role:** Tests handling of negative base values and indexed sub-prefix block from Heimdal-style source.
- **Risks/study notes:** Negative long constants can be portability-sensitive on unusual ABIs; reserved slots preserve error-space continuity.

### `sources/base-system/e2fsprogs/lib/et/test_cases/heimdal2.et`
- **Purpose:** Source for `kadm` table with extensive admin errors and a password-quality sub-prefix region.
- **Important symbols/config:** `et kadm`; `index 64`; `prefix KADM_PASS_Q` then `NULL/TOOSHORT/CLASS/DICT`.
- **Dependencies:** et compiler support for prefix switching mid-table and index relocation.
- **Integration role:** Exercises advanced parser/generator behavior (multiple semantic groups in one table).
- **Risks/study notes:** Typo retained in message (“Attempt do delete…”), showing generator preserves literals verbatim.

### `sources/base-system/e2fsprogs/lib/et/test_cases/heimdal2.h`
- **Purpose:** Generated constants/API for `kadm` table.
- **Important symbols/config:** Base `-1783126272L`; main macros `KADM_*` plus password quality `KADM_PASS_Q_*`.
- **Dependencies:** `com_err.h`; runtime initializer symbols.
- **Integration role:** Confirms macro namespace behavior when source changes prefix and index.
- **Risks/study notes:** Mixed-prefix table can surprise consumers expecting one naming domain; code should include intended header only.

### `sources/base-system/e2fsprogs/lib/et/test_cases/heimdal3.c`
- **Purpose:** Minimal generated table (`h3test`) used as a small compatibility test.
- **Important symbols/config:** `et_h3test_error_table = { text, 43787520L, 2 }`; messages “Test message 1/2”.
- **Dependencies:** Same com_err runtime registration and `malloc`.
- **Integration role:** Likely verifies parsing of alternate `error_table` declaration form with two identifiers in source.
- **Risks/study notes:** Base overlaps with `continuation` (`43787520L`), useful for collision testing but risky in real combined deployments.

### `sources/base-system/e2fsprogs/lib/et/test_cases/heimdal3.et`
- **Purpose:** Tiny `.et` source using `error_table ovk h3test` syntax.
- **Important symbols/config:** `prefix H3TEST`; two `ec` entries `TEST1`, `TEST2`.
- **Dependencies:** Parser behavior for multi-token `error_table` line (Heimdal compatibility edge).
- **Integration role:** Input fixture for validating table-name resolution and macro prefix emission.
- **Risks/study notes:** Ambiguous-looking first line is intentional test material; avoid “cleaning up” without checking expected generator output.

### `sources/base-system/e2fsprogs/lib/et/test_cases/heimdal3.h`
- **Purpose:** Generated header for `h3test` constants/init functions.
- **Important symbols/config:** `H3TEST_TEST1`/`H3TEST_TEST2`; base `ERROR_TABLE_BASE_h3test (43787520L)`.
- **Dependencies:** `com_err.h`.
- **Integration role:** Verifies resulting symbol namespace from `prefix H3TEST`.
- **Risks/study notes:** Same numeric base as other test tables can mask lookup issues if multiple conflicting tables are registered.

### `sources/base-system/e2fsprogs/lib/et/test_cases/imap_err.c`
- **Purpose:** Large generated Cyrus IMAP error table binding 61 status texts to one base.
- **Important symbols/config:** `et_imap_error_table = { text, -1904809472L, 61 }`; includes format-string messages (`%s`, `%d%%`) and escaped `\\Seen`.
- **Dependencies:** `malloc`, `_et_list`, com_err lookup/formatting flow.
- **Integration role:** High-coverage fixture for real-world table size, varied wording, and message formatting tokens.
- **Risks/study notes:** Format placeholders require callers to supply correct args when used as templates; incorrect handling can cause runtime format bugs.

### `sources/base-system/e2fsprogs/lib/et/test_cases/imap_err.et`
- **Purpose:** Authoritative `.et` source for Cyrus IMAP program error codes/messages.
- **Important symbols/config:** `error_table imap`; many `ec IMAP_*` entries grouped by subsystem (mailbox, protocol, SASL, quota response text).
- **Dependencies:** et compiler; licensing/provenance comments preserved in source.
- **Integration role:** Generates IMAP constants and message table used for i18n-capable user-facing diagnostics.
- **Risks/study notes:** Some entries are protocol response text rather than strict “errors”; semantic mixing is deliberate and should be preserved.

### `sources/base-system/e2fsprogs/lib/et/test_cases/imap_err.h`
- **Purpose:** Generated header exposing IMAP error numeric macros and init APIs.
- **Important symbols/config:** Sequential `IMAP_*` constants from base `-1904809472L`; compatibility aliases `init_imap_err_tbl`, `imap_err_base`.
- **Dependencies:** `com_err.h`.
- **Integration role:** Compile-time contract for IMAP-related code to emit stable numeric/status identifiers.
- **Risks/study notes:** Long macro list increases chance of name collision in broad include scopes; include hygiene matters.

### `sources/base-system/e2fsprogs/lib/et/test_cases/simple.c`
- **Purpose:** Small generated `krb` table without sparse index gaps; baseline parser/generator test.
- **Important symbols/config:** `et_krb_error_table = { text, 39525376L, 22 }`; same init/registration pattern as other generated `.c` files.
- **Dependencies:** `malloc`, `_et_list`.
- **Integration role:** Minimal counterpart to `heimdal.c`, useful for comparing plain `error_code`/`ec` generation behavior.
- **Risks/study notes:** Shares table name/base with other `krb` fixtures; linking multiple variants simultaneously would create ambiguity/conflicts.

### `sources/base-system/e2fsprogs/lib/et/test_cases/simple.et`
- **Purpose:** Basic `.et` source for Kerberos-like errors using both `error_code` and `ec` syntactic forms.
- **Important symbols/config:** `error_table krb`; 22 entries from `KRB_MK_AP_TKFIL` through `KRB_SKDC_CANT`; no explicit `prefix`.
- **Dependencies:** Standard et grammar support for alias keyword forms.
- **Integration role:** Grammar regression test for canonical/simple authoring style.
- **Risks/study notes:** Mixed keyword style is intentional; normalizing syntax may reduce test coverage.

### `sources/base-system/e2fsprogs/lib/et/test_cases/simple.h`
- **Purpose:** Generated simple Kerberos header with direct `KRB_*` macros and init APIs.
- **Important symbols/config:** Base `39525376L`; contiguous constants ending at `39525397L`.
- **Dependencies:** `com_err.h`, runtime registration function symbols.
- **Integration role:** Expected output contract for `simple.et`; used to verify deterministic numbering in basic case.
- **Risks/study notes:** Symbol names overlap conceptually with Heimdal-prefixed variants; include-path discipline is needed in mixed test setups.

