# Research: sources/security/gnupg/sm/certreqgen-ui.c

Source group: `group-026483-f74060502796`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/gnupg/sm/certchain.c`

- **Purpose:** Core X.509 chain builder/validator for `gpgsm`, including issuer discovery, trust-anchor handling, validity/policy checks, revocation checks, and validation-model switching (shell/chain/STEED).
- **Important symbols/config:**
  - `gpgsm_validate_chain`, `do_validate_chain`, `gpgsm_walk_cert_chain`, `gpgsm_is_root_cert`.
  - Issuer lookup helpers: `find_up`, `find_up_dirmngr`, `find_up_external`, `find_up_via_auth_info_access`, `find_up_search_by_keyid`.
  - Validation helpers: `unknown_criticals`, `allowed_ca`, `check_cert_policy`, `check_validity_period`, `check_validity_period_cm`, `is_cert_still_valid`.
  - Flags: `VALIDATE_FLAG_*`, `COMPAT_NO_CHAIN_CACHE`, `opt.auto_issuer_key_retrieve`, `opt.no_crl_check`, `opt.no_policy_check`, `ctrl->offline`.
- **Dependencies:** heavy coupling to `keydb` (including ephemeral DB and cert flags), `dirmngr` lookups/validity API, `gpg-agent` trust decisions (`gpgsm_agent_istrusted`, marktrusted), libksba cert parsing, libgcrypt fingerprints.
- **Integration role:** trust decision engine used by cert selection/verification flows; feeds audit logs, sets cached per-cert metadata (`is_qualified`, `is_de_vs`), and normalizes chain cert persistence (clearing ephemeral flags).
- **Risks/edge cases:**
  - Complex fallback graph for issuer retrieval can be hard to reason about and test.
  - Global/static session state (`marktrusted_info`, `no_dirmngr`, policy-file cache flag) may complicate long-lived process behavior.
  - Subtle logic around expired reissued CA certs and “find next issuer” retry may still miss unusual PKI layouts.
  - Policy-file parser is strict and line-length bounded; malformed config can hard-fail validation.
- **Study notes:** Focus on `do_validate_chain` loop + `find_up` path order first; then map how `rootca_flags` changes behavior (`relax`, `chain_model`, qualified/de_vs flags).

---

### `sources/security/gnupg/sm/certcheck.c`

- **Purpose:** Cryptographic signature verification/signing primitives for X.509/CMS certificate signatures (not full trust validation).
- **Important symbols/config:**
  - `gpgsm_check_cert_sig` verifies cert signature with issuer cert.
  - `gpgsm_check_cms_signature` and `gpgsm_create_cms_signature` for CMS.
  - `extract_pss_params` enforces RSA-PSS safety policy (allowed hashes + salt-length match).
  - `do_encode_md` builds PKCS#1/DSA-style encoded hash frames.
- **Dependencies:** libgcrypt S-expressions/PK verify APIs, libksba getters for sig/public key/tbs hash, agent signing API (`gpgsm_agent_pksign`).
- **Integration role:** called by chain validation (`certchain.c`) and CMS verification code; provides algorithm/OID bridging and compatibility paths (PSS, Ed25519/Ed448, ECDSA OID mapping).
- **Risks/edge cases:**
  - Manual OID mapping must stay aligned with libgcrypt capabilities.
  - EdDSA fallback that derives pubkey from SKI is heuristic and explicitly noted as limited.
  - Any mismatch between `extract_pss_params` policy and upstream standards/compliance expectations can reject otherwise valid signatures.
- **Study notes:** Read `gpgsm_check_cert_sig` top-to-bottom; it is the best single path to understand algorithm handling decisions.

---

### `sources/security/gnupg/sm/certdump.c`

- **Purpose:** Certificate/name/serial formatting and debug dump utilities for logs, status messages, and pinentry prompts.
- **Important symbols/config:**
  - Serial helpers: `gpgsm_get_serial`, `gpgsm_print_serial`, `gpgsm_format_serial`.
  - DN rendering: `parse_dn`, `print_dn_parts`, `gpgsm_es_print_name2`, `gpgsm_format_name2`.
  - Cert/debug output: `gpgsm_dump_cert`, `gpgsm_cert_log_name`, `gpgsm_fpr_and_name_for_status`, `gpgsm_format_keydesc`.
- **Dependencies:** libksba for cert fields, libgcrypt for S-expression pretty printing and MPI decimal conversion, estream/membuf/i18n helpers.
- **Integration role:** shared presentation layer used across validation, signing, and UI flows for human-readable diagnostics and status protocol output.
- **Risks/edge cases:**
  - Custom DN parser is intentionally non-validating and RFC2253-limited.
  - Formatting helpers assume well-formed S-expressions; malformed inputs fall back to error strings or `BUG()` in some paths.
- **Study notes:** If investigating user-visible cert text differences, start with `gpgsm_es_print_name2` and `print_dn_parts` ordering.

---

### `sources/security/gnupg/sm/certlist.c`

- **Purpose:** Certificate selection and filtering logic (usage suitability, ambiguity handling, and validated list construction).
- **Important symbols/config:**
  - `cert_usage_p` plus wrappers (`gpgsm_cert_use_*_p`) enforce keyUsage/extKeyUsage policy.
  - `gpgsm_add_to_certlist` resolves user specifiers, filters candidates, handles duplicates/ambiguity, optional secret-key presence, and calls `gpgsm_validate_chain`.
  - `gpgsm_find_cert` lightweight single-cert lookup with optional SKI filter and ambiguity policy.
  - `gpgsm_cert_has_well_known_private_key` extension check for special trust behavior.
- **Dependencies:** keydb search APIs, chain validation (`check_validity_period_cm`, `gpgsm_validate_chain`), agent key-presence checks, ksba usage extension parsing.
- **Integration role:** front door from user/config identifiers into concrete cert objects for signing/encryption/verification operations.
- **Risks/edge cases:**
  - Ambiguity-resolution logic is complex and context-sensitive (usage + validity + identical-image handling).
  - Usage filtering combines keyUsage and critical extKeyUsage in a nontrivial mask path; misconfiguration can produce surprising “wrong usage” errors.
- **Study notes:** Trace `gpgsm_add_to_certlist` with a multi-cert same-subject scenario to understand fallback behavior.

---

### `sources/security/gnupg/sm/certreqgen-ui.c`

- **Purpose:** Interactive TTY wizard for generating CSR/self-signed cert parameter blocks and invoking `gpgsm_genkey`.
- **Important symbols/config:**
  - `gpgsm_gencertreq_tty` main flow (key source selection, usage, DN/SAN input, optional self-sign).
  - Helpers: `ask_mb_lines`, `store_key_value_lf`, `store_mb_lines`, `check_keygrip`.
- **Dependencies:** tty I/O helpers, gpg-agent card/key APIs, `gpgsm_genkey` backend, membuf assembly.
- **Integration role:** usability layer over unattended parameter format handled in `certreqgen.c`.
- **Risks/edge cases:**
  - Input validation is basic; many semantic checks are deferred to backend parsing.
  - “Extensions” input is appended through the URI buffer object (works by prefixing lines but is easy to misread/maintain).
  - Interactive flow loops can be long and stateful; error recovery returns to earlier prompts.
- **Study notes:** Treat this as a thin frontend; authoritative validation and encoding rules live in `certreqgen.c`.

---

### `sources/security/gnupg/sm/certreqgen.c`

- **Purpose:** Parser and executor for unattended cert/CSR generation parameter files; key creation/retrieval; CSR or certificate assembly and signing.
- **Important symbols/config:**
  - Parameter model: `enum para_name`, linked list `para_data_s`, parser `read_parameters`.
  - Validation/dispatch: `proc_parameters` (checks algorithms, sizes, DN/email/date/extension syntax, key source).
  - Builder/signer: `create_request` (subjects/SANs, keyUsage/basicConstraints/custom extensions, AKI/SKI, serial/validity, signature).
  - Entry point: `gpgsm_genkey`.
- **Dependencies:** libksba certreq builder/writer, libgcrypt hashing/S-expressions, gpg-agent/scdaemon for key generation/signing, ksba I/O wrappers for PEM/base64 output.
- **Integration role:** primary backend for both CLI unattended mode and TTY UI mode; produces final CSR/cert artifacts.
- **Risks/edge cases:**
  - Manual DER construction for several extensions (AKI/SKI/keyUsage) is fragile if requirements evolve.
  - ECC/EdDSA default AKI/SKI derivation has algorithm assumptions and length limits.
  - Signing key/public key algorithm mismatch paths are partially handled and noted with FIXMEs.
- **Study notes:** Start with `read_parameters` → `proc_parameters` → `create_request`; this gives full lifecycle from text config to signed object.

