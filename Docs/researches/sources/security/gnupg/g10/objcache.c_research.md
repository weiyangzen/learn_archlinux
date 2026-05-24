# Research: sources/security/gnupg/g10/objcache.c

Source group: `group-026463-015547209e6e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/security/gnupg/g10/mainproc.c`
- **Purpose:** Central OpenPGP packet-processing engine for decrypt/verify/list flows; builds packet trees, dispatches per-packet handlers, and emits status/log outputs.
- **Important symbols/configuration:** `struct mainproc_context` (`CTX`), global `literals_seen`, `do_proc_packets`, `proc_encrypted`, `proc_plaintext`, `check_sig_and_print`, `proc_tree`, `MAX_NESTING_DEPTH`; heavily driven by global `opt` flags (`list_only`, `list_packets`, `skip_verify`, `ignore_mdc_error`, compliance flags, auto-key-retrieve flags).
- **Dependencies:** `packet.h` parse/build/free APIs, key lookup (`keydb.h`), trust/compliance checks, crypto/digest helpers, keyserver/dirmngr integration, status channel APIs, plaintext/compression/decrypt handlers.
- **Integration role:** This is the main runtime bridge between raw packet parsing and higher-level GPG behaviors (verification semantics, decryption policy, compliance signaling, key retrieval fallback).
- **Risks:** Large state machine with mixed global/context state (`literals_seen`, `glo_ctrl.lasterr`) is regression-prone; legacy compatibility branches (MDC handling, old signature forms) are security-sensitive; many option-dependent branches increase test matrix size.
- **Study notes:** Trace `do_proc_packets` dispatch first, then focus on `proc_encrypted` and `check_sig_and_print`; track where `c->list` is mutated/reset (`release_list`, control packets) to understand signature composition checks.

## `sources/security/gnupg/g10/mdfilter.c`
- **Purpose:** Streaming hash filters for IOBUF reads, including a threaded producer/consumer variant to overlap IO and hashing.
- **Important symbols/configuration:** `md_filter`, `free_md_filter_context`; threaded path `md_thd_filter`, `md_thread`, `struct md_thd_filter_context`, `md_thd_filter_set_md`; control codes `IOBUFCTRL_INIT/UNDERFLOW/FREE/DESC`.
- **Dependencies:** Libgcrypt digest handles, IOBUF filter API, NPth threading primitives (`npth_mutex`, `npth_cond`, `npth_create/join`).
- **Integration role:** Used by signature verification/signing data paths to compute message digests while data streams through filters.
- **Risks:** Correctness relies on strict buffer handoff protocol and EOF signaling; unusual teardown paths could be fragile if `FREE` happens before worker quiescence; concurrency bugs would be subtle.
- **Study notes:** Model the two-slot buffer state machine (`written0/1`, `produce/consume`) and verify all wait/signal transitions.

## `sources/security/gnupg/g10/migrate.c`
- **Purpose:** One-time migration of legacy `secring.gpg` secret keys (pre-2.1) into modern agent-managed storage.
- **Important symbols/configuration:** `migrate_secring`, migration flag filename `V21_MIGRATION_FNAME`, lockfile via `dotlock_*`, agent version gate `>= 2.1.0`.
- **Dependencies:** homedir/path helpers, locking, agent RPC (`agent_get_version`), key import (`import_old_secring`), estream file IO.
- **Integration role:** Startup/maintenance compatibility path to preserve old user key material without repeated imports.
- **Risks:** Partial failure handling depends on flag-file semantics; migration is skipped if flag exists even if earlier import was incomplete; locking correctness is critical under concurrent invocations.
- **Study notes:** Verify when this function is called in startup flow and whether errors are surfaced strongly enough for unattended environments.

## `sources/security/gnupg/g10/misc.c`
- **Purpose:** Broad utility module: algorithm mapping/testing, checksums, option parsing helpers, warnings/deprecation notices, key parameter metadata, weak-digest policy helpers, path helpers, SELinux secure-file tracking hooks.
- **Important symbols/configuration:** `map_*_openpgp_to_gcry`, `openpgp_*_test_algo`, `string_to_*_algo`, `parse_options`, `optsep/argsplit`, `pubkey_get_n*`, `pubkey_nbits`, `additional_weak_digest`, `is_weak_digest`, compliance helpers; compile-time gates (`GPG_USE_*`, `ENABLE_SELINUX_HACKS`, `HAVE_*`).
- **Dependencies:** Global `opt`, libgcrypt APIs, packet/key types, i18n/logging, optional card/SELinux/platform-specific APIs.
- **Integration role:** Shared policy/mechanics layer consumed across keygen, sign/verify, packet parsing, and command-line/config handling.
- **Risks:** “God file” coupling increases maintenance risk; many compile-time branches can hide platform-specific bugs; parsing helpers are permissive and legacy-compatible, so edge-case behavior is easy to misread.
- **Study notes:** For focused study, isolate domains: algorithm mapping, option tokenization, and weak-digest enforcement; ignore unrelated utilities on first pass.

## `sources/security/gnupg/g10/objcache.c`
- **Purpose:** In-memory cache mapping keys (keyid/fingerprint) to primary UID strings to reduce repeated keydb/userid lookups.
- **Important symbols/configuration:** hash tables `uid_table`/`key_table`, bucket limits (`NO_OF_*_BUCKETS`, `MAX_*_PER_BUCKET`), eviction paths in `uid_table_put` and `key_table_put`, APIs `cache_put_keyblock`, `cache_get_uid_bykid`, `cache_get_uid_byfpr`.
- **Dependencies:** key fingerprint/keyid extractors, keyblock packet structures, allocator/logging utilities.
- **Integration role:** Performance optimization layer used after keyblock loads/merges; read-side queries support status/log output paths.
- **Risks:** Concurrency model is intentionally weak (race-tolerant cache semantics, no explicit locks); duplicate keyid handling returns `NULL` (caller must handle ambiguity); memory growth bounded per-bucket but global lifecycle is process-long.
- **Study notes:** Understand that UID items are refcounted but lazily reclaimed; key eviction is usecount-biased via `qsort` half-drop strategy.

## `sources/security/gnupg/g10/objcache.h`
- **Purpose:** Public interface for object-cache operations.
- **Important symbols/configuration:** `objcache_dump_stats`, `cache_put_keyblock`, `cache_get_uid_bykid`, `cache_get_uid_byfpr`.
- **Dependencies:** Relies on `kbnode_t`, OpenPGP keyid/fingerprint types from included headers in consumers.
- **Integration role:** Thin boundary exposing cache services to the rest of `g10`.
- **Risks:** API has no explicit thread-safety contract; callers may assume stronger guarantees than implementation provides.
- **Study notes:** Pair header with `objcache.c` to infer ownership/lifetime expectations of returned UID strings.

## `sources/security/gnupg/g10/openfile.c`
- **Purpose:** File-opening and output filename policy layer for encryption/sign/verify workflows, including overwrite prompts and signature-data file matching.
- **Important symbols/configuration:** `overwrite_filep`, `make_outfile_name`, `ask_outfile_name`, `open_outfile`, `get_matching_datafile`, `open_sigfile`, `try_make_homedir`, `get_openpgp_revocdir`; behavior toggled by `opt.batch`, `opt.outfile`, `opt.answer_yes/no`, `opt.dry_run`, `opt.compat_flags`.
- **Dependencies:** IOBUF APIs, tty/cpr prompt APIs, secure-file checks (`is_secured_file/is_secured_filename`), filesystem helpers.
- **Integration role:** Centralizes user-interactive and noninteractive file decisions, reducing duplication across commands.
- **Risks:** Interactive prompt paths and batch semantics can diverge unexpectedly; embedded filename suggestion is intentionally restricted for security, but compatibility flags can loosen behavior; platform filename rules add edge cases.
- **Study notes:** Follow `open_outfile` decision order (`out_fd` → stdout/pipe → generated name) and how overwrite loops terminate under batch mode.

## `sources/security/gnupg/g10/options.h`
- **Purpose:** Global option/state schema for `gpg`, including runtime toggles, policy flags, keyserver configuration, compliance/debug modes, and shared global control struct.
- **Important symbols/configuration:** giant global `opt` struct; nested `opt.flags`; `glo_ctrl`; trust/compliance enums; debug masks (`DBG_*`); option bitmasks for import/export/list/verify/keyserver behavior.
- **Dependencies:** core project types (`packet.h`, `tofu.h`, compliance/session-env/common types).
- **Integration role:** Contract between CLI/config parsing and almost every execution path; many modules branch directly on `opt`.
- **Risks:** Global mutable state complicates reentrancy/concurrency and testing; bitmask sprawl can create subtle interaction bugs; some comments already note architectural debt.
- **Study notes:** Build a map of high-impact fields (`compliance`, `verify_options`, `keyserver_options`, `flags.require_*`) before tracing behavior in processing modules.

## `sources/security/gnupg/g10/packet.h`
- **Purpose:** Core OpenPGP packet/type definitions and packet-processing API declarations for `g10`.
- **Important symbols/configuration:** packet structs (`PKT_*`), unions (`PACKET`), signature classes and usage flags, parse context `parse_packet_ctx_s`, constants for packet length limits, function prototypes for parse/build/free/check/decrypt/sign paths.
- **Dependencies:** common OpenPGP defs/types, IOBUF, DEK/filter/key structures, libgcrypt MPI types.
- **Integration role:** Foundational ABI-like header tying parser, crypto operations, key management, and message handling modules together.
- **Risks:** Very high coupling and broad surface area; serialized vs derived fields are mixed in structs, so misuse is possible; any structural change has wide blast radius.
- **Study notes:** Distinguish “serialized fields” from “derived/runtime metadata” in each struct; then follow only the APIs relevant to your target path (`parse_packet` + handler pipeline in `mainproc.c`).

