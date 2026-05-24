# Research: sources/security/gnupg/common/t-openpgp-oid.c

Source group: `group-026435-03b476a2e8a9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/security/gnupg/common/sysutils.c`
- **Purpose:** Cross-platform system utility layer (file/dir ops, temp files, sleep, env vars, fd/handle translation, user switching, inotify helpers, socket-name lookup).
- **Important symbols/config:** `gnupg_dir_s`, `allow_special_filenames`, Windows flags (`inhibit_set_foregound_window`, `no_translate_sys2libc_fd`), `gnupg_parse_fdstr`, `check_special_filename`, `gnupg_tmpfile`, `gnupg_rename_file`, `gnupg_chuid`, `gnupg_inotify_*`; heavy `HAVE_W32_SYSTEM`/`HAVE_INOTIFY_INIT`/`USE_NPTH` gating.
- **Dependencies:** libc/posix (`open`, `rename`, `stat`, `setrlimit`, `setuid`, `inotify`, `socket`), Windows APIs (`CreateFileW`, `DeleteFileW`, `AllowSetForegroundWindow`, token APIs), libgcrypt nonce generation, gpgrt wrappers (`gpgrt_mkdir/chdir/getcwd/access`), estream/Assuan types.
- **Integration role:** Core portability shim consumed broadly by common and higher-level GnuPG components; hides OS differences and normalizes error handling/logging.
- **Risks/gaps:** Windows errno mapping can drift; sharing-violation retry loops can block indefinitely; many platform-specific branches are hard to exhaustively test; special `-&NNN` filename path can be misuse-prone if enabled; `gnupg_mkdtemp`/tmp logic is custom and security-sensitive.
- **Study notes:** Track callers of `gnupg_check_special_filename` and `gnupg_rename_file` (signal-block contract), and verify inotify paths only execute with both `USE_NPTH` and inotify support.

## `sources/security/gnupg/common/sysutils.h`
- **Purpose:** Public interface for `sysutils.c`.
- **Important symbols/config:** `gnupg_fd_t` abstraction (HANDLE-like on Windows, `int` on POSIX), fd conversion macros (`INT2FD`, `FD2INT`, `GNUPG_INVALID_FD`), `gnupg_dir_t`/`gnupg_dirent_t` API, prototypes for wrappers and helpers.
- **Dependencies:** `gpg-error`/estream types via included common headers; optional `<sys/stat.h>`.
- **Integration role:** Contract boundary for platform-neutral call sites.
- **Risks/gaps:** API semantics vary by platform (notably fd vs handle); consumers must respect ownership/validity rules for `gnupg_dirent_t` buffer lifetime.

## `sources/security/gnupg/common/t-ccparray.c`
- **Purpose:** Unit test for `ccparray` dynamic const-char* array behavior.
- **Important symbols/config:** `ccparray_init/put/get`; verifies element counting including a `NULL` inserted as regular element.
- **Dependencies:** `util.h`, `ccparray.h`.
- **Integration role:** Guards argument-vector style container behavior.
- **Risks/gaps:** Minimal validation (mostly count/path); does not inspect element content ordering deeply.

## `sources/security/gnupg/common/t-convert.c`
- **Purpose:** Module tests for hex/bin/string conversion helpers.
- **Important symbols/config:** `hex2bin`, `hexcolon2bin`, `bin2hex`, `bin2hexcolon`, `hex2str`, `hex2str_alloc`, `hex2fixedbuf`; extensive valid/invalid vectors and boundary lengths.
- **Dependencies:** `util.h`.
- **Integration role:** Protects low-level parsing/encoding logic used across crypto/key IO.
- **Risks/gaps:** `fail` macro does not exit (commented out), so process may return success despite failures unless manually inspected.

## `sources/security/gnupg/common/t-dotlock.c`
- **Purpose:** Standalone stress-style test harness for `dotlock.c`.
- **Important symbols/config:** Includes `dotlock.c` directly; looped `dotlock_take/release`; `--one-shot`/`--silent`; signal/CTRL-C stop logic.
- **Dependencies:** OS APIs, `dotlock.h`; Windows-only local compatibility helpers.
- **Integration role:** Exercises lock creation/contention loop behavior outside full framework.
- **Risks/gaps:** Mostly behavioral smoke test; no deterministic race orchestration; long-running by default.

## `sources/security/gnupg/common/t-exechelp.c`
- **Purpose:** Tests helpers in `exechelp.c` (FD enumeration/closure and stream writing path).
- **Important symbols/config:** `test_close_all_fds` (POSIX), `run_server` (`--server`) writes 12KB in chunks through estream syshd.
- **Dependencies:** `util.h`, `sysutils.h`, `exechelp.h`, estream.
- **Integration role:** Validates process-exec support primitives and descriptor hygiene.
- **Risks/gaps:** FD tests are explicitly “crude”; path and behavior differ by platform.

## `sources/security/gnupg/common/t-exectool.c`
- **Purpose:** Tests `gnupg_exec_tool` command execution/capture behavior.
- **Important symbols/config:** Runs `/bin/true`, `/bin/false`, `/bin/cat`; checks exit-error mapping, binary-safe I/O length/terminator rules.
- **Dependencies:** `util.h`, `exectool.h`, estream.
- **Integration role:** Regression guard for subprocess capture utility.
- **Risks/gaps:** Hardcoded Unix paths; skips tests if binaries unavailable; limited Windows relevance.

## `sources/security/gnupg/common/t-gettime.c`
- **Purpose:** Tests date/time parsing and conversion helpers.
- **Important symbols/config:** `scan_secondsstr`, `isotime2epoch`, `epoch2isotime`, `string2isotime`, `isodate_human_to_tm`; includes overflow and format-acceptance vectors.
- **Dependencies:** `util.h`.
- **Integration role:** Protects validity/round-trip behavior of time parsing used in key metadata and policy.
- **Risks/gaps:** Some expectations depend on `time_t` width (`SIZEOF_TIME_T > 4` guards).

## `sources/security/gnupg/common/t-helpfile.c`
- **Purpose:** CLI test driver for help/template retrieval.
- **Important symbols/config:** `gnupg_get_template(domain,key,flags)` with `GET_TEMPLATE_SUBST_ENVVARS` and `GET_TEMPLATE_CRLF`; `i18n_init`.
- **Dependencies:** `util.h`, `i18n.h`.
- **Integration role:** Manual/automation probe for localized template lookup.
- **Risks/gaps:** Only checks presence; content correctness is not asserted.

## `sources/security/gnupg/common/t-iobuf.c`
- **Purpose:** Functional tests for iobuf filter stack, buffering, and line-reading behavior.
- **Important symbols/config:** Custom filters (`every_other_filter`, `double_filter`, `content_filter`), `iobuf_read_line`, push-filter after partial reads/writes.
- **Dependencies:** `iobuf.h`, `stringhelp.h`.
- **Integration role:** Verifies I/O pipeline semantics used by packet/key processing.
- **Risks/gaps:** Assertion-heavy (depends on assertions enabled); targeted scenarios, not fuzz-like coverage.

## `sources/security/gnupg/common/t-mapstrings.c`
- **Purpose:** Regression tests for static string/macro mapping utilities.
- **Important symbols/config:** `map_static_macro_string`, `map_static_strings`; validates substitution and stable returned pointer reuse.
- **Dependencies:** `t-support.h`, `stringhelp.h`.
- **Integration role:** Guards deterministic static text mapping used in UI/help/version strings.
- **Risks/gaps:** Relies on cache-like internals; no concurrency checks.

## `sources/security/gnupg/common/t-mbox-util.c`
- **Purpose:** Tests mailbox extraction/normalization and DNS name validation.
- **Important symbols/config:** `mailbox_from_userid(..., no_sub)`, `is_valid_domain_name`; optional `--filter` stream mode.
- **Dependencies:** `util.h`, `mbox-util.h`.
- **Integration role:** Validates email/user-id parsing used in key/user metadata flows.
- **Risks/gaps:** Intentionally tolerates some non-RFC patterns; behavior is GnuPG-specific, not strict RFC conformance.

## `sources/security/gnupg/common/t-name-value.c`
- **Purpose:** Broad tests for name-value container parsing, mutation, and private-key embedding.
- **Important symbols/config:** `nvc_parse`, `nvc_write`, `nvc_set/add/delete`, `nvc_get_private_key`, private-key mode toggle.
- **Dependencies:** `util.h`, `name-value.h`, libgcrypt S-expressions, estream.
- **Integration role:** Protects extended private-key text format parsing/writing and in-memory editing.
- **Risks/gaps:** Assert-driven; complex but still deterministic vectors only; special `Key:` handling can be easy to break.

## `sources/security/gnupg/common/t-openpgp-oid.c`
- **Purpose:** Tests OpenPGP OID conversion and curve/keyalgo naming utilities.
- **Important symbols/config:** `openpgp_oid_from_str/to_str`, `openpgp_oid_is_ed25519`, `openpgp_enum_curves`, `get_keyalgo_string`.
- **Dependencies:** `util.h`, libgcrypt MPI/PK constants.
- **Integration role:** Ensures stable OID and algorithm naming used in key display/interoperability logic.
- **Risks/gaps:** Curve availability can vary by crypto backend build; partial assumptions about standard curves.

## `sources/security/gnupg/common/t-percent.c`
- **Purpose:** Tests percent/plus escaping and unescaping routines.
- **Important symbols/config:** `percent_plus_escape/unescape(_inplace)`, `percent_data_escape` (plus and non-plus modes), includes embedded-NUL cases.
- **Dependencies:** `util.h`.
- **Integration role:** Guards URL-ish/transport escaping primitives.
- **Risks/gaps:** Unescape tests reuse plus-decoder for some prefix checks (explicitly noted edge behavior).

## `sources/security/gnupg/common/t-recsel.c`
- **Purpose:** Tests record-selection expression parser/evaluator.
- **Important symbols/config:** `recsel_parse_expr`, `recsel_select`; covers substring, case flags, anchors, numeric/string comparisons, truthiness predicates.
- **Dependencies:** `util.h`, `recsel.h`.
- **Integration role:** Protects selection/filter language behavior.
- **Risks/gaps:** File itself notes missing tests for more complex combined conditions.

## `sources/security/gnupg/common/t-session-env.c`
- **Purpose:** Tests session environment object CRUD/default resolution.
- **Important symbols/config:** `session_env_putenv/setenv/getenv/getenv_or_default/listenv`; mass add/delete loops.
- **Dependencies:** `util.h`, `session-env.h`.
- **Integration role:** Validates controlled env propagation for subprocess/session handling.
- **Risks/gaps:** Platform-dependent defaults (e.g., `HOME`) reduce strict portability of some expectations.

## `sources/security/gnupg/common/t-sexputil.c`
- **Purpose:** Tests S-expression utility functions around signatures/keys and ECC point normalization.
- **Important symbols/config:** `hash_algo_from_sigval`, RSA pubkey canon encode/decode, `cmp_canon_sexp`, `uncompress_ecc_q_in_canon_sexp`.
- **Dependencies:** `util.h`, libgcrypt sexp/MPI.
- **Integration role:** Guards key material serialization and compatibility helpers.
- **Risks/gaps:** Behavior may depend on backend curve support (brainpool fallback warning path present).

## `sources/security/gnupg/common/t-ssh-utils.c`
- **Purpose:** Tests SSH fingerprint generation from protected private-key S-expressions.
- **Important symbols/config:** `ssh_get_fingerprint_string` for SHA256/MD5; sample key vectors; FIPS-mode handling and expected failures.
- **Dependencies:** `util.h`, `ssh-utils.h`, libgcrypt.
- **Integration role:** Validates SSH-export/interoperability fingerprint consistency.
- **Risks/gaps:** Large embedded fixtures are brittle; FIPS behavior is branchy and environment-dependent.

## `sources/security/gnupg/common/t-stringhelp.c`
- **Purpose:** Large regression suite for string/path/version/text-format helpers.
- **Important symbols/config:** tests for `percent_escape`, filename comparison/builders, tokenizers/splitters, `format_text`, `compare_version_strings`, `replace_substr`, `substitute_envvars`.
- **Dependencies:** `t-support.h`, `sysutils.h`, `stringhelp.h`, optional passwd APIs.
- **Integration role:** Protects many utility routines used across command parsing, formatting, and path handling.
- **Risks/gaps:** Extensive but table-driven only; helper `stresc` is only for diagnostics and appears fragile, so debugging output itself may misbehave if modified.

## `sources/security/gnupg/common/t-strlist.c`
- **Purpose:** Regression tests for string-list operations.
- **Important symbols/config:** `strlist_rev`, `tokenize_to_strlist`, list length/content validation with existing-prefix preservation.
- **Dependencies:** `strlist.h`, `t-support.h`.
- **Integration role:** Guards list primitives used in option and token aggregation flows.
- **Risks/gaps:** Error-path expectation tied to specific errno-to-gpg mapping (`ENOENT`).

## `sources/security/gnupg/common/t-support.c`
- **Purpose:** Test-support implementation: memory wrappers and minimal stubs.
- **Important symbols/config:** `gcry_xmalloc/xcalloc/xrealloc/xstrdup`, `gcry_free`; out-of-memory hard fail; stubbed `gpg_err_code_*` with `assert`.
- **Dependencies:** libc; optional interaction with gpg-error inlining behavior.
- **Integration role:** Provides deterministic allocator/error behavior for regression binaries without full runtime.
- **Risks/gaps:** Stub functions intentionally abort if unexpectedly called; can hide integration issues until runtime.

## `sources/security/gnupg/common/t-support.h`
- **Purpose:** Shared header for regression tests (allocator macro remaps, `fail/pass`, utility macros).
- **Important symbols/config:** `xmalloc`→`gcry_xmalloc` remaps, `DIM`, static `errcount` and `no_exit_on_fail`, `LEAN_T_SUPPORT` gate.
- **Dependencies:** `gpg-error.h`, stdlib/stdio.
- **Integration role:** Normalizes test infrastructure and failure accounting across many test files.
- **Risks/gaps:** Static globals in header are per-translation-unit; behavior can surprise if reused differently.

## `sources/security/gnupg/common/t-sysutils.c`
- **Purpose:** Minimal module test for `gnupg_tmpfile`.
- **Important symbols/config:** Opens multiple temp files, writes/rewinds/reads fixed string, closes all.
- **Dependencies:** `util.h`, `sysutils.h`.
- **Integration role:** Smoke test for temporary-file wrapper across runtime.
- **Risks/gaps:** Very narrow coverage; file itself notes missing tests for `setenv`/`unsetenv`.

## `sources/security/gnupg/common/t-timestuff.c`
- **Purpose:** Regression tests for `timegm`/`gmtime` round-trip behavior.
- **Important symbols/config:** `test_timegm` table includes epoch/boundary cases; fallback to `mktime` with forced `TZ=UTC` when `timegm` unavailable.
- **Dependencies:** `mischelp.h`, `t-support.h`, libc time APIs.
- **Integration role:** Guards UTC conversion correctness and boundary behavior (including 2038-adjacent values).
- **Risks/gaps:** Still constrained by platform `time_t` range and libc behavior differences.

