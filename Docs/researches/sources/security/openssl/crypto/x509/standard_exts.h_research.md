# Research: sources/security/openssl/crypto/x509/standard_exts.h

Source group: `group-026939-66ab95b36871`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/openssl/crypto/x509/build.info`
- **Purpose:** Build manifest wiring X.509 core, lookup backends, policy engine, and many V3 extension handlers into `libcrypto`.
- **Important symbols/config:** `LIBS=../../libcrypto`; `SOURCE[...]` long file list; conditional `x509type.c` under `!$disabled{'deprecated-3.0'}`.
- **Dependencies/integration:** Central integration point for this directory; determines which features compile into X.509 processing.
- **Risks:** Ordering/omission mistakes can cause missing extension handlers or unresolved symbols at link time.
- **Study notes:** Map each `v3_*`, `pcy_*`, and `by_*` file here to runtime behavior in lookup/verification flows.

### `sources/security/openssl/crypto/x509/by_dir.c`
- **Purpose:** `X509_LOOKUP` method that loads certs/CRLs from hashed filenames in directories.
- **Important symbols/config:** `BY_DIR`, `BY_DIR_ENTRY`, `BY_DIR_HASH`; `X509_LOOKUP_hash_dir()`, `add_cert_dir()`, `get_cert_by_subject_ex()`.
- **Dependencies/integration:** Uses `X509_NAME_hash_ex()`, `X509_load_cert_file_ex()`, `X509_load_crl_file()`, store object cache/hashtable, thread locks.
- **Risks:** Filename probing loop can be expensive on large dirs; CRL suffix cache correctness depends on locking/sorting discipline; pointer-copy into `ret` relies on store object lifetime.
- **Study notes:** Understand hashed filename convention (`%08lx.rN` for CRLs), and why CRL suffix memoization exists.

### `sources/security/openssl/crypto/x509/by_file.c`
- **Purpose:** File-based `X509_LOOKUP` control path and helper loaders for cert/CRL PEM/ASN.1 files.
- **Important symbols/config:** `X509_LOOKUP_file()`, `by_file_ctrl_ex()`, `X509_load_cert_file_ex()`, `X509_load_crl_file()`, `X509_load_cert_crl_file_ex()`.
- **Dependencies/integration:** Uses BIO/PEM/ASN.1 decoding and inserts into `X509_STORE`; supports libctx/propq aware loading.
- **Risks:** PEM loop error-mark logic is subtle; partial parse can reset `count` to 0 and surface failure; duplicate additions depend on store semantics.
- **Study notes:** Compare cert-only vs mixed cert+CRL loading paths and how `X509_FILETYPE_DEFAULT` resolves env/default locations.

### `sources/security/openssl/crypto/x509/by_store.c`
- **Purpose:** `X509_LOOKUP` backend for loading objects from generic `OSSL_STORE` URIs.
- **Important symbols/config:** `CACHED_STORE`, `cache_objects()`, `by_store_ctrl_ex()`, `by_store_subject()`, `X509_LOOKUP_store()`.
- **Dependencies/integration:** Uses `OSSL_STORE_open_ex/find/load`, caches cert/CRL into `X509_STORE`, then resolves by subject from store cache.
- **Risks:** Criterion is best-effort optimization only; may over-cache many objects; recursive directory-like traversal depth-limited but still can be costly.
- **Study notes:** Key design: backend is cache-first; retrieval still happens through existing store object lookup APIs.

### `sources/security/openssl/crypto/x509/ext_dat.h`
- **Purpose:** Internal registry declarations for X509V3 extension method objects.
- **Important symbols/config:** Many `extern const X509V3_EXT_METHOD ossl_v3_*` declarations and `ossl_v3_name_cmp()`.
- **Dependencies/integration:** Consumed by extension tables (for lookup/dispatch) and extension implementation files.
- **Risks:** Declaration/definition mismatch breaks linker or extension availability.
- **Study notes:** Use this as index of implemented extension handlers in this subtree.

### `sources/security/openssl/crypto/x509/pcy_cache.c`
- **Purpose:** Builds and caches per-certificate policy metadata from policy-related extensions.
- **Important symbols/config:** `policy_cache_new()`, `policy_cache_create()`, `ossl_policy_cache_set()`, `EXFLAG_INVALID_POLICY`.
- **Dependencies/integration:** Parses `certificatePolicies`, `policyConstraints`, `policyMappings`, `inhibitAnyPolicy`; relies on `pcy_data`/`pcy_map`.
- **Risks:** Invalid/duplicate policy OIDs mark cert invalid; cache init concurrency relies on cert lock and lazy initialization path.
- **Study notes:** Track `any_skip`, `explicit_skip`, `map_skip` counters; they drive later tree evaluation.

### `sources/security/openssl/crypto/x509/pcy_data.c`
- **Purpose:** Allocation/free logic for `X509_POLICY_DATA`.
- **Important symbols/config:** `ossl_policy_data_new()`, `ossl_policy_data_free()`, `POLICY_DATA_FLAG_*`.
- **Dependencies/integration:** Used by cache/mapping/tree code to represent policy OIDs, qualifiers, expected-policy sets.
- **Risks:** Ownership transfer is explicit (`policy->policyid/qualifiers` nulled); wrong ownership handling would double-free/leak.
- **Study notes:** Distinguish cloned-ID path (`cid`) vs move-from-`POLICYINFO` path.

### `sources/security/openssl/crypto/x509/pcy_lib.c`
- **Purpose:** Public accessor APIs for policy tree/levels/nodes.
- **Important symbols/config:** `X509_policy_tree_get0_*`, `X509_policy_level_get0_node()`, `X509_policy_node_get0_*`.
- **Dependencies/integration:** Thin wrappers over internal structs from `pcy_local.h`.
- **Risks:** Callers must handle nullable returns and index bounds.
- **Study notes:** Good entry point for understanding externally visible policy API surface.

### `sources/security/openssl/crypto/x509/pcy_local.h`
- **Purpose:** Internal policy engine data structures, flags, and function prototypes.
- **Important symbols/config:** `X509_POLICY_DATA/CACHE/NODE/LEVEL/TREE`, `POLICY_DATA_FLAG_*`, `POLICY_FLAG_ANY_POLICY`.
- **Dependencies/integration:** Shared internal contract across all `pcy_*` implementation units.
- **Risks:** Structural changes are high-impact across cache/map/node/tree logic.
- **Study notes:** Read first before deep-diving `pcy_tree.c`; it defines invariants and ownership expectations.

### `sources/security/openssl/crypto/x509/pcy_map.c`
- **Purpose:** Applies `PolicyMappings` extension into cached policy data.
- **Important symbols/config:** `ossl_policy_cache_set_mapping()`, `POLICY_DATA_FLAG_MAPPED(_ANY)`, `expected_policy_set`.
- **Dependencies/integration:** Called during policy cache construction; mutates cache and consumes mapping objects.
- **Risks:** Mapping to/from `anyPolicy` is rejected; partial failures can mark policy invalid path downstream.
- **Study notes:** Important behavior: can synthesize mapped entries from `anyPolicy` qualifiers.

### `sources/security/openssl/crypto/x509/pcy_node.c`
- **Purpose:** Node container operations for policy tree build/match.
- **Important symbols/config:** `ossl_policy_level_add_node()`, `ossl_policy_level_find_node()`, `ossl_policy_node_match()`.
- **Dependencies/integration:** Used heavily by tree building/pruning in `pcy_tree.c`.
- **Risks:** Enforces `node_maximum` cap (CVE-2023-0464 mitigation); mapping-mode match semantics can surprise readers.
- **Study notes:** Understand difference between matching `valid_policy` and `expected_policy_set` under map inhibition flags.

### `sources/security/openssl/crypto/x509/pcy_tree.c`
- **Purpose:** Full RFC5280 policy tree init/evaluation/pruning and final policy set computation.
- **Important symbols/config:** `X509_policy_check()`, `tree_init()`, `tree_evaluate()`, `tree_prune()`, `OPENSSL_POLICY_TREE_NODES_MAX`.
- **Dependencies/integration:** Consumes per-cert policy caches, cert chain flags, user policy OIDs; returns final tree/explicit-policy result.
- **Risks:** Complex state machine and counters (`explicit_policy`, `any_skip`, `map_skip`); memory growth guarded by node cap; subtle correctness/security surface.
- **Study notes:** Follow flow: init cache -> init tree -> per-level link/prune -> authority set -> user set.

### `sources/security/openssl/crypto/x509/standard_exts.h`
- **Purpose:** Static ordered table of built-in extension methods for bsearch lookup.
- **Important symbols/config:** `standard_exts[]`, `STANDARD_EXTENSION_COUNT`; compile-time feature gates (`OPENSSL_NO_*`).
- **Dependencies/integration:** Extension resolution depends on this being sorted by `ext_nid`.
- **Risks:** Wrong order breaks lookup correctness; conditional compilation changes effective table content.
- **Study notes:** Cross-check with `ext_dat.h` declarations and implemented `ossl_v3_*` methods.

### `sources/security/openssl/crypto/x509/t_acert.c`
- **Purpose:** Human-readable printing of X.509 Attribute Certificates.
- **Important symbols/config:** `X509_ACERT_print_ex()`, `print_attribute()`, flag handling (`X509_FLAG_*`, `XN_FLAG_*`).
- **Dependencies/integration:** Uses ACERT getters and V3 extension printers.
- **Risks:** Handles mixed ASN.1 attribute value types; unsupported types only print fallback text.
- **Study notes:** Good reference for ACERT field layout and extension rendering behavior.

### `sources/security/openssl/crypto/x509/t_crl.c`
- **Purpose:** CRL pretty-printer APIs (`BIO` and `FILE*`).
- **Important symbols/config:** `X509_CRL_print_ex()`, revoked-entry loop, extension printing.
- **Dependencies/integration:** Used by CLI/tools and diagnostics.
- **Risks:** Mostly formatting path; assumes revocation stack integrity.
- **Study notes:** Compare output style/flags with cert and CSR printers.

### `sources/security/openssl/crypto/x509/t_req.c`
- **Purpose:** CSR (`X509_REQ`) pretty-printing with configurable field suppression.
- **Important symbols/config:** `X509_REQ_print_ex()`, attribute loop, requested extensions extraction.
- **Dependencies/integration:** Uses pubkey extraction, extension decode/print, signature print helpers.
- **Risks:** Attribute parsing has multi-value control flow with `goto`-style iteration; extension stack ownership handled locally.
- **Study notes:** Watch how extension attributes are skipped in generic attribute output and rendered separately.

### `sources/security/openssl/crypto/x509/t_x509.c`
- **Purpose:** Main cert pretty-printer plus verification-diagnostic helpers.
- **Important symbols/config:** `X509_print_ex()`, `X509_ocspid_print()`, `X509_STORE_CTX_print_verify_cb()`, `ossl_serial_number_print()`.
- **Dependencies/integration:** Central diagnostics path for verification failures; used by CLI/lib callers.
- **Risks:** Diagnostic callback assembles large memory BIO messages; refcount/ownership handling in detailed print helpers is delicate.
- **Study notes:** `X509_STORE_CTX_print_verify_cb()` is key for actionable verify error context.

### `sources/security/openssl/crypto/x509/v3_aaa.c`
- **Purpose:** ASN.1 model + printer for Allowed Attribute Assignments extension.
- **Important symbols/config:** `OSSL_ALLOWED_ATTRIBUTES_*` types, `ossl_v3_allowed_attribute_assignments`.
- **Dependencies/integration:** Registered as V3 extension method and rendered through `X509V3_EXT_print`.
- **Risks:** CHOICE/SET OF nesting is complex; malformed content can fail print paths.
- **Study notes:** Note explicit tagging comment on `holderDomain` due CHOICE embedding requirements.

### `sources/security/openssl/crypto/x509/v3_ac_tgt.c`
- **Purpose:** ASN.1 model + printer for Target Information-related AC extension structures.
- **Important symbols/config:** `OSSL_TARGETING_INFORMATION`, `OSSL_TARGET`, `OSSL_OBJECT_DIGEST_INFO`, `ossl_v3_targeting_information`.
- **Dependencies/integration:** Shares issuer-serial concepts with ACERT code; uses generic signature dump helpers.
- **Risks:** Deprecated sig-print path branches; multiple optional nested fields increase edge-case complexity.
- **Study notes:** Useful map of target name/group/cert choice semantics.

### `sources/security/openssl/crypto/x509/v3_addr.c`
- **Purpose:** RFC3779 IP address resources extension (parse, canonicalize, print, subset/path validation).
- **Important symbols/config:** `X509v3_addr_*` APIs, `v2i_IPAddrBlocks()`, canonicalization/sort comparators, path validation internals.
- **Dependencies/integration:** Compiled under `!OPENSSL_NO_RFC3779`; integrates with chain validation callbacks and cert cached `rfc3779_addr`.
- **Risks:** High-complexity resource math (ranges/prefixes/adjacency/inheritance); canonical-form checks are strict and security-relevant.
- **Study notes:** Read in layers: ASN.1 types -> parse/build helpers -> canonicalize -> subset -> path validation.

### `sources/security/openssl/crypto/x509/v3_admis.c`
- **Purpose:** Admission extension ASN.1 definitions, printer, and mutator/accessor helpers.
- **Important symbols/config:** `NAMING_AUTHORITY`, `PROFESSION_INFO`, `ADMISSIONS`, `ADMISSION_SYNTAX`, `ossl_v3_ext_admission`.
- **Dependencies/integration:** Extension method used by generic V3 printing/decoding; API helpers expose internal fields.
- **Risks:** Many `set0` mutators free previous members; callers must honor ownership transfer.
- **Study notes:** Focus on nested entries: admission authority -> profession infos -> OIDs/text blocks.

### `sources/security/openssl/crypto/x509/v3_admis.h`
- **Purpose:** Struct declarations for admission extension internals.
- **Important symbols/config:** `NamingAuthority_st`, `ProfessionInfo_st`, `Admissions_st`, `AdmissionSyntax_st`.
- **Dependencies/integration:** Shared layout contract with `v3_admis.c`.
- **Risks:** Header is structural ABI for internal code; incompatible changes ripple.
- **Study notes:** Minimal but useful when tracing accessor/setter behavior.

### `sources/security/openssl/crypto/x509/v3_akeya.c`
- **Purpose:** ASN.1 definition/constructors for `AUTHORITY_KEYID` type.
- **Important symbols/config:** `ASN1_SEQUENCE(AUTHORITY_KEYID)`, `IMPLEMENT_ASN1_FUNCTIONS(AUTHORITY_KEYID)`.
- **Dependencies/integration:** Type backing for AKID extension logic in `v3_akid.c`.
- **Risks:** Legacy foundational file; changes impact AKID encoding/decoding globally.
- **Study notes:** Separation of ASN.1 type definition from policy/config logic is intentional.

### `sources/security/openssl/crypto/x509/v3_akid.c`
- **Purpose:** AKID extension i2v/v2i conversion including issuer/keyid policy options.
- **Important symbols/config:** `ossl_v3_akey_id`, `v2i_AUTHORITY_KEYID()`, qualifiers `NEVER/NONSS/MAYBE/GOTTO`.
- **Dependencies/integration:** Depends on issuer cert context (`X509V3_CTX`), SKID extension, optional synthesized key hash.
- **Risks:** Option semantics (`always`, `nonss`) are subtle; self-issued/self-signed edge handling is security-sensitive.
- **Study notes:** Read comments around fallback keyid synthesis and same-issuer-but-not-self-signed case.

### `sources/security/openssl/crypto/x509/v3_asid.c`
- **Purpose:** RFC3779 AS Identifier extension (build/parse/canonicalize/subset/path validation).
- **Important symbols/config:** `X509v3_asid_*` APIs, `v2i_ASIdentifiers()`, canonicalization and inheritance checks.
- **Dependencies/integration:** Integrated into cert validation via `X509v3_asid_validate_path()`.
- **Risks:** Numeric range adjacency/merge logic uses BN/ASN1 conversions; inheritance and chain coverage rules are strict.
- **Study notes:** Parallel in design to `v3_addr.c`; compare both RFC3779 validators.

### `sources/security/openssl/crypto/x509/v3_attrdesc.c`
- **Purpose:** ASN.1 + printer for Attribute Descriptor extension.
- **Important symbols/config:** `OSSL_ATTRIBUTE_DESCRIPTOR`, `OSSL_PRIVILEGE_POLICY_ID`, `ossl_v3_attribute_descriptor`.
- **Dependencies/integration:** Uses helper printers (`ossl_print_attribute_value`, `ossl_bio_print_hex`, `GENERAL_NAMES` printer).
- **Risks:** Mix of textual and ASN.1-any fields can produce hard-to-validate payloads.
- **Study notes:** Numeric OID output is deliberate (not friendly names) for unambiguous diagnostics.

### `sources/security/openssl/crypto/x509/v3_attrmap.c`
- **Purpose:** ASN.1 + printer for Attribute Mappings extension (type and type+value mapping).
- **Important symbols/config:** `OSSL_ATTRIBUTE_MAPPING` CHOICE, `ossl_v3_attribute_mappings`.
- **Dependencies/integration:** Prints ATAV values via attribute-type-aware formatter.
- **Risks:** ASN1_ANY value mapping interpretation depends on OID context; malformed mappings may print poorly/fail.
- **Study notes:** Distinguish `OSSL_ATTR_MAP_TYPE` vs `OSSL_ATTR_MAP_VALUE` branches.

### `sources/security/openssl/crypto/x509/v3_audit_id.c`
- **Purpose:** Minimal extension method for audit identity as octet string.
- **Important symbols/config:** `ossl_v3_audit_identity` with `i2s/s2i_ASN1_OCTET_STRING`.
- **Dependencies/integration:** Simple registration into V3 extension framework.
- **Risks:** No custom validation beyond octet-string conversion.
- **Study notes:** Example of lightweight extension wrapper with generic converters.

### `sources/security/openssl/crypto/x509/v3_authattid.c`
- **Purpose:** ASN.1 + printer for Authority Attribute Identifier syntax.
- **Important symbols/config:** `OSSL_AUTHORITY_ATTRIBUTE_ID_SYNTAX`, `ossl_v3_authority_attribute_identifier`.
- **Dependencies/integration:** Reuses `OSSL_ISSUER_SERIAL` ASN.1 item from AC target support.
- **Risks:** Nested issuer serial/name/UID handling can fail print on malformed inputs.
- **Study notes:** Structurally similar printing patterns to `v3_ac_tgt.c`.

### `sources/security/openssl/crypto/x509/v3_battcons.c`
- **Purpose:** Basic Attribute Constraints extension parse/serialize.
- **Important symbols/config:** `OSSL_BASIC_ATTR_CONSTRAINTS`, `ossl_v3_battcons`, keys `authority` and `pathlen`.
- **Dependencies/integration:** Config-driven v2i/i2v path through X509V3 framework.
- **Risks:** Accepts only known option names; invalid names hard-fail.
- **Study notes:** Mirrors classic basic constraints style with different semantic field names.

### `sources/security/openssl/crypto/x509/v3_bcons.c`
- **Purpose:** Basic Constraints extension parse/serialize.
- **Important symbols/config:** `BASIC_CONSTRAINTS`, `ossl_v3_bcons`, keys `CA` and `pathlen`.
- **Dependencies/integration:** Core X.509 CA/path-length semantics in cert profiles and validation.
- **Risks:** Misconfiguration of `CA/pathlen` directly affects trust and chain-building behavior.
- **Study notes:** Compare with `v3_battcons.c` to see parallel extension plumbing patterns.

### `sources/security/openssl/crypto/x509/v3_bitst.c`
- **Purpose:** Bitstring extension handlers for Netscape cert type and key usage.
- **Important symbols/config:** `ns_cert_type_table`, `key_usage_type_table`, `ossl_v3_nscert`, `ossl_v3_key_usage`, `i2v/v2i_ASN1_BIT_STRING`.
- **Dependencies/integration:** Generic bit-name table mechanism under X509V3 extension framework.
- **Risks:** Alias bits (e.g., `nonRepudiation`/`contentCommitment`) require canonical handling to avoid duplicate output confusion.
- **Study notes:** Good reference for table-driven extension parsing/formatting pattern.

