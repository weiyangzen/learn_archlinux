# Research: sources/security/gnupg/g10/parse-packet.c

Source group: `group-026464-8114e810226b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/security/gnupg/g10/parse-packet.c`

**Purpose**
- Core OpenPGP packet parser/dispatcher for `g10`: reads CTB/length encodings, decodes packet bodies into `PACKET`, supports copy/skip/list modes, and enforces packet-size/type sanity checks.

**Important symbols/configuration**
- Entry points: `parse_packet`, `search_packet`, `copy_all_packets`, `copy_some_packets`, `skip_some_packets`.
- Core engine: static `parse(...)` with filters `onlykeypkts`, `do_skip`, `out` (copy path).
- Sub-decoders: `parse_key`, `parse_signature`, `parse_pubkeyenc`, `parse_symkeyenc`, `parse_encrypted(_aead)`, `parse_plaintext`, `parse_attribute`, etc.
- MPI/octet handling: `mpi_read`, `sos_read` (opaque MPI + `GCRYMPI_FLAG_USER2`), `read_octet_string`, `read_sized_octet_string`.
- Signature subpacket logic: `enum_sig_subpkt`, `parse_sig_subpkt`, `can_handle_critical`, `parse_one_sig_subpkt`.
- Global/listing behavior: `set_packet_list_mode`, `mpi_print_mode`, `list_mode`, `listfp`.
- Notation handling: `register_known_notation`, `known_notations_list`.

**Dependencies**
- Heavy use of `iobuf` streaming API, packet structs/types from `packet.h`, libgcrypt MPI/S-expression utilities, options/debug globals (`opt`, `glo_ctrl`), and utility/status/log helpers.

**Integration role**
- Sits at the ingest boundary for keyring/message parsing and feeds higher-level operations (verification, decryption, key processing).
- Provides packet introspection output (`--list-packets`) and packet-preserving copy/skip utilities used by other import/export paths.

**Risks**
- Explicit FIXME: potential leaks on parse error in `parse` after `xmalloc` allocations.
- Complex length/partial-body logic is attack-sensitive; malformed packet handling is broad but still high-risk code.
- Unknown algorithms are partially preserved as opaque data, which is compatibility-friendly but increases edge-case paths.
- `parse_ring_trust` mutates context (`ctx->last_pkt`) and metadata flow; subtle ordering bugs are possible.

**Study notes**
- First follow `parse()` CTB/length branches (old/new/partial/indeterminate), then trace key packet types (`PKT_*`) to decoder functions.
- Subpacket critical-bit handling is central for signature policy enforcement (`SIGSUBPKT_TEST_CRITICAL` path).
- Note modern algorithm support paths already present (AEAD, ECDH SOS, Kyber/KEM-related fields).

---

## FILE: `sources/security/gnupg/g10/passphrase.c`

**Purpose**
- Passphrase acquisition/cache glue between CLI/batch modes and `gpg-agent`, plus S2K-to-DEK derivation.

**Important symbols/configuration**
- Static passphrase state: `fd_passwd`, `next_pw`, `last_pw`.
- Interfaces: `have_static_passphrase`, `get_static_passphrase`, `set_next_passphrase`, `get_last_passphrase`, `set_passphrase_from_string`, `read_passphrase_from_fd`.
- Agent call path: `passphrase_get(...)` using `agent_get_passphrase`.
- Main derivation API: `passphrase_to_dek(...)` with `STRING2KEY` setup, optional S2K cache-id (`'S'+salt hex`), `gcry_kdf_derive`.
- Status/reporting: emits `STATUS_NEED_PASSPHRASE(_SYM)`, `STATUS_MISSING_PASSPHRASE`, `STATUS_CANCELED_BY_USER`.
- Prompt construction helpers: `emit_status_need_passphrase`, `gpg_format_keydesc`.

**Dependencies**
- `call-agent.h`, status/i18n, `options.h`, keydb helpers, and libgcrypt KDF/random APIs.

**Integration role**
- Centralized passphrase policy for symmetric encryption/decryption and secret-key operations, honoring batch/loopback pinentry semantics and caching policy.

**Risks**
- Global mutable passphrase buffers require careful lifetime sequencing.
- FD-based passphrase input and command-line passphrase usage are sensitive operationally even with secure memory.
- Error mapping intentionally treats many agent errors as cancel-like in upper layers; behavior can mask specific failure causes.

**Study notes**
- Trace `passphrase_to_dek` branches: `next_pw` -> static fd passphrase -> agent.
- Observe interaction between `create`, `nocache`, `opt.no_symkey_cache`, and S2K salt/count generation.

---

## FILE: `sources/security/gnupg/g10/photoid.c`

**Purpose**
- Photo UID creation/parsing/display support for OpenPGP user attributes (primarily JPEG).

**Important symbols/configuration**
- Create flow: `generate_photo_id` reads JPEG, builds attribute subpacket (`build_attribute_subpkt`), parses attributes, builds printable UID name.
- Header parser: `parse_image_header` (little-endian header length, version/type extraction).
- Type mapping: `image_type_to_string` (ext/name/MIME forms).
- Display entry: `show_photos` plus platform-specific process launching (`w32_system`, `show_photo`, temp-file/pipe paths).
- Viewer command expansion supports `%i` / `%I` placeholders and default viewer selection (`get_default_photo_command`).

**Dependencies**
- `packet.h` user-attribute structs, tty/cpr prompting, process spawning (`gpgrt_process_*`), file I/O, trust/key metadata for expando args.

**Integration role**
- Connects UX for adding/viewing photo IDs with attribute packet machinery parsed in `parse-packet.c`.

**Risks**
- External viewer execution path is security-sensitive; mitigations include `opt.exec_disable`, secured-file checks, temp-file handling.
- Large image handling/comments show potential threshold inconsistency (`len>6144` message/logic suggests historical mismatch).
- Noninteractive mode avoids viewer confirmation; usability/security tradeoff.

**Study notes**
- Read with `parse_attribute_subpkts`/`make_attribute_uidname` from parser side to understand end-to-end attribute lifecycle.
- Viewer command expansion and temp-file cleanup are key audit points.

---

## FILE: `sources/security/gnupg/g10/photoid.h`

**Purpose**
- Public interface for photo ID functionality.

**Important symbols/configuration**
- Declares: `generate_photo_id`, `parse_image_header`, `image_type_to_string`, `show_photos`.

**Dependencies**
- Includes `packet.h` for `PKT_user_id`, `PKT_public_key`, and attribute types.

**Integration role**
- Small API bridge used by packet parsing, key editing/listing flows, and trust UI paths.

**Risks**
- Thin header; risk is mainly API stability/consistency with implementation semantics.

**Study notes**
- Keep function contracts synced with `photoid.c` behavior (especially output ownership and type assumptions).

---

## FILE: `sources/security/gnupg/g10/pkclist.c`

**Purpose**
- Recipient/signer trust and key-selection logic for encryption/signature verification workflows.

**Important symbols/configuration**
- Recipient status helper: `send_status_inv_recp`.
- Revocation display: `show_revocation_reason`, `do_show_revocation_reason`.
- Ownertrust editing UI: `do_edit_ownertrust`, `edit_ownertrust` (when trust models enabled).
- Trust gates: `do_we_trust`, `do_we_trust_pre`, `write_trust_status`.
- Signature trust check: `check_signatures_trust` (supports signer UID/sender matching and trust model outputs).
- Recipient list management: `find_and_check_key`, `build_pk_list`, `release_pk_list`.
- Preference negotiation: `algo_available`, `select_algo_from_prefs`, `select_mdc_from_pklist`, `select_aead_from_pklist`, warning helpers.

**Dependencies**
- Keydb/trustdb, status/i18n/tty, TOFU hooks, preference/subpacket structures, compliance flags (`PGP7/PGP8`, `opt.compliance`, trust model options).

**Integration role**
- Core policy layer deciding which recipient keys are accepted, how trust warnings/errors are surfaced, and which algorithms are chosen across recipient sets.

**Risks**
- Interactive/noninteractive branching is complex and user-safety critical.
- Preference/tie-breaking and compatibility modes can silently alter algorithm choice.
- Duplicate/ambiguous key handling is acknowledged as improvable (commented TODO around `get_pubkeys`).

**Study notes**
- For encryption flow, follow `build_pk_list` -> `find_and_check_key` -> trust checks.
- For verification UX, focus on `check_signatures_trust` and `statusmbox` derivation behavior with `--sender`.

---

## FILE: `sources/security/gnupg/g10/pkglue.c`

**Purpose**
- Glue layer translating OpenPGP packet key/signature structures to libgcrypt S-expressions and crypto operations.

**Important symbols/configuration**
- S-expression helpers: `get_mpi_from_sexp`, `sexp_extract_param_sos`, `sexp_extract_param_sos_nlz`.
- Signature verify bridge: `pk_verify` (RSA/DSA/ECDSA/EdDSA/ElGamal paths).
- Encryption bridges:
- `pk_encrypt` dispatcher.
- `do_encrypt_rsa_elg` for RSA/ElGamal.
- `do_encrypt_ecdh` for ECDH + KDF + AESWRAP session-key wrapping.
- `do_encrypt_kem` for Kyber hybrid KEM flow (ECC + ML-KEM combiner, AES-256 wrap).
- Secret-key consistency: `pk_check_secret_key`.

**Dependencies**
- Strong libgcrypt coupling: S-expressions, KEM APIs, cipher/KDF/hash operations.
- ECC/KDF helpers from `ecdh.c` (`ecc_build_kdf_params`, `gnupg_ecc_kem_*`, `gnupg_kem_combiner`), OpenPGP OID/curve utilities.

**Integration role**
- Cryptographic adaptation layer between packet parser/serializer formats and actual crypto engine calls.

**Risks**
- High sensitivity to format correctness (opaque MPI bit lengths, Ed25519 fixed-width handling, curve/OID mapping).
- Multiple algorithm-specific branches increase maintenance risk.
- Temporary key material handling exists (`wipememory`) but any missed path is high impact.

**Study notes**
- Start with `pk_encrypt` dispatch and inspect each algorithm family independently.
- Compare SOS/NLZ extraction semantics to parser SOS handling in `parse-packet.c` for consistency.

---

## FILE: `sources/security/gnupg/g10/pkglue.h`

**Purpose**
- Declarations for `pkglue.c` and related ECDH parameter/KDF helpers.

**Important symbols/configuration**
- Public APIs: `pk_verify`, `pk_encrypt`, `pk_check_secret_key`, `sexp_extract_param_sos(_nlz)`, `get_mpi_from_sexp`.
- ECDH helpers exposed: `pk_ecdh_default_params`, `ecc_build_kdf_params`.

**Dependencies**
- Depends on `packet.h` for `PKT_public_key` and shared key/fingerprint constants.

**Integration role**
- Narrow contract between higher-level g10 modules and crypto glue layer.

**Risks**
- Interface drift risk if libgcrypt/OpenPGP algorithm support evolves without matching header/API updates.

**Study notes**
- Keep header signatures aligned with new algorithm support (e.g., KEM-specific needs already reflected via `pk_encrypt` args).

---

## FILE: `sources/security/gnupg/g10/plaintext.c`

**Purpose**
- Plaintext packet output handling and detached-data hashing utilities.

**Important symbols/configuration**
- Output resolution: `get_output_file` chooses destination from `--output`, embedded filename rules, special-fd/stdout paths.
- Packet consumption: `handle_plaintext` writes packet content, performs text/binary conversion, updates message digests, enforces `opt.max_output`.
- Hash helpers: `do_hash`, `ask_for_detached_datafile`, `hash_datafiles`, `hash_datafile_by_fd`.
- Packet creation helper: `setup_plaintext_name` prepares plaintext filename field for outbound packets.

**Dependencies**
- IOBUF filters/readers, status emission (`STATUS_PLAINTEXT`, `STATUS_PLAINTEXT_LENGTH`), tty prompts, progress context helpers, i18n/util.

**Integration role**
- Bridge from parsed literal data packets to filesystem/stdout and to signature verification hash pipelines.

**Risks**
- Output path handling must avoid unsafe filenames; secured-file checks are present but edge cases are critical.
- Text-mode newline conversion behavior is compatibility-driven and subtle.
- Static `count` for max-output enforcement is shared across calls and can affect cumulative behavior.

**Study notes**
- Follow `handle_plaintext` by packet type: known length, partial length, clearsign path.
- Detached signature workflows rely heavily on `open_sigfile` + hash routines here.

---

## FILE: `sources/security/gnupg/g10/progress.c`

**Purpose**
- Emits machine-readable progress status lines via an IOBUF filter.

**Important symbols/configuration**
- Context lifecycle: `new_progress_context`, `release_progress_context`.
- Filter: `progress_filter` handles init/underflow/free and periodically emits `STATUS_PROGRESS`.
- Setup helper: `handle_progress` attaches filter, derives total size from input file or `opt.set_filesize`.

**Dependencies**
- IOBUF filter framework, status output, options (`opt.enable_progress_filter`, `opt.input_size_hint`), timestamp utility.

**Integration role**
- Shared utility used by hashing/IO flows to report progress to frontends (e.g., GPGME consumers).

**Risks**
- Scaling/units are intentionally compatibility-biased; consumers may misinterpret large-file progress precision.
- Refcount correctness is important because filters may outlive local stack scopes on malformed streams.

**Study notes**
- Understand refcount behavior: caller retains one reference, filter adds another, release happens on `IOBUFCTRL_FREE`.
- Progress cadence is time-based (`last_time`) and EOF-triggered for final flush.

