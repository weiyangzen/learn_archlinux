# Research: sources/security/gnupg/tools/gpg-wks-client.w32-manifest.in

Source group: `group-026511-be2e0092eebe`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/security/gnupg/tools/gpg-pair-tool.c`
- **Purpose**: CLI implementing a 4-message pairing protocol (`COMMIT -> DHPART1 -> DHPART2 -> CONFIRM`) using Curve25519, SHA-256, and HMAC-SHA256, with local per-session state files.
- **Important symbols/config**:
  - Commands: `--initiate`, `--respond`, `--get`, `--cleanup`.
  - Message constants: `MSG_TYPE_*`, magic `"GPG-pa1"`, realm `REALM_STANDARD`.
  - State dir: `GNUPG_CACHE_DIR/state`, files `<sessionid>.pa1`.
  - Crypto helpers: `create_dh_keypair`, `compute_master_secret`, `kdf`, `hash_data`, `hmac_data`.
  - SAS flow: `display_sas`, optional `--sas` verification format `DDD-DDD-DDD`.
- **Dependencies**: GnuPG common libs (`util`, `name-value`, `status`, `sysutils`), libgcrypt (ECC/hash/MAC/random), estream/gpgrt.
- **Integration role**: Standalone pairing transport tool that persists handshake progress and derived secret material for later key retrieval/use by other components.
- **Risks / caveats**:
  - State files store sensitive values (`DH-SK*`, `DH-Master`) in cleartext; code has explicit TODO to encrypt state at rest.
  - `read_message` truncates to required length but ignores trailing bytes (“garbage at end” accepted).
  - `command_get` is incomplete (session-less retrieval not implemented).
  - Integrity approach includes early malleable hash chaining (documented in comments) and depends on later MAC checks + SAS human verification.
- **Study notes**: Good file to trace protocol state machine and on-disk state schema (`State:`, `Expires:`, `Hash-*`, `DH-*` fields).

---

### FILE: `sources/security/gnupg/tools/gpg-wks-client-w32info.rc`
- **Purpose**: Windows resource script for `gpg-wks-client.exe` metadata and icon.
- **Important symbols/config**:
  - Includes shared version macros from `../common/w32info-rc.h`.
  - Sets `ICON`, `VERSIONINFO` string table fields, and manifest resource binding.
- **Dependencies**: Windows RC toolchain (`afxres.h`), shared GnuPG Windows version macros.
- **Integration role**: Packaging/build-time metadata only; no runtime protocol behavior.
- **Risks**: Mostly branding/version drift risk if shared macros or executable naming changes.
- **Study notes**: Check alongside `.w32-manifest` and build scripts when troubleshooting Windows binary properties.

---

### FILE: `sources/security/gnupg/tools/gpg-wks-client.c`
- **Purpose**: Client-side WKS tool handling capability checks, key publication request creation, confirmation-response handling, LDAP mirroring into local WKD, and WKD hash/URL utilities.
- **Important symbols/config**:
  - Commands: `--supported`, `--check`, `--create`, `--receive`, `--read`, `--mirror`, `--install-key`, `--remove-key`, `--print-wkd-hash`, `--print-wkd-url`.
  - Policy/submission resolution: `get_policy_and_sa` combines WKD policy + submission-address lookup.
  - MIME/crypto pipeline: `command_create` -> `wks_armor_key` -> `encrypt_response` -> `mime_maker_*` -> `wks_send_mime`.
  - Confirmation path: `read_confirmation_request` / `process_confirmation_request` / `send_confirmation_response`.
  - Blacklist support: `--blacklist` + `is_in_blacklist` for mirror filtering.
- **Dependencies**: `gpg-wks.h` API (`wks_*`), `mime-maker`, `send-mail`, dirmngr calls, external `gpg` via `gnupg_exec_tool_stream`.
- **Integration role**: User/admin-facing entry point for WKS client workflows; bridges local keyring, WKD network lookups, MIME transport, and dirmngr.
- **Risks / caveats**:
  - Several explicit `FIXME` checks missing (e.g., sender/address consistency checks in confirmation processing).
  - Special-case compatibility hack for `posteo.de` and older protocol versions can diverge behavior.
  - Trust/security relies on parsing gpg status (`DECRYPTION_KEY`, `otrust`) and external gpg invocation correctness.
- **Study notes**: Focus on `command_create` and confirmation handlers first; they represent most of the protocol/security-critical client logic.

---

### FILE: `sources/security/gnupg/tools/gpg-wks-client.w32-manifest.in`
- **Purpose**: Windows application manifest template for `gpg-wks-client`.
- **Important symbols/config**:
  - `assemblyIdentity` with `@BUILD_VERSION@` substitution.
  - Supported OS GUIDs (Vista through Windows 10).
  - `requestedExecutionLevel level="asInvoker"`.
- **Dependencies**: Build-time template substitution and Windows resource embedding.
- **Integration role**: Controls Windows compatibility/UAC behavior in packaged executable.
- **Risks**: Stale OS compatibility declarations or incorrect build-version substitution.
- **Study notes**: Pure deployment metadata; pair with RC file for full Windows packaging context.

---

### FILE: `sources/security/gnupg/tools/gpg-wks-server.c`
- **Purpose**: Server-side WKS processor for incoming submissions/confirmations, key pending queue management, publication to WKD (and optional DANE), domain maintenance, and cron-style cleanup.
- **Important symbols/config**:
  - Commands: `--receive`, `--cron`, `--list-domains`, `--check`, `--install-key`, `--remove-key`, `--revoke-key`.
  - Pending TTL: `PENDING_TTL` (3 days).
  - Domain filesystem model under `opt.directory` (`pending`, `hu`, optional `dane`, `policy`, `submission-address`).
  - Core flow: `process_new_key` -> `store_key_as_pending` -> `send_confirmation_request`; response path `process_confirmation_response` -> `check_and_publish`.
  - Draft handling: `WKS_RECEIVE_DRAFT2` flag changes confirmation message composition/signing behavior.
- **Dependencies**: `gpg-wks.h` API, MIME/send-mail modules, external gpg tool invocations for encryption/signing/import-export transforms, filesystem ownership/permission checks.
- **Integration role**: Operational backend component for WKD publication lifecycle and housekeeping.
- **Risks / caveats**:
  - Security depends heavily on filesystem integrity/permissions; code enforces ownership and rejects overly permissive top dir.
  - `auth_submit` path is noted as not implemented (`log_debug ("auth-submit not yet working!")`).
  - Contains workaround for whitespace bug in name-value parsing (`nonce` trimming comment), indicating cross-module fragility.
- **Study notes**: Understand directory layout and pending filename derivation (`make_pending_fname`) to debug publication failures.

---

### FILE: `sources/security/gnupg/tools/gpg-wks.h`
- **Purpose**: Shared interface/config header for WKS client and server tools.
- **Important symbols/config**:
  - `WKS_DRAFT_VERSION 3`.
  - Shared global `opt` structure (verbosity, debug, send mode, output/gpg program/dir, headers, feature flags).
  - Debug flag bitmask constants (`DBG_MIME_VALUE`, `DBG_CRYPTO_VALUE`, etc.).
  - Core data types: `policy_flags_s`, `uidinfo_list_s`.
  - Public APIs for key handling, policy parsing, MIME sending, file/path computation, receive callback protocol.
- **Dependencies**: Common GnuPG utility headers and `mime-maker`.
- **Integration role**: Contract boundary for `gpg-wks-client.c`, `gpg-wks-server.c`, and supporting `wks-*.c` modules.
- **Risks**:
  - Shared mutable global options can couple behavior across modules tightly.
  - API correctness depends on consistent ownership conventions (`wks_free_policy`, `free_uidinfo_list`, stream lifetime).
- **Study notes**: Use this as the map of available WKS helper primitives before diving into `wks-util.c`/`wks-receive.c`.

