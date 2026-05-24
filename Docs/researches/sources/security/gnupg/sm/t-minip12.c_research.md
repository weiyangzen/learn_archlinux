# Research: sources/security/gnupg/sm/t-minip12.c

Source group: `group-026486-25994e27cb62`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/gnupg/sm/server.c`

**Purpose**
- Implements GPGSM Assuan server mode entrypoint (`gpgsm_server`) and command dispatch for S/MIME operations.
- Bridges IPC commands to crypto workflows (`gpgsm_encrypt`, `gpgsm_decrypt`, `gpgsm_sign`, `gpgsm_verify`, import/export/list/genkey/passwd).

**Important symbols/configuration**
- `struct server_local_s`: per-connection mutable state (recipient/signer lists, list modes, audit enablement, pinentry notify forwarding, output mode flags).
- Option plumbing via `option_handler`: controls session env (`DISPLAY`, `GPG_TTY`, etc.), trust/offline behavior, list output behavior, validation model, ephemeral keys, request origin, protection flags.
- Lifecycle hooks: `reset_notify`, `input_notify`, `output_notify` reset/derive encoding and fd state.
- Status channel split: `gpgsm_status2` sends either Assuan statuses (server mode) or `[GNUPG:]` lines (`no_server` mode), with duplicate-`FAILURE` suppression (`any_failure_printed`).

**Dependencies**
- Assuan (`assuan_*`) for command protocol and fd handling.
- GPGSM core ops (`gpgsm_*`), key/cert list utilities, audit subsystem, session environment helpers.
- Estream cookie writers (`data_line_cookie_*`) for Assuan D-line output.

**Integration role**
- Central control-plane file for `sm` module: parses client intent/options, opens IO streams, invokes operation-specific implementations (`sign.c`, `verify.c`, encrypt/decrypt/import/export modules), and normalizes cleanup.
- Enforces per-command state reset/teardown after most operations (close streams/fds, clear transient lists).

**Risks / sharp edges**
- Many runtime behavior switches come from string options; weak client-side validation can trigger subtle mode mismatches.
- `GETINFO cmd_has_option` is manually maintained (`command_has_option` only knows `IMPORT re-import`), so capability discovery can drift from actual command implementation.
- Detached verify/message fd handling relies on correct command sequencing (`INPUT`/`MESSAGE`/`OUTPUT`) and explicit cleanup.
- Trust/offline semantics combine global opts (`opt.*`) and per-session opts (`ctrl.*`), easy to misread in audits.

**Study notes**
- Good first file for protocol-level understanding: read `register_commands`, `option_handler`, then `cmd_*` wrappers.
- Track state transitions around `reset_notify` and per-command post-cleanup; this explains many user-facing “why did state reset?” behaviors.
- For output semantics, compare `list_to_output` vs D-line cookie mode and `EXPORT --data` override path.

---

### `sources/security/gnupg/sm/sign.c`

**Purpose**
- Implements CMS/S/MIME signing pipeline (`gpgsm_sign`) for embedded and detached signatures, including signer selection, digest selection, attribute handling, certificate embedding, and final encoding.

**Important symbols/configuration**
- Signer resolution: `get_default_signer`, `gpgsm_get_default_cert` (uses keydb + agent key availability).
- Hash/data helpers: `hash_data`, `hash_and_copy_data`.
- Attribute system: `add_attribute` parses user attributes (`OID:type:data`), `add_system_attribute` supports special internal attributes (currently `_signingCertificateV2`).
- Certificate chain embedding policy: `add_certificate_list` driven by `ctrl->include_certs` semantics (`-2` excludes root, negative means “as many as possible” with cap).
- Detached signature normalization: `write_detached_signature` rewrites BER NDEF structure to definite-length DER-like output for interoperability/trailing-zero handling scenarios.

**Dependencies**
- libksba CMS/DER APIs (`ksba_cms_*`, `ksba_der_*`, BER parsing helpers).
- libgcrypt digest/signature primitives and algorithm mapping.
- keydb and gpg-agent interaction for signer/key material and signing op execution.

**Integration role**
- Core signing engine called from server command `SIGN`; consumes `ctrl` flags set by server options (output armor/base64, attributes, compliance, include cert policy, input size hint).
- Emits status/audit events consumed by CLI/server UX and audit log retrieval (`GETAUDITLOG`).

**Risks / sharp edges**
- Digest fallback to SHA-1 for unsupported/unknown signer hash cases is compatibility-friendly but security-sensitive in modern contexts.
- Attribute parsing is strict and somewhat low-level; malformed user-specified attributes fail late in signing flow.
- Detached signature rewriting assumes expected CMS structure; nonconforming blobs can fail with `GPG_ERR_INV_CMS_OBJ`.
- Multi-signer hashing/signing path is intricate; changes risk cross-signer hash state bugs.

**Study notes**
- Read `gpgsm_sign` top-down once, then re-read the `KSBA_SR_*` state machine loop; that loop is the core.
- Map option influence from `server.c` (`create_pem`, `create_base64`, `attributes`, `include_certs`) into branches here.
- Audit/compliance checks are interleaved early (RNG/digest/pk checks) and should be traced before debugging signing failures.

---

### `sources/security/gnupg/sm/t-minip12.c`

**Purpose**
- Standalone test driver for `minip12` PKCS#12 parser functionality, supporting regression tests, ad-hoc parsing, and BER octet-string “cram” transformation mode.

**Important symbols/configuration**
- Main test paths: `one_file` (manual parse), `run_tests_from_file` + `run_one_test` (descriptor-driven regression).
- Result comparison strategy: certificate SHA-1 list via callbacks (`cert_collect_cb`) and hashed textual MPI dump for key material (`resulthash`).
- Extra test discovery from `~/.gnupg-autogen.rc` (`GNUPG_EXTRA_TESTS_DIR`), unless `--no-extra`.
- `--cram` mode (`cram_file`) rewrites constructed indefinite-length octet strings into primitive definite-length encoding for diagnostics/transforms.

**Dependencies**
- `minip12.h` parser API (`p12_parse`, `p12_parse_free_kparms`, `p12_set_verbosity`).
- Common utility/membuf/tlv parsing helpers.
- libgcrypt hash/MPI formatting utilities.

**Integration role**
- Not runtime product logic; supports parser correctness/regression testing in `sm` component.
- Descriptor file format (`Description-p12`) enables reproducible expected-output validation.

**Risks / sharp edges**
- Uses SHA-1 for expected-hash comparison artifacts; acceptable for fixture matching but not cryptographic trust.
- Test key-result hashing relies on serialized textual MPI format; format drift could break tests without parser regressions.
- `cram_file` performs low-level BER assumptions and exits on many parse anomalies; intended for debugging, not robust conversion tooling.

**Study notes**
- Useful for understanding parser output contracts: inspect `run_one_test` expected cert/key handling.
- `cram_file` is a practical reference for BER walking with `parse_ber_header`.

---

### `sources/security/gnupg/sm/verify.c`

**Purpose**
- Implements CMS signature verification flow (`gpgsm_verify`) for detached and embedded signatures, including data hashing, signer cert lookup, signature cryptographic check, chain validation, compliance checks, and status/audit output.

**Important symbols/configuration**
- Parsing/stream setup via KSBA reader/writer with mode flags from `ctrl` (`is_pem`, `is_base64`, `autodetect_encoding`, output encoding flags).
- Hash handling: enables digest algorithms discovered from CMS; supports `opt.extra_digest_algo`.
- Signer processing loop: issuer/serial extraction, signed-attribute checks (content-type + messageDigest), signature verification (`gpgsm_check_cms_signature`), key usage and chain validation.
- Assertion features: `check_assert_signer_list` handles `--assert-signer` against fingerprints or files; updates global assertion state.
- Compliance and trust signaling: DE-VS handling, `STATUS_*` emissions (`GOODSIG`, `BADSIG`, `VALIDSIG`, trust statuses, compliance status).

**Dependencies**
- libksba CMS parse APIs, libgcrypt hashing/sexp, keydb cert storage/search, chain validation utilities, compliance policy helpers.
- Audit subsystem for detailed verification trail.

**Integration role**
- Main verification engine called by server `VERIFY`; depends on optional `MESSAGE` fd for detached data.
- Emits user-visible status lines used by frontends/scripts and informs policy gates (`require_compliance`, assert flags).

**Risks / sharp edges**
- Complex mixed-path logic for detached vs embedded signatures; caller-supplied detached hint (`data_fp != NULL`) influences parser setup.
- Accepts “certs-only” messages in specific detached/no-data case; behavior is intentional but easy to misinterpret.
- Multiple policy layers (crypto validity, key usage, chain trust, compliance mode) can produce non-obvious final outcomes.
- Global/assertion side effects (`assert_signer_true`, `assert_validsig_true`) require attention in multi-operation process contexts.

**Study notes**
- Best read in phases: parse state machine (`KSBA_SR_*`), signer loop, then trust/compliance/reporting.
- Compare messageDigest/signed-attrs validation here with signature construction in `sign.c` for end-to-end consistency.
- For troubleshooting, focus on where `STATUS_ERROR verify.*` and `AUDIT_SIG_STATUS` are set; those branches encode failure taxonomy.

