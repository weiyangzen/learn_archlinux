# Research: sources/virtualization-containers/moby/vendor/github.com/zmap/zlint/v3/lints/etsi/lint_qcstatem_etsi_present_qcs_critical.go

Source group: `group-034081-7a9759196e7f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/zmap/zlint/v3/lints/etsi/lint_qcstatem_etsi_present_qcs_critical.go`
- **Purpose:** Enforces ETSI rule that if any ETSI QC statement is present inside `QcStatements`, the extension must **not** be marked critical.
- **Key symbols/config:** Lint name `e_qcstatem_etsi_present_qcs_critical`; applies only when `util.QcStateOid` exists and `util.IsAnyEtsiQcStatementPresent(...)` is true.
- **Dependencies:** `x509.Certificate`, `lint.RegisterLint`, `util.GetExtFromCert`, `util.IsExtInCert`.
- **Integration role:** Policy gate in zlint ETSI profile; returns `lint.Error` on critical flag violation.
- **Risks/study notes:** Logic is minimal and deterministic; depends heavily on correctness of `IsAnyEtsiQcStatementPresent` parser behavior.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/zmap/zlint/v3/lints/etsi/lint_qcstatem_etsi_type_as_statem.go`
- **Purpose:** Detects misuse where ETSI **QcType OIDs** (`...qctEsign`, `...qctEseal`, `...qctWeb`) are encoded as standalone QC statements.
- **Key symbols/config:** Lint `e_qcstatem_etsi_type_as_statem`; iterates fixed OID list and parses each via `util.ParseQcStatem`.
- **Dependencies:** `fmt`, `asn1.ObjectIdentifier`, `util.AppendToStringSemicolonDelim`.
- **Integration role:** Prevents semantic confusion between QC statement type and QC type declaration.
- **Risks/study notes:** Aggregates parser errors and misuse findings into one string; good for diagnostics but may blur root-cause ordering.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/zmap/zlint/v3/lints/etsi/lint_qcstatem_mandatory_etsi_statems.go`
- **Purpose:** If any ETSI QC statement is present, requires mandatory `id-etsi-qcs-QcCompliance`.
- **Key symbols/config:** Lint `e_qcstatem_mandatory_etsi_statems`; mandatory OID list currently contains only `util.IdEtsiQcsQcCompliance`.
- **Dependencies:** `asn1`, `util.IsAnyEtsiQcStatementPresent`, `util.ParseQcStatem`.
- **Integration role:** Cross-statement completeness check (section-level conformance).
- **Risks/study notes:** Mandatory list is hardcoded length-1; future ETSI profile changes would require code updates.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/zmap/zlint/v3/lints/etsi/lint_qcstatem_qccompliance_valid.go`
- **Purpose:** Validates encoding/form of `id-etsi-qcs-QcCompliance` statement.
- **Key symbols/config:** Lint `e_qcstatem_qccompliance_valid`; `getStatementOid()` returns `IdEtsiQcsQcCompliance`.
- **Dependencies:** `util.ParseQcStatem` for both applicability and validation.
- **Integration role:** Base per-statement validator; pass/fail solely driven by parser error info.
- **Risks/study notes:** No semantic checks beyond parser-level structure; if parser is permissive, lint is permissive.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/zmap/zlint/v3/lints/etsi/lint_qcstatem_qclimitvalue_valid.go`
- **Purpose:** Validates `id-etsi-qcs-QcLimitValue` structure and field constraints.
- **Key symbols/config:** Lint `e_qcstatem_qclimitvalue_valid`; checks `Amount >= 0`, numeric currency in `[1,999]`, alphabetic currency length `3` and letters-only.
- **Dependencies:** `unicode`, `util.EtsiQcLimitValue`, `util.ParseQcStatem`.
- **Integration role:** Adds semantic constraints after ASN.1 parse success.
- **Risks/study notes:** Uses `unicode.IsLetter` (accepts non-ASCII letters), which may be broader than strict ISO 4217 uppercase A-Z expectation.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/zmap/zlint/v3/lints/etsi/lint_qcstatem_qcpds_lang_case.go`
- **Purpose:** Warns when QcPDS language code contains characters not lowercase.
- **Key symbols/config:** Lint `w_qcstatem_qcpds_lang_case` (warning severity); helper `isOnlyLowerCaseLetters`.
- **Dependencies:** `unicode`, `fmt`, `util.EtsiQcPds`.
- **Integration role:** Style/normalization lint layered on top of structural validity.
- **Risks/study notes:** Uses `unicode.IsLower` only; does not enforce 2-character length or ASCII-only by itself (handled elsewhere).

### FILE: `sources/virtualization-containers/moby/vendor/github.com/zmap/zlint/v3/lints/etsi/lint_qcstatem_qcpds_valid.go`
- **Purpose:** Validates `id-etsi-qcs-QcEuPDS` content: non-empty list, language length, uniqueness, and English presence.
- **Key symbols/config:** Lint `e_qcstatem_qcpds_valid`; enforces `len(Language)==2`, at least one `en` (case-insensitive), no duplicate language codes (case-insensitive check).
- **Dependencies:** `strings`, `fmt`, `util.EtsiQcPds`.
- **Integration role:** Main semantic validator for PDS entries.
- **Risks/study notes:** Duplicate check compares lowercase query against mixed-case stored values, so case-variant duplicates (`EN` then `en`) may evade detection.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/zmap/zlint/v3/lints/etsi/lint_qcstatem_qcretentionperiod_valid.go`
- **Purpose:** Validates `id-etsi-qcs-QcRetentionPeriod` structure and non-negative period.
- **Key symbols/config:** Lint `e_qcstatem_qcretentionperiod_valid`; cast to `util.EtsiQcRetentionPeriod` then checks `Period < 0`.
- **Dependencies:** `asn1`, `util.ParseQcStatem`.
- **Integration role:** Focused numeric sanity check for retention semantics.
- **Risks/study notes:** Direct type assertion without `ok` guard could panic if parser returns unexpected type despite empty error info.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/zmap/zlint/v3/lints/etsi/lint_qcstatem_qcsscd_valid.go`
- **Purpose:** Validates form of `id-etsi-qcs-QcSSCD`.
- **Key symbols/config:** Lint `e_qcstatem_qcsscd_valid`; no extra semantic checks beyond parse errors.
- **Dependencies:** `asn1`, `util.ParseQcStatem`.
- **Integration role:** Structural conformance gate for SSCD statement presence.
- **Risks/study notes:** Very thin validator; any nuanced SSCD policy must live in parser or other lints.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/zmap/zlint/v3/lints/etsi/lint_qcstatem_qctype_valid.go`
- **Purpose:** Validates `Id-etsi-qcs-QcType` contains a non-empty OID list and only allowed values (`Esign`, `Eseal`, `Web`).
- **Key symbols/config:** Lint `e_qcstatem_qctype_valid`; cast to `util.Etsi423QcType`; iterates `TypeOids`.
- **Dependencies:** `fmt`, `asn1`, `util.IdEtsiQcsQct*`.
- **Integration role:** Core whitelist validator for QcType semantics.
- **Risks/study notes:** Direct type assertion could panic on parser/type mismatch; no duplicate detection for repeated valid OIDs.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/zmap/zlint/v3/lints/etsi/lint_qcstatem_qctype_web.go`
- **Purpose:** Warns if QcType does not include `IdEtsiQcsQctWeb`.
- **Key symbols/config:** Lint `w_qcstatem_qctype_web`; warning only, error reserved for parse/empty-sequence issues.
- **Dependencies:** `fmt`, `util.Etsi423QcType`, `util.IdEtsiQcsQctWeb`.
- **Integration role:** Profile-oriented advisory lint for web cert signaling.
- **Risks/study notes:** Policy is opinionated as warning; environments not requiring web usage may intentionally ignore it.

