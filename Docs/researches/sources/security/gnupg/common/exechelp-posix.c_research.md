# Research: sources/security/gnupg/common/exechelp-posix.c

Source group: `group-026432-57acd67467a8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/security/gnupg/common/compliance.c`
- **Purpose:** Implements runtime crypto-policy checks for compliance modes (especially `CO_DE_VS`) across public-key, cipher, digest, RNG, and Libgcrypt version/features.
- **Important symbols/config:** `gnupg_initialize_compliance`, `gnupg_pk_is_compliant/allowed`, `gnupg_cipher_is_compliant/allowed`, `gnupg_digest_is_compliant/allowed`, `gnupg_rng_is_compliant`, `gnupg_gcrypt_is_compliant`; globals `initialized`, `module`, `min_compliant_rsa_length`; env/registry override `GNUPG_ASSUME_COMPLIANCE=de-vs`.
- **Dependencies:** Libgcrypt (`gcry_*` APIs/config strings), OpenPGP algo constants, platform gates (`HAVE_W32_SYSTEM`), utility parsing helpers.
- **Integration role:** Central policy gate used by callers to distinguish “what we may generate” vs “what we may accept” and to emit compliance status/notation strings.
- **Risks:** Global mutable state and one-time initialization; compliance cache can become stale after environment/library changes; policy defaults are permissive for non-`CO_DE_VS`; Windows RNG check path is subtle and easy to regress.
- **Study notes:** Track call order (`gnupg_initialize_compliance` first), module-specific mode rules (`GPG` vs `GPGSM`), and the `--compliance` parsing/flag mapping helpers.

## FILE: `sources/security/gnupg/common/compliance.h`
- **Purpose:** Public interface for compliance mode logic.
- **Important symbols/config:** Enums `gnupg_compliance_mode`, `pk_use_case`; flags `PK_ALGO_FLAG_RSAPSS`, `PK_ALGO_FLAG_ECC18`; prototypes for all compliance predicate and option helpers.
- **Dependencies:** `gcrypt.h`, `openpgpdefs.h`.
- **Integration role:** Contract used across components to enforce shared crypto-policy semantics.
- **Risks:** Enum/flag expansion must preserve existing behavior and CLI mapping.
- **Study notes:** Keep header and `compliance.c` switch coverage aligned when adding new algorithms/modes.

## FILE: `sources/security/gnupg/common/convert.c`
- **Purpose:** Hex/binary/text conversion utilities with strict length/delimiter checks.
- **Important symbols/config:** `hex2bin`, `hexcolon2bin`, `bin2hex`, `bin2hexcolon`, `hex2str`, `hex2str_alloc`, `hex2fixedbuf`.
- **Dependencies:** `util.h` helpers (`hexdigitp`, `xtoi_2`, alloc wrappers), `errno`.
- **Integration role:** Shared low-level parser/formatter for key material, fingerprints, config values, and protocol encodings.
- **Risks:** In-place conversion permitted but source may be garbled on error; caller must provide exact expected lengths; mixed delimiter rules differ between functions.
- **Study notes:** Prefer `hex2fixedbuf` when exact-length parsing is required; `hex2str` appends terminating NUL semantics carefully.

## FILE: `sources/security/gnupg/common/dotlock.c`
- **Purpose:** Portable advisory lock mechanism using `.lock` files (hardlink strategy on POSIX, Win32 byte-range locking on Windows).
- **Important symbols/config:** `dotlock_create[_with]`, `dotlock_take`, `dotlock_release`, `dotlock_destroy`, `dotlock_remove_lockfiles`, `dotlock_disable`; handle fields for lock state/mode.
- **Dependencies:** OS syscalls/APIs (`link/open/stat/kill` or `LockFileEx`), optional pthread mutex, util/string wrappers when built inside GnuPG.
- **Integration role:** Core cross-process lock primitive for databases/state files where POSIX record locking is unreliable.
- **Risks:** Documented stale-lock race window on POSIX; Windows path marked non-thread-safe; correctness depends on filesystem semantics (hardlink support, NFS/CIFS quirks); callback behavior affects diagnostics and cancellation.
- **Study notes:** Understand two modes (`hardlink` vs `O_EXCL`) and stale lock detection (`pid + nodename`) before modifying retry/timeout logic.

## FILE: `sources/security/gnupg/common/dotlock.h`
- **Purpose:** Public API and constants for dotlock subsystem.
- **Important symbols/config:** `dotlock_t`, `enum dotlock_reasons`, flags `DOTLOCK_LOCK_BY_PARENT`, `DOTLOCK_LOCKED`; optional symbol prefixing via `DOTLOCK_EXT_SYM_PREFIX`.
- **Dependencies:** None beyond C ABI.
- **Integration role:** Stable interface for callers and for embedding outside GnuPG with namespacing support.
- **Risks:** Prefix macro misuse can break linkage; callback reason semantics should remain stable.
- **Study notes:** Use `dotlock_create_with` when you need custom logging/cancel behavior.

## FILE: `sources/security/gnupg/common/dynload.h`
- **Purpose:** Uniform dynamic loading interface (`dlopen`-style) across POSIX and MinGW.
- **Important symbols/config:** POSIX passthrough `<dlfcn.h>`; MinGW inline wrappers for `dlopen/dlsym/dlerror/dlclose`.
- **Dependencies:** Windows loader APIs on MinGW (`LoadLibraryEx`, `GetProcAddress`).
- **Integration role:** Allows runtime feature loading with one include.
- **Risks:** Windows wrapper behavior is not fully `dl*`-equivalent (error reporting and handle lifecycle semantics differ), so portability edge cases are possible.
- **Study notes:** Audit call sites expecting strict POSIX `dlerror`/`dlclose` behavior.

## FILE: `sources/security/gnupg/common/exaudit.awk`
- **Purpose:** Build-time extractor for audit event codes from `audit.h`.
- **Important symbols/config:** Scans between `AUDIT_NULL_EVENT` and `AUDIT_LAST_EVENT`, emits tab-separated `code symbol description`.
- **Dependencies:** AWK; source format assumptions for `audit.h`.
- **Integration role:** Generates derived tables/docs without hand-maintaining code numbers.
- **Risks:** Fragile to header formatting/name-pattern changes.
- **Study notes:** Keep enum naming and sentinel markers stable if tooling depends on this output.

## FILE: `sources/security/gnupg/common/exechelp-posix.c`
- **Purpose:** POSIX helpers for FD management and pipe creation for subprocess execution infrastructure.
- **Important symbols/config:** `get_max_fds`, `close_all_fds`, `get_all_open_fds`, `gnupg_create_inbound_pipe`, `gnupg_create_outbound_pipe`, `gnupg_create_pipe`, `gnupg_close_pipe`.
- **Dependencies:** `getrlimit/sysconf`, Linux `/proc/self/fd` optimization, estream APIs.
- **Integration role:** Shared plumbing for process-launch code (`exectool` and related modules).
- **Risks:** FD exception list must be sorted; portability varies with platform limits/procfs availability.
- **Study notes:** Linux fast-path reduces close-loop overhead significantly; preserve this when refactoring.

## FILE: `sources/security/gnupg/common/exechelp-w32.c`
- **Purpose:** Windows counterpart of execution helpers with inheritable-handle pipe setup.
- **Important symbols/config:** `create_inheritable_pipe`, same public helper API as POSIX file.
- **Dependencies:** Win32 handle APIs, `_open_osfhandle`, estream system-handle open.
- **Integration role:** Normalizes pipe/FD behavior for higher-level process code on Windows.
- **Risks:** `close_all_fds` is a no-op on Windows by design; handle inheritance mistakes can leak handles into children.
- **Study notes:** Track `GNUPG_PIPE_*` flags carefully; they directly control inheritable ends.

## FILE: `sources/security/gnupg/common/exechelp.h`
- **Purpose:** Cross-platform header for process execution helper primitives.
- **Important symbols/config:** FD utility prototypes, pipe creation APIs, `GNUPG_PIPE_*` enum values.
- **Dependencies:** gpg-error and estream types via included project headers.
- **Integration role:** Shared contract for POSIX/W32 implementations.
- **Risks:** Behavior differences between implementations must stay documented and acceptable to callers.
- **Study notes:** Keep comments about inheritance semantics synchronized with both C files.

## FILE: `sources/security/gnupg/common/exectool.c`
- **Purpose:** High-level utility to run helper programs with streamed stdin/stdout/stderr handling and optional status-line callback parsing.
- **Important symbols/config:** `gnupg_exec_tool_stream`, `gnupg_exec_tool`; internal `read_and_log_stderr`, `copy_buffer_*`; marker replacement `-&@INEXTRA@`.
- **Dependencies:** `gpgrt_process_spawn`/spawn actions, estream poll/read/write, logging, membuf.
- **Integration role:** Common subprocess execution path used by components invoking other GnuPG tools.
- **Risks:** Temporarily mutates `argv` for inextra FD injection (explicitly non-thread-safe hack); nonblocking I/O + flush/error paths are subtle; buffer growth required for status callback correctness.
- **Study notes:** Distinguish stderr status channel (`[GNUPG:]`) from normal logs; review cleanup/termination path on partial failures.

## FILE: `sources/security/gnupg/common/exectool.h`
- **Purpose:** Public interface for exectool wrappers.
- **Important symbols/config:** `exec_tool_status_cb_t`, `gnupg_exec_tool`, `gnupg_exec_tool_stream`.
- **Dependencies:** gpg-error and estream types.
- **Integration role:** Stable API for tool invocation and status parsing by higher modules.
- **Risks:** Callback mutability contract (`args` modifiable) must be preserved.
- **Study notes:** Use stream variant for large or incremental I/O; string variant for simple request/response.

## FILE: `sources/security/gnupg/common/exstatus.awk`
- **Purpose:** Build-time extractor for `STATUS_*` constants from `status.h`.
- **Important symbols/config:** Prints numeric index, symbol name, and suffix description.
- **Dependencies:** AWK and stable header format.
- **Integration role:** Generates derived status code listings.
- **Risks:** Formatting-sensitive parser.
- **Study notes:** Keep enum declaration style compatible with the regex (`^[ \t]+STATUS_...`).

## FILE: `sources/security/gnupg/common/fwddecl.h`
- **Purpose:** Minimal forward declaration header for `struct server_control_s`.
- **Important symbols/config:** `typedef struct server_control_s *ctrl_t`.
- **Dependencies:** None.
- **Integration role:** Reduces include coupling where only opaque control pointer is needed.
- **Risks:** Low; mainly ABI/name consistency.
- **Study notes:** Include this instead of full control-struct headers where possible.

## FILE: `sources/security/gnupg/common/gc-opt-flags.h`
- **Purpose:** Defines stable external option flag bits used by `gpgconf` backends/frontends.
- **Important symbols/config:** `GC_OPT_FLAG_DEFAULT`, `DEF_DESC`, `NO_ARG_DESC`, `NO_CHANGE`; warning not to renumber existing flags.
- **Dependencies:** None.
- **Integration role:** Shared cross-component/UI protocol surface.
- **Risks:** Bit value changes are external-interface breaks.
- **Study notes:** Add only new bits; never repurpose existing ones.

## FILE: `sources/security/gnupg/common/get-passphrase.c`
- **Purpose:** Passphrase retrieval/clearing via `gpg-agent` (Assuan protocol).
- **Important symbols/config:** `gnupg_prepare_get_passphrase`, `gnupg_get_passphrase`, `gnupg_clear_passphrase`; static `agent_ctx`; `GET_PASSPHRASE --data --repeat`.
- **Dependencies:** Assuan, `asshelp` startup logic, membuf, secure memory path, pinentry foreground-window handling.
- **Integration role:** Centralized passphrase UX and cache interaction for clients.
- **Risks:** Explicitly not thread-safe (shared static context/args); command-line length limits for escaped messages; secure-data handling relies on correct wipe path.
- **Study notes:** Read `default_inq_cb` behavior for `PINENTRY_LAUNCHED`; legacy cancel code normalization is compatibility-critical.

## FILE: `sources/security/gnupg/common/get-passphrase.h`
- **Purpose:** API declarations for agent-based passphrase operations.
- **Important symbols/config:** prepare/get/clear prototypes; `session_env_t` integration.
- **Dependencies:** `session-env.h`, gpg-error types.
- **Integration role:** Shared interface for components delegating passphrase prompts to agent.
- **Risks:** Caller must honor lifetime/encoding assumptions of string parameters.
- **Study notes:** Call `prepare` before first use in a process.

## FILE: `sources/security/gnupg/common/gettime.c`
- **Purpose:** Time abstraction/utilities: fake time modes, ISO parsing/formatting, epoch conversion, date arithmetic, and printable timestamps.
- **Important symbols/config:** `gnupg_get_time`, `gnupg_set_time`, `timegm_u64`, `isotime2epoch[_u64]`, `string2isotime`, `parse_timestamp`, `add_seconds_to_isotime`, `add_days_to_isotime`.
- **Dependencies:** libc time APIs, optional locale/nl_langinfo, Windows time conversion APIs.
- **Integration role:** Canonical time logic for crypto metadata, validity checks, and test time-warping.
- **Risks:** Several routines use static buffers (not reentrant); non-Windows `timegm` fallback manipulates `TZ` (not thread-safe); 32-bit `time_t` edge-case behavior is guarded but complex.
- **Study notes:** Distinguish strict machine format (`YYYYMMDDThhmmss`) from human format parsing and delimiter rules.

## FILE: `sources/security/gnupg/common/gettime.h`
- **Purpose:** Public API/type definitions for `gettime.c`.
- **Important symbols/config:** `gnupg_isotime_t` (16-byte buffer), `GNUPG_ISOTIME_NONE`, conversion/manipulation prototypes.
- **Dependencies:** `<time.h>`, `<gpg-error.h>`, integer types.
- **Integration role:** Shared time utility contract across the codebase.
- **Risks:** API consumers must respect fixed buffer sizes and return-value sentinels.
- **Study notes:** Prefer this API over ad-hoc time parsing in callers for consistency.

## FILE: `sources/security/gnupg/common/gnupg.ico`
- **Purpose:** Binary Windows icon resource.
- **Important symbols/config:** Multiple embedded icon sizes/color depths.
- **Dependencies:** Windows resource/tooling pipeline.
- **Integration role:** Branding/UI asset for Windows executables/installers.
- **Risks:** Not source-readable; edits should use icon tooling to avoid corruption.
- **Study notes:** Treat as binary artifact in diffs/reviews.

## FILE: `sources/security/gnupg/common/gpgrlhelp.c`
- **Purpose:** Optional readline integration shim that installs hooks into tty layer without forcing direct readline dependency everywhere.
- **Important symbols/config:** `gnupg_rl_initialize`; hook wiring to `tty_private_set_rl_hooks`; history read/write wrapper.
- **Dependencies:** `HAVE_LIBREADLINE`, GNU readline/history APIs, common tty hook API.
- **Integration role:** Enables interactive command/history/completion behavior in tools that use libcommon tty abstraction.
- **Risks:** Behavior is compile-time optional; history semantics depend on caller-provided mode/line limits.
- **Study notes:** Read/write history wrapper has nuanced mode matrix (clear/truncate/read-range).

## FILE: `sources/security/gnupg/common/helpfile.c`
- **Purpose:** Template/help text loader by key from locale-specific text files in sysconf/datadir.
- **Important symbols/config:** `gnupg_get_template`, `gnupg_get_help_string`; flags like `GET_TEMPLATE_CURRENT_LOCALE`, `GET_TEMPLATE_SUBST_ENVVARS`, `GET_TEMPLATE_CRLF`.
- **Dependencies:** estream I/O, locale helpers, membuf, env substitution, filesystem dir helpers.
- **Integration role:** Runtime configurable/help messaging mechanism with locale fallback chain.
- **Risks:** Parser is format-sensitive (`.<key>` blocks, dot-escape rules, line length caps); malformed files log errors and may silently skip content.
- **Study notes:** Fallback order is locale+territory, locale-only, then default domain file unless restricted by flags.

## FILE: `sources/security/gnupg/common/homedir.c`
- **Purpose:** Determines/normalizes GnuPG home and runtime directories, module path resolution, portable-install handling, socket path policy, and gpgconf.ctl overrides.
- **Important symbols/config:** `gnupg_homedir`, `gnupg_set_homedir`, `gnupg_socketdir`, `gnupg_sysconfdir`, `gnupg_module_name`, `_gnupg_socketdir_internal`; `gpgconf_ctl` parsed keys (`gnupg`, `rootdir`, `sysconfdir`, `socketdir`, `portable`, `.enable`).
- **Dependencies:** platform APIs (Win32 folders/registry/proc path), filesystem/stat, hashing (`gcry_md_hash_buffer`), base32 (`zb32`), many util path helpers.
- **Integration role:** Central path authority for almost all components and helper executable discovery.
- **Risks:** Security-sensitive directory permission checks (especially socket dir) are complex; many static cached values with “leaked on purpose” lifetime; platform-specific fallback chains can diverge subtly.
- **Study notes:** Understand precedence order (`portable`/ctl/env/default) and non-default homedir hashing behavior for socket subdirs.

## FILE: `sources/security/gnupg/common/host2net.h`
- **Purpose:** Endian conversion macros/inlines for network-order serialization/deserialization.
- **Important symbols/config:** `ulongtobuf`, `ushorttobuf`, `buf16_to_*`, `buf32_to_*`.
- **Dependencies:** project integer typedefs (`types.h`).
- **Integration role:** Shared low-level binary encoding helpers used in protocol and packet code.
- **Risks:** Caller must ensure buffer length/alignment expectations; macro arguments should avoid side effects.
- **Study notes:** Prefer typed inline readers (`buf32_to_u32`, etc.) for clarity and portability.

