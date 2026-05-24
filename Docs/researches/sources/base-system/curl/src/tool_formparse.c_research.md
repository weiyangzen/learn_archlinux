# Research: sources/base-system/curl/src/tool_formparse.c

Source group: `group-001368-e9f9381c2797`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/curl/src/.checksrc`
- **Purpose:** Enables checksrc diagnostics to stderr.
- **Key config:** `enable STDERR`.
- **Dependencies:** curl’s `checksrc.pl` tooling.
- **Integration role:** Style/lint control file for source checks.
- **Risks/study notes:** Minimal; affects developer feedback channel only.

### `sources/base-system/curl/src/.gitignore`
- **Purpose:** Ignores generated/built artifacts in `src/`.
- **Key entries:** `curl`, `tool_ca_embed.c`, `tool_hugehelp.c`, unity files, `curlinfo`.
- **Dependencies:** Build systems that generate these files.
- **Integration role:** Keeps working tree clean across CMake/Autotools/test builds.
- **Risks/study notes:** If generated filenames change, stale artifacts may be tracked.

### `sources/base-system/curl/src/CMakeLists.txt`
- **Purpose:** CMake build orchestration for curl CLI target and helper targets.
- **Key symbols/config:** `ENABLE_CURL_MANUAL`, `CURL_CA_EMBED_SET`, `BUILD_STATIC_CURL`, `CURL_CODE_COVERAGE`, `CURL_CLANG_TIDY`, `CURL_HAS_LTO`.
- **Dependencies:** Perl scripts (`mkhelp.pl`, `mk-file-embed.pl`), transformed `Makefile.inc`, libcurl target/libs, generated docs input (`CURL_ASCIIPAGE`).
- **Integration role:** Builds main executable, `curlinfo`, static `curltool` for unittests, and optional generated sources (`tool_hugehelp.c`, `tool_ca_embed.c`).
- **Risks/study notes:** Feature behavior depends on tool availability (Perl/zlib/options); manual/CA embedding silently degrade with warnings.

### `sources/base-system/curl/src/Makefile.am`
- **Purpose:** Autotools build rules mirroring CMake behavior.
- **Key symbols/config:** `USE_MANUAL`, `USE_UNITY`, `CURL_CA_EMBED_SET`, `BUILD_UNITTESTS`, `DEBUGBUILD`, `CURL_WERROR`.
- **Dependencies:** `Makefile.inc`, Perl scripts, docs-generated asciipage, libcurl `.la`, optional windres.
- **Integration role:** Produces `curl`, optional `libcurltool.la` for tests, generated help/embed C files, checksrc/tidy helper targets.
- **Risks/study notes:** Multiple conditional branches can diverge from CMake semantics; generated fallback stubs can hide missing toolchain support.

### `sources/base-system/curl/src/Makefile.inc`
- **Purpose:** Shared source file manifest for CMake/Autotools.
- **Key symbols/config:** `CURL_CFILES`, `CURL_HFILES`, `CURLX_*`, `TOOLX_*`, `CURL_RCFILES`.
- **Dependencies:** `src/` sources + selected `../lib/curlx/*`.
- **Integration role:** Single source-of-truth list transformed/consumed by both build systems.
- **Risks/study notes:** Manifest drift directly causes missing objects or mismatched target composition.

### `sources/base-system/curl/src/config2setopts.c`
- **Purpose:** Central translation layer from `OperationConfig` to `curl_easy_setopt` calls.
- **Key symbols/config:** `config2setopts()`, protocol-specific helpers (`http_setopts`, `ftp_setopts`, `ssh_setopts`, TLS/cookie/proxy/tcp helpers), `BUFFER_SIZE`, `tlsversion()`.
- **Dependencies:** `tool_cfgable` structs, callback modules (`tool_cb_*`), libcurl feature flags/options, IPFS rewrite helper, global flags (`feature_ssl`, `feature_ech`, etc.).
- **Integration role:** Runtime heart of CLI behavior; wires parsed CLI/config state into each transfer handle.
- **Risks/study notes:** Very high blast radius; ordering and feature-gated paths matter (proxy/header leakage prevention, insecure/TLS option combinations, platform sockopt support fallbacks).

### `sources/base-system/curl/src/config2setopts.h`
- **Purpose:** Public declaration of `config2setopts`.
- **Key symbols/config:** `CURLcode config2setopts(...)`.
- **Dependencies:** `OperationConfig`, `per_transfer`, libcurl handle types.
- **Integration role:** Contract used by transfer setup path.
- **Risks/study notes:** Interface is simple; behavior complexity lives in `.c`.

### `sources/base-system/curl/src/curl.rc`
- **Purpose:** Windows resource metadata for `curl.exe`.
- **Key symbols/config:** `RC_VERSION`, `VS_VERSION_INFO`, `DEBUGBUILD`/`UNITTESTS` file flags.
- **Dependencies:** `winver.h`, `tool_version.h`.
- **Integration role:** Embeds product/version/license strings in Windows binary resources.
- **Risks/study notes:** Metadata mismatch risk if version macros change unexpectedly.

### `sources/base-system/curl/src/curlinfo.c`
- **Purpose:** Auxiliary diagnostic binary printing ON/OFF status for compile-time features not obvious in `curl -V`.
- **Key symbols/config:** `disabled[]` table from many `#ifdef` checks; prints in `main`.
- **Dependencies:** internal build macros (`CURL_DISABLE_*`, resolver/SSL feature macros, platform macros).
- **Integration role:** Build/debug introspection tool (`EXCLUDE_FROM_ALL` in CMake, noinst in Autotools).
- **Risks/study notes:** Static macro table can become stale if new features are added without updating this file.

### `sources/base-system/curl/src/mk-file-embed.pl`
- **Purpose:** Generates C byte-array source from stdin content.
- **Key symbols/config:** `--var` option names output symbol; emits `const unsigned char <var>[]`.
- **Dependencies:** Perl runtime; consumed by CA embed generation.
- **Integration role:** Build-time generator for `tool_ca_embed.c`.
- **Risks/study notes:** Raw byte embedding can bloat source/object size; no validation of input semantics.

### `sources/base-system/curl/src/mkhelp.pl`
- **Purpose:** Generates `tool_hugehelp.c` from manual text (plain or gzip-compressed variant).
- **Key symbols/config:** `-c` compression mode, emits `hugehelp()` and `showhelp()`, optional zlib inflate path.
- **Dependencies:** Perl, optional `IO::Compress::Gzip`, zlib headers/libs for compressed output.
- **Integration role:** Build-time manual embedding used when `USE_MANUAL` enabled.
- **Risks/study notes:** Complex generated C path; compression support silently downgraded if Perl module missing.

### `sources/base-system/curl/src/slist_wc.c`
- **Purpose:** Wrapper around `curl_slist` with cached tail pointer.
- **Key symbols/config:** `slist_wc_append`, `slist_wc_free_all`.
- **Dependencies:** libcurl `curl_slist`, `curlx_malloc/free`.
- **Integration role:** Used by easy-source generation to append efficiently.
- **Risks/study notes:** Compile-gated by `CURL_DISABLE_LIBCURL_OPTION`; callers must handle NULL on OOM.

### `sources/base-system/curl/src/slist_wc.h`
- **Purpose:** Declaration of tail-cached slist wrapper.
- **Key symbols/config:** `struct slist_wc { first, last; }`.
- **Dependencies:** `tool_setup.h`, libcurl list types.
- **Integration role:** Shared utility API for easysrc internals.
- **Risks/study notes:** Minimal; only available when libcurl option generation is enabled.

### `sources/base-system/curl/src/terminal.c`
- **Purpose:** Detect terminal width.
- **Key symbols/config:** `get_terminal_columns()`, environment override via `COLUMNS`, platform-specific ioctl/Win console code.
- **Dependencies:** `curl_getenv`, numeric parsing utility, system ioctls/Win API.
- **Integration role:** Progress/UI formatting helper.
- **Risks/study notes:** Falls back to `79`; unusual terminals can report unexpected sizes.

### `sources/base-system/curl/src/terminal.h`
- **Purpose:** Terminal-width API declaration.
- **Key symbols/config:** `unsigned int get_terminal_columns(void)`.
- **Dependencies:** `tool_setup.h`.
- **Integration role:** Consumed by progress display module.
- **Risks/study notes:** None beyond caller assumptions about range.

### `sources/base-system/curl/src/tool_cb_dbg.c`
- **Purpose:** Implements `CURLOPT_DEBUGFUNCTION` callback and trace formatting.
- **Key symbols/config:** `tool_debug_cb`, dump modes (`TRACE_PLAIN`, ASCII/BIN), optional time/xfer/conn IDs.
- **Dependencies:** global config flags, `tool_stderr`, `toolx_localtime`, libcurl info APIs.
- **Integration role:** Drives `--trace*`/verbose diagnostic output path.
- **Risks/study notes:** Stateful static newline/data flags; output file open failures degrade debugging clarity.

### `sources/base-system/curl/src/tool_cb_dbg.h`
- **Purpose:** Declaration of debug callback.
- **Key symbols/config:** `int tool_debug_cb(...)`.
- **Dependencies:** libcurl callback signature types.
- **Integration role:** Registered by transfer setup when tracing is enabled.
- **Risks/study notes:** None.

### `sources/base-system/curl/src/tool_cb_hdr.c`
- **Purpose:** Header callback handling: display, dump-header, etag save, Content-Disposition/Location filename logic.
- **Key symbols/config:** `tool_header_cb`, `content_disposition`, `parse_filename`, `save_etag`, optional hyperlink formatting (`OSC 8`) for Location.
- **Dependencies:** output writer (`tool_create_output_file`, `tool_write_headers`), protocol token checks, URL API, Windows filename sanitizer.
- **Integration role:** Central response-header processing in transfers.
- **Risks/study notes:** Filename derivation/path handling and delayed header buffering are sensitive; must avoid clobbering/leaking headers across states.

### `sources/base-system/curl/src/tool_cb_hdr.h`
- **Purpose:** Header callback API + state struct.
- **Key symbols/config:** `struct HdrCbData`, `tool_header_cb`, `tool_write_headers`.
- **Dependencies:** `OperationConfig`, `OutStruct`, `curl_slist`.
- **Integration role:** Shared state handoff into header callback path.
- **Risks/study notes:** `headlist` lifecycle must be synchronized with output writes.

### `sources/base-system/curl/src/tool_cb_prg.c`
- **Purpose:** Progress bar callback and rendering.
- **Key symbols/config:** `tool_progress_cb`, `progressbarinit`, sinusoid “fly” animation for unknown totals.
- **Dependencies:** terminal width helper, timing utilities, per-transfer progress state.
- **Integration role:** Custom progress mode when enabled by global settings.
- **Risks/study notes:** Update throttling/time math affects responsiveness; width assumptions capped by `MAX_BARLENGTH`.

### `sources/base-system/curl/src/tool_cb_prg.h`
- **Purpose:** Progress callback declarations and state struct.
- **Key symbols/config:** `ProgressData`, `CURL_PROGRESS_BAR/STATS`.
- **Dependencies:** `curltime`, `OperationConfig`.
- **Integration role:** Shared contract between setup and callback code.
- **Risks/study notes:** None.

### `sources/base-system/curl/src/tool_cb_rea.c`
- **Purpose:** Read callback for uploads plus read-busy unpause callback.
- **Key symbols/config:** `tool_read_cb`, `tool_readbusy_cb`, optional `waitfd()` on non-Windows.
- **Dependencies:** per-transfer input fd/socket state, timeout config, pause/resume via `curl_easy_pause`.
- **Integration role:** Upload data source plumbing, including nonblocking stdin behavior.
- **Risks/study notes:** Platform-specific EAGAIN/WouldBlock handling is subtle; static `ulprev` in readbusy callback is shared across calls.

### `sources/base-system/curl/src/tool_cb_rea.h`
- **Purpose:** Declarations for read callbacks.
- **Key symbols/config:** `tool_read_cb`, `tool_readbusy_cb`.
- **Dependencies:** libcurl callback signatures.
- **Integration role:** Registered in transfer setup.
- **Risks/study notes:** None.

### `sources/base-system/curl/src/tool_cb_see.c`
- **Purpose:** Seek callback for rewind/retry and resumed reads.
- **Key symbols/config:** `tool_seek_cb`, compatibility path for systems where `curl_off_t` > `off_t`.
- **Dependencies:** file descriptor in `per_transfer`, `curl_lseek`.
- **Integration role:** Enables libcurl to reposition upload input stream.
- **Risks/study notes:** Large-offset fallback only supports `SEEK_SET` in special path; non-seekable streams return `CANTSEEK`.

### `sources/base-system/curl/src/tool_cb_see.h`
- **Purpose:** Seek callback declaration.
- **Key symbols/config:** `int tool_seek_cb(...)`.
- **Dependencies:** libcurl types.
- **Integration role:** Callback registration point.
- **Risks/study notes:** None.

### `sources/base-system/curl/src/tool_cb_soc.c`
- **Purpose:** Open-socket callback enabling MPTCP when requested.
- **Key symbols/config:** `tool_socket_open_mptcp_cb`, Linux-only `IPPROTO_MPTCP` fallback define.
- **Dependencies:** socket creation wrapper, protocol family/socktype from libcurl.
- **Integration role:** Used when `config->mptcp` is set.
- **Risks/study notes:** Non-Linux returns `CURL_SOCKET_BAD` for TCP path; feature must be guarded by caller expectations.

### `sources/base-system/curl/src/tool_cb_soc.h`
- **Purpose:** Declaration of MPTCP open-socket callback.
- **Key symbols/config:** `curl_socket_t tool_socket_open_mptcp_cb(...)`.
- **Dependencies:** libcurl socket callback types.
- **Integration role:** Hook from setopt layer.
- **Risks/study notes:** None.

### `sources/base-system/curl/src/tool_cb_wrt.c`
- **Purpose:** Write callback for response/body output + file creation policy.
- **Key symbols/config:** `tool_write_cb`, `tool_create_output_file`, clobber modes, Windows console UTF-8→UTF-16 path.
- **Dependencies:** `OutStruct`, global tty flags, header buffering integration, OS file APIs.
- **Integration role:** Core output sink; enforces binary-to-tty warning behavior and optional no-buffer flushing.
- **Risks/study notes:** File clobber/retry naming logic and terminal encoding paths are high-sensitivity for data loss/usability.

### `sources/base-system/curl/src/tool_cb_wrt.h`
- **Purpose:** Declarations for write callback and output-file creation helper.
- **Key symbols/config:** `tool_write_cb`, `tool_create_output_file`.
- **Dependencies:** `OutStruct`, `OperationConfig`.
- **Integration role:** Used by transfer engine and header handling.
- **Risks/study notes:** None.

### `sources/base-system/curl/src/tool_cfgable.c`
- **Purpose:** Global and per-operation configuration allocation/init/free.
- **Key symbols/config:** `config_alloc`, `config_free`, `globalconf_init`, `globalconf_free`, global pointer `global`.
- **Dependencies:** many modules for defaults and cleanup (`tool_formparse`, `tool_main`, libcurl global init APIs).
- **Integration role:** Lifecycle backbone for CLI config graph and libcurl process-level init/teardown.
- **Risks/study notes:** Massive ownership map; memory/resource cleanup correctness is critical to avoid leaks/dangling state.

### `sources/base-system/curl/src/tool_cfgable.h`
- **Purpose:** Defines principal runtime data models (`OperationConfig`, `GlobalConfig`, `State`).
- **Key symbols/config:** exhaustive option fields/bitflags (TLS/proxy/auth/protocol/output/retry/UX/etc.), `checkprefix` macro.
- **Dependencies:** `tool_sdecls`, URL globbing structs, var system.
- **Integration role:** Shared schema connecting parsing, setup, callbacks, and execution.
- **Risks/study notes:** Struct growth and flag interactions are complexity hotspot; changes ripple across many modules.

### `sources/base-system/curl/src/tool_dirhie.c`
- **Purpose:** Recursively creates output directory hierarchy for generated output paths.
- **Key symbols/config:** `create_dir_hierarchy`, platform `PATH_DELIMITERS`, detailed errno reporting.
- **Dependencies:** mkdir wrappers (`toolx_mkdir`), dynbuf utilities, messaging.
- **Integration role:** Supports globbed/multi-output file writes.
- **Risks/study notes:** Path parsing edge cases (drive letters/separators) are platform-sensitive; partial creation failure returns write error.

### `sources/base-system/curl/src/tool_dirhie.h`
- **Purpose:** Directory hierarchy helper declarations.
- **Key symbols/config:** `create_dir_hierarchy`, unit-test tracing hook.
- **Dependencies:** `tool_setup.h`.
- **Integration role:** Called before creating nested output files.
- **Risks/study notes:** None.

### `sources/base-system/curl/src/tool_doswin.c`
- **Purpose:** Windows/MS-DOS specific utilities: filename sanitization, terminal setup, CA bundle search, stdin thread bridge, module path listing.
- **Key symbols/config:** `sanitize_file_name`, `rename_if_reserved_dos`, `FindWin32CACert`, `win32_stdin_read_thread`, `win32_init`, `tool_term_has_bold`.
- **Dependencies:** Win32 API (`CreateFile`, console modes, sockets, threads), DOS-specific path logic.
- **Integration role:** Platform adaptation layer used by output/header/input/bootstrap paths.
- **Risks/study notes:** High complexity with legacy path rules and thread/socket stdin redirection; subtle platform regressions likely if modified.

### `sources/base-system/curl/src/tool_doswin.h`
- **Purpose:** Public Windows/MS-DOS utility interface.
- **Key symbols/config:** sanitize flags (`SANITIZE_ALLOW_PATH`, `SANITIZE_ALLOW_RESERVED`), Win helper declarations.
- **Dependencies:** platform macros and `OperationConfig` (for CA search).
- **Integration role:** Shared API across callback/output/bootstrap modules.
- **Risks/study notes:** Compile-time guards control API visibility; cross-platform callers must guard usage.

### `sources/base-system/curl/src/tool_easysrc.c`
- **Purpose:** Implements `--libcurl` source-code generation output.
- **Key symbols/config:** global slist accumulators (`easysrc_decl/data/code/...`), `easysrc_add*`, `easysrc_init/perform/cleanup`, `dumpeasysrc`.
- **Dependencies:** `slist_wc` wrapper, global config `libcurl` output target, message/log helpers.
- **Integration role:** Collects translated option calls from setopt layer and emits compilable sample program.
- **Risks/study notes:** OOM path must free all queues; generation quality depends on upstream option conversion coverage.

### `sources/base-system/curl/src/tool_easysrc.h`
- **Purpose:** Declarations/macros for easysrc subsystem.
- **Key symbols/config:** extern slist trackers/counters; no-op macro substitutions when disabled.
- **Dependencies:** `CURL_DISABLE_LIBCURL_OPTION` feature gate.
- **Integration role:** Allows rest of code to call easysrc hooks conditionally with minimal ifdefs.
- **Risks/study notes:** Stub macros can hide behavior in disabled builds; test both feature states.

### `sources/base-system/curl/src/tool_filetime.c`
- **Purpose:** Cross-platform get/set file modification times.
- **Key symbols/config:** `getfiletime`, `setfiletime`, Windows FILETIME conversion constants/capping.
- **Dependencies:** platform stat/utime or Win32 file attribute APIs.
- **Integration role:** Supports `--remote-time` and related timestamp behavior.
- **Risks/study notes:** Time conversion boundaries and DST-related platform differences are explicit risk areas.

### `sources/base-system/curl/src/tool_filetime.h`
- **Purpose:** File time API declarations with portability macro fallback.
- **Key symbols/config:** `setfiletime` no-op macro when unavailable.
- **Dependencies:** build feature macros (`HAVE_UTIME`, `_WIN32`, `SIZEOF_CURL_OFF_T`).
- **Integration role:** Uniform callsite contract across platforms.
- **Risks/study notes:** Silent no-op on unsupported targets can surprise behavior expectations.

### `sources/base-system/curl/src/tool_findfile.c`
- **Purpose:** Locate config/support files in environment/home paths.
- **Key symbols/config:** `findfile`, ordered `conf_list` search strategy, `checkhome`.
- **Dependencies:** env vars (`CURL_HOME`, `XDG_CONFIG_HOME`, `HOME`, Windows profile vars), optional `getpwuid/geteuid`.
- **Integration role:** Used for `.curlrc` and likely known_hosts/default file discovery.
- **Risks/study notes:** Search order is intentional and user-visible; platform/env differences can change which file is selected.

### `sources/base-system/curl/src/tool_findfile.h`
- **Purpose:** Declaration and platform macro for `.curlrc` dot/underscore search behavior.
- **Key symbols/config:** `CURLRC_DOTSCORE` (`2` on Windows, `1` elsewhere), `findfile`.
- **Dependencies:** `_WIN32` macro.
- **Integration role:** Encodes platform policy for config filename fallback.
- **Risks/study notes:** Windows underscore fallback may pick unintended files if both exist.

### `sources/base-system/curl/src/tool_formparse.c`
- **Purpose:** Parses `-F/--form` syntax into internal MIME tree and converts to libcurl mime objects.
- **Key symbols/config:** `formparse`, `tool_mime_*` constructors/free, `tool2curlmime/tool2curlparts`, parameter parsers (`type=`, `filename=`, `headers=`, `encoder=`), stdin/file data handling.
- **Dependencies:** `OperationConfig`, dynbuf/file helpers, `curl_mime_*` APIs, config-line parser for header files.
- **Integration role:** Critical multipart/form-data command parsing and request body construction.
- **Risks/study notes:** Parsing grammar and quoting/escaping edge cases are complex; header file ingestion and stdin buffering paths require careful error handling.

### `sources/base-system/curl/src/tool_formparse.h`
- **Purpose:** Defines internal MIME node model and parser/conversion APIs.
- **Key symbols/config:** `toolmimekind`, `struct tool_mime`, `formparse`, `tool2curlmime`, `tool_mime_free`.
- **Dependencies:** libcurl mime types and curl slists.
- **Integration role:** Shared interface between argument parsing and transfer setup.
- **Risks/study notes:** Tree ownership/lifetime must stay consistent with conversion and cleanup paths.

