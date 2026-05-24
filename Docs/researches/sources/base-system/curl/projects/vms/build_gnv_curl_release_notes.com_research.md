# Research: sources/base-system/curl/projects/vms/build_gnv_curl_release_notes.com

Source group: `group-001365-1a5a175e1b33`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/curl/projects/vms/Makefile.am`
- **Purpose:** Declares VMS-specific artifacts to ship with curl source tarballs via `EXTRA_DIST`.
- **Important symbols/config:** Single large `EXTRA_DIST` list; it is the authoritative inventory for VMS build, packaging, startup, message, and helper scripts.
- **Dependencies:** Autotools distribution machinery; all listed files must exist and stay in sync.
- **Integration role:** Entry point that ensures VMS porting/kitting assets are present in source releases.
- **Risks/study notes:** Drift between this list and actual workflow files will silently break downstream VMS kit generation.

### `sources/base-system/curl/projects/vms/backup_gnv_curl_src.com`
- **Purpose:** Creates backup savesets (`.bck`) for original source and optional VMS-specific source for PCSI source distribution.
- **Important symbols/config:** Requires `GNV_PCSI_KITNAME`, `GNV_PCSI_PRODUCER`, `GNV_PCSI_FILENAME_BASE`; computes `interchange` mode from architecture and VMS version.
- **Dependencies:** Logical names `src_root:`/`src_root1:` and `vms_root:`/`vms_root1:`; VMS `backup`/`directory` behavior.
- **Integration role:** Produces source payload consumed by PCSI descriptor/text generation and kit assembly.
- **Risks/study notes:** NFS/ODS-5 handling is fragile; behavior varies by OS version and arch parse mode.

### `sources/base-system/curl/projects/vms/build_curl-config_script.com`
- **Purpose:** Generates `curl-config.` from `curl-config.in` with VMS substitutions.
- **Important symbols/config:** Derives arch (`VAX` vs others), feature/protocol strings, library flags, and version from `include/curl/curlver.h`; daily builds switch prefix to `/beta`.
- **Dependencies:** `curl-config.in`, `curlver.h`, DCL string parsing over `@TOKEN@` placeholders.
- **Integration role:** Produces pkg-config-like metadata script for consumers of installed curl.
- **Risks/study notes:** Custom `@...@` parser is brittle for malformed template lines; feature list is hard-coded and can lag actual build config.

### `sources/base-system/curl/projects/vms/build_gnv_curl.com`
- **Purpose:** Orchestrates end-to-end GNV build/install/link cleanup sequence.
- **Important symbols/config:** Calls `setup_gnv_curl_build.com`, `gnv_curl_configure.sh`, `clean_gnv_curl.com`, `make_gnv_curl_install.sh`, `gnv_link_curl.com`.
- **Dependencies:** Bash + GNV environment + all helper procedures.
- **Integration role:** Convenience wrapper for repeatable GNV build path.
- **Risks/study notes:** No gating/checkpointing between steps; failures can leave partial install state.

### `sources/base-system/curl/projects/vms/build_gnv_curl_pcsi_desc.com`
- **Purpose:** Generates the PCSI descriptor (`.pcsi$desc`) including dependencies, install/remove/upgrade actions, file lists, optional source option, startup/release-note entries.
- **Important symbols/config:** Parses `GNV_PCSI_KITNAME` components; enforces VMS and ZLIB prerequisites; reads `pcsi_gnv_curl_file_list.txt`; handles daily-kit path rewrite (`[gnv.usr]` -> `[gnv.beta]`).
- **Dependencies:** Prior run of kit-name script, file list input, optional source savesets.
- **Integration role:** Core metadata/control file driving PCSI install behavior.
- **Risks/study notes:** Complex multi-pass DCL flow and dynamic command-string assembly are error-prone; alias/rename logic is tightly coupled to filename conventions.

### `sources/base-system/curl/projects/vms/build_gnv_curl_pcsi_text.com`
- **Purpose:** Builds user-facing PCSI text (`.pcsi$text`) from generated headers plus curl `readme` and `copying`.
- **Important symbols/config:** Uses producer identity logicals; generates prompts for PRODUCT/NOTICE/PRODUCER and prerequisite errors.
- **Dependencies:** `readme`/`copying` files (including NFS-mangled `$README.` variants).
- **Integration role:** Supplies installer informational text and prompt catalog.
- **Risks/study notes:** Contains apparent typo (`producter`); formatting relies on first-column PCSI control semantics.

### `sources/base-system/curl/projects/vms/build_gnv_curl_release_notes.com`
- **Purpose:** Concatenates multiple docs into `*.release_notes`.
- **Important symbols/config:** Requires `GNV_PCSI_FILENAME_BASE`; appends curl readme, VMS readme, curl release notes, local intro, SSL info, copying, build steps.
- **Dependencies:** `gnv_link_curl.com` must have created `hp_ssl_release_info.txt`.
- **Integration role:** Produces release notes file referenced by PCSI kit.
- **Risks/study notes:** Linear file existence checks are strict; failure in any input blocks output.

### `sources/base-system/curl/projects/vms/build_libcurl_pc.com`
- **Purpose:** Generates `libcurl.pc` from template with VMS-aware substitutions.
- **Important symbols/config:** Kit type drives `/usr` vs `/beta`; arch drives features/libs (`-lgssapi` omitted on VAX); version from `src/tool_version.h`; comments out template `Libs:`.
- **Dependencies:** `libcurl.pc.in` (with fallback filenames for VMS mangling).
- **Integration role:** Provides pkg-config metadata for downstream builds.
- **Risks/study notes:** Several literal strings appear typo-prone (e.g., brace formatting); hard-coded protocols/features may drift from actual build.

### `sources/base-system/curl/projects/vms/build_vms.com`
- **Purpose:** Main native DCL build system for curl on OpenVMS (compile, link, clean variants, optional SSL/LDAP/Kerberos/ZLIB paths).
- **Important symbols/config:** Rich option parser (`CLEAN`, `64`, `DEBUG`, `NOSSL`, `NOZLIB`, etc.); auto-detects architecture, parse style, toolchain features; builds object libraries and final `CURL.EXE`/`CURL_DEBUG.EXE`.
- **Dependencies:** DEC C/MESSAGE/LIBRARIAN/LINK, OpenSSL variants, LDAP, Kerberos, ZLIB, generated config headers, VMS helper scripts.
- **Integration role:** Canonical non-GNV build path and prerequisite producer for some kit artifacts (`hp_ssl_release_info.txt`, config headers, options files).
- **Risks/study notes:** Very large monolithic script with many platform branches; maintenance risk is high. Apparent quoting/line issues in excerpt should be audited before modification.

### `sources/base-system/curl/projects/vms/clean_gnv_curl.com`
- **Purpose:** Cleans GNV configure/build byproducts; `REALCLEAN` additionally removes generated configure products and binaries.
- **Important symbols/config:** Two-tier cleanup policy based on `P1`.
- **Dependencies:** Logical roots like `lcl_root:` and common VMS wildcard semantics.
- **Integration role:** Reset utility used before/after GNV build cycles and in automation wrappers.
- **Risks/study notes:** Broad wildcard deletes can remove unintended artifacts if logical names point unexpectedly; one apparent unterminated string (`conf*.dir`) should be validated.

### `sources/base-system/curl/projects/vms/compare_curl_source.com`
- **Purpose:** Compares reference/copy directory trees (default, `SRCBCK`, `VMSBCK`) and optionally updates copy tree.
- **Important symbols/config:** Uses rooted logicals (`src_root`, `src_root1`, `vms_root`, `vms_root1`), parse-style handling, diff skip rules for unsupported file types.
- **Dependencies:** VMS `diff`, directory layout assumptions for vmsports repository.
- **Integration role:** Keeps backup staging trees synchronized for source saveset creation.
- **Risks/study notes:** Strong assumptions about directory naming and ODS behavior; several apparent typos (`wrk_spc`, stray quotes) imply script should be syntax-checked locally.

### `sources/base-system/curl/projects/vms/config_h.com`
- **Purpose:** Heuristic generator for `config.h` and bootstrap `config_vms.h`, compensating for unreliable Unix `configure` results on VMS.
- **Important symbols/config:** Massive rule engine over `#undef` tokens; probes DECC headers/symbols (`decc$rtldef`, `decc$shr`, starlet), SSL/Kerberos headers, and `configure` script assignments.
- **Dependencies:** DEC C runtime artifacts, `configure`, `config.h.in` variants, many temporary files in `SYS$SCRATCH`.
- **Integration role:** Central compatibility layer feeding native builds and sometimes GNV workflows.
- **Risks/study notes:** High complexity and heuristic behavior can create false positives/negatives; manual review remains mandatory for non-portable macros.

### `sources/base-system/curl/projects/vms/curl_crtl_init.c`
- **Purpose:** LIB$INITIALIZE module that sets DECC C RTL feature defaults at image startup.
- **Important symbols/config:** `set_feature_default`, `set_features`; uses `SYS$TRNLNM`/`SYS$CRELNM`; conditional behavior for VAX vs non-VAX; toggles many `DECC$...` features (argv parse, EFS, Unix filename/reporting, glob/version semantics, etc.).
- **Dependencies:** VMS system services and DECC feature API (`decc$feature_get_index`, `decc$feature_set_value`) or logical-name fallback on VAX.
- **Integration role:** Runtime behavior normalization for curl/libcurl process semantics on VMS.
- **Risks/study notes:** Startup-time global feature changes can affect all CRTL behavior in process; careful regression testing needed across shell/non-shell contexts.

### `sources/base-system/curl/projects/vms/curl_gnv_build_steps.txt`
- **Purpose:** Human operational runbook for GNV build, staging, PCSI kit creation, and source backup workflow.
- **Important symbols/config:** Defines required logical names (`SRC_ROOT`, `VMS_ROOT`, `LCL_ROOT`, `PRJ_ROOT`, producer vars, `STAGE_ROOT`), expected command sequence, and known GNV warnings.
- **Dependencies:** Environment/tooling documentation fidelity.
- **Integration role:** Bridges automation scripts with operator setup responsibilities.
- **Risks/study notes:** Contains historical version constraints and manual procedures that may be stale; verify against current GNV/OpenVMS toolchain before use.

### `sources/base-system/curl/projects/vms/curl_release_note_start.txt`
- **Purpose:** Preface content merged into release notes and distributed kits.
- **Important symbols/config:** Documents support stance, runtime behavior differences (DCL vs shell exit/status), SSL workaround instructions, daily-build caveats.
- **Dependencies:** Used by release-notes generation and PCSI communications.
- **Integration role:** Sets operator/user expectations for this port.
- **Risks/study notes:** Contains procedural guidance tied to older HP SSL/GNV realities; should be periodically reconciled with current packaging state.

### `sources/base-system/curl/projects/vms/curl_startup.com`
- **Purpose:** System startup procedure to define curl logicals and install shared images.
- **Important symbols/config:** Ensures `GNV$GNU`; initializes ZLIB startup; resolves SSL image paths; defines `gnv$libcurl`, `gnv$curl_include`, SSL logicals; `install ADD/REPLACE`.
- **Dependencies:** GNV, ZLIB package, SSL images, installed curl binaries in expected directories.
- **Integration role:** Runtime activation hook for system-wide use of libcurl/curl images.
- **Risks/study notes:** Any missing dependency yields startup failure; contains apparent quoting/typo issues in excerpt that should be syntax-tested.

### `sources/base-system/curl/projects/vms/curlmsg.h`
- **Purpose:** Generated C header exposing VMS condition-code constants for curl errors.
- **Important symbols/config:** `CURL_FACILITY` and per-error numeric constants; alias `CURL_FTP_WEIRD_SERVER_REPLY`.
- **Dependencies:** Generated from message definitions; must stay synchronized with `.msg/.sdl` and mapping header.
- **Integration role:** Compile-time constants for VMS-style error translation.
- **Risks/study notes:** Drift from curl’s evolving `CURLE_*` enum causes mismatched status mapping.

### `sources/base-system/curl/projects/vms/curlmsg.msg`
- **Purpose:** VMS MESSAGE source defining facility, severities, and textual messages for curl conditions.
- **Important symbols/config:** `.FACILITY CURL,1793 /PREFIX=CURL_`, `.BASE 1`; `OK` success then all other symbols at error severity.
- **Dependencies:** VMS MESSAGE utility; downstream SDL/header generation.
- **Integration role:** Authoritative semantic source for VMS condition codes.
- **Risks/study notes:** Must be updated when curl adds/removes error codes; 31-char symbol length constraints drive name shortening.

### `sources/base-system/curl/projects/vms/curlmsg.sdl`
- **Purpose:** SDL representation of generated message constants.
- **Important symbols/config:** `MODULE $CURDEF` constants with hex values and `PREFIX "CURL"`.
- **Dependencies:** Generated from `.msg`; consumed by SDL tools for headers.
- **Integration role:** Intermediate artifact in message-code generation chain.
- **Risks/study notes:** Treated as generated snapshot; manual edits risk divergence from `.msg`.

### `sources/base-system/curl/projects/vms/curlmsg_vms.h`
- **Purpose:** Maps libcurl `CURLE_*` ordinal positions to VMS condition codes via `vms_cond[]`.
- **Important symbols/config:** Includes `curlmsg.h`; static array ordered to match curl error enum.
- **Dependencies:** Exact synchronization with both curl enum ordering and `curlmsg` constants.
- **Integration role:** Runtime/status translation bridge for VMS-native exit codes.
- **Risks/study notes:** Apparent inconsistency: last entries use `CURLE_SSL_CRL_BADFILE`/`CURLE_SSL_ISSUER_ERROR` while array otherwise uses `CURL_...`; likely a defect or portability hazard.

### `sources/base-system/curl/projects/vms/generate_config_vms_h_curl.com`
- **Purpose:** Generates curl-specific `[curl.lib]config_vms.h` overlays to correct/override generic configure output.
- **Important symbols/config:** Parses feature toggles (`nossl`, `nohpssl`, `noldap`, `nozlib`, `nokerberos`, optional `libidn/libssh2`); sets `CURL_OS`, `curl_ca_path`, and many `CURL_DISABLE_*`/`USE_*` fixes.
- **Dependencies:** Environment logical names for SSL/LDAP/Kerberos/ZLIB and architecture detection.
- **Integration role:** Curates final curl feature macros for VMS builds (especially GNV path).
- **Risks/study notes:** Heavy forced `#undef/#define` policy can mask real capability detection; excerpt includes apparent syntax typos (quotes/paths) requiring validation.

### `sources/base-system/curl/projects/vms/generate_vax_transfer.com`
- **Purpose:** Generates/assembles VAX transfer-vector artifacts from `gnv_libcurl_symbols.opt`.
- **Important symbols/config:** Creates `gnv_libcurl_xfer.mar_exact/.obj/.opt`; patches Macro32 (`macro32_exactcase.exe`) for case-sensitive symbols; dual-vector + alias strategy.
- **Dependencies:** VAX-only environment, patched MACRO32, symbol option file ordering.
- **Integration role:** Preserves ABI/symbol compatibility for VAX shared-image exports.
- **Risks/study notes:** Toolchain patching is invasive; symbol order is critical for compatibility and easy to break.

### `sources/base-system/curl/projects/vms/gnv_conftest.c_first`
- **Purpose:** Helper source injected to make configure tests behave correctly on VMS.
- **Important symbols/config:** Overrides `exit` to `__posix_exit`; stubs selected SSL/LDAP symbols; macro remaps uppercase HP SSL symbols for case mismatch.
- **Dependencies:** Configure test harness and HP/OpenSSL symbol naming quirks.
- **Integration role:** Test-time shim to reduce false negatives during autoconf probing.
- **Risks/study notes:** Deliberate test fakery can hide genuine incompatibilities; should remain tightly scoped to configure phase only.

### `sources/base-system/curl/projects/vms/gnv_curl_configure.sh`
- **Purpose:** Wrapper to run curl `./configure` under GNV with VMS-specific environment.
- **Important symbols/config:** Exports `GNV_CC_MAIN_POSIX_EXIT`, `GNV_OPT_DIR`, `LIB_OPENSSL`, `GNV_CC_QUALIFIERS=/STANDARD=RELAXED`; passes configure flags (`--with-gssapi`, `--disable-ntlm-wb`, CA path).
- **Dependencies:** Bash/GNV, project root layout (`cd ../..`), helper options/libraries.
- **Integration role:** Standardized configure invocation used by GNV build orchestration.
- **Risks/study notes:** Hard-coded feature flags and paths may not match local SSL/Kerberos packaging.

### `sources/base-system/curl/projects/vms/gnv_libcurl_symbols.opt`
- **Purpose:** Manual symbol-export contract for `GNV$LIBCURL` shared image.
- **Important symbols/config:** `GSMATCH=LEQUAL,1,719050`, `CASE_SENSITIVE=YES`, paired `SYMBOL_VECTOR` entries for exact-case and uppercase aliases.
- **Dependencies:** Linker and transfer-vector generation (`generate_vax_transfer.com`), libcurl public API stability.
- **Integration role:** ABI compatibility anchor for existing binaries on VMS.
- **Risks/study notes:** Strict append-only ordering requirement; any reordering/removal breaks compatibility. Long-name alias rules require careful manual maintenance.

