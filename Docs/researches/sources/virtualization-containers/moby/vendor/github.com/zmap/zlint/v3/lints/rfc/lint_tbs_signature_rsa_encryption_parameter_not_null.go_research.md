# Research: sources/virtualization-containers/moby/vendor/github.com/zmap/zlint/v3/lints/rfc/lint_tbs_signature_rsa_encryption_parameter_not_null.go

Source group: `group-034084-dbb39bc8a6b3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/vendor/github.com/zmap/zlint/v3/lints/rfc/lint_subject_surname_recommended_max_length.go`
- **Purpose:** Registers `w_subject_surname_recommended_max_length`; warns when any `Subject.Surname` entry exceeds recommended X.411 upper bound (64).
- **Important symbols/config:** `SubjectSurnameRecommendedMaxLength`, `CheckApplies` (always `true`), `Execute` with `utf8.RuneCountInString`, `EffectiveDate: util.RFC2459Date`, status `lint.Warn`.
- **Dependencies:** `zcrypto/x509` certificate model, `zlint/lint` framework, `zlint/util` date constants, Go `unicode/utf8`.
- **Integration role:** Compatibility-oriented warning lint in RFC profile; participates in global lint registration via `init()`.
- **Risks:** Description cites 64 **bytes**, but implementation counts **runes**; multibyte UTF-8 surnames can diverge from byte-bound interpretation.
- **Study notes:** Compare with other DN-length lints for whether they use bytes vs runes and whether that is intentional.

### `sources/virtualization-containers/moby/vendor/github.com/zmap/zlint/v3/lints/rfc/lint_superfluous_ku_encoding.go`
- **Purpose:** Registers `e_superfluous_ku_encoding`; errors when KeyUsage DER has a superfluous trailing `00` byte.
- **Important symbols/config:** `superfluousKuEncoding`, `CheckApplies` requires KeyUsage extension and non-empty value, `Execute` checks `ku[len(ku)-1] == 0`, emits detailed byte/binary dump.
- **Dependencies:** `util.GetExtFromCert`, `util.KeyUsageOID`, `lint` statuses, `fmt`/`strings` for diagnostics.
- **Integration role:** Strict DER-encoding hygiene lint for KeyUsage extension content.
- **Risks:** Heuristic is narrowly “last byte is zero”; may miss other non-minimal encodings and relies on raw extension value semantics.
- **Study notes:** Review how `zcrypto` exposes `Extension.Value` (inner DER payload) to confirm this byte-level check is at the correct ASN.1 layer.

### `sources/virtualization-containers/moby/vendor/github.com/zmap/zlint/v3/lints/rfc/lint_tbs_signature_alg_matches_cert_signature_alg.go`
- **Purpose:** Registers `e_cert_sig_alg_not_match_tbs_sig_alg`; enforces RFC 5280 requirement that outer cert `signatureAlgorithm` equals `tbsCertificate.signature`.
- **Important symbols/config:** `mismatchingSigAlg`, `Execute` parses `c.Raw` with `cryptobyte`, compares raw ASN.1 `SEQUENCE` bytes via `bytes.Equal`.
- **Dependencies:** `cryptobyte` ASN.1 parsing, `zcrypto/x509`, `lint`, `util.RFC5280Date`.
- **Integration role:** Structural consistency lint across two certificate layers.
- **Risks:** Exact byte equality is strict; any non-canonical-but-equivalent encoding would fail (though DER should minimize this ambiguity). Parsing failures return `lint.Fatal`.
- **Study notes:** This lint complements parameter-specific lints (like RSA NULL parameter checks) by enforcing full identifier identity.

### `sources/virtualization-containers/moby/vendor/github.com/zmap/zlint/v3/lints/rfc/lint_tbs_signature_rsa_encryption_parameter_not_null.go`
- **Purpose:** Registers `e_tbs_signature_rsa_encryption_parameter_not_null`; enforces RSA `AlgorithmIdentifier` parameters in TBS signature are `NULL`.
- **Important symbols/config:** `rsaTBSSignatureEncryptionParamNotNULL`, `CheckApplies` gated by `util.RSAAlgorithmIDToDER`, `Execute` parses `c.RawTBSCertificate`, reads signature AlgorithmIdentifier with `ReadAnyASN1Element`, validates via `util.CheckAlgorithmIDParamNotNULL`.
- **Dependencies:** `cryptobyte` ASN.1 APIs, RSA OID map/util helpers, lint framework.
- **Integration role:** RFC 4055 conformance check scoped specifically to `tbsCertificate.signature`.
- **Risks:** Applies only to known RSA signature OIDs in the util map; unknown/novel RSA OIDs won’t be checked.
- **Study notes:** Paired with outer-signature and alg-match lints to cover both placement and value correctness.

### `sources/virtualization-containers/moby/vendor/github.com/zmap/zlint/v3/lints/rfc/lint_utc_time_does_not_include_seconds.go`
- **Purpose:** Registers `e_utc_time_does_not_include_seconds`; enforces UTCTime validity values include seconds.
- **Important symbols/config:** `utcNoSecond`, `CheckApplies` if either validity field ASN.1 tag is UTCTime (`23`), `Execute` accepts lengths `13` or `17`, else error.
- **Dependencies:** `util.GetTimes`, `util.FindTimeType`, `zcrypto/x509`, lint statuses.
- **Integration role:** Time-format compliance lint on certificate validity encoding.
- **Risks:** Length-based validation only; does not fully validate UTCTime lexical form beyond expected byte count.
- **Study notes:** `13` corresponds to Zulu form (`YYMMDDHHMMSSZ`); `17` accommodates differential forms, while Zulu enforcement is handled by a separate lint.

### `sources/virtualization-containers/moby/vendor/github.com/zmap/zlint/v3/lints/rfc/lint_utc_time_not_in_zulu.go`
- **Purpose:** Registers `e_utc_time_not_in_zulu`; enforces UTCTime values are in GMT/Zulu.
- **Important symbols/config:** `utcTimeGMT`, helper `utcNotGmt(time.Time, *lint.LintStatus)`, checks `t.Location() == time.UTC`, preserves existing `Error`.
- **Dependencies:** Go `time`, `util.GetTimes`/`FindTimeType`, `zcrypto/x509`, lint framework.
- **Integration role:** Companion lint to second-inclusion check; both target RFC 5280 §4.1.2.5.1 constraints.
- **Risks:** Decision is based on parsed `time.Time` location, not raw ASN.1 text; behavior depends on parser normalization semantics.
- **Study notes:** Verify how `zcrypto` populates `NotBefore`/`NotAfter` location for UTCTime with offsets to assess potential false negatives/positives.

### `sources/virtualization-containers/moby/vendor/github.com/zmap/zlint/v3/lints/rfc/lint_wrong_time_format_pre2050.go`
- **Purpose:** Registers `e_wrong_time_format_pre2050`; rejects GeneralizedTime encoding for validity dates before 2050.
- **Important symbols/config:** `generalizedPre2050`, always applies, checks tags from `util.FindTimeType`, marshals/unmarshals `asn1.RawValue` to `time.Time`, compares with `util.GeneralizedDate`.
- **Dependencies:** `zcrypto/encoding/asn1`, `time`, `zlint/util` threshold/date parsing helpers, lint framework.
- **Integration role:** Enforces RFC boundary rule: pre-2050 must be UTCTime.
- **Risks:** Parse failures are `lint.Fatal`; logic only covers “GeneralizedTime used too early” (the inverse rule for 2050+ is expected in other lints).
- **Study notes:** This lint should be read alongside post-2050/time-type lints for complete validity-encoding coverage.

