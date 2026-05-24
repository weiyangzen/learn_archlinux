# Research: sources/base-system/openssh-portable/smult_curve25519_ref.c

Source group: `group-004267-cd4d2e4be115`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/openssh-portable/sftp.c`
- **Purpose:** Main `sftp` client executable logic: CLI option parsing, ssh transport spawning, interactive/batch command parsing, dispatch, file transfer orchestration, local/remote shell/ls helpers, and optional libedit completion.
- **Important symbols/config:** Global transfer toggles (`global_rflag`, `global_aflag`, `global_pflag`, `global_fflag`), `batchmode`, `quiet`, `showprogress`; command enum `sftp_command`; parser pipeline `makeargv()` → `parse_args()` → `parse_dispatch_command()`; transfer paths via `process_get()` / `process_put()`.
- **Dependencies:** `sftp-client.h`, `sftp-common.h`, `sshbuf.h`, `misc.h`, `sftp-usergroup.h`, `glob(3)`, signals, and optionally `libedit`.
- **Integration role:** User-facing frontend that converts command strings/options into calls to lower SFTP client API (`sftp_upload`, `sftp_download`, `sftp_statvfs`, `sftp_rename`, etc.) over an ssh child process created in `connect_to_server()`.
- **Risks:** Complex quoting/globbing edge cases (`makeargv`, `undo_glob_escape`); signal/child lifecycle coupling (`sshpid`, `SIGCHLD`, suspend/interrupt paths); static parser buffers (`MAXARGS`, `MAXARGLEN`) can reject long input.
- **Study notes:** Trace one full command path (e.g. `get -R`) through parse/dispatch/transfer; then review completion path (`complete_*`) separately since it uses “sloppy” parsing behavior.

## FILE: `sources/base-system/openssh-portable/sftp.h`
- **Purpose:** Protocol-level constants for SFTP v3 and server entrypoint declarations.
- **Important symbols/config:** Message opcodes (`SSH2_FXP_*`), attribute flags (`SSH2_FILEXFER_ATTR_*`), open flags (`SSH2_FXF_*`), status codes (`SSH2_FX_*`), protocol version (`SSH2_FILEXFER_VERSION`).
- **Dependencies:** Used by both client/server-side SFTP code paths.
- **Integration role:** Shared ABI contract layer ensuring packet type/status/flag consistency across implementation units.
- **Risks:** Version drift: this header targets v3-era constants; extensions must be handled elsewhere (`EXTENDED` opcodes).
- **Study notes:** Keep this beside `sftp-client/server` code while reading packet encode/decode paths.

## FILE: `sources/base-system/openssh-portable/sk-api.h`
- **Purpose:** Public middleware API for security-key (FIDO/U2F/WebAuthn-style) operations.
- **Important symbols/config:** Flags (`SSH_SK_USER_PRESENCE_REQD`, `SSH_SK_USER_VERIFICATION_REQD`, `SSH_SK_RESIDENT_KEY`), algorithms (`SSH_SK_ECDSA`, `SSH_SK_ED25519`), error namespace (`SSH_SK_ERR_*`), structs for enroll/sign/resident key results.
- **Dependencies:** Consumed by OpenSSH SK plumbing and provider implementations (e.g., USB HID backend).
- **Integration role:** Stable function contract between OpenSSH and SK provider implementations (`sk_enroll`, `sk_sign`, `sk_load_resident_keys`).
- **Risks:** Memory ownership is implicit in C API; caller/provider mismatch can leak/free incorrectly if not aligned.
- **Study notes:** Pair with concrete backend (`sk-usbhid.c`) to confirm allocation and error mapping semantics.

## FILE: `sources/base-system/openssh-portable/sk-usbhid.c`
- **Purpose:** Built-in FIDO/libfido2-backed implementation of `sk-api.h` (enabled under `ENABLE_SK_INTERNAL`).
- **Important symbols/config:** Device selection/probing (`sk_probe`, `sk_select_by_cred`, `sk_select_by_touch`), enroll/sign/resident operations (`sk_enroll`, `sk_sign`, `sk_load_resident_keys`), compat shims for older libfido2 APIs, OpenSSL-assisted ECDSA packing.
- **Dependencies:** `libfido2`, optional OpenSSL ECC, OpenSSH misc/log/xmalloc helpers, conditional platform bits (e.g., Cygwin WinHello path).
- **Integration role:** Concrete provider that turns OpenSSH SK requests into CTAP/FIDO operations and returns normalized OpenSSH response structs/errors.
- **Risks:** Heavy feature gating by compile-time macros; behavior varies with libfido2 version; multi-device touch polling and UV/PIN handling are subtle and security-sensitive.
- **Study notes:** Start at `sk_enroll`/`sk_sign` happy path, then inspect `fidoerr_to_skerr` and option handling to understand user-visible failure modes.

## FILE: `sources/base-system/openssh-portable/smult_curve25519_ref.c`
- **Purpose:** Reference implementation of Curve25519 scalar multiplication (`crypto_scalarmult_curve25519`).
- **Important symbols/config:** Field ops (`add/sub/squeeze/freeze/mult/square`), Montgomery ladder core (`mainloop`), inversion (`recip`), scalar clamping in top-level function.
- **Dependencies:** Standalone C math; no external crypto library needed.
- **Integration role:** Provides portable fallback/reference path for X25519 arithmetic.
- **Risks:** Reference-style code prioritizes clarity/portability over performance; constant-time properties depend on compiler behavior and surrounding build assumptions.
- **Study notes:** Verify ladder flow and clamping first; then map finite-field reduction (`squeeze/freeze`) to `2^255-19` arithmetic.

## FILE: `sources/base-system/openssh-portable/sntrup761.c`
- **Purpose:** Inlined SNTRUP761 KEM implementation (guarded by `USE_SNTRUP761X25519`), including generated constant-time integer helpers and sort primitives.
- **Important symbols/config:** KEM parameters (`p=761`, `q=4591`, `w=286`), encode/decode pipelines, ring arithmetic (`R3_*`, `Rq_*`), high-level KEM APIs (`crypto_kem_sntrup761_keypair/enc/dec`), masking/fallback logic in decapsulation.
- **Dependencies:** `crypto_api.h` for RNG/hash/KEM sizes; generated cryptoint helpers; explicit_bzero; no-ops for `crypto_declassify`.
- **Integration role:** Post-quantum KEM component used when hybrid SNTRUP/X25519 mode is enabled.
- **Risks:** Extremely dense generated arithmetic and bit-trick code is hard to audit; correctness and side-channel safety rely on strict constant-time behavior and compiler assumptions; large inlined file raises maintenance burden.
- **Study notes:** Focus on high-level flow (`ZKeyGen/Hide/HashSession/dec mask-merge`) before diving into generated `crypto_int*` internals.

## FILE: `sources/base-system/openssh-portable/sntrup761.sh`
- **Purpose:** Code-generation/import script that assembles `sntrup761.c` from upstream Supercop sources with OpenSSH-specific rewrites.
- **Important symbols/config:** `FILES` manifest, `sed` transforms (static-ifying, renaming symbols, deleting includes/externs), targeted patches for overflow-safe `crypto_int32_minmax`, entropy-fetch replacements for `Short_random`/`Small_random`.
- **Dependencies:** POSIX shell + `sed`, upstream Supercop tree layout passed as `$1`.
- **Integration role:** Reproducible transformation tool documenting how vendored PQC code is adapted to OpenSSH style/build constraints.
- **Risks:** Fragile text-based rewrites can silently break if upstream formatting/signatures change.
- **Study notes:** Treat this as authoritative provenance; compare generated output when updating Supercop versions.

## FILE: `sources/base-system/openssh-portable/srclimit.c`
- **Purpose:** Enforces per-source preauth connection limits and per-source temporary penalties.
- **Important symbols/config:** `srclimit_init/check_allow/done`; penalty tables keyed by masked address and expiry via RB trees; penalty config (`penalty_min`, `penalty_max`, per-type durations, overflow modes, exempt list).
- **Dependencies:** `addr.*` utilities, `servconf` penalty config struct, `match` for exemption matching, monotonic time helpers, `sys/tree.h` RB macros.
- **Integration role:** Shared listener-side defense layer for connection flood/abuse control and adaptive blocking based on child exit reasons.
- **Risks:** Stateful global tables; overflow policy tradeoffs (`DENY_ALL` vs permissive early expiry); correctness depends on address masking and cleanup timing.
- **Study notes:** Follow lifecycle: `check_allow` admission, child completion `done`, then penalty path `srclimit_penalise` + `srclimit_penalty_check_allow`.

## FILE: `sources/base-system/openssh-portable/srclimit.h`
- **Purpose:** Public interface and constants for source limiting/penalty subsystem.
- **Important symbols/config:** API declarations, penalty type enums (`SRCLIMIT_PENALTY_*`), meaningful child exit codes (`EXIT_LOGIN_GRACE`, `EXIT_CHILD_CRASH`, etc.) consumed by listener logic.
- **Dependencies:** Forward declarations for `xaddr` and `per_source_penalty`.
- **Integration role:** Contract between sshd listener/child management and penalty engine.
- **Risks:** Exit-code coupling: mismatches with child exit semantics can misclassify penalties.
- **Study notes:** Cross-check these constants against preauth child exit paths in sshd code.

## FILE: `sources/base-system/openssh-portable/ssh-add.1`
- **Purpose:** User manual for `ssh-add` behavior, options, environment, and exit status.
- **Important symbols/config:** Action flags (`-D/-d/-l/-L/-Q/-T/-x/-X`), key-loading controls (`-c/-t/-k/-C/-N`), hardware/provider options (`-K/-S/-s/-e`), destination constraints (`-h`, `-H`), environment vars (`SSH_AUTH_SOCK`, `SSH_SK_PROVIDER`, askpass controls).
- **Dependencies:** Documents interactions with `ssh-agent`, `ssh`, hostkey files, and forwarded-agent behavior.
- **Integration role:** Canonical UX contract that `ssh-add.c` should implement.
- **Risks:** Destination-constraint security caveat is explicit: enforcement is cooperative and not absolute against further forwarding abuse.
- **Study notes:** Use alongside `ssh-add.c` option parsing to confirm implementation/doc parity.

## FILE: `sources/base-system/openssh-portable/ssh-add.c`
- **Purpose:** Implements `ssh-add` CLI: add/remove/list/test/lock keys in agent, PKCS#11 and FIDO resident-key workflows, destination constraints, cert handling.
- **Important symbols/config:** Default key list (`default_files`), passphrase cache (`pass`), action handlers (`add_file`, `delete_file`, `delete_all`, `list_identities`, `test_key`, `load_resident_keys`), destination constraint parser (`parse_dest_constraint*`), cert lifetime logic (`check_cert_lifetime`).
- **Dependencies:** Agent protocol (`authfd.h`), key parsing (`sshkey`, `authfile`), SK provider API (`ssh-sk.h`, `sk-api.h`), hostkey loading for constraints (`hostfile.h`), time conversion/hash helpers.
- **Integration role:** Primary client utility speaking to `ssh-agent`; enforces option semantics documented in `ssh-add.1`.
- **Risks:** Many mode combinations and side conditions (key-only/cert-only/delete/add/provider/test); hostkey-based destination constraint resolution can fail hard if host keys missing; passphrase handling must remain memory-safe (`freezero` paths).
- **Study notes:** Read `main()` dispatch matrix first, then deep-dive `add_file()` and constraint parsing, since those contain most policy logic.

