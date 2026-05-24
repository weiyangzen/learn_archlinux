# Research: sources/security/gnupg/g10/call-dirmngr.c

Source group: `group-026453-e295fb716bd6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/gnupg/g10/Makefile.am`
- **Purpose:** Automake build recipe for `g10` binaries (`gpg`, `gpgv`) and local module tests.
- **Important symbols/config:**
  - Feature-gated source sets: `ENABLE_BZIP2_SUPPORT`, `ENABLE_CARD_SUPPORT`, `NO_TRUST_MODELS`, `USE_TOFU`.
  - Core source aggregations: `common_source`, `gpg_sources`, plus target-specific `gpg_SOURCES` and `gpgv_SOURCES`.
  - Test wiring: `module_tests`, `TESTS`, and `all-tests.scm` integration.
  - Platform branch: `HAVE_W32_SYSTEM` adds RC/manifest objects.
- **Dependencies:** Links internal libs (`../kbx/libkeybox.a`, `../regexp/libregexp.a`, `../common/libgpgrl.a`) and external stacks (`libgcrypt`, `libassuan`, `npth`, `gpg-error`, `sqlite3`, `zlib`, `iconv`, etc.).
- **Integration role:** Defines what code is compiled into full `gpg` vs verifier-only `gpgv`, and controls optional security features at build-time.
- **Risks:** Mis-set configure flags can silently drop trust/card/tofu code paths; test toggles (`DISABLE_TESTS`) can reduce regression coverage.
- **Study notes:** `module_tests` is authoritative for test discovery (consumed by `all-tests.scm`).

### `sources/security/gnupg/g10/all-tests.scm`
- **Purpose:** Scheme test manifest generator that parses `g10/Makefile.am` to discover test binaries dynamically.
- **Important symbols/config:**
  - Loads `makefile.scm`.
  - Uses `parse-makefile-expand(..., "module_tests")`.
  - Builds test binaries with `EXEEXT` and `objdir` path mapping.
- **Dependencies:** Relies on GnuPG test framework helpers (`test::binary`, `with-path`, `in-srcdir`) and the Makefile variable `module_tests`.
- **Integration role:** Keeps test runner synchronized with build definitions without duplicating test lists.
- **Risks:** Breaks if `Makefile.am` variable naming/layout changes in ways parser doesn’t expect.
- **Study notes:** Useful pattern for avoiding drift between build/test metadata.

### `sources/security/gnupg/g10/armor.c`
- **Purpose:** OpenPGP ASCII armor filter: detect armor, parse headers, decode/encode radix64, verify CRC24, and handle clearsigned text canonicalization.
- **Important symbols/config:**
  - State and context lifecycle: `new_armor_context`, `release_armor_context`, `push_armor_filter`, `was_armored`.
  - Detection path: `is_armored`, `use_armor_filter`, `check_input`.
  - Decoding/validation: `radix64_read`, `invalid_crc`, `get_afx_crc`.
  - Clearsign handling: `parse_hash_header`, `fake_packet`, dash-escaping logic, injected control/literal packets.
  - Output path: `armor_output_buf_as_radix64`, `armor_filter` (`IOBUFCTRL_*` controls), trailer/CRC emission.
- **Dependencies:** Heavy coupling to `iobuf` filter framework, packet constants, options (`RFC2440`, compat flags), status emission, and `libgcrypt` hash API (`CRC24_RFC2440`).
- **Integration role:** Boundary layer between raw OpenPGP packet processing and text transport-safe armored form.
- **Risks:** Complex state machine and permissive compatibility workarounds (quoted-printable fixes, truncated-line behavior) can be subtle security/interop surface; large-line handling (`MAX_LINELEN`) affects robustness.
- **Study notes:** Start from `armor_filter()` control flow (`UNDERFLOW`, `FLUSH`, `FREE`) and map transitions to context fields (`inp_checked`, `faked`, `idx`, `radbuf`).

### `sources/security/gnupg/g10/build-packet.c`
- **Purpose:** Serializer for OpenPGP packets and related metadata/subpacket construction utilities.
- **Important symbols/config:**
  - Main dispatch: `build_packet`, `build_packet_and_meta`, `build_keyblock_image`.
  - Header/length encoding: `write_header2`, `write_new_header`, `calc_header_length`, `ctb_*` helpers.
  - Packet writers: `do_key`, `do_signature`, `do_plaintext`, `do_pubkey_enc`, `do_symkey_enc`, `do_encrypted*`, `do_compressed`, `do_onepass_sig`.
  - MPI encoders: `gpg_mpi_write`, `sos_write`, opaque variants.
  - Signature metadata tooling: `build_sig_subpkt`, `build_sig_subpkt_from_sig`, notation parse/build/free functions.
- **Dependencies:** Uses `packet.h` structures, pubkey algorithm helpers, iobuf temp streams, libgcrypt MPI/sexp APIs, and GnuPG option/state flags.
- **Integration role:** Canonical outbound encoding path for keys/signatures/messages; correctness here determines protocol interoperability.
- **Risks:** Header-length semantics (`len==0` meaning partial/indeterminate in some paths), algorithm-specific branches (ECDH/ECDSA/EdDSA/Kyber), and mixed v3/v4/v5 handling are high regression risk.
- **Study notes:** Validate each writer against RFC fields and check old/new CTB edge cases; `do_key` is the densest logic (secret key protection modes + v5 counts).

### `sources/security/gnupg/g10/call-agent.c`
- **Purpose:** IPC client layer from `g10` to `gpg-agent`/`scdaemon` for passphrase, private-key, and smartcard operations.
- **Important symbols/config:**
  - Session setup: global `agent_ctx`, `start_agent`, version/option negotiation (`pinentry-mode`, request-origin, compliance checks).
  - Generic inquiry/status handlers: `default_inq_cb`, `cache_nonce_status_cb`, multiple command-specific callbacks.
  - Smartcard API: `agent_scd_*` family (`learn`, `getattr`, `genkey`, `readkey`, `apdu`, `keyinfo`, `cardlist`, PIN ops).
  - Private-key ops: `agent_pksign`, `agent_pkdecrypt`, `agent_import_key`, `agent_export_key`, `agent_delete_key`, `agent_passwd`.
  - Capability probing/cache: `agent_probe_secret_key`, `agent_probe_any_secret_key`.
- **Dependencies:** Assuan transport, shared GnuPG status channel, tty/cpr prompting, libgcrypt sexp handling, and global `opt` behavior knobs.
- **Integration role:** Critical bridge for secret-key isolation model (agent-owned secrets) and card offload; `g10` delegates sensitive actions here.
- **Risks:** Global shared context and mutable global options imply thread/concurrency sensitivity; command-string construction and parsing of status lines must remain strict to avoid logic flaws; many paths degrade behavior based on agent feature support.
- **Study notes:** Trace one full command lifecycle (`RESET`/`SETKEYDESC`/.../`assuan_transact`) to understand common control pattern and error propagation.

### `sources/security/gnupg/g10/call-agent.h`
- **Purpose:** Public interface and data structures for `g10` ↔ agent/scdaemon interaction.
- **Important symbols/config:**
  - Rich card model: `struct agent_card_info_s` (reader/app/version/fingerprints/keygrips/PIN policy/extcap/UIF/supported algos).
  - Key listing model: `struct keypair_info_s`.
  - API surface for card management, key operations, passphrase, probing, ephemeral mode, version query.
- **Dependencies:** Types from wider `g10` (`ctrl_t`, `PKT_public_key`, `kbnode_t`, `strlist_t`, `gcry_sexp_t`).
- **Integration role:** Contract boundary used by higher-level command handlers (`card-util`, key edit/list/sign/decrypt paths).
- **Risks:** Header comment/prototype drift risk; callers must manage ownership of returned heap objects consistently.
- **Study notes:** Use alongside `call-agent.c` to map memory ownership (who allocates/frees each out-parameter).

### `sources/security/gnupg/g10/call-dirmngr.c`
- **Purpose:** IPC client layer from `g10` to `dirmngr` for keyserver/WKD/DNS CERT operations.
- **Important symbols/config:**
  - Context pool per session: `struct dirmngr_local_s`, `open_context`, `close_context`, `clear_context_flags`, deinit.
  - Keyserver commands: `gpg_dirmngr_ks_list/search/get/fetch/put`.
  - DNS/WKD retrieval: `gpg_dirmngr_dns_cert`, `gpg_dirmngr_wkd_get`.
  - Status/data callbacks: `ks_status_cb`, `ks_search_data_cb`, `ks_get_data_cb`, `dns_cert_*`.
  - Safety limit: `MAX_WKD_RESULT_LENGTH` (256 KiB).
- **Dependencies:** Assuan + dirmngr startup helpers, keyserver config/options, keyblock parser/merge paths for KS_PUT metadata.
- **Integration role:** Network-facing retrieval/publish path isolated behind dirmngr, with per-session option synchronization.
- **Risks:** Context activity bookkeeping is strict (fatal on misuse); callback-driven parsing and line assembly can fail on malformed server output; option interactions (Tor/honor-keyserver-url/proxy) can alter behavior significantly.
- **Study notes:** Good file to study session-scoped IPC resource management without global singleton reuse.

### `sources/security/gnupg/g10/call-dirmngr.h`
- **Purpose:** Public API declarations for dirmngr-backed key discovery/retrieval/publish operations.
- **Important symbols/config:** Function set mirrors implementation (`ks_*`, `dns_cert`, `wkd_get`, session deinit), with callback-based search API.
- **Dependencies:** Uses `ctrl_t`, `keyserver_spec_t`, `kbnode_t`, `estream_t`.
- **Integration role:** Narrow contract used by keyserver and lookup subsystems in `g10`.
- **Risks:** Minimal itself; correctness depends on callers obeying ownership and callback contracts.
- **Study notes:** Entry point map for locating where network key operations are initiated in the wider codebase.

