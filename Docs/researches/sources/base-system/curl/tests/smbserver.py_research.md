# Research: sources/base-system/curl/tests/smbserver.py

Source group: `group-001375-d51e8b5b57df`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/curl/tests/servers.pm`
- **Purpose:** Central test-harness server orchestrator for curl tests: discovers capabilities, starts/stops protocol servers, verifies responsiveness, tracks ports/PIDs/certs, and expands `%VARIABLES` in test files.
- **Important symbols/config:** `%run`, `%PORT`, `%doesntrun`, `%serverpidfile`, `%serverportfile`, `%protofunc`; exported `initserverconfig`, `serverfortest`, `stopserver(s)`, `subvariables`, `localhttp`; uses dynamic ports (`getfreeport`) and per-server pid/port/log files.
- **Dependencies:** `serverhelp`, `sshhelp`, `pathhelp`, `processhelp`, `globalconfig`, `testutil`, plus helper server scripts (`http-server.pl`, `sshserver.pl`, `secureserver.pl`, `smbserver.py`, etc.).
- **Integration role:** Called from `runtests.pl` path to satisfy per-test server requirements; enforces protocol prerequisites (stunnel, gnutls-serv SRP, ssh/sftp tools), and keeps dependent servers coherent (e.g., `http` with `http/2` and `http/3` proxy servers).
- **Risks:** Heavy global mutable state; many protocol-specific branches; PID-file races/false stale PID detection; subtle dependency stop/start cascades; platform divergence (Windows/OpenSSH-Windows path and PID behavior).
- **Study notes:** Focus first on `startservers`, `run*server`, and `verify*` flows; then `subvariables` to understand test template substitutions and port mapping conventions.

## `sources/base-system/curl/tests/smbserver.py`
- **Purpose:** Custom SMB test server (impacket-based) used by curl tests, including synthetic files for health-check (`verifiedserver`) and test-data-backed responses.
- **Important symbols/config:** `TestSmbServer`, `create_and_x` hook for `SMB_COM_NT_CREATE_ANDX`; magic shares `SERVER_MAGIC`/`TESTS_MAGIC`; `VERIFIED_RSP` emits `WE ROOLZ: {pid}`; `ShutdownHandler` enables signal-driven clean shutdown.
- **Dependencies:** `impacket` (`smb`, `smbserver`, NT error codes), local `util.TestData` and `ClosingFileHandler`.
- **Integration role:** Launched by `servers.pm` (`runsmbserver`), then verified via curl SMB request parsing expected `WE ROOLZ` marker.
- **Risks:** Hooks protocol internals (fragile across impacket changes); temporary file lifecycle must be clean; only read/open disposition supported; limited error-path robustness.
- **Study notes:** Trace `create_and_x -> get_server_path/get_test_path -> write_to_fid`; this is the core behavior curl relies on.

## `sources/base-system/curl/tests/sshhelp.pm`
- **Purpose:** Shared SSH/SFTP utility module for locating binaries, path candidates, config/log filename constants, and SSH version parsing.
- **Important symbols/config:** exported tool names (`$sshdexe`, `$sftpexe`, etc.), config/log filenames (`$sshdconfig`, `$sftpconfig`, ...), search paths (`@sftppath`, `@httptlssrvpath`), `find_httptlssrv` SRP capability check.
- **Dependencies:** `File::Spec`, `pathhelp::exe_ext`.
- **Integration role:** Used by `servers.pm` and `sshserver.pl` for discovery and capability gating.
- **Risks:** PATH/search-path assumptions; version parsing regexes can miss vendor format changes; `find_httptlssrv` depends on parsing `gnutls-serv -l` output text.
- **Study notes:** Understand `sshversioninfo` return tuple (`id`, numeric version, printable version, error) since multiple callers branch on it.

## `sources/base-system/curl/tests/sshserver.pl`
- **Purpose:** Generates ephemeral SSH/SFTP test environment (keys, known_hosts, sshd/ssh/sftp configs), validates configs, and runs sshd in foreground for test harness.
- **Important symbols/config:** CLI flags (`--pidfile`, `--sshport`, `--keyalgo`, `--debugprotocol`), generated files (`curl_sshd_config`, `curl_ssh_config`, `curl_sftp_config`, host/client keys + hashes), optional env knobs (`CURL_TEST_SSH_KEY_FORMAT`, `CURL_TEST_SSH_ENABLE_KEX`, `...DISABLE_KEX`).
- **Dependencies:** `sshhelp`, `serverhelp`, `pathhelp`, digest/base64 modules, local OpenSSH toolchain (`sshd`, `ssh`, `sftp`, `ssh-keygen`).
- **Integration role:** Spawned from `servers.pm::runsshserver`; outputs artifacts used later by SFTP verification and variable substitution (`SSHSRVMD5`, `SSHSRVSHA256`).
- **Risks:** Complex cross-platform path/ACL handling (Cygwin/MSYS/OpenSSH-Windows); many version-conditional config options; cleanup removes generated keys/configs after daemon exits.
- **Study notes:** Read in phases: option parsing, tool/version checks, key generation, sshd config probing (`sshd_supports_opt`), client configs, daemon launch.

## `sources/base-system/curl/tests/test1119.pl`
- **Purpose:** Consistency checker between public symbols in headers/enums, docs (`symbols-in-versions`), and markdown references.
- **Important symbols/config:** Scans preprocessed enums + `#define` symbols, ignores placeholders (`OBSOLETE`, `_LAST`, etc.), checks `docs/libcurl/*.md` and `docs/libcurl/opts/*.md` references.
- **Dependencies:** optional `configurehelp` for preprocessor command; filesystem layout under `include/curl` and `docs/libcurl`.
- **Integration role:** CI guard ensuring symbol registry and docs stay synchronized.
- **Risks:** Regex-driven parsing may miss unusual macro patterns; script exits `0` even on misses (intentional for this test harness style), so caller semantics matter.
- **Study notes:** Key output categories: missing symbols in docs registry, undocumented header symbols, and non-public symbols referenced in docs.

## `sources/base-system/curl/tests/test1135.pl`
- **Purpose:** Extracts exported libcurl function names from public headers.
- **Important symbols/config:** Looks for `CURL_EXTERN` declarations, including two-line forms; optional `--sort`; optional `--heading=...`.
- **Dependencies:** only header files in `include/curl`.
- **Integration role:** Utility checker/input for tests comparing API exports or ordering.
- **Risks:** Parsing is simplistic (regex over declarations), can miss atypical formatting/macros.
- **Study notes:** Good quick inventory tool for API symbol list generation.

## `sources/base-system/curl/tests/test1139.pl`
- **Purpose:** Validates documentation completeness and sync for option symbols and command-line options across source/docs/help output.
- **Important symbols/config:** Reads `symbols-in-versions`, verifies per-option man pages exist, ensures index pages mention all options, cross-checks `tool_getparam.c`, `curl.1`, and `tool_listhelp.c`; has curated exceptions in `%opts`.
- **Dependencies:** `include/curl/curl.h`, docs tree, tool source files.
- **Integration role:** Prevents drift between parser, manpage, and `curl -h` output.
- **Risks:** Manual exception list can stale; parser assumes specific source formatting and ordering.
- **Study notes:** Errors are emitted to `STDERR`; final printed numeric error count is machine-consumable.

## `sources/base-system/curl/tests/test1140.pl`
- **Purpose:** Manpage syntax/link linter for roff markup and manpage cross-references.
- **Important symbols/config:** Checks `\f` formatting pairs, `.BR` links, and existence of referenced man pages under docs roots.
- **Dependencies:** docs filesystem; invoked with docs root + list of manpages.
- **Integration role:** Basic roff hygiene guard.
- **Risks:** Regex parser is intentionally shallow; may false-positive on unusual formatting constructs.
- **Study notes:** Caches discovered manpages in `%manp` for repeated reference checks.

## `sources/base-system/curl/tests/test1165.pl`
- **Purpose:** Ensures `CURL_DISABLE_*` feature toggles are aligned across configure, CMake, generated config header template, C source usage, and docs.
- **Important symbols/config:** scans `configure.ac`, `m4/*.m4`, `CMakeLists.txt`, `lib/curl_config-cmake.h.in`, source dirs, and `docs/CURL-DISABLE.md`; whitelist exceptions for non-runtime toggles.
- **Dependencies:** build-system files + source tree + docs.
- **Integration role:** Prevents dead/unpropagated/undocumented disable flags.
- **Risks:** Regex scanning can over/under-match; requires maintaining whitelist and excluded symbols as build system evolves.
- **Study notes:** Excellent map of where feature-gating macro plumbing can break.

## `sources/base-system/curl/tests/test1167.pl`
- **Purpose:** Validates that symbols in public headers (enums + defines) follow naming policy (`curl*`/`CURL*`).
- **Important symbols/config:** Preprocesses headers with `-DCURL_DISABLE_DEPRECATION`, filters to in-tree include paths, prints offending symbols.
- **Dependencies:** optional `configurehelp` preprocessor; `include/curl`.
- **Integration role:** Public API namespace hygiene test.
- **Risks:** Preprocessor/`#line` handling is delicate; may be sensitive to toolchain output variations.
- **Study notes:** Verbose mode (`-v`) prints source/line provenance for each extracted symbol.

## `sources/base-system/curl/tests/test1173.pl`
- **Purpose:** Comprehensive libcurl manpage style/structure/link checker (sections, references, tagging, formatting, SEE ALSO separators, trailing whitespace).
- **Important symbols/config:** Mandatory section orders for option vs function pages, symbol list from `symbols-in-versions`, deprecation exceptions, docs-directory reference checks.
- **Dependencies:** manpage set + symbols registry.
- **Integration role:** Main quality gate for manpage consistency and link integrity.
- **Risks:** Large regex rule set can be brittle; many heuristic checks may need updates as style conventions evolve.
- **Study notes:** Understand `reqex`/`optpage` branching to interpret why a given page fails specific checks.

## `sources/base-system/curl/tests/test1175.pl`
- **Purpose:** Cross-checks error symbols between `symbols-in-versions` and `docs/libcurl/libcurl-errors.md`.
- **Important symbols/config:** tracks `CURL[EM]_` symbols, skips obsolete entries.
- **Dependencies:** docs files only.
- **Integration role:** Ensures user-facing error-code docs stay complete.
- **Risks:** Narrow symbol regex scope; format changes in docs headings can break extraction.
- **Study notes:** Produces symmetric missing reports (each side against the other).

## `sources/base-system/curl/tests/test1177.pl`
- **Purpose:** Verifies `curl_version_info` feature bits and feature names are synchronized across manpage, header macros, and source feature table.
- **Important symbols/config:** parses `CURL_VERSION_*` defines, manpage “mask bit” lines, source `FEATURE("...")` entries; special-case fake presence for deprecated `NTLM_WB`.
- **Dependencies:** `curl_version_info.3`, header, source file path passed in.
- **Integration role:** Prevents feature-reporting API/docs mismatch.
- **Risks:** Text-pattern coupling to docs/source style; special-case maintenance burden.
- **Study notes:** Distinguishes bit macro presence from human-readable feature name presence.

## `sources/base-system/curl/tests/test1222.pl`
- **Purpose:** Ensures deprecation status/version consistency for functions/options across headers, manpages, and `symbols-in-versions`.
- **Important symbols/config:** multi-source status encoding (`X`, `?`, explicit version), scans header macros including `CURLOPTDEPRECATED` and `CURL_DEPRECATED`, scans generated manpages in build tree.
- **Dependencies:** source tree + built docs (`$bldroot/docs/libcurl`).
- **Integration role:** High-value API lifecycle consistency checker.
- **Risks:** Complex parsing (folded lines/comments/roff sections) can be fragile; depends on built manpages existing.
- **Study notes:** Output legend plus inconsistency table is useful for triage; ignores some alias-only deprecated symbols intentionally.

## `sources/base-system/curl/tests/test1275.pl`
- **Purpose:** Markdown prose lint: catches lowercase sentence starts immediately after periods.
- **Important symbols/config:** scans tracked `.md` files from `git ls-files`, skips code blocks/front matter/indented blocks, has allowlist (`curl`, `libcurl`, `macOS`, etc.).
- **Dependencies:** git availability and repository file tracking.
- **Integration role:** Documentation style consistency gate.
- **Risks:** Heuristic grammar checker can false-positive/false-negative; allowlist requires curation.
- **Study notes:** Emits caret-positioned diagnostics for quick fixes.

## `sources/base-system/curl/tests/test1276.pl`
- **Purpose:** Verifies generated `lib/easyoptions.c` matches current generator output.
- **Important symbols/config:** runs `perl lib/optiontable.pl include/curl/curl.h`, byte-compares with checked-in file, shows first ~10 differing lines.
- **Dependencies:** Perl generator script and target source file.
- **Integration role:** Enforces regeneration discipline after option-table changes.
- **Risks:** Line-ending/encoding differences can trigger failures (script normalizes CRLF for diff display, but full-join compare is strict).
- **Study notes:** Failing message clearly indicates stale generated artifact.

## `sources/base-system/curl/tests/test1477.pl`
- **Purpose:** Checks that libcurl error-code manpage (`libcurl-errors.3`) and public headers contain the same error symbols.
- **Important symbols/config:** scans `CURL(E|UE|SHE|HE|M)_*`, excluding obsolete/reserved/last markers and one known exception (`CURLM_CALL_MULTI_SOCKET`).
- **Dependencies:** headers + built manpage path.
- **Integration role:** Another focused error-code parity guard (roff output side).
- **Risks:** Assumes specific manpage roff format (`.IP "SYMBOL"`).
- **Study notes:** Emits origin location (`file:line`) for missing symbols to speed fixes.

## `sources/base-system/curl/tests/test1486.pl`
- **Purpose:** Verifies `%{write-out}` variables are synchronized between source (`tool_writeout.c`) and docs (`write-out.md`), and source list is alphabetically ordered.
- **Important symbols/config:** parses `static const struct writeoutvar`, compares against markdown `## \`var\`` headings, skips parameterized “special” names.
- **Dependencies:** `src/tool_writeout.c`, docs file.
- **Integration role:** Prevents CLI write-out docs drift and ordering regressions.
- **Risks:** Depends on source/docs layout conventions; alphabetical check tied to current table ordering policy.
- **Study notes:** Good example of dual consistency + style/order check in one script.

## `sources/base-system/curl/tests/test1488.pl`
- **Purpose:** Validates `Added-in` version in libcurl markdown manpages matches `symbols-in-versions`, and versions exist in release history.
- **Important symbols/config:** reads `Title:` and `Added-in:` fields from markdown pages, loads known versions via `allversions` module.
- **Dependencies:** `allversions` Perl module, docs tree, symbols registry, versions file path arg.
- **Integration role:** Release metadata integrity check for API docs.
- **Risks:** Relies on front-matter field formatting; duplicate titles produce failures.
- **Study notes:** Flags both impossible versions and cross-source mismatches.

## `sources/base-system/curl/tests/test1544.pl`
- **Purpose:** Ensures OS/400 translation wrapper handles all string-type `CURLOPT` options and only valid ones, in sorted order.
- **Important symbols/config:** extracts `CURLOPTTYPE_STRINGPOINT` options from `include/curl/curl.h`; compares to `BEGIN/END TRANSLATABLE STRING OPTIONS` switch cases in `projects/OS400/ccsidcurl.c`.
- **Dependencies:** public header + OS/400 project wrapper source.
- **Integration role:** Platform-specific parity guard for translated string option handling.
- **Risks:** Parser is regex/format-dependent; folded-line/comment handling is custom and could miss novel declaration styles.
- **Study notes:** Fails on three classes: missing translation, stale translation case, non-alphabetic case ordering.

