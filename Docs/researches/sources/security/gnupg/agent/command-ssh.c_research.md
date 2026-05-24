# Research: sources/security/gnupg/agent/command-ssh.c

Source group: `group-026410-527978481db8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/security/gnupg/agent/call-scd.c`

**Purpose**
- Implements gpg-agent’s smartcard bridge to `scdaemon` over Assuan.
- Wraps card operations (learn, serial lookup, sign/decrypt, read/write key/cert, key info, passthrough SCD commands) with daemon lifecycle handling (`start_scd` / `unlock_scd`).

**Important symbols / configuration**
- `handle_pincache_put`, `handle_pincache_get`, `pincache_put_cb`: synchronize PIN cache between scdaemon status/inquiries and agent cache.
- `inq_needpin`: central inquiry handler for `NEEDPIN`, pinpad prompt messages, `PINCACHE_GET`, and optional inquiry passthrough.
- `prepare_setdata`: chunks binary payload into `SETDATA` / `SETDATA --append` Assuan commands.
- High-level card APIs: `agent_card_learn`, `agent_card_serialno`, `agent_card_pksign`, `agent_card_pkdecrypt`, `agent_card_readcert`, `agent_card_readkey`, `agent_card_writekey`, `agent_card_getattr`, `agent_card_keyinfo`.
- Special case: `DEVINFO --watch` path (`agent_card_devinfo`) uses an NPTH thread and forced socket shutdown to stop streaming.

**Dependencies**
- Internal agent daemon abstraction: `daemon_start`, `daemon_unlock`, `daemon_type_ctx`.
- Assuan IPC: `assuan_transact`, status/inquiry/data callbacks, confidential mode flags.
- Agent cache/key utilities: `agent_get_cache`, `agent_put_cache`, `percent_plus_unescape`, `split_fields`, `gcry_sexp_canon_len`.
- Threading/select: `npth_*`, socket shutdown APIs.

**Integration role**
- Core glue layer between generic agent operations and smartcard backend behavior/protocol details.
- Normalizes scdaemon status/inquiry semantics into gpg-agent callbacks and cache policies.
- Supports both structured API calls and “raw pass-through” command forwarding (`agent_card_scd`).

**Risks / edge cases**
- `agent_card_pksign` explicitly has a FIXME around large data + mdalgo path limitations.
- `agent_card_writekey` ignores `serialno` enforcement (`not implemented` comment), so caller-side card selection guarantees matter.
- `agent_card_devinfo` has unusual thread/socket coordination; potential fragility around blocking/select behavior.
- Inquiry forwarding in `inq_needpin` caps pass-through inquiry data at 8096 bytes; larger payloads fail.

**Study notes**
- `PINCACHE_PUT` handling is intentionally cross-cutting and appears in many callbacks; this is a key behavior to preserve.
- `READKEY --info` + `KEYPAIRINFO` extraction provides keyref discovery when multiple cards/keys exist.
- This file is a good map of scdaemon command surface exposed through gpg-agent.

---

## FILE: `sources/security/gnupg/agent/call-tpm2d.c`

**Purpose**
- Implements gpg-agent’s TPM2 daemon (`tpm2d`) client wrapper for key import (`IMPORT`) and private ops (`PKSIGN`, `PKDECRYPT`).

**Important symbols / configuration**
- `start_tpm2d` / `unlock_tpm2d` / local `daemon_ctx`: TPM2 daemon lifecycle/context access.
- `struct inq_parm_s`: inquiry state for PIN callback and streaming `KEYDATA` / `EXTRA`.
- Inquiry handlers: `inq_needpin`, `inq_keydata`, `inq_extra` chain.
- Public entry points: `agent_tpm2d_writekey`, `agent_tpm2d_pksign`, `agent_tpm2d_pkdecrypt`.
- `pin_cb`: retrieves cached passphrase by keygrip (`CACHE_MODE_USER`) or prompts and caches on success.

**Dependencies**
- Assuan transaction model (`assuan_transact`, inquiry callbacks, membuf output collection).
- Libgcrypt S-expression serialization (`gcry_sexp_sprint`, `gcry_sexp_canon_len`).
- Agent passphrase/cache APIs (`agent_ask_new_passphrase`, `agent_get_cache`, `agent_get_passphrase`, `agent_put_cache`).

**Integration role**
- TPM-backed private key path parallel to card/software-key paths; plugs into same `ctrl_t` and keygrip-based caching model.
- Moves secret key material to TPM2-protected “shadow info” and delegates signing/decryption to `tpm2d`.

**Risks / edge cases**
- `agent_tpm2d_writekey` allocates `kbuf` with `xtrymalloc(n)` but does not check null before second `gcry_sexp_sprint`.
- PIN returned by inquiry is cached on successful sign/decrypt; lifetime is `0` (implementation-specific default behavior).
- No explicit status callback handling (unlike scdaemon PINCACHE status), so protocol evolution may need extra handling.

**Study notes**
- Data flow for `PKSIGN/PKDECRYPT`: `KEYDATA` carries canonical shadow S-expression, `EXTRA` carries digest/ciphertext.
- This file is compact and protocol-focused; good candidate for targeted hardening (allocation checks, logging granularity).

---

## FILE: `sources/security/gnupg/agent/command-ssh.c`

**Purpose**
- Full SSH agent protocol v2 implementation inside gpg-agent: request parsing, key enumeration, signing, key import/remove, extensions, and socket/mmapped serving paths.

**Important symbols / configuration**
- Protocol constants: request/response IDs (`SSH_REQUEST_*`, `SSH_RESPONSE_*`), options (`SSH_OPT_CONSTRAIN_*`), RSA SHA2 flags.
- Dispatch table: `request_specs[]` mapping request type -> handler + whether request may contain secret input.
- Algorithm table: `ssh_key_types[]` describing SSH identifier, Gcrypt algo, MPI layouts, curve mapping, signature encoder, flags (ECDSA/EdDSA/cert/fixed-length RSA).
- `sshcontrol` integration:
- `open_control_file`, `read_control_file_item`, `search_control_file`, `add_control_entry`.
- per-key policy lookups: `ttl_from_sshcontrol`, `confirm_flag_from_sshcontrol`.
- Key conversion/parsing core:
- stream helpers (`stream_read_*`, `stream_write_*`), MPI/blob readers, `sexp_key_construct`, `ssh_key_to_blob`, `ssh_receive_key`.
- Signature path:
- `ssh_handler_sign_request` -> hash/flag processing -> `data_sign` -> `agent_pksign_do` with `CACHE_MODE_SSH`.
- `SPEC_FLAG_WITH_FIXEDLENGTH` ensures RSA SHA2 signature encoding matches expected modulus length.
- Card-aware key listing:
- `get_ssh_keyinfo_on_cards`, `card_key_available`, `ssh_send_available_keys` with ordering logic and smartcard fallback.
- Server loops:
- `start_command_handler_ssh_stream`, `start_command_handler_ssh`, and Windows `serve_mmapped_ssh_request`.

**Dependencies**
- Heavy use of agent core APIs: key store access, passphrase/pinentry, caching, smartcard key lookup, environment/session handling.
- Libgcrypt: MPI/sexp parsing, keygrip, signature extraction/encoding.
- Estream abstraction for secure/unsecure in-memory streams.
- Platform socket credential APIs (`SO_PEERCRED`, `LOCAL_PEERPID`, etc.) to fill `ctrl->client_pid`/`client_uid`.

**Integration role**
- Acts as compatibility layer between OpenSSH wire protocol and gpg-agent key infrastructure.
- Bridges three key sources: local private keys, smartcard-backed shadow keys, and keys imported via `ssh-add`.
- Enforces per-key runtime policy (TTL + confirmation) from `sshcontrol` during signing.

**Risks / edge cases**
- Multiple explicit stubs:
- `ssh_identity_drop` does not actually delete key/cache material.
- `ssh_identities_remove_all`, `ssh_lock`, `ssh_unlock` are effectively no-op/success.
- `add_control_entry` always returns `0` even if intermediate errors occurred (possible silent failure to persist policy).
- Parser strictness in `read_control_file_item` logs and continues for some malformed flags/TTL semantics; policy interpretation could be surprising.
- Large request handling relies on secure memory allocation for secret-bearing messages; pressure can cause failures (commented in code as acceptable DoS boundary for trusted clients).
- Some cert-handling/key-format paths are subtle (certificate nonce skip, mixed source streams for MPIs); easy place for regression.

**Study notes**
- The key type spec table is the central design artifact; most format and signature behavior hangs off it.
- Ordering in `ssh_send_available_keys` is policy-rich (sshcontrol line number, “Use-for-ssh” order, card serial sorting); changes here alter user-visible key order.
- Confirmation UX is tied directly to `sshcontrol confirm` flag and key fingerprint/comment extraction before signing.

