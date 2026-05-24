# Research: sources/base-system/systemd/src/test/test-coredump-stacktrace.c

Source group: `group-008851-f50f2e3f973d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/systemd/src/test/test-copy.c`
- **Purpose:** Comprehensive tests for file/tree copy helpers (`copy_file*`, `copy_tree*`, `copy_bytes`, atomic copy), including replacement semantics, links, sparse files, locks, and fs-verity preservation.
- **Important symbols/config:** `COPY_REFLINK`, `COPY_REPLACE`, `COPY_MERGE`, `COPY_HARDLINKS`, `COPY_HOLES`, `COPY_LOCK_BSD`, `COPY_VERIFY_LINKED`, `COPY_PRESERVE_FS_VERITY`; denylist via inode hashmap; `UID_INVALID/GID_INVALID`.
- **Dependencies:** Heavy use of systemd util layers (`fileio`, `fs-util`, `tmpfile-util`, `xattr-util`, `chase`, `mkdir`, `rm-rf`) plus kernel APIs (`fallocate`, `SEEK_HOLE`, `FS_IOC_ENABLE_VERITY`, xattrs).
- **Integration role:** Guards copy primitives used across systemd components where metadata fidelity and safety matter (xattrs, symlinks/hardlinks, sockets, locks, fs-verity, truncation signaling).
- **Risks/study notes:** Environment-sensitive behavior (filesystem support for holes/xattrs/fs-verity/reflink, permissions, `/tmp` vs `/var/tmp`) causes skip/error branches; good source for return-code contracts (`0` vs `1` truncation, specific `-errno` expectations).

### `sources/base-system/systemd/src/test/test-core-unit.c`
- **Purpose:** Validates escaping/quoting logic for unit settings and argv-like string vector serialization.
- **Important symbols/config:** `unit_escape_setting()`, `unit_concat_strv()`, flags `UNIT_ESCAPE_EXEC_SYNTAX_ENV`, `UNIT_ESCAPE_EXEC_SYNTAX`, `UNIT_ESCAPE_C`.
- **Dependencies:** `unit.h`, `escape.h`, `strv.h`, test macros/logging.
- **Integration role:** Ensures deterministic escaping for unit-file parsing, Exec* syntax handling, and C-string-compatible output.
- **Risks/study notes:** Tests clarify subtle differences between shell/env/C escaping; useful when modifying parser/formatter behavior to avoid regression in quoting rules.

### `sources/base-system/systemd/src/test/test-coredump-stacktrace.c`
- **Purpose:** Minimal crash generator to produce predictable stack traces.
- **Important symbols/config:** `foo()` → `bar()` → `baz()` call chain with `__attribute__((noinline))`; null dereference in `baz`.
- **Dependencies:** libc `rand`, compiler honoring `noinline`.
- **Integration role:** Fixture binary for coredump/stacktrace tests elsewhere.
- **Risks/study notes:** Optimization/toolchain differences can still affect frames; `noinline` reduces but does not eliminate variability.

### `sources/base-system/systemd/src/test/test-coredump-util.c`
- **Purpose:** Tests coredump filter parsing/mask conversion and AUXV parsing across ELF classes/architectures.
- **Important symbols/config:** `coredump_filter_*` mapping APIs; `parse_auxv()`; constants like `COREDUMP_FILTER_MASK_DEFAULT/ALL`; endianness-gated datasets.
- **Dependencies:** `coredump-util.h`, ELF constants, testdata files under `auxv`.
- **Integration role:** Verifies kernel/core-filter configuration parsing and credential/security extraction from dumped auxv blobs.
- **Risks/study notes:** Coverage depends on curated sample files and host endianness branch; malformed/unknown token handling is a key contract.

### `sources/base-system/systemd/src/test/test-cpu-set-util.c`
- **Purpose:** Exhaustive coverage for CPU set parse/format/DBus serialization helpers.
- **Important symbols/config:** `CPUSet`, `parse_cpu_set`, `cpu_set_to_{string,range_string,mask_string}`, `cpu_set_to_dbus/from_dbus`, `cpu_set_add(_range)`, `cpus_online`.
- **Dependencies:** glibc CPU affinity macros (`CPU_ALLOC_SIZE`, `CPU_COUNT_S`), systemd parser/config glue.
- **Integration role:** Validates `CPUAffinity=` parsing and transport format correctness for manager and DBus APIs.
- **Risks/study notes:** Boundary behavior (max CPU index 8191, overflow `ERANGE`, invalid ranges) is explicit; strong reference for expected mask string encoding layout.

### `sources/base-system/systemd/src/test/test-creds.c`
- **Purpose:** Tests credential file reading/validation and credential encryption/decryption modes.
- **Important symbols/config:** `read_credential_strings_many`, `credential_name_valid`, `credential_glob_valid`, `encrypt_credential_and_warn`, `decrypt_credential_and_warn`; modes like `CRED_AES256_GCM_BY_*`.
- **Dependencies:** env vars `CREDENTIALS_DIRECTORY`, `SYSTEMD_CREDENTIAL_SECRET`; optional TPM2 support (`HAVE_TPM2`); machine-id presence.
- **Integration role:** Protects systemd credential ingestion and cryptographic encapsulation behavior across host/user/TPM2 scopes.
- **Risks/study notes:** Many conditional skips (`machine-id`, crypto backend, TPM2 availability); includes security-relevant mismatch checks (`EDESTADDRREQ` on wrong name).

### `sources/base-system/systemd/src/test/test-crypto-util.c`
- **Purpose:** Validation suite for crypto utility wrappers (key import/export, signatures, digests/HMAC/KDF/cipher/ECDH, hash formatting).
- **Important symbols/config:** `openssl_pubkey_from_pem`, RSA/ECC conversions, `openssl_digest_many`, `openssl_hmac_many`, `kdf_kb_hmac_derive`, `kdf_ss_derive`, `openssl_cipher_many`, `ecc_ecdh`.
- **Dependencies:** OpenSSL/libcrypto dynamic loading via intro (`dlopen_libcrypto`), many fixed known-answer vectors.
- **Integration role:** Ensures deterministic cryptographic primitives used by credential, signature, and secure-communication paths.
- **Risks/study notes:** Backend/algorithm availability can vary (`-EOPNOTSUPP` paths); vectors are high-value regression anchors when touching wrappers or provider config.

### `sources/base-system/systemd/src/test/test-curl-util.c`
- **Purpose:** Tests async curl glue integrated with `sd-event`, including lifecycle, floating slots, explicit slot ownership, cancellation, and concurrency.
- **Important symbols/config:** `CurlGlue`, `CurlSlot`, `curl_glue_perform_async`, callbacks `write_callback`/`on_finished`; file URLs from temp files.
- **Dependencies:** `libcurl` (runtime-loaded), `sd-event`, temp file utilities.
- **Integration role:** Verifies event-loop-safe HTTP/file transfer orchestration abstraction used by higher-level consumers.
- **Risks/study notes:** Cancellation correctness is timing-sensitive but handled with sentinel completion; requires careful ownership (`TAKE_PTR`, slot unref semantics) to avoid callback-after-free bugs.

### `sources/base-system/systemd/src/test/test-daemon.c`
- **Purpose:** Exerciser for daemon notification and listen-fd interfaces plus pidfd inode-id probing.
- **Important symbols/config:** `sd_listen_fds_with_names`, `sd_notify` states (`READY=1`, `RELOADING=1`, `STOPPING=1`), optional duration arg.
- **Dependencies:** `sd-daemon`, `eventfd`, `pidfd_open`, `sd_pidfd_get_inode_id`.
- **Integration role:** Smoke test for service manager protocol interactions and pidfd compatibility handling.
- **Risks/study notes:** Behavior depends on invocation context (socket activation, notification socket); inode-id path has kernel-feature fallback branches.

### `sources/base-system/systemd/src/test/test-data-fd-util.c`
- **Purpose:** Tests `copy_data_fd` across regular files, memfd, and streaming sockets.
- **Important symbols/config:** `copy_data_fd`, content equality helper, forked producer writing ~1.5 MiB through socketpair.
- **Dependencies:** `memfd-util`, `pidref`/fork helpers, UNIX sockets.
- **Integration role:** Validates generic “materialize FD data” primitive used when callers need seekable copies from arbitrary FD types.
- **Risks/study notes:** Stream copy reliability under larger payloads is explicitly checked; confirms semantics after source FD closure/recreation.

### `sources/base-system/systemd/src/test/test-date.c`
- **Purpose:** Parser/formatter tests for timestamp grammar, relative time, timezone tokens, and range limits.
- **Important symbols/config:** `parse_timestamp`, `format_timestamp_style`, `format_timestamp_relative`; hardcoded timezone neutrality by unsetting `TZ`.
- **Dependencies:** `time-util`, zoneinfo presence checks (`Asia/Seoul`).
- **Integration role:** Anchors user-facing time parsing used in CLI/config paths.
- **Risks/study notes:** Includes boundary tests for `time_t` width (`2038` on 32-bit, year 9999 on 64-bit); relative tokens (`today`, `now`, `+2d`) are context-sensitive.

### `sources/base-system/systemd/src/test/test-dev-setup.c`
- **Purpose:** Verifies creation of inaccessible device placeholder nodes and idempotency.
- **Important symbols/config:** `make_inaccessible_nodes`, expected modes `0000`, node types (`reg/dir/fifo/sock/chr/blk`).
- **Dependencies:** Requires `CAP_DAC_OVERRIDE`; filesystem setup under temp root.
- **Integration role:** Ensures sandbox/dev setup logic produces correct deny nodes for service isolation.
- **Risks/study notes:** Char/block nodes may be absent depending on environment; test accepts `ENOENT` in those cases.

### `sources/base-system/systemd/src/test/test-device-nodes.c`
- **Purpose:** Tests escaping of device node names.
- **Important symbols/config:** `encode_devnode_name`; helper compares expected `\xNN` escapes.
- **Dependencies:** `device-nodes.h`, UTF-8 input handling.
- **Integration role:** Protects canonical encoding used in device-node related naming/path serialization.
- **Risks/study notes:** Includes non-ASCII and slash/backslash cases; confirms exactly which chars are escaped.

### `sources/base-system/systemd/src/test/test-devnum-util.c`
- **Purpose:** Tests parsing/formatting and path conversion for device major/minor numbers.
- **Important symbols/config:** `parse_devnum`, `DEVICE_MAJOR_VALID`, `device_path_make_canonical`, `FORMAT_DEVNUM`, pointer conversion macros.
- **Dependencies:** `stat`, real `/dev/*` nodes, optional inaccessible nodes from runtime setup.
- **Integration role:** Validates device identifier handling used in udev/unit and path mapping code.
- **Risks/study notes:** Containerized environments may lack canonical symlink trees (`/dev/char`/`/dev/block`), leading to graceful skips.

### `sources/base-system/systemd/src/test/test-dirent-util.c`
- **Purpose:** Tests directory-entry helpers for type inference and file filtering heuristics.
- **Important symbols/config:** `dirent_ensure_type`, `readdir_ensure_type`, `dirent_is_file`, `dirent_is_file_with_suffix`.
- **Dependencies:** temp dirs/files, optional `symlink`/`mknod` availability.
- **Integration role:** Supports robust directory scanning logic in components that must ignore dot/backup/temp files.
- **Risks/study notes:** d_type may be `DT_UNKNOWN`; tests model fallback behavior and hidden/suffix filters explicitly.

### `sources/base-system/systemd/src/test/test-display-quota.c`
- **Purpose:** CLI-style test utility to query and print user disk quota for one or more paths.
- **Important symbols/config:** `quotactl_fd_with_fallback`, `Q_GETQUOTA`, user resolution via `userdb_by_name`, printed `dqblk` fields and validity mask bits.
- **Dependencies:** quota kernel/filesystem support, sufficient privileges, userdb stack.
- **Integration role:** Diagnostic harness for quota-util correctness and error mapping.
- **Risks/study notes:** Not a pure unit test; runtime behavior heavily environment/privilege dependent (`-ESRCH`, `-EOPNOTSUPP`, privilege errors).

### `sources/base-system/systemd/src/test/test-dlopen-so.c`
- **Purpose:** Verifies all weak/optional shared-library dependencies can be loaded under build feature flags.
- **Important symbols/config:** `ASSERT_DLOPEN` macro checks `HAVE_*` compile-time options vs runtime `dlopen_*` result.
- **Dependencies:** Large set of optional libs (curl, openssl, selinux, pcre2, tpm2, etc.) and systemd wrapper headers.
- **Integration role:** Early detection of SONAME drift/package mismatch in distro environments.
- **Risks/study notes:** Fails when build-time feature matrix and runtime library availability diverge unexpectedly.

### `sources/base-system/systemd/src/test/test-dlopen.c`
- **Purpose:** Minimal loader/unloader test for arbitrary shared objects from argv.
- **Important symbols/config:** `dlopen_safe`, reverse-order `dlclose`.
- **Dependencies:** dynamic linker (`dlfcn`), shared-forward asserts.
- **Integration role:** Simple smoke harness for loader safety utility.
- **Risks/study notes:** No symbol resolution checks; only open/close success semantics.

### `sources/base-system/systemd/src/test/test-dns-domain.c`
- **Purpose:** Extensive DNS domain utility conformance tests: label escaping, wire format conversion, normalization, comparisons, suffix operations, SRV/service parsing, IDNA, reverse mapping.
- **Important symbols/config:** Core APIs like `dns_label_unescape`, `dns_name_to/from_wire_format`, `dns_name_equal/between/endswith`, `dns_service_join/split`, `dns_name_apply_idna`; flags (`DNS_LABEL_LDH`, `DNS_LABEL_NO_ESCAPES`).
- **Dependencies:** `dns-domain.h`, address utilities, optional `libidn2` behavior.
- **Integration role:** Central regression net for resolver/DNS-SD logic correctness and RFC-edge-case handling.
- **Risks/study notes:** Very rich boundary coverage (length limits, escapes, invalid labels, case-insensitivity, root semantics); some expected results vary with IDNA backend strictness.

### `sources/base-system/systemd/src/test/test-ellipsize.c`
- **Purpose:** Tests UTF-8/ANSI-safe truncation with ellipsis for UI/log output.
- **Important symbols/config:** `ellipsize_mem`, `ellipsize`, percent bias parameter, ANSI escape preservation tests, wide-char width checks.
- **Dependencies:** UTF-8 width helpers, terminal columns, ANSI color constants.
- **Integration role:** Protects readable output formatting without breaking multibyte glyphs or escape sequences.
- **Risks/study notes:** Width vs byte-length distinctions are critical; includes infinite-loop regression test around raw ESC handling.

### `sources/base-system/systemd/src/test/test-emergency-action.c`
- **Purpose:** Validates parsing of emergency actions under system vs user runtime scope.
- **Important symbols/config:** `parse_emergency_action`, enums `EMERGENCY_ACTION_*`, `RUNTIME_SCOPE_USER/SYSTEM`.
- **Dependencies:** `emergency-action.h`, `runtime-scope.h`.
- **Integration role:** Ensures policy gating (e.g., reboot/poweroff unsupported in user scope) for unit directives.
- **Risks/study notes:** Good reference for scope-specific acceptance matrix and error codes (`-EOPNOTSUPP`, `-EINVAL`).

### `sources/base-system/systemd/src/test/test-engine.c`
- **Purpose:** Transaction/dependency engine integration test for unit/job manager behavior.
- **Important symbols/config:** `manager_add_job` with `JOB_*`/`JOB_REPLACE|FAIL`, cycle detection (`-EDEADLK`), dependency atom mapping verification, `unit_merge`, slice assignment semantics.
- **Dependencies:** Core manager/service/slice internals, test unit files (`test-engine` data dir), cgroup availability.
- **Integration role:** High-value behavioral test for scheduler/transaction merging/conflict rules and dependency graph invariants.
- **Risks/study notes:** Complex stateful test; can skip if cgroup environment unavailable. Useful map of expected job-merge and dependency-atom uniqueness contracts.

### `sources/base-system/systemd/src/test/test-env-file.c`
- **Purpose:** Broad parser/writer tests for environment files, quoting/escaping, multiline continuation, merge semantics, UTF-8 validation.
- **Important symbols/config:** `load_env_file`, `parse_env_file`, `write_env_file`, `merge_env_file`, `load_env_file_pairs`; multiple crafted fixture strings.
- **Dependencies:** file I/O utilities, shell compatibility checks via `popen`.
- **Integration role:** Ensures env file behavior aligns with shell and systemd-specific parsing expectations.
- **Risks/study notes:** Contains nuanced behavior (comments, escaped newlines, duplicate keys, variable expansion over repeated merges); strong regression source for parser changes.

### `sources/base-system/systemd/src/test/test-env-util.c`
- **Purpose:** Tests environment vector manipulation and variable substitution helpers.
- **Important symbols/config:** `strv_env_*` family (merge/delete/assign/get/clean/validate), `replace_env` and `replace_env_argv`, `putenv_dup`, `setenv_systemd_exec_pid`.
- **Dependencies:** process env (`environ`, `getenv/setenv`), parse/process helpers.
- **Integration role:** Core utility correctness for constructing/sanitizing env blocks passed to spawned units/processes.
- **Risks/study notes:** Highlights distinction between strict and permissive replacement flags; includes tests for malformed names, unset tracking, and environment poisoning cleanup.

### `sources/base-system/systemd/src/test/test-errno-list.c`
- **Purpose:** Verifies errno name tables and numeric↔name mapping behavior.
- **Important symbols/config:** `errno_name_no_fallback`, `errno_from_name`, `ERRNO_NAME`, generated `errno-to-name.inc`.
- **Dependencies:** platform errno set and aliases (`ECANCELLED`, `EREFUSED`).
- **Integration role:** Ensures stable diagnostic formatting and parser behavior across platforms.
- **Risks/study notes:** Alias handling is platform-sensitive; test explicitly accounts for glibc/kernel naming differences.

### `sources/base-system/systemd/src/test/test-errno-util.c`
- **Purpose:** Tests thread-safe error string macros and errno-preservation helpers/macros.
- **Important symbols/config:** `STRERROR`, `STRERROR_OR_EOF`, `PROTECT_ERRNO`, `UNPROTECT_ERRNO`, `RET_GATHER`, transient-error predicates.
- **Dependencies:** `errno-util.h`, stdio helpers.
- **Integration role:** Validates foundational error-handling primitives used throughout systemd.
- **Risks/study notes:** Demonstrates why raw `strerror()` is unsafe for concurrent/multi-call formatting; includes type-width edge cases for transient checks.

### `sources/base-system/systemd/src/test/test-escape.c`
- **Purpose:** Coverage for escaping/unescaping helpers (C-style, hex, octal/decimal, shell quoting, command-line quoting).
- **Important symbols/config:** `cescape`, `xescape_full`, `cunescape` flags (`UNESCAPE_RELAX`, `UNESCAPE_ACCEPT_NUL`), `shell_escape`, `shell_maybe_quote`, `quote_command_line`.
- **Dependencies:** `escape.h`, allocation/util helpers.
- **Integration role:** Ensures consistent escaping across parser, logging, shell-invocation, and serialization paths.
- **Risks/study notes:** Includes malformed/incomplete escape sequences and invalid UTF-8 quoting behavior; useful for checking compatibility changes in shell-quoting policy.

