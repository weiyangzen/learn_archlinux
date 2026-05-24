# Research: sources/security/gnupg/common/simple-pwquery.c

Source group: `group-026434-d48141279fe0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/security/gnupg/common/openpgp-fpr.c`
- **Purpose:** Computes OpenPGP key fingerprints for generic key packets, RSA params, and ECC params.
- **Important symbols/config:** `compute_openpgp_fpr`, `compute_openpgp_fpr_rsa`, `compute_openpgp_fpr_ecc`; prefix formats differ for v4 (`0x99`, SHA-1) vs v5 (`0x9a`, SHA-256); `default_ecdh_params` injects RFC6637 KDF defaults.
- **Dependencies:** `gcry_md_hash_buffers`, `gcry_buffer_t`, OpenPGP algo constants from `openpgpdefs.h`, curve helpers from `openpgp-oid.c`.
- **Integration role:** Shared utility for key material serialization + hash computation used when creating/verifying OpenPGP key fingerprints across RSA/ECC.
- **Risks/study notes:** `iov[0]` is temporarily overwritten (callers must not assume preserved contents); bit-count helpers differ for MPI vs simple octet strings, so misuse can silently alter fingerprints; v4 SHA-1 path is legacy-critical.

### FILE: `sources/security/gnupg/common/openpgp-oid.c`
- **Purpose:** OpenPGP OID/curve mapping, OID encoding/decoding, curve support checks, and algo-name normalization/caching.
- **Important symbols/config:** `oidtable` (central curve metadata); `openpgp_oid_from_str` / `openpgp_oidbuf_to_str`; curve mapping functions (`openpgp_curve_to_oid`, `openpgp_oid_to_curve`, `openpgp_oid_or_name_to_curve`); algo mapping (`map_gcry_pk_to_openpgp`, `map_openpgp_pk_to_gcry`); cached strings via `get_keyalgo_string`.
- **Dependencies:** Libgcrypt MPI/sexp APIs, `util.h` alloc/log helpers, OpenPGP constants.
- **Integration role:** Canonical translation layer between user-facing curve names, OIDs in packets, and libgcrypt identifiers; used by key parsing, fingerprinting, and display/reporting.
- **Risks/study notes:** Multiple valid OIDs for Curve25519 are selector-sensitive (v4/v5 implications); `get_keyalgo_string` cache is process-global and intentionally unbounded except fatal hard cap (DoS guard at 1M entries); `curve_supported_p` is runtime-capability dependent.

### FILE: `sources/security/gnupg/common/openpgp-s2k.c`
- **Purpose:** Encodes S2K iteration count into RFC4880 compact byte form.
- **Important symbols/config:** `encode_s2k_iterations`; uses `S2K_DECODE_COUNT` macro to round upward when between representable values.
- **Dependencies:** `openpgpdefs.h` macro, basic util/error headers.
- **Integration role:** Converts user/configured PBKDF iteration targets into on-wire OpenPGP S2K parameter byte.
- **Risks/study notes:** Hard clamps to min compatibility (`<=1024 -> 0`) and max (`>=65011712 -> 255`); callers should understand encoded result is approximate, not exact.

### FILE: `sources/security/gnupg/common/openpgpdefs.h`
- **Purpose:** Shared OpenPGP constants, enums, limits, and selected public function declarations.
- **Important symbols/config:** Packet type enums, signature subpacket IDs, cipher/hash/compression/public-key IDs (including post-quantum IDs), `S2K_DECODE_COUNT`, max parameter-count macros.
- **Dependencies:** Consumed widely by common and protocol modules.
- **Integration role:** Protocol contract header ensuring consistent numeric IDs across serialization, parsing, UI/status, and crypto dispatch.
- **Risks/study notes:** Enum values are wire-format sensitive; any changes require strict interoperability review. Includes function prototypes that tie module boundaries (`openpgp-fpr.c`, `openpgp-oid.c`, `openpgp-s2k.c`).

### FILE: `sources/security/gnupg/common/percent.c`
- **Purpose:** Percent/plus escaping and unescaping helpers for strings and binary payload-like buffers.
- **Important symbols/config:** `percent_plus_escape`, `percent_data_escape`, `{percent_,percent_plus_}unescape`, inplace variants; `nulrepl` lets callers preserve C-string safety when decoding `%00`.
- **Dependencies:** `util.h` (`xtoi_2`, alloc helpers), libc string ops.
- **Integration role:** Shared encoding utility for command channels/config strings where control chars/space/NUL must be represented safely.
- **Risks/study notes:** Decoder accepts any `%xx` triplet without strict validation context; inplace unescape does not NUL-terminate automatically by design.

### FILE: `sources/security/gnupg/common/pkscreening.c`
- **Purpose:** Screens RSA moduli for ROCA vulnerability pattern (CVE-2017-15361).
- **Important symbols/config:** `screen_key_for_roca`; static prime/bitmap table; helper `my_mpi_get_ui` for remainder extraction.
- **Dependencies:** Libgcrypt MPI arithmetic (`mod`, bit tests), `pkscreening.h`, gnupg error wrappers.
- **Integration role:** Defensive key-validation step for imported/observed RSA public keys.
- **Risks/study notes:** Result is probabilistic (“very likely vulnerable”); static lazy table init is best-effort for concurrent first-use but not full lock-based synchronization.

### FILE: `sources/security/gnupg/common/pkscreening.h`
- **Purpose:** Public interface for key vulnerability screening.
- **Important symbols/config:** `screen_key_for_roca(gcry_mpi_t modulus)`.
- **Dependencies:** Expects libgcrypt MPI types and gnupg error types.
- **Integration role:** Small API surface enabling callers to add ROCA checks without binding to implementation internals.
- **Risks/study notes:** Only covers ROCA; callers must still run broader key sanity checks.

### FILE: `sources/security/gnupg/common/recsel.c`
- **Purpose:** Parses and evaluates mini expression language for record/property filtering.
- **Important symbols/config:** `recsel_parse_expr`, `recsel_select`, AST node `recsel_expr_s`; operators include string/numeric comparisons, substring/anchored matches, emptiness/truth tests, conjunction/disjunction.
- **Dependencies:** `util.h` string helpers (`trim_spaces`, `memistr`, `gnupg_memstr`, `memicmp`), custom error/log wrappers.
- **Integration role:** Generic selector engine reusable by modules needing user-specified filtering logic over key/value records.
- **Risks/study notes:** Parsing is permissive and in-place on copied expression; precedence is fixed (`&&` before `||` via skip logic); callback `getval` returning NULL is treated as missing field/false.

### FILE: `sources/security/gnupg/common/recsel.h`
- **Purpose:** Declares opaque selector type and API.
- **Important symbols/config:** `recsel_expr_t`, parse/release/debug/dump/select functions.
- **Dependencies:** Consumed by modules that expose searchable record sets.
- **Integration role:** Stable boundary hiding parser/evaluator internals.
- **Risks/study notes:** Callers own lifecycle (`recsel_release`) and must provide deterministic `getval` semantics for correct filtering.

### FILE: `sources/security/gnupg/common/server-help.c`
- **Purpose:** Parses option-style tokens in Assuan server command lines.
- **Important symbols/config:** `skip_options`, `has_option`, `has_leading_option`, `has_option_name`, `get_option_value`, `option_value`.
- **Dependencies:** `util.h` (`spacep`, alloc/error/log wrappers).
- **Integration role:** Shared command-line tokenizer for server command handlers to avoid duplicate parsing code.
- **Risks/study notes:** Designed for simple unquoted option values; `has_option`/`option_value` use substring search with boundary checks (study carefully for ambiguous token collisions); `get_option_value` mutates temporarily for extraction.

### FILE: `sources/security/gnupg/common/server-help.h`
- **Purpose:** Header for Assuan command option parsing helpers.
- **Important symbols/config:** Declarations for all parser/query helpers; includes `has_leading_option_name` declaration not shown in provided `.c` excerpt.
- **Dependencies:** Used by server implementations.
- **Integration role:** Common API for consistent option handling across commands.
- **Risks/study notes:** Interface supports both strict leading-option parsing and looser substring checks; callers should choose deliberately.

### FILE: `sources/security/gnupg/common/session-env.c`
- **Purpose:** Manages per-session environment variables (set/get/list/default propagation) and standard env pass-through list for pinentry/agent flows.
- **Important symbols/config:** `session_env_t` object; `session_env_putenv/setenv/getenv/getenv_or_default/listenv`; `session_env_list_stdenvnames`; mutable standard env table via `session_env_mod_stdenvnames`.
- **Dependencies:** `util.h`, libc `getenv`, tty helper `gnupg_ttyname`.
- **Integration role:** Isolation layer between process environment and long-lived session state, used by agent/pinentry communication.
- **Risks/study notes:** Global `lastallocatedarraysize` and cached comma-string are not thread-safe; defaults are cached as internal copies, so later OS env changes won’t be observed unless re-created.

### FILE: `sources/security/gnupg/common/session-env.h`
- **Purpose:** Public API for session environment container and standard-name enumeration.
- **Important symbols/config:** `session_env_t` opaque type; mutation/query/list functions.
- **Dependencies:** Imported by agent/server code that needs controlled env handling.
- **Integration role:** Encapsulates environment logic and ownership in one reusable interface.
- **Risks/study notes:** Returned value pointers are internal storage; invalidated by updates/removals or object release.

### FILE: `sources/security/gnupg/common/sexp-parse.h`
- **Purpose:** Inline primitives for parsing canonical S-expression byte streams.
- **Important symbols/config:** `snext` (length parser), `sskip` (skip nested list), `smatch` (token match), `smklen` (format length prefix).
- **Dependencies:** `gpg-error.h`, libc string ops.
- **Integration role:** Low-level parser helpers used by higher-level S-expression utilities to avoid repeated ad-hoc parsing.
- **Risks/study notes:** `snext` disallows zero-length atoms; callers must enforce bounds externally when operating on untrusted buffers.

### FILE: `sources/security/gnupg/common/sexputil.c`
- **Purpose:** High-level canonical S-expression utilities: conversion, comparison, key extraction, algorithm identification, and ECC point decompression.
- **Important symbols/config:** `canon_sexp_to_string`, `make_canon_sexp(_pad)`, `keygrip_from_canon_sexp`, `cmp_canon_sexp`, `hash_algo_from_sigval`, `make_canon_sexp_from_rsa_pk`, `get_rsa_pk_from_canon_sexp`, `get_ecc_q_from_canon_sexp`, `uncompress_ecc_q_in_canon_sexp`, `pubkey_algo_string`.
- **Dependencies:** Libgcrypt sexp/MPI/hash APIs, `sexp-parse.h`, `openpgp-oid` mapping helpers, `util.h`.
- **Integration role:** Central glue between canonical wire/key blobs and internal crypto operations; feeds fingerprinting, SSH export, and key metadata logic.
- **Risks/study notes:** Parsing functions assume structurally valid canonical sexps and return detailed GPG errors on mismatch; ECC uncompression path is math-heavy and curve-dependent (`p mod 4 == 3` path), so unsupported curves return `NOT_IMPLEMENTED`.

### FILE: `sources/security/gnupg/common/shareddefs.h`
- **Purpose:** Shared small enums for cross-module behaviors (pinentry/request origin).
- **Important symbols/config:** `pinentry_mode_t`, `request_origin_t`, parser/stringifier prototypes.
- **Dependencies:** Used by agent/client option-processing code.
- **Integration role:** Prevents duplicated numeric conventions for user-interaction policy and trust/origin routing.
- **Risks/study notes:** Enum values are part of inter-module protocol expectations; changing order/value can break behavior silently.

### FILE: `sources/security/gnupg/common/signal.c`
- **Purpose:** Signal setup, fatal-signal handling, optional cleanup callback, and global block/unblock helpers.
- **Important symbols/config:** `gnupg_init_signals`, `got_fatal_signal`, `gnupg_block_all_signals`, `gnupg_unblock_all_signals`; tracks `caught_fatal_sig`, `caught_sigusr1`.
- **Dependencies:** POSIX signal APIs (`sigaction`/`signal`, `sigprocmask`), logging helpers.
- **Integration role:** Process-level safety net for daemon/tool cleanup and deterministic shutdown behavior.
- **Risks/study notes:** Fatal handler uses async-signal-safe `write` paths intentionally; blocking logic keeps static state and assumes balanced calls; platform branches (`HAVE_DOSISH_SYSTEM`) reduce behavior symmetry.

### FILE: `sources/security/gnupg/common/simple-pwquery.c`
- **Purpose:** Lightweight client for gpg-agent passphrase commands (`GET_PASSPHRASE`, `CLEAR_PASSPHRASE`, generic query).
- **Important symbols/config:** `simple_pw_set_socket`, `simple_pwquery`, `simple_pwclear`, `simple_query`; Assuan transaction flow; environment-to-agent option forwarding (`DISPLAY`, `GPG_TTY`, locale, etc.).
- **Dependencies:** Libassuan, libgcrypt allocators (via header macros), gnupg misc/sys helpers.
- **Integration role:** Reusable non-interactive bridge for components needing passphrase retrieval through an already-running agent.
- **Risks/study notes:** Socket path is global static (`default_gpg_agent_info`); command building relies on custom percent escaping; older-agent compatibility branches intentionally ignore some option errors.

### FILE: `sources/security/gnupg/common/simple-pwquery.h`
- **Purpose:** Public API + compile-time allocator/logging configuration for simple password-query client.
- **Important symbols/config:** Macro-configurable alloc/free hooks when `SIMPLE_PWQUERY_IMPLEMENTATION` is defined; function declarations for query/clear/socket set.
- **Dependencies:** Ties implementation to libgcrypt and gnupg logging when compiled in implementation mode.
- **Integration role:** Allows embedding module with local policy on memory management and logging.
- **Risks/study notes:** Header-level config means compile units must keep consistent macro expectations.

### FILE: `sources/security/gnupg/common/ssh-utils.c`
- **Purpose:** SSH key utility layer: SSH fingerprint generation and public-key export to OpenSSH base64 line format.
- **Important symbols/config:** `ssh_get_fingerprint`, `ssh_get_fingerprint_string`, `ssh_public_key_in_base64`; internal `get_fingerprint`, `sexp_to_sshblob`, stream write helpers.
- **Dependencies:** Libgcrypt sexp/mpi/hash, estream + gpgrt base64 APIs, `get_pk_algo_from_key` from `sexputil.c`.
- **Integration role:** Bridges GnuPG key structures to SSH ecosystem formats and fingerprint conventions.
- **Risks/study notes:** Curve support in ECDSA path is explicit/limited (nistp256/384/521); EdDSA blob handling strips expected prefix byte in certain encodings.

### FILE: `sources/security/gnupg/common/ssh-utils.h`
- **Purpose:** Public declarations for SSH helper operations.
- **Important symbols/config:** Fingerprint raw/string APIs and `ssh_public_key_in_base64`.
- **Dependencies:** Used by agent/key export tooling.
- **Integration role:** Stable interface separating format/encoding details from callers.
- **Risks/study notes:** Caller owns returned allocations from fingerprint APIs.

### FILE: `sources/security/gnupg/common/status.c`
- **Purpose:** Central status-line emitter (`[GNUPG:] ...`) and status-code string lookup.
- **Important symbols/config:** `gnupg_set_status_fd`, `gnupg_status_printf`, `gnupg_status_strings`, `get_status_string`, `get_inv_recpsgnr_code`; global `statusfp`.
- **Dependencies:** Generated status string tables (`status-codes.h`), estream/logging/error helpers.
- **Integration role:** Common reporting channel used by frontends/wrappers parsing machine-readable status output.
- **Risks/study notes:** Global output stream is process-wide mutable state; callers must avoid emitting unsafe newlines in formatted payloads.

### FILE: `sources/security/gnupg/common/status.h`
- **Purpose:** Defines status code enum and status-output API declarations.
- **Important symbols/config:** Large `STATUS_*` enum contract used on status channel; function prototypes for emitters and invalid-recipient/signer code mapping.
- **Dependencies:** Shared across many modules and front-end integrations.
- **Integration role:** Canonical source for status IDs, preserving compatibility with tooling that parses status lines.
- **Risks/study notes:** Enum order/value is externally observable; additions must preserve existing meanings.

### FILE: `sources/security/gnupg/common/stringhelp.c`
- **Purpose:** Broad string/path/text utility collection (search, trim, tokenize, path build, escaping, version compare, formatting, substitution).
- **Important symbols/config:** `memistr/gnupg_memstr`, trim helpers, `make_filename*`, ASCII ctype functions, `percent_escape`, concat/tokenize/split helpers, `compare_version_strings`, `substitute_vars`.
- **Dependencies:** `util.h`, platform APIs (`pwd`, Windows), UTF-8 conversion helpers, sysutils.
- **Integration role:** Foundational utility layer used across nearly all common/agent modules to avoid libc portability gaps and centralize conventions.
- **Risks/study notes:** Many functions intentionally mutate input buffers; path behavior has OS-specific semantics; some helpers are best-effort compatibility shims (e.g., fallback implementations for missing libc calls).

### FILE: `sources/security/gnupg/common/stringhelp.h`
- **Purpose:** Public declarations/macros for string/path/escape/tokenization helpers and compatibility shims.
- **Important symbols/config:** API surface for all helpers in `stringhelp.c`, fallback declarations for absent libc routines, macros like `STR2`.
- **Dependencies:** Included widely as core utility header.
- **Integration role:** Provides one portability and helper contract for cross-platform string handling.
- **Risks/study notes:** Some declarations are conditional on platform feature macros; consumers must compile with consistent config headers.

### FILE: `sources/security/gnupg/common/strlist.c`
- **Purpose:** Linked-list utilities for string collections (add/append/copy/reverse/pop/find/tokenize).
- **Important symbols/config:** `strlist_t` operations: `add_to_strlist*`, `append_to_strlist*`, `tokenize_to_strlist`, `free_strlist(_wipe)`, `strlist_pop(_try)`, `strlist_rev`.
- **Dependencies:** `util.h` allocation helpers, UTF-8 conversion, `trim_spaces`.
- **Integration role:** Reusable container for option lists, tokenized config values, and dynamic string sets.
- **Risks/study notes:** Ownership rules are manual; wipe variant is for sensitive content; tokenize returns `NULL`+`ENOENT` when no tokens (distinguish from allocation failure).

### FILE: `sources/security/gnupg/common/strlist.h`
- **Purpose:** Declares string-list node type and APIs.
- **Important symbols/config:** `struct string_list` (`next`, `flags`, inline char payload), all lifecycle/mutation/query function prototypes.
- **Dependencies:** Used by modules needing lightweight appendable string collections.
- **Integration role:** Stable container interface shared across common components.
- **Risks/study notes:** Inline flexible payload (`char d[1]`) assumes allocations sized correctly by helper functions; callers should not stack-allocate nodes manually.

