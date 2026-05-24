# Research: sources/base-system/curl/projects/OS400/config400.default

Source group: `group-001359-13826ceba23f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/curl/projects/OS400/.checksrc`
- **Purpose:** Local checksrc policy override for OS/400 code.
- **Important config:** `allowfunc calloc/free/malloc/realloc` suppresses allocator-related warnings.
- **Dependencies:** curl’s `checksrc` lint tooling.
- **Integration role:** Keeps OS/400-specific files passing style checks despite patterns checksrc cannot validate here.
- **Risks:** Can hide real allocator misuse if over-relied on.
- **Study notes:** Treat this as lint-noise control, not correctness proof.

## `sources/base-system/curl/projects/OS400/README.OS400`
- **Purpose:** Authoritative design/build/runtime notes for the IBM i (OS/400 ILE) port.
- **Important symbols/config:** ASCII-internal strategy via QADRT, CCSID wrapper APIs (`*_ccsid`), enum-int pragma requirement, manual build scripts, optional `WITH_ZLIB` / `WITH_LIBSSH2`.
- **Dependencies:** QADRT mandatory; ZLIB and LIBSSH2 optional; Qshell workflow.
- **Integration role:** Explains why extra wrappers/modules exist (`ccsidcurl.*`, `os400sys.c`, RPG include members) and how artifacts are produced.
- **Risks:** Test environment not supported; wrapper memory ownership differs from standard APIs; protocol/runtime behavior differs from mainstream builds (for example HTTP/2 push helpers noted as effectively unavailable).
- **Study notes:** Read this first before touching OS/400 files; it defines ABI and encoding assumptions for the whole subtree.

## `sources/base-system/curl/projects/OS400/ccsidcurl.c`
- **Purpose:** Core implementation of CCSID-aware wrapper APIs for libcurl on OS/400.
- **Important symbols/config:** `ASCII_CCSID=819`, `NOCONV_CCSID=65535`, `convert()`, `dynconvert()`, `curl_easy_setopt_ccsid()`, `curl_easy_getinfo_ccsid()`, MIME/URL/header/push-header wrappers, RPG helper shims.
- **Dependencies:** `iconv`, libcurl public + internal headers (`urldata.h`, `setopt.h`, `getinfo.h`), thread buffers from `os400sys.h`.
- **Integration role:** Bridge between caller CCSID and libcurl’s ASCII-internal OS/400 build; also deep-copies/owns converted data when base APIs return internal pointers.
- **Risks:** Heavy vararg/tag handling is error-prone; conversion-length recalculation paths are subtle (`COPYPOSTFIELDS`, blobs); memory ownership differs from base APIs. Also notable naming inconsistency around `curl_pushheader_bynum_cssid` spelling can create ABI/prototype drift risk.
- **Study notes:** Focus review on conversion helpers + vararg wrappers first; they are the highest complexity and most regression-prone logic.

## `sources/base-system/curl/projects/OS400/ccsidcurl.h`
- **Purpose:** Public header declaring OS/400 non-standard CCSID wrapper API surface.
- **Important symbols/config:** Declarations for `*_ccsid`, conversion helpers (`curl_from_ccsid`, `curl_to_ccsid`), RPG numeric shims.
- **Dependencies:** `curl.h`, `easy.h`, `multi.h`.
- **Integration role:** Export contract consumed by C/C++ and build/export scripts (`make-lib.sh` symbol extraction).
- **Risks:** Must stay exactly aligned with `ccsidcurl.c`; typos/signature drift here directly impacts link/runtime compatibility.
- **Study notes:** Diff against implementation whenever wrappers are added/removed.

## `sources/base-system/curl/projects/OS400/config400.default`
- **Purpose:** Default build-time configuration for OS/400 scripts.
- **Important symbols/config:** `TARGETLIB`, binding dirs, `SRVPGM`, `TGTCCSID`, `DEBUG`, `OPTIMIZE`, `IFSDIR`, `QADRTDIR`, `PASEPERL`, `WITH_ZLIB`, `WITH_LIBSSH2`.
- **Dependencies:** Sourced by `initscript.sh` and all `make-*.sh` scripts.
- **Integration role:** Central parameter source; users override via `config400.override`.
- **Risks:** Wrong defaults can silently misconfigure object CCSID, linkage, or optional feature availability.
- **Study notes:** For investigations, capture effective values after default+override sourcing.

## `sources/base-system/curl/projects/OS400/curl.cmd`
- **Purpose:** CL command definition that fronts the curl CLI bridge program.
- **Important symbols/config:** Single `CMDARGS` parameter (`*CHAR`, length 5000, variable length).
- **Dependencies:** `CURLCL` program created by build scripts.
- **Integration role:** Exposes curl invocation to CL users with one quoted argument string.
- **Risks:** One-field argument transport increases quoting/escaping fragility.
- **Study notes:** Pair with `curlcl.c` parser behavior when debugging CLI invocation issues.

## `sources/base-system/curl/projects/OS400/curl.inc.in`
- **Purpose:** Large template for ILE/RPG include member (`curl.inc`) with constants, enums, structs, and prototypes.
- **Important symbols/config:** Version placeholders (`@LIBCURL_VERSION@` etc.), exhaustive curl API constants/types, CCSID wrapper prototypes, RPG overload sections for V7R4M0.
- **Dependencies:** Filled by `versioned_copy` in `initscript.sh`; installed via `make-include.sh`.
- **Integration role:** Primary ABI contract for RPG consumers; mirrors C headers plus OS/400-specific wrappers.
- **Risks:** High sync burden with upstream curl headers; stale numeric values or prototype mismatches can cause subtle runtime breakage.
- **Study notes:** Treat as generated-maintained interface spec; verify against upstream headers and `ccsidcurl.*` during upgrades.

## `sources/base-system/curl/projects/OS400/curlcl.c`
- **Purpose:** CL interface program that parses a single command string and invokes bound curl program.
- **Important symbols/config:** `parse_command_line()`, `struct vary2`, `_CALLPGMV`, `rslvsp`, `LU_RC` exit propagation.
- **Dependencies:** IBM MI headers/libraries (`milib.h`, `mih/callpgmv.h`) and CL command payload format.
- **Integration role:** Runtime adapter from CL command object to argv-style program call.
- **Risks:** Custom parser may diverge from expected shell semantics; malformed quoting/escaping returns errors; fixed max input size from command definition.
- **Study notes:** Debug path is parse -> resolve target PGM -> call -> propagate `LU_RC`.

## `sources/base-system/curl/projects/OS400/curlmain.c`
- **Purpose:** Replacement launcher for QADRT main handling; forces reliable argument transcoding before entering `main_a`.
- **Important symbols/config:** `main_a`, `QadrtInit` extern set, iconv from EBCDIC job CCSID form to UTF-8 (`IBMCCSID01208` target), locale setup via `setlocale_a`.
- **Dependencies:** `iconv`, QADRT runtime helpers.
- **Integration role:** Entry module for CLI build (`ENTMOD(CURLMAIN)` in `make-src.sh`) ensuring predictable ASCII/UTF-8 argv behavior.
- **Risks:** Relies on OS/400 iconv calling conventions and conversion-table behavior; argument conversion path is low-level and easy to break with platform changes.
- **Study notes:** Keep this in sync with QADRT behavior assumptions; it is a critical portability shim.

## `sources/base-system/curl/projects/OS400/initscript.sh`
- **Purpose:** Shared build helper library loaded by all OS/400 build scripts.
- **Important symbols/config:** `CLcommand`, `setenv`, `action_needed`, `canonicalize_path`, `make_module`, `db2_name`, `versioned_copy`, `get_make_vars`; extracts `SONAME` and curl version macros.
- **Dependencies:** Qshell tools (`sed`, `grep`, `expr`, `system`), config files, source tree layout.
- **Integration role:** Provides incremental build logic, module compile command construction, makefile-variable import, and common environment setup.
- **Risks:** Central single point of failure; shell/IFS/path edge cases impact all downstream scripts.
- **Study notes:** Most OS/400 build behavior is encoded here; review this before individual `make-*.sh` files.

## `sources/base-system/curl/projects/OS400/make-docs.sh`
- **Purpose:** Builds/install docs for OS/400 packaging when Perl is available.
- **Important symbols/config:** Uses `scripts/managen`, `Makefile.inc` (`DPAGES`), writes `tool_listhelp.c`, `curl.txt`, DB2 member copy via `CPY`.
- **Dependencies:** `PASEPERL`, docs sources, `initscript.sh`.
- **Integration role:** Produces help artifacts consumed by CLI build (`make-src.sh` can embed manual from generated text).
- **Risks:** Silent no-op when Perl unavailable; doc freshness depends on this step running before CLI build.
- **Study notes:** If hugehelp/manual content is missing in CLI, inspect this script first.

## `sources/base-system/curl/projects/OS400/make-include.sh`
- **Purpose:** Installs headers into OS/400 source physical files and IFS symlink layout.
- **Important symbols/config:** `copy_hfile()` injects `#pragma enum(int)`/`#pragma enum(pop)`; creates `H.FILE`; generates `CURL.INC.MBR`; duplicates `H` to `CURL`.
- **Dependencies:** `initscript.sh`, source headers, DB2 object commands.
- **Integration role:** Establishes consumable include paths for C/C++ and RPG on OS/400.
- **Risks:** Header transformation/injection must remain correct; stale members or symlinks can desync C vs RPG interfaces.
- **Study notes:** This is the ABI packaging step, not just file copying.

## `sources/base-system/curl/projects/OS400/make-lib.sh`
- **Purpose:** Compiles libcurl modules and builds static/dynamic binding artifacts and service program.
- **Important symbols/config:** Compiles `os400sys.c`, `ccsidcurl.c`, `CSOURCES`; builds `STATBNDDIR`, export list extraction from headers, `BNDSRC`, `CRTSRVPGM`.
- **Dependencies:** `initscript.sh`, `lib/Makefile.inc`, headers, optional zlib/libssh2 libs/binding dirs.
- **Integration role:** Produces OS/400 libcurl deliverables and exported symbol set.
- **Risks:** Export list is regex-derived from headers; header/prototype anomalies propagate directly to service-program exports.
- **Study notes:** For link/export problems, inspect generated `BNDSRC` and header parsing pipeline.

## `sources/base-system/curl/projects/OS400/make-src.sh`
- **Purpose:** Builds curl CLI program and CL command wrappers for OS/400.
- **Important symbols/config:** Optional `USE_MANUAL` generation (`mkhelp.pl`), compiles `CURLX_CFILES` + `CURL_CFILES`, links `CRTPGM` with entry `CURLMAIN`, creates `/curl/bin/curl` symlink, builds `CURLCL` and `CURL` command.
- **Dependencies:** `initscript.sh`, `src/Makefile.inc`, optional docs output, service program from `make-lib.sh`.
- **Integration role:** Final assembly step for executable tool + command interface.
- **Risks:** Build order coupling (docs/lib first), module list expansion/string handling, and command-wrapper drift can break CLI usability.
- **Study notes:** End-to-end CLI issues often involve both this script and `curlcl.c`/`curl.cmd`.

