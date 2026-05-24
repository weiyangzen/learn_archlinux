# Research: sources/security/openssl/test/recipes/15-test_ecparam_data/valid/wap-wsg-idm-ecid-wtls12-explicit.pem

Source group: `group-027137-ca623293e24d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `c2pnb163v1-named.pem`
- **Purpose / integration:** Valid named-curve fixture for X9.62 binary curve `c2pnb163v1`; used by `15-test_ecparam_data` to confirm EC parameter parsing/acceptance of OID-only encoding.
- **Symbols/config/deps/risks/study:** PEM label `EC PARAMETERS` with short DER payload (`BggqhkjOPQMAAQ==`, effectively curve OID only); depends on OpenSSL ASN.1 + OBJ lookup tables; risk focus is legacy binary-field curve support and regressions in named-curve resolution.

### `c2pnb163v2-explicit.pem`
- **Purpose / integration:** Valid explicit-parameter fixture for `c2pnb163v2`; checks parser support for full EC domain parameter structure, not just OID form.
- **Symbols/config/deps/risks/study:** DER includes field/polynomial, coefficients, base point, order, cofactor; depends on EC explicit-parameter decoder and consistency checks; risk area is malformed/edge explicit parsing and drift vs named equivalent.

### `c2pnb163v2-named.pem`
- **Purpose / integration:** Named-form companion for `c2pnb163v2`, validating OID-path parsing in the same recipe.
- **Symbols/config/deps/risks/study:** `EC PARAMETERS` + OID-only DER (`BggqhkjOPQMAAg==`); depends on curve registry mapping; useful for named-vs-explicit equivalence checks and backward compatibility.

### `c2pnb163v3-explicit.pem`
- **Purpose / integration:** Explicit-domain fixture for `c2pnb163v3`, exercising full ASN.1 ECParameters ingestion.
- **Symbols/config/deps/risks/study:** Includes all domain components in DER; depends on explicit parser and EC group construction; risk is acceptance of incorrect explicit params if validation weak.

### `c2pnb163v3-named.pem`
- **Purpose / integration:** Named-form fixture for `c2pnb163v3`; confirms OID decoding path.
- **Symbols/config/deps/risks/study:** OID-only DER (`BggqhkjOPQMAAw==`) in `EC PARAMETERS`; depends on OBJ database; study point is fast path vs explicit canonicalization.

### `c2pnb176v1-explicit.pem`
- **Purpose / integration:** Explicit fixture for binary curve `c2pnb176v1`, ensuring less-common binary curves still parse.
- **Symbols/config/deps/risks/study:** Full EC domain tuple encoded; depends on binary-field arithmetic parameter handling; risk is low-usage curve codepaths rotting.

### `c2pnb176v1-named.pem`
- **Purpose / integration:** Named counterpart for `c2pnb176v1`.
- **Symbols/config/deps/risks/study:** OID-only DER (`BggqhkjOPQMABA==`); depends on NID/OID table completeness; study note: validates minimal parameter encoding acceptance.

### `c2pnb208w1-named.pem`
- **Purpose / integration:** Named-only valid fixture for `c2pnb208w1`.
- **Symbols/config/deps/risks/study:** `EC PARAMETERS` with OID-only DER (`BggqhkjOPQMACg==`); dependency is object resolver path; risk is hidden breakage for curves without explicit sibling in this set.

### `c2pnb272w1-explicit.pem`
- **Purpose / integration:** Explicit fixture for `c2pnb272w1`, testing larger binary-field explicit parsing.
- **Symbols/config/deps/risks/study:** Rich DER ECParameters sequence; depends on big-integer/asn1 decode correctness; study note: helps catch length/size handling bugs.

### `c2pnb272w1-named.pem`
- **Purpose / integration:** Named fixture for `c2pnb272w1`.
- **Symbols/config/deps/risks/study:** OID-only DER (`BggqhkjOPQMAEA==`); depends on built-in curve metadata; risk is incorrect OID-to-curve binding.

### `c2pnb304w1-explicit.pem`
- **Purpose / integration:** Explicit fixture for `c2pnb304w1`, validating high-bit-length binary explicit parameter ingestion.
- **Symbols/config/deps/risks/study:** Full explicit domain values; dependencies include ASN.1 integer/octet parsing and EC group checks; risk is parser fragility with larger fields/cofactor values.

### `c2pnb304w1-named.pem`
- **Purpose / integration:** Named-form pair for `c2pnb304w1`.
- **Symbols/config/deps/risks/study:** OID DER (`BggqhkjOPQMAEQ==`); depends on OBJ lookup and curve table; study note: compare round-trip behavior with explicit file.

### `c2pnb368w1-explicit.pem`
- **Purpose / integration:** Explicit fixture for `c2pnb368w1`.
- **Symbols/config/deps/risks/study:** Full ASN.1 ECParameters over binary field; depends on large-parameter decode and EC validation; risk is uncommon curve support drift.

### `c2pnb368w1-named.pem`
- **Purpose / integration:** Named fixture for `c2pnb368w1`.
- **Symbols/config/deps/risks/study:** OID-only DER (`BggqhkjOPQMAEw==`); dependency on curve registry; study note: confirms named acceptance for high-degree binary curve.

### `c2tnb191v1-explicit.pem`
- **Purpose / integration:** Explicit fixture for trinomial-basis binary curve `c2tnb191v1`.
- **Symbols/config/deps/risks/study:** Explicit polynomial basis parameters encoded; depends on explicit-field representation support; risk is niche-basis parsing regressions.

### `c2tnb191v1-named.pem`
- **Purpose / integration:** Named companion for `c2tnb191v1`.
- **Symbols/config/deps/risks/study:** OID DER (`BggqhkjOPQMABQ==`); depends on OID mapping; useful for named/explicit parity testing.

### `c2tnb191v2-explicit.pem`
- **Purpose / integration:** Explicit fixture for `c2tnb191v2`.
- **Symbols/config/deps/risks/study:** Full domain parameters in DER; dependencies are ASN.1 decoder + EC group constructor; risk is insufficient validation of explicit subgroup/order values.

### `c2tnb191v2-named.pem`
- **Purpose / integration:** Named-form `c2tnb191v2` validity input.
- **Symbols/config/deps/risks/study:** OID-only (`BggqhkjOPQMABg==`); depends on built-in object IDs; study note: validates compact encoding path.

### `c2tnb191v3-explicit.pem`
- **Purpose / integration:** Explicit fixture for `c2tnb191v3`.
- **Symbols/config/deps/risks/study:** Includes all EC domain components; depends on decoder and point/order checks; risk: explicit-parameter attack surface is broader than named curves.

### `c2tnb191v3-named.pem`
- **Purpose / integration:** Named fixture for `c2tnb191v3`.
- **Symbols/config/deps/risks/study:** OID-only DER (`BggqhkjOPQMABw==`); dependency on OID catalog; study note: ensures legacy X9.62 curve aliases remain wired.

### `c2tnb239v1-explicit.pem`
- **Purpose / integration:** Explicit fixture for `c2tnb239v1`.
- **Symbols/config/deps/risks/study:** DER ECParameters with larger field and subgroup values; depends on robust ASN.1 length/value parsing; risk includes parser integer-boundary issues.

### `c2tnb239v1-named.pem`
- **Purpose / integration:** Named counterpart for `c2tnb239v1`.
- **Symbols/config/deps/risks/study:** OID-only DER (`BggqhkjOPQMACw==`); depends on object resolver; study note: cross-check with explicit pair for canonical equivalence.

### `c2tnb239v2-explicit.pem`
- **Purpose / integration:** Explicit fixture for `c2tnb239v2`.
- **Symbols/config/deps/risks/study:** Full explicit domain form; dependency on EC explicit parser; risk is under-tested code paths for older curves.

### `c2tnb239v2-named.pem`
- **Purpose / integration:** Named-form `c2tnb239v2` valid input.
- **Symbols/config/deps/risks/study:** OID DER (`BggqhkjOPQMADA==`); depends on curve table; study note: minimal OID payload validates lightweight parse path.

### `c2tnb239v3-explicit.pem`
- **Purpose / integration:** Explicit fixture for `c2tnb239v3`.
- **Symbols/config/deps/risks/study:** Encodes complete domain set; dependencies include EC group/point validation; risk around acceptance of odd explicit parameters if checks regress.

### `c2tnb239v3-named.pem`
- **Purpose / integration:** Named fixture for `c2tnb239v3`.
- **Symbols/config/deps/risks/study:** OID-only DER (`BggqhkjOPQMADQ==`); depends on OID registry path; study note: verifies parser behavior consistency across v1/v2/v3 variants.

### `c2tnb359v1-explicit.pem`
- **Purpose / integration:** Explicit fixture for `c2tnb359v1`.
- **Symbols/config/deps/risks/study:** Large explicit binary EC parameters; depends on big-value ASN.1 handling and validation logic; risk is parser complexity with long blobs.

### `c2tnb359v1-named.pem`
- **Purpose / integration:** Named-form curve fixture for `c2tnb359v1`.
- **Symbols/config/deps/risks/study:** OID DER (`BggqhkjOPQMAEg==`); dependency on built-in NIDs; study note: confirms named encoding remains available for uncommon curve.

### `c2tnb431r1-explicit.pem`
- **Purpose / integration:** Explicit fixture for very large binary curve `c2tnb431r1`.
- **Symbols/config/deps/risks/study:** Highest-size explicit blob in this subset; depends on memory-safe parsing and large-number handling; risk focus is length parsing and computational overhead paths.

### `c2tnb431r1-named.pem`
- **Purpose / integration:** Named companion for `c2tnb431r1`.
- **Symbols/config/deps/risks/study:** OID-only DER (`BggqhkjOPQMAFA==`); depends on OBJ resolver; study note: useful baseline when explicit parsing is disabled/restricted.

### `prime192v1-explicit.pem`
- **Purpose / integration:** Explicit fixture for prime-field curve `prime192v1` (aka NIST P-192 lineage), validating prime-field explicit decoding.
- **Symbols/config/deps/risks/study:** DER carries prime `p`, coefficients, generator, order, cofactor; depends on prime-field EC parser; risk: 192-bit curve now legacy-strength.

### `prime192v1-named.pem`
- **Purpose / integration:** Named fixture for `prime192v1`.
- **Symbols/config/deps/risks/study:** OID-only (`BggqhkjOPQMBAQ==`); depends on X9.62 prime OID mapping; study note: compare with explicit to test conversion/canonicalization.

### `prime192v2-explicit.pem`
- **Purpose / integration:** Explicit fixture for `prime192v2`.
- **Symbols/config/deps/risks/study:** Full prime-field ECParameters sequence; dependencies include ASN.1 integer decoding; risk is outdated-curve acceptance policy differences across builds/providers.

### `prime192v2-named.pem`
- **Purpose / integration:** Named-form valid input for `prime192v2`.
- **Symbols/config/deps/risks/study:** OID DER (`BggqhkjOPQMBAg==`); dependency on object table; study note: ensures all v1/v2/v3 OIDs stay registered.

### `prime192v3-explicit.pem`
- **Purpose / integration:** Explicit fixture for `prime192v3`.
- **Symbols/config/deps/risks/study:** Prime-field explicit domain tuple encoded; depends on EC group construction checks; risk: explicit parsing can bypass expected named-curve policies if not normalized.

### `prime192v3-named.pem`
- **Purpose / integration:** Named fixture for `prime192v3`.
- **Symbols/config/deps/risks/study:** OID-only DER (`BggqhkjOPQMBAw==`); depends on OID-to-NID resolution; study note: tiny payload tests minimum valid PEM case.

### `prime239v1-explicit.pem`
- **Purpose / integration:** Explicit fixture for `prime239v1`.
- **Symbols/config/deps/risks/study:** Full explicit prime-field parameters; dependencies include bignum parsing and EC validity routines; risk: medium-size explicit values stress parser boundaries.

### `prime239v1-named.pem`
- **Purpose / integration:** Named counterpart for `prime239v1`.
- **Symbols/config/deps/risks/study:** OID-only DER (`BggqhkjOPQMBBA==`); depends on curve registry; study note: named form is interoperability baseline vs explicit form.

### `prime239v2-explicit.pem`
- **Purpose / integration:** Explicit fixture for `prime239v2`.
- **Symbols/config/deps/risks/study:** Complete explicit ECParameters for variant v2; depends on strict DER and EC checks; risk: low-usage curves may get less runtime coverage outside tests.

### `prime239v2-named.pem`
- **Purpose / integration:** Named fixture for `prime239v2`.
- **Symbols/config/deps/risks/study:** OID DER (`BggqhkjOPQMBBQ==`); dependencies on OBJ lookup; study note: validates compact encoding acceptance.

### `prime239v3-explicit.pem`
- **Purpose / integration:** Explicit fixture for `prime239v3`.
- **Symbols/config/deps/risks/study:** Full prime-field domain encoding; depends on parser/group integrity validation; risk is acceptance of explicit params in contexts expecting named-only curves.

### `prime239v3-named.pem`
- **Purpose / integration:** Named fixture for `prime239v3`.
- **Symbols/config/deps/risks/study:** OID-only DER (`BggqhkjOPQMBBg==`); depends on OID catalog; study note: ensures all prime239 variants resolve correctly.

### `prime256v1-explicit.pem`
- **Purpose / integration:** Explicit fixture for `prime256v1` (widely used P-256), critical for mainstream prime-field explicit parsing.
- **Symbols/config/deps/risks/study:** Contains full P-256 domain parameters; depends on EC parser and commonly used crypto paths; risk: explicit acceptance policy/security hardening should not break valid legacy inputs.

### `prime256v1-named.pem`
- **Purpose / integration:** Named-form fixture for `prime256v1` (core interoperability case).
- **Symbols/config/deps/risks/study:** OID-only DER (`BggqhkjOPQMBBw==`); dependencies include NID mapping and provider curve availability; study note: primary sanity check for named-curve path.

### `secp112r1-explicit.pem`
- **Purpose / integration:** Explicit fixture for SEC curve `secp112r1`.
- **Symbols/config/deps/risks/study:** Prime-field explicit domain data; depends on explicit parser; risk: 112-bit security is obsolete, so runtime policies may reject for usage while parser still accepts syntax.

### `secp112r1-named.pem`
- **Purpose / integration:** Named fixture for `secp112r1`.
- **Symbols/config/deps/risks/study:** OID-only DER (`BgUrgQQABg==`); depends on SEC OID mapping; study note: useful for validating parser-vs-policy separation.

### `secp112r2-explicit.pem`
- **Purpose / integration:** Explicit fixture for `secp112r2`.
- **Symbols/config/deps/risks/study:** Full EC parameter sequence; depends on ASN.1 and EC checks; risk: ancient curves can be accidentally dropped from object tables.

### `secp112r2-named.pem`
- **Purpose / integration:** Named fixture for `secp112r2`.
- **Symbols/config/deps/risks/study:** OID-only DER (`BgUrgQQABw==`); dependency on curve registry; study note: minimal payload coverage for SEC-family named curves.

### `secp128r1-explicit.pem`
- **Purpose / integration:** Explicit fixture for `secp128r1`.
- **Symbols/config/deps/risks/study:** Prime-field explicit parameters encoded; depends on explicit parser path; risk: low-security legacy curve handling regressions.

### `secp128r1-named.pem`
- **Purpose / integration:** Named-form fixture for `secp128r1`.
- **Symbols/config/deps/risks/study:** OID-only DER (`BgUrgQQAHA==`); depends on SEC OID map; study note: verifies curve identifier decoding independent of explicit values.

### `secp128r2-explicit.pem`
- **Purpose / integration:** Explicit fixture for `secp128r2`.
- **Symbols/config/deps/risks/study:** Full domain tuple in DER; dependencies include bignum parse and EC group build; risk: explicit parsing complexity vs limited real-world use.

### `secp128r2-named.pem`
- **Purpose / integration:** Named fixture for `secp128r2`.
- **Symbols/config/deps/risks/study:** OID-only DER (`BgUrgQQAHQ==`); depends on OBJ lookup; study note: complements explicit sibling for parity tests.

### `secp160k1-named.pem`
- **Purpose / integration:** Named-only fixture for `secp160k1`.
- **Symbols/config/deps/risks/study:** OID-only DER (`BgUrgQQACQ==`); depends on SEC Koblitz curve registration; risk: no explicit mate here, so explicit parser coverage comes from other files.

### `secp160r1-explicit.pem`
- **Purpose / integration:** Explicit fixture for `secp160r1`.
- **Symbols/config/deps/risks/study:** Prime-field explicit ECParameters included; depends on explicit decode and field arithmetic setup; risk is legacy-strength curve acceptance in strict policy modes.

### `secp160r1-named.pem`
- **Purpose / integration:** Named counterpart for `secp160r1`.
- **Symbols/config/deps/risks/study:** OID DER (`BgUrgQQACA==`); depends on OID table; study note: named path should remain stable even if usage discouraged.

### `secp160r2-explicit.pem`
- **Purpose / integration:** Explicit fixture for `secp160r2`.
- **Symbols/config/deps/risks/study:** Full DER domain params; dependencies include parser and curve validation; risk: edge-case explicit handling for small primes.

### `secp160r2-named.pem`
- **Purpose / integration:** Named fixture for `secp160r2`.
- **Symbols/config/deps/risks/study:** OID-only DER (`BgUrgQQAHg==`); dependency on SEC curve registry; study note: confirms OID parsing for r2 variant.

### `secp192k1-named.pem`
- **Purpose / integration:** Named-only fixture for `secp192k1`.
- **Symbols/config/deps/risks/study:** OID-only DER (`BgUrgQQAHw==`); depends on Koblitz curve OID resolution; risk: curve may be disabled by policy but should still parse in validity tests.

### `secp224k1-named.pem`
- **Purpose / integration:** Named-only fixture for `secp224k1`.
- **Symbols/config/deps/risks/study:** OID DER (`BgUrgQQAIA==`); depends on SEC/NID table; study note: ensures coverage of less common Koblitz prime curves.

### `secp224r1-explicit.pem`
- **Purpose / integration:** Explicit fixture for `secp224r1` (NIST P-224 class), validating explicit form for moderately common curve.
- **Symbols/config/deps/risks/study:** DER contains full prime-field domain parameters; dependencies: ASN.1 EC parser and group validation; risk: explicit vs named policy mismatch.

### `secp224r1-named.pem`
- **Purpose / integration:** Named counterpart for `secp224r1`.
- **Symbols/config/deps/risks/study:** OID-only DER (`BgUrgQQAIQ==`); depends on OID mapping; study note: often used as control when checking conversion from explicit to named.

### `secp256k1-named.pem`
- **Purpose / integration:** Named-only fixture for `secp256k1`.
- **Symbols/config/deps/risks/study:** OID-only DER (`BgUrgQQACg==`); depends on SEC registry and provider exposure; risk: policy/runtime differences (enabled/disabled) can affect downstream tests beyond parser validity.

### `secp384r1-explicit.pem`
- **Purpose / integration:** Explicit fixture for `secp384r1` (NIST P-384), a high-value mainstream explicit parsing case.
- **Symbols/config/deps/risks/study:** Large prime-field explicit domain block; depends on robust large-bignum DER handling and EC checks; risk: parser bugs with big parameter sizes.

### `secp384r1-named.pem`
- **Purpose / integration:** Named fixture for `secp384r1`.
- **Symbols/config/deps/risks/study:** OID-only DER (`BgUrgQQAIg==`); depends on curve object resolution; study note: baseline for widely deployed named-curve behavior.

### `secp521r1-named.pem`
- **Purpose / integration:** Named-only fixture for `secp521r1` (P-521), ensuring OID parsing for largest common prime curve.
- **Symbols/config/deps/risks/study:** OID-only DER (`BgUrgQQAIw==`); dependency on P-521 registration; risk: high-bit-size curves stress downstream keygen/sign code, though this file tests params parsing only.

### `sect113r1-named.pem`
- **Purpose / integration:** Named fixture for binary SEC curve `sect113r1`.
- **Symbols/config/deps/risks/study:** OID-only DER (`BgUrgQQABA==`); depends on binary-curve OID map; study note: parser must support SEC binary families even when seldom used.

### `sect113r2-named.pem`
- **Purpose / integration:** Named fixture for `sect113r2`.
- **Symbols/config/deps/risks/study:** OID-only DER (`BgUrgQQABQ==`); dependency on OBJ lookup; risk: obsolete-strength binary curve kept mainly for compatibility coverage.

### `sect131r1-explicit.pem`
- **Purpose / integration:** Explicit fixture for binary curve `sect131r1`.
- **Symbols/config/deps/risks/study:** Explicit polynomial-basis parameters encoded; depends on explicit binary-field parsing and validation; risk: niche codepath correctness.

### `sect131r1-named.pem`
- **Purpose / integration:** Named counterpart for `sect131r1`.
- **Symbols/config/deps/risks/study:** OID-only DER (`BgUrgQQAFg==`); depends on SEC binary curve mapping; study note: named vs explicit parity point.

### `sect131r2-explicit.pem`
- **Purpose / integration:** Explicit fixture for `sect131r2`.
- **Symbols/config/deps/risks/study:** Full DER ECParameters for binary field; dependencies include parser and EC_GROUP construction; risk: explicit parameter validation regressions.

### `sect131r2-named.pem`
- **Purpose / integration:** Named fixture for `sect131r2`.
- **Symbols/config/deps/risks/study:** OID-only DER (`BgUrgQQAFw==`); dependency on object table; study note: compact encoded valid case.

### `sect163k1-named.pem`
- **Purpose / integration:** Named fixture for `sect163k1` (binary Koblitz).
- **Symbols/config/deps/risks/study:** OID-only DER (`BgUrgQQAAQ==`); depends on Koblitz binary curve registration; risk: provider policy may differ from parser acceptance.

### `sect163r1-explicit.pem`
- **Purpose / integration:** Explicit fixture for `sect163r1`.
- **Symbols/config/deps/risks/study:** Explicit binary-field domain parameters; depends on parser handling of polynomial basis and point/order; risk: rare explicit binary cases can hide defects.

### `sect163r1-named.pem`
- **Purpose / integration:** Named fixture for `sect163r1`.
- **Symbols/config/deps/risks/study:** OID-only DER (`BgUrgQQAAg==`); depends on SEC object IDs; study note: used with explicit sibling to check equivalence.

### `sect163r2-named.pem`
- **Purpose / integration:** Named-only fixture for `sect163r2`.
- **Symbols/config/deps/risks/study:** OID-only DER (`BgUrgQQADw==`); depends on curve lookup tables; risk: no explicit mate in this subset.

### `sect193r1-named.pem`
- **Purpose / integration:** Named-only fixture for `sect193r1`.
- **Symbols/config/deps/risks/study:** OID-only DER (`BgUrgQQAGA==`); depends on binary SEC OID entries; study note: broadens coverage across less common binary sizes.

### `sect193r2-named.pem`
- **Purpose / integration:** Named-only fixture for `sect193r2`.
- **Symbols/config/deps/risks/study:** OID-only DER (`BgUrgQQAGQ==`); dependency on OBJ resolver; risk: seldom-used curve metadata can be accidentally pruned.

### `sect233k1-named.pem`
- **Purpose / integration:** Named-only fixture for `sect233k1`.
- **Symbols/config/deps/risks/study:** OID-only DER (`BgUrgQQAGg==`); depends on binary Koblitz OID mapping; study note: relevant to NIST K-233 legacy compatibility.

### `sect233r1-named.pem`
- **Purpose / integration:** Named-only fixture for `sect233r1`.
- **Symbols/config/deps/risks/study:** OID-only DER (`BgUrgQQAGw==`); depends on curve registry; risk: named-curve parser must still resolve both k/r variants correctly.

### `sect239k1-named.pem`
- **Purpose / integration:** Named-only fixture for `sect239k1`.
- **Symbols/config/deps/risks/study:** OID-only DER (`BgUrgQQAAw==`); dependency on SEC OID map; study note: keeps historical binary Koblitz coverage.

### `sect283k1-named.pem`
- **Purpose / integration:** Named-only fixture for `sect283k1`.
- **Symbols/config/deps/risks/study:** OID-only DER (`BgUrgQQAEA==`); depends on NID registration; risk: large binary curves may be less frequently exercised outside tests.

### `sect283r1-named.pem`
- **Purpose / integration:** Named-only fixture for `sect283r1`.
- **Symbols/config/deps/risks/study:** OID-only DER (`BgUrgQQAEQ==`); depends on curve object database; study note: paired family coverage with `sect283k1`.

### `sect409k1-named.pem`
- **Purpose / integration:** Named-only fixture for `sect409k1`.
- **Symbols/config/deps/risks/study:** OID-only DER (`BgUrgQQAJA==`); depends on support for large binary Koblitz IDs; risk area is long-identifier and policy compatibility.

### `sect409r1-named.pem`
- **Purpose / integration:** Named-only fixture for `sect409r1`.
- **Symbols/config/deps/risks/study:** OID-only DER (`BgUrgQQAJQ==`); depends on curve registry; study note: ensures both 409-bit k/r variants remain resolvable.

### `sect571k1-named.pem`
- **Purpose / integration:** Named-only fixture for `sect571k1`.
- **Symbols/config/deps/risks/study:** OID-only DER (`BgUrgQQAJg==`); depends on highest-size SEC binary OID handling; risk is low-runtime coverage outside tests.

### `sect571r1-named.pem`
- **Purpose / integration:** Named-only fixture for `sect571r1`.
- **Symbols/config/deps/risks/study:** OID-only DER (`BgUrgQQAJw==`); depends on curve table availability; study note: max-size binary named curve parser sanity case.

### `sm2-explicit.pem`
- **Purpose / integration:** Explicit fixture for SM2 curve parameters, testing SM2-specific parameter block handling.
- **Symbols/config/deps/risks/study:** Uses `SM2 PARAMETERS` PEM label (not `EC PARAMETERS`) with explicit prime-field domain values; depends on SM2 ASN.1 handling and EC parser interoperability; risk: label/type-specific parsing regressions.

### `sm2-named.pem`
- **Purpose / integration:** Named-form SM2 fixture for OID-based SM2 parameter recognition.
- **Symbols/config/deps/risks/study:** `SM2 PARAMETERS` with OID-only DER (`BggqgRzPVQGCLQ==`); depends on SM2 OID registration; study note: validates specialized header + named curve path.

### `wap-wsg-idm-ecid-wtls1-named.pem`
- **Purpose / integration:** Named-only WTLS curve fixture (`wtls1`) for legacy WAP OID namespace parsing.
- **Symbols/config/deps/risks/study:** OID-only DER (`BgVnKwEEAQ==`); depends on non-SEC/non-X9.62 OID table entries; risk: old WTLS IDs are easy to break during cleanup.

### `wap-wsg-idm-ecid-wtls10-named.pem`
- **Purpose / integration:** Named WTLS `wtls10` parser-validity fixture.
- **Symbols/config/deps/risks/study:** OID-only DER (`BgVnKwEECg==`); depends on WTLS object mappings; study note: broadens namespace coverage in ecparam tests.

### `wap-wsg-idm-ecid-wtls11-named.pem`
- **Purpose / integration:** Named WTLS `wtls11` fixture.
- **Symbols/config/deps/risks/study:** OID-only DER (`BgVnKwEECw==`); dependency on WAP/WTLS OID support; risk: these curves are legacy and may be disabled in stricter builds.

### `wap-wsg-idm-ecid-wtls12-explicit.pem`
- **Purpose / integration:** Explicit fixture for WTLS12 parameters (structurally close to secp224r1), verifying explicit parse in WTLS context.
- **Symbols/config/deps/risks/study:** Full EC domain parameters in DER under `EC PARAMETERS`; depends on explicit parser and WTLS mapping logic; study note: compare against `wtls12-named` for equivalence.

### `wap-wsg-idm-ecid-wtls12-named.pem`
- **Purpose / integration:** Named counterpart for `wtls12`.
- **Symbols/config/deps/risks/study:** OID-only DER (`BgVnKwEEDA==`); depends on WTLS OID registry; risk: curve aliasing confusion with SEC/NIST equivalents.

### `wap-wsg-idm-ecid-wtls3-named.pem`
- **Purpose / integration:** Named-only fixture for `wtls3`.
- **Symbols/config/deps/risks/study:** OID DER (`BgVnKwEEAw==`); depends on WTLS ID resolution; study note: ensures contiguous WTLS IDs decode correctly.

### `wap-wsg-idm-ecid-wtls4-named.pem`
- **Purpose / integration:** Named-only fixture for `wtls4`.
- **Symbols/config/deps/risks/study:** OID DER (`BgVnKwEEBA==`); dependency on legacy OID table; risk: rarely used namespace may lack ongoing runtime validation.

### `wap-wsg-idm-ecid-wtls5-named.pem`
- **Purpose / integration:** Named-only fixture for `wtls5`.
- **Symbols/config/deps/risks/study:** OID DER (`BgVnKwEEBQ==`); depends on WTLS object registry; study note: parser should treat as standard named EC parameters despite namespace.

### `wap-wsg-idm-ecid-wtls6-explicit.pem`
- **Purpose / integration:** Explicit fixture for `wtls6` (parameter-equivalent family to small SEC prime curves), covering explicit parsing for WTLS set.
- **Symbols/config/deps/risks/study:** Full explicit ECParameters; dependencies include explicit decode + curve validity checks; risk is legacy low-strength curve support and explicit parser hardening.

### `wap-wsg-idm-ecid-wtls6-named.pem`
- **Purpose / integration:** Named counterpart for `wtls6`.
- **Symbols/config/deps/risks/study:** OID-only DER (`BgVnKwEEBg==`); depends on WTLS OID mapping; study note: useful for named/explicit compatibility checks.

### `wap-wsg-idm-ecid-wtls7-explicit.pem`
- **Purpose / integration:** Explicit fixture for `wtls7`.
- **Symbols/config/deps/risks/study:** Full DER domain parameter encoding; depends on explicit parser path and EC checks; risk: mismatch between explicit values and named alias if validation regresses.

### `wap-wsg-idm-ecid-wtls7-named.pem`
- **Purpose / integration:** Named fixture for `wtls7`.
- **Symbols/config/deps/risks/study:** OID-only DER (`BgVnKwEEBw==`); depends on WTLS registry; study note: validates OID lookup for mid-range WTLS IDs.

### `wap-wsg-idm-ecid-wtls8-named.pem`
- **Purpose / integration:** Named-only fixture for `wtls8`.
- **Symbols/config/deps/risks/study:** OID DER (`BgVnKwEECA==`); dependency on WTLS object map; risk: named-curve list drift can remove legacy IDs unintentionally.

### `wap-wsg-idm-ecid-wtls9-named.pem`
- **Purpose / integration:** Named-only fixture for `wtls9`.
- **Symbols/config/deps/risks/study:** OID DER (`BgVnKwEECQ==`); depends on legacy WTLS OID support; study note: closes contiguous WTLS curve-id coverage in this manifest.

**Cross-file study notes (group-level):**
- This group is a validity corpus for EC/SM2 parameter parsing, with deliberate coverage of both `named_curve` (OID-only) and `explicit` encodings.
- Integration target is OpenSSL test recipe `15-test_ecparam_data`, likely exercised through `ecparam` read/check flows and ASN.1 decode paths.
- Main risks covered: legacy curve compatibility, object-ID mapping integrity, explicit-parameter parser safety, and policy-vs-parser behavior separation (syntactically valid does not imply cryptographically recommended).

