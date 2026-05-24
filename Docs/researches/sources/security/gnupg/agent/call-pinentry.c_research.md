# Research: sources/security/gnupg/agent/call-pinentry.c

Source group: `group-026409-710c08628e12`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/security/gnupg/agent/ChangeLog-2011`
- **Purpose**: Historical maintenance log for the `agent/` subtree (actually spanning 2000–2011), ending with a note that manual ChangeLog updates stopped on **2011-12-01** in favor of Git history.
- **Important symbols/config**: Dense reference map of function/option evolution (`pinentry-mode=loopback`, `--allow-loopback-pinentry`, `CACHE_MODE_*`, `--s2k-count`, SSH support paths, scdaemon/tpm2d interactions).
- **Dependencies surfaced**: Repeated API migrations around `libassuan`, `libgpg-error`, `libgcrypt`, `npth/pth`, plus platform conditionals (W32/W32CE).
- **Integration role**: Architectural archaeology index; helps explain why current interfaces in `agent.h`, `call-pinentry.c`, `call-scd.c`, `command*.c`, and `protect*.c` look the way they do.
- **Risks**: Not authoritative for current behavior; includes reverted work and historical compat hacks. Some entries are terse/typoed, so commit-level verification is needed.
- **Study notes**: Best used to trace feature provenance (e.g., loopback pinentry, SSH cache modes, passphrase constraints) and identify cross-file coupling before refactors.

## `sources/security/gnupg/agent/Makefile.am`
- **Purpose**: Automake build manifest for agent binaries, helper tools, and module tests.
- **Important symbols/config**:
  - Targets: `gpg-agent`, `gpg-protect-tool`, `gpg-preset-passphrase`.
  - Conditional sources: `tpm2_sources` under `HAVE_LIBTSS`.
  - Windows resource object gating under `HAVE_W32_SYSTEM`.
  - Test declaration via `module_tests = t-protect`.
- **Dependencies**: `libcommon`, `libcommonpth`, `libsimple-pwquery`, `LIBGCRYPT`, `LIBASSUAN`, `NPTH`, `GPG_ERROR`, `LIBINTL`, `NETLIBS`, `LIBICONV`.
- **Integration role**: Defines compilation/link topology for all core modules and provides the `module_tests` hook consumed by `all-tests.scm`.
- **Risks**: Feature skew across build flags (`HAVE_LIBTSS`, `DISABLE_TESTS`, W32) can hide codepaths; link-order/library macro correctness is critical in this older autotools layout.
- **Study notes**: Treat this as the source of truth for what actually ships and what test binaries exist.

## `sources/security/gnupg/agent/agent.h`
- **Purpose**: Central ABI/API contract for the agent subsystem.
- **Important symbols/config**:
  - Global runtime options: `opt` struct (cache TTLs, pinentry policy, daemon paths, trustlist policy, constraints).
  - Session state: `struct server_control_s` (daemon locals, env/locale, digest/keygrip state, pinentry mode, preset TTL).
  - Core enums/macros: `daemon_type`, `cache_mode_t`, key type enums, debug flags, `MAX_DIGEST_LEN`, `MAX_PASSPHRASE_LEN`.
  - Cross-module function prototypes for pinentry, daemon/scd/tpm2d, key handling, protect/unprotect, trustlist, signing/decrypt.
- **Dependencies**: `gpg-error`, `assuan`, `gcrypt`, and multiple `../common/*` headers (`util`, `membuf`, `session-env`, etc.).
- **Integration role**: Shared interface glue for almost every `agent/*.c` file; dictates control/data flow boundaries.
- **Risks**: Large mutable global/stateful interface increases coupling; thread-safety depends on disciplined locking in implementation files.
- **Study notes**: Read first when mapping call graphs or adding options; many behavior switches are encoded as fields/flags here.

## `sources/security/gnupg/agent/all-tests.scm`
- **Purpose**: Scheme test manifest generator that discovers agent module tests from `Makefile.am`.
- **Important symbols/config**: Loads `makefile.scm`; parses `module_tests`; emits `test::binary` entries with `EXEEXT` and `objdir` handling.
- **Dependencies**: Test framework primitives (`test::binary`, `path-join`), environment (`EXEEXT`, `objdir`), source path resolver (`in-srcdir`).
- **Integration role**: Keeps test runner aligned with automake test declarations without duplicating test lists.
- **Risks**: If `Makefile.am` structure or key names change, discovery breaks silently or partially.
- **Study notes**: To add agent module tests, update `module_tests` in `Makefile.am`; this script auto-picks them up.

## `sources/security/gnupg/agent/cache.c`
- **Purpose**: In-memory cache for passphrases/data/PIN material with TTL policy, mode isolation, and internal-at-rest encryption.
- **Important symbols/config**:
  - TTL defaults and policy: `DEF_CACHE_TTL_DATA`, mode-specific TTL selection, max TTL via `opt`.
  - Encryption path: `init_encryption`, AES128 key-wrap (`GCRY_CIPHER_MODE_AESWRAP`) with random in-memory key.
  - Data model: `cache_item_s`, timer queues (`the_timer_list`, `the_timer_list_new`), mutex `cache_lock`.
  - Public API: `agent_put_cache`, `agent_get_cache`, `agent_flush_cache`, `agent_cache_expiration`, `agent_store_cache_hit`.
- **Dependencies**: `npth` mutex/time APIs, libgcrypt cipher/random, agent globals (`opt`, `agent_kick_the_loop`).
- **Integration role**: Shared credential cache backend used by pinentry/scdaemon/sign/decrypt/key operations.
- **Risks**:
  - Security scope: encryption mainly mitigates plain-memory grep, not full memory-compromise.
  - Complex timer bookkeeping (delta-encoded list + new queue) is correctness-sensitive.
  - Mode/restriction matching is subtle and central to cache isolation.
- **Study notes**: Focus review on expiration recomputation and cache mode matching (`CACHE_MODE_ANY`, `USER`, `NONCE`, `PIN`, `DATA`).

## `sources/security/gnupg/agent/call-daemon.c`
- **Purpose**: Common lifecycle/connection manager for auxiliary daemons (`scdaemon`, `tpm2d`).
- **Important symbols/config**:
  - Mapping: `daemon_modules[DAEMON_MAX_TYPE]`.
  - State structs: per-connection `daemon_local_s`; per-daemon global `daemon_global_s`.
  - Locking and lifecycle: `start_daemon_lock`, `daemon_start`, `daemon_unlock`, `agent_reset_daemon`, `agent_kill_daemon`.
  - Reuse strategy: `primary_ctx` + `primary_ctx_reusable`; optional secondary socket connections.
- **Dependencies**: Assuan process/socket APIs, `npth`, agent option/config state (`opt.*daemon*`, `opt.sigusr2_enabled`), cache flush.
- **Integration role**: Serialization and context ownership layer used by call-sites that need card/TPM daemon operations.
- **Risks**:
  - Shared-state complexity across threads (`in_use`, `invalid`, reusable primary ctx).
  - Daemon-specific shutdown command (`KILLSCD`) called from generic path is explicitly marked as FIXME.
  - Recovery logic around daemon death and context invalidation is subtle.
- **Study notes**: Trace lock boundaries carefully; most correctness depends on `start_daemon_lock` discipline and cleanup ordering.

## `sources/security/gnupg/agent/call-pinentry.c`
- **Purpose**: Serialized pinentry IPC layer for PIN/passphrase prompts, confirmations, and popup UI operations.
- **Important symbols/config**:
  - Global prompt state: `entry_ctx`, `entry_lock`, `popup_tid`, `entry_features`.
  - Core flow: `start_pinentry` → setup options/env/localization → `do_getpin`/`assuan_transact` → `unlock_pinentry`.
  - Major APIs: `agent_askpin`, `agent_get_passphrase`, `agent_get_confirmation`, `agent_popup_message_start/stop`, `agent_clear_passphrase`.
  - Advanced behavior: loopback/cancel modes, quality bar, passphrase constraints, generated passphrase (`GENPIN` + zbase32), status handling (`PINENTRY_STATUS_*`).
- **Dependencies**: Assuan, `npth`, libgcrypt, session env/i18n helpers, `zb32`.
- **Integration role**: Single gate for all user-interactive secret entry; enforces global mutual exclusion and policy mapping from `ctrl`/`opt`.
- **Risks**:
  - Global serialization can become contention/timeout point (`LOCK_TIMEOUT`).
  - Legacy compatibility handling (old Assuan cancel codes, unknown options) increases branch complexity.
  - Batch/loopback behavior differences must be validated by caller expectations.
- **Study notes**: For behavior changes, audit both `agent_askpin` and `agent_get_passphrase` paths; they are similar but not identical and have independent retry/error semantics.

