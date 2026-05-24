# Research: sources/base-system/curl/projects/OS400/make-tests.sh

Source group: `group-001360-97c54af60a28`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/curl/projects/OS400/make-tests.sh`

- **Purpose:** Builds curl test executables on IBM i (OS/400) for `tests/server` and `tests/libtest`, using Makefile-derived variables instead of GNU make logic.
- **Important symbols/config:**
  - `build_all_programs()` drives compile+link per entry in `noinst_PROGRAMS`.
  - Uses dynamic per-target vars via `eval`: `${PGM}_CFLAGS`, `${PGM}_SOURCES`, `${PGM}_LDADD`.
  - Converts names with `db2_name`, compiles via `make_module`, checks rebuilds with `action_needed`.
  - Links with `CRTPGM`, fixed entry module `CURLMAIN`, and binds service programs (`BNDSRVPGM(... QADRTTS)`).
- **Dependencies:**
  - `initscript.sh` helpers: `db2_name`, `make_module`, `action_needed`, `CLcommand`, `get_make_vars`.
  - OS/400 build model: modules, programs, service programs, target library naming.
- **Integration role:** OS/400-specific test build layer mapping autotools-style metadata (`noinst_PROGRAMS`, `*_SOURCES`) into IBM i objects.
- **Risks/edge cases:**
  - Heavy `eval` usage means malformed Makefile vars can break parsing.
  - Module naming collisions are possible (mitigated partly with `X` prefix for `../` sources).
  - Re-link decision depends on `action_needed` timestamps/metadata behavior.
- **Study notes:** Trace `make_module`/`action_needed` in `initscript.sh` to fully understand incremental behavior and object path conventions.

## FILE: `sources/base-system/curl/projects/OS400/makefile.sh`

- **Purpose:** Top-level OS/400 build/bootstrap script for curl; replaces conventional `make` flow on systems where make is not standard.
- **Important symbols/config:**
  - Normalizes file CCSID to UTF-8 (`1208`) with `find | xargs ls -S` + `CPY`.
  - Creates target library (`CRTLIB`) and source physical files (`CRTSRCPF`) like `DOCS`, `RPGXAMPLES`.
  - Copies docs/examples into DB2 members, updates member text (`CHGPFM`), compiles `curlmain.c` into module `CURLMAIN`.
  - Build knobs from init env: `TARGETLIB`, `LIBIFSNAME`, `TGTCCSID`, `TGTRLS`, `OUTPUT`, `OPTIMIZE`, `DEBUG`.
- **Dependencies:**
  - `initscript.sh` for env and helper commands (`action_needed`, `CLcommand`, `db2_name`).
  - IBM i CL commands for library/object lifecycle.
  - Sub-build scripts: `make-include.sh`, `make-lib.sh`, `make-docs.sh`, `make-src.sh`.
- **Integration role:** Entry point that prepares encoding, documentation/examples, runtime entry module, then dispatches directory-specific compilers.
- **Risks/edge cases:**
  - Bulk CCSID conversion is invasive; incorrect detection/conversion could alter text unexpectedly.
  - Portability assumptions in `ls -S` parsing are Qshell-specific.
  - `tests` build is currently excluded (`for SUBDIR in include lib docs src`), so test artifacts are not part of default run.
- **Study notes:** Review `README.OS400` and each `make-*.sh` to map full object graph and optional test-build path.

## FILE: `sources/base-system/curl/projects/OS400/os400sys.c`

- **Purpose:** Provides OS/400 compatibility wrappers mainly for ASCII/EBCDIC conversion and runtime gaps not covered by QADRT.
- **Important symbols/config:**
  - Thread-local buffer system: `Curl_thread_buffer` function pointer with lazy strategy selection (`buffer_undef` → `buffer_threaded`/`buffer_unthreaded`), keys from `localkey_t`.
  - Conversion helpers via QADRT: `QadrtConvertA2E` / `QadrtConvertE2A`.
  - Network wrappers: `Curl_getnameinfo_a`, `Curl_getaddrinfo_a`, socket-address converters (`sockaddr2ebcdic`, `sockaddr2ascii`) and wrappers around `connect/bind/sendto/recvfrom/getpeername/getsockname`.
  - Optional subsystems under feature macros:
    - `HAVE_GSSAPI`: GSS name/token/status conversion wrappers.
    - `!CURL_DISABLE_LDAP`: LDAP bind/search/attribute/DN/string wrappers.
    - `HAVE_LIBZ`: zlib version and inflate-message wrappers.
- **Dependencies:**
  - OS/400 runtime headers/libs (`qadrt.h`, pthreads, sockets).
  - External libs gated by macros: GSSAPI, LDAP, zlib.
  - Local API contract from `os400sys.h`.
- **Integration role:** Central adaptation layer used by curl/libcurl OS/400 build to keep internal logic ASCII-facing while interoperating with EBCDIC-oriented APIs.
- **Risks/edge cases:**
  - Manual memory handling across many wrappers; error paths must remain leak-safe.
  - In-place conversion for GSS/LDAP-returned buffers is required by allocator ownership rules; fragile if assumptions change.
  - Address conversion logic is mostly relevant to `AF_UNIX` path strings; non-path families are pass-through.
  - Lazy thread capability detection relies on `pthread_key_create` behavior in interactive jobs.
- **Study notes:** Cross-check call sites of `Curl_*_a` wrappers to confirm every external text boundary uses conversion-safe APIs.

## FILE: `sources/base-system/curl/projects/OS400/os400sys.h`

- **Purpose:** Declares OS/400 support primitives shared by compatibility code.
- **Important symbols/config:**
  - `localkey_t` enum defines per-thread buffer slots (LDAP/GSK/curl/zlib message/version strings, etc.).
  - `extern char *(*Curl_thread_buffer)(localkey_t key, long size);` exposes thread-buffer allocator/accessor hook.
  - `MAX_CONV_EXPANSION` set to `4` to size buffers for worst-case charset expansion (UTF-8 safe margin).
- **Dependencies:** Consumed by `os400sys.c` and likely other OS/400-specific modules needing thread-local converted strings.
- **Integration role:** Small ABI surface for shared buffer-key conventions and conversion sizing policy.
- **Risks/edge cases:**
  - `localkey_t` ordering/count is coupled with buffer allocation size (`LK_LAST`); changes require synchronized updates.
  - Misestimating `MAX_CONV_EXPANSION` would risk truncation/overflow in conversion callers.
- **Study notes:** Audit all `LK_*` usages to ensure each key has consistent lifetime/ownership expectations.

