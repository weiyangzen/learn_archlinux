# Research: sources/security/gnupg/agent/gpg-agent.w32-manifest.in

Source group: `group-026412-d0d939051175`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/security/gnupg/agent/findkey.c`
- **Purpose:** Core secret-key storage and retrieval layer for `gpg-agent`; handles key file I/O, metadata, passphrase unprotection, shadow keys (card/TPM stubs), and key deletion/update flows.
- **Important symbols/config:** `agent_key_from_file`, `read_key_file`, `agent_write_private_key`, `agent_update_private_key`, `agent_delete_key`, `agent_write_shadow_key`, `public_key_from_file`; metadata keys like `Token:`, `Created:`, `Link:`, `Label:`, `Confirm:`, `Use-for-ssh:`.
- **Dependencies:** Libgcrypt S-expressions (`gcry_sexp_*`), NVC private-key container (`nvc_*`), pinentry/caching APIs (`agent_askpin`, `agent_get_cache`, `agent_put_cache`), card/TPM helpers, filesystem helpers (`gnupg_rename_file`, `gnupg_remove_ext`).
- **Integration role:** Sits between high-level crypto operations (`pksign`, `pkdecrypt`, SSH export) and on-disk/in-memory key storage; enforces policy prompts and passphrase lifecycle.
- **Risks:** Very large stateful logic with many branches (ephemeral vs disk, protected vs shadowed, token vs local key); subtle cache/pinentry races are explicitly acknowledged; correctness depends on strict metadata consistency and secure cleanup paths.
- **Study notes:** Track the full path `agent_key_from_file -> read_key_file -> unprotect/dispatch`; understand extended key format migration behavior and the guard that prevents replacing regular keys with shadow keys.

## `sources/security/gnupg/agent/genkey.c`
- **Purpose:** Key generation, passphrase prompting/validation, and storage (disk or ephemeral session store).
- **Important symbols/config:** `agent_genkey`, `store_key`, `agent_ask_new_passphrase`, `check_passphrase_constraints`, `agent_protect_and_store`, `clear_ephemeral_keys`; policy options via `opt.min_passphrase_len`, `opt.min_passphrase_nonalpha`, `opt.check_passphrase_pattern`, `opt.enforce_passphrase_constraints`.
- **Dependencies:** Libgcrypt keygen/protection, pinentry flow, external pattern checker process (`check-pattern` helper), cache nonce handling, `agent_write_private_key`.
- **Integration role:** Produces and persists private keys for the rest of agent operations; also seeds cache nonce/keygrip cache entries after generation.
- **Risks:** Passphrase policy enforcement differs by mode (loopback bypasses checks); external helper availability/config errors can block passphrase acceptance; sensitive data handling mixes secure and non-secure buffers.
- **Study notes:** Compare behavior across `GENKEY_FLAG_NO_PROTECTION`, preset cache modes, and `ephemeral_mode`; verify policy UX path (`failed_constraint` vs silent validation).

## `sources/security/gnupg/agent/gpg-agent-w32info.rc`
- **Purpose:** Windows resource metadata for `gpg-agent.exe` (icon, version info, manifest binding).
- **Important symbols/config:** `VERSIONINFO` fields (`FileDescription`, `ProductVersion`, etc.), `RT_MANIFEST "gpg-agent.w32-manifest"`, `../common/w32info-rc.h` macros.
- **Dependencies:** Windows RC toolchain (`afxres.h`) and shared GnuPG resource macros.
- **Integration role:** Build-time packaging metadata; affects Windows file properties and embedded runtime manifest linkage.
- **Risks:** Mostly packaging correctness/version drift; low runtime logic risk.
- **Study notes:** Keep in sync with shared `w32info` macros and manifest template versioning.

## `sources/security/gnupg/agent/gpg-agent.c`
- **Purpose:** Main daemon entrypoint and runtime orchestration: option parsing, environment setup, socket lifecycle, threading, signal handling, and connection dispatch.
- **Important symbols/config:** `opts[]` (full CLI/config surface), defaults (`DEFAULT_CACHE_TTL*`, passphrase policy constants), socket globals (`socket_name*`, nonces), `handle_connections`, `create_server_socket`, `parse_rereadable_options`, `reread_configuration`.
- **Dependencies:** nPth threading/signals, Libassuan sockets/protocol plumbing, Libgcrypt initialization/debug hooks, GnuPG common subsystem (homedir, env/session, logging, inotify wrappers).
- **Integration role:** Process supervisor and IPC front door for all agent commands (native, restricted sockets, browser socket, SSH socket, Windows Putty/OpenSSH adapters).
- **Risks:** High complexity concurrency/state machine (shutdown, supervised mode, socket takeover detection, reload behavior); option re-read leaks for string options are documented; platform-specific branches can diverge.
- **Study notes:** Map startup modes (`--server`, `--daemon`, `--supervised`) and how each reaches `handle_connections`; follow socket ownership/cleanup rules carefully to understand takeover and shutdown semantics.

## `sources/security/gnupg/agent/gpg-agent.w32-manifest.in`
- **Purpose:** Windows application manifest template for compatibility and execution level.
- **Important symbols/config:** `@BUILD_VERSION@`, supported OS GUID list (Vista through Windows 10), `requestedExecutionLevel level="asInvoker"`.
- **Dependencies:** Build substitution pipeline and Windows manifest embedding.
- **Integration role:** Controls Windows compatibility declarations and privilege model at runtime.
- **Risks:** Stale OS compatibility declarations; privilege model changes can alter UX/security expectations.
- **Study notes:** Confirm build system substitutes `@BUILD_VERSION@` and that embedded manifest matches target Windows support policy.

## `sources/security/gnupg/agent/learncard.c`
- **Purpose:** Implements LEARN-card workflow: enumerate card keypairs/certs/status, emit status lines, create local shadow stubs, optionally stream certs to Assuan client.
- **Important symbols/config:** `agent_handle_learn`, callbacks `kpinfo_cb`, `certinfo_cb`, `sinfo_cb`, helper `send_cert_back`; cert ordering via `certtype_list`.
- **Dependencies:** Card interface APIs (`agent_card_learn`, `agent_card_readkey`, `agent_card_readcert`, `agent_card_getattr`), shadow key writer (`agent_write_shadow_key`), Assuan status/data output.
- **Integration role:** Synchronizes smartcard state into local agent keystub/cert view so later signing/decryption can be diverted correctly.
- **Risks:** String parsing of callback lines is strict and brittle to protocol format changes; partial updates possible when some card reads fail; behavior differs when `force` or `ephemeral_mode` toggles.
- **Study notes:** Trace when keys are skipped (`agent_key_available` unless `force`) and when certs are sent once vs per-keypair path.

## `sources/security/gnupg/agent/pkdecrypt.c`
- **Purpose:** Private-key decryption operations, including classic PK decryption and KEM-based decrypt for ECC and composite PQC (ECC+ML-KEM) flows.
- **Important symbols/config:** `agent_pkdecrypt`, `agent_kem_decrypt`, `ecc_kem_decrypt`, `composite_pgp_kem_decrypt`, `ecc_kem_decap`; uses `KEM_PGP`, `KEM_CMS`, `KEM_PQC_PGP`.
- **Dependencies:** Libgcrypt PK/KEM/cipher APIs, key loading (`agent_key_from_file`), card/TPM diversion APIs, ECC parameter registry (`gnupg_get_ecc_params`) and KDF/combiner helpers.
- **Integration role:** Decryption backend invoked after command parsing; chooses local key vs shadow-card/TPM path and normalizes returned S-expression output.
- **Risks:** Crypto path complexity and many format assumptions (MPI lengths, prefixes, key-type matching); composite mode currently assumes PQ key from file (no smartcard path); sensitive material wiping is critical.
- **Study notes:** There is a notable cleanup bug candidate in `ecc_kem_decrypt`: `wipememory (kek, sizeof kek)` wipes pointer-size bytes, not `kek_len`; review/patch should use the allocated key length.

## `sources/security/gnupg/agent/pksign.c`
- **Purpose:** Signature backend for agent: digest encoding per algorithm, private-key/card/TPM signing, and optional post-sign verification.
- **Important symbols/config:** `agent_pksign_do`, `agent_pksign`, encoding helpers `do_encode_md`, `do_encode_dsa`, `do_encode_eddsa`, `do_encode_raw_pkcs1`; RFC6979 hash selection; TLS MD5+SHA1 special handling.
- **Dependencies:** Libgcrypt signing/verification, key retrieval/public-key extraction (`agent_key_from_file`, `agent_public_key_from_file`), smartcard/TPM diversion (`divert_pksign`, `divert_tpm2_pksign`), digest metadata in `ctrl->digest`.
- **Integration role:** Called by command handlers to produce canonical signature S-expressions regardless of backend signer (software key vs token).
- **Risks:** Algorithm-conditional encoding is easy to break (DSA/ECDSA truncation rules, EdDSA format, raw PKCS#1 framing); unsupported RSA-PSS software path can surprise callers.
- **Study notes:** Follow smartcard fallback logic when no local stub exists (`no_shadow_info` path creates stub after card lookup) and the signature self-check branch for tamper/fault detection.

## `sources/security/gnupg/agent/preset-passphrase.c`
- **Purpose:** Standalone utility (`gpg-preset-passphrase`) to insert/remove passphrases in agent cache via Assuan commands.
- **Important symbols/config:** CLI options `--preset`, `--forget`, `--passphrase`, `--restricted`; `preset_passphrase`, `forget_passphrase`; sends `PRESET_PASSPHRASE` / `CLEAR_PASSPHRASE` over `simple_query`.
- **Dependencies:** Agent socket discovery (`gnupg_socketdir`), simple password query transport (`simple-pwquery`), common init/logging.
- **Integration role:** Operational/admin tool used by automation and preset workflows; not the daemon itself.
- **Risks:** `--passphrase` exposes secret in process args; stdin passphrase buffer is fixed-size and non-secure memory (`FIXME` noted); relies on agent config allowing presetting.
- **Study notes:** Verify interaction with agent-side `allow-preset-passphrase` policy and restricted cache semantics before operational use.

