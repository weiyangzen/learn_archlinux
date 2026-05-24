# Research: sources/base-system/curl/lib/curl_sha512_256.c

Source group: `group-001335-dc713ff0949a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/curl/lib/curl_ntlm_core.c`
- **Purpose:** Implements libcurl’s built-in NTLM/NTLMv2 crypto primitives (LM/NT hashes, LM/NTLMv2 responses) when `USE_CURL_NTLM_CORE` is enabled.
- **Key symbols/config:** Backend-gated DES paths (`USE_OPENSSL_DES`, `USE_WOLFSSL_DES`, `USE_GNUTLS_DES`, `USE_MBEDTLS_DES`, `USE_OS400CRYPTO`, `USE_WIN32_CRYPTO`), `extend_key_56_to_64`, `Curl_ntlm_core_mk_lm_hash`, `Curl_ntlm_core_mk_nt_hash`, `Curl_ntlm_core_mk_ntlmv2_hash`, `Curl_ntlm_core_mk_ntlmv2_resp`, `Curl_ntlm_core_mk_lmv2_resp`.
- **Dependencies:** `curl_md4`, `curl_hmac` (MD5), `curl_md5`, `vauth/vauth.h`, TLS/crypto backend DES APIs, `struct ntlmdata`.
- **Integration role:** Supplies low-level auth math used by higher NTLM auth flow (e.g., SASL/HTTP NTLM builders).
- **Risks/study notes:** LM/NTLM algorithms are legacy and weak by modern standards; many backend-specific branches increase maintenance burden; `ascii_to_unicode_le` is byte-wise (not full UTF-8->UTF-16), so non-ASCII password behavior is limited by design.

### `sources/base-system/curl/lib/curl_ntlm_core.h`
- **Purpose:** Public internal interface for NTLM core helpers.
- **Key symbols/config:** `SHORTPAIR`, `LONGQUARTET` endian macros; NTLM hash/response function declarations; `#ifndef USE_WINDOWS_SSPI` gates v2 helper declarations.
- **Dependencies:** `curl_setup.h`, forward `struct ntlmdata`.
- **Integration role:** Shared contract between auth logic and crypto core.
- **Risks/study notes:** Header exposes byte-layout macros used in on-wire message assembly; correctness relies on little-endian packing expectations.

### `sources/base-system/curl/lib/curl_printf.h`
- **Purpose:** Small internal support header for curl printf implementation.
- **Key symbols/config:** `MERR_OK`, `MERR_MEM`, `MERR_TOO_LARGE`; extern digit tables `Curl_ldigits`, `Curl_udigits`.
- **Dependencies:** None beyond consumer files.
- **Integration role:** Shared constants/tables for numeric formatting internals.
- **Risks/study notes:** Minimal surface; mostly static utility contract.

### `sources/base-system/curl/lib/curl_range.c`
- **Purpose:** Parses and applies byte-range syntax into transfer state.
- **Key symbols/config:** `Curl_range`, gated for FTP/FILE builds; parses `X-`, `-Y`, `X-Y`; sets `data->state.resume_from` and `data->req.maxdownload`.
- **Dependencies:** `curlx/strparse.h`, `Curl_easy` state fields, tracing via `curl_trc.h`.
- **Integration role:** Normalizes user range requests before protocol transfer logic consumes them.
- **Risks/study notes:** Strict malformed-range rejection (`CURLE_RANGE_ERROR`); debug logging at end references `from/to` across branches, worth checking in debug builds for uninitialized-use risk.

### `sources/base-system/curl/lib/curl_range.h`
- **Purpose:** Declaration header for range parsing.
- **Key symbols/config:** `CURLcode Curl_range(struct Curl_easy *data);`
- **Dependencies:** `urldata.h`, `curl_setup.h`.
- **Integration role:** Called by protocol setup paths that honor range semantics.
- **Risks/study notes:** Thin wrapper; behavior defined entirely in `.c`.

### `sources/base-system/curl/lib/curl_sasl.c`
- **Purpose:** Core SASL mechanism negotiation and state machine for IMAP/SMTP/POP3/LDAP(OpenLDAP).
- **Key symbols/config:** `mechtable`, `Curl_sasl_init/start/continue`, per-mech selectors (`sasl_choose_*`), states (`SASL_*`), base64 in/out helpers.
- **Dependencies:** `vauth` mechanism builders/parsers (NTLM, GSSAPI, DIGEST, OAUTH, GSASL), `bufref`, `cfilters`, credentials APIs, protocol-provided callbacks (`SASLproto`).
- **Integration role:** Central auth orchestrator bridging server challenges and mechanism-specific token generation.
- **Risks/study notes:** State machine complexity is high (many compile-time branches); mechanism selection depends on both offered and configured flags; good target for table-driven/state-transition tests.

### `sources/base-system/curl/lib/curl_sasl.h`
- **Purpose:** SASL types, flags, state enums, protocol callback interface.
- **Key symbols/config:** `SASL_MECH_*` bitmasks/strings, `saslstate`, `saslprogress`, `struct SASLproto`, `struct SASL`.
- **Dependencies:** `bufref.h`, `Curl_easy/connectdata` forward declarations.
- **Integration role:** Shared ABI for protocol modules and SASL core.
- **Risks/study notes:** Bitmask-based mech config is flexible but easy to misconfigure; `maxirlen` is protocol-sensitive and affects initial-response behavior.

### `sources/base-system/curl/lib/curl_setup.h`
- **Purpose:** Master portability/configuration header controlling platform/compiler feature setup for libcurl.
- **Key symbols/config:** Massive compile-time switches (`USE_*`, `CURL_DISABLE_*`, threading, resolver modes, socket wrappers, allocator indirection, debug macros, tracing toggles).
- **Dependencies:** Generated config headers, platform SDK headers, `curl/system.h`, `curl/curl.h`, many internal helper headers.
- **Integration role:** Foundational include for nearly all libcurl sources; defines global compile contract.
- **Risks/study notes:** High blast radius; macro ordering and platform workarounds are critical. Any change here can silently alter behavior across protocols/backends.

### `sources/base-system/curl/lib/curl_sha256.h`
- **Purpose:** Internal SHA-256/HMAC-SHA256 interface.
- **Key symbols/config:** `Curl_HMAC_SHA256`, `CURL_SHA256_DIGEST_LENGTH`, `Curl_sha256it`.
- **Dependencies:** `curl_hmac.h`; compiled when AWS/DIGEST/SSH2/SSL paths need SHA-256.
- **Integration role:** Shared hash primitive for auth/signing features.
- **Risks/study notes:** Header-only contract here; implementation/backend behavior is elsewhere.

### `sources/base-system/curl/lib/curl_sha512_256.c`
- **Purpose:** Implements SHA-512/256 and HMAC parameter block, preferring crypto backend implementations with local fallback.
- **Key symbols/config:** Backend selection macros (`USE_OPENSSL_SHA512_256`, `USE_WOLFSSL_SHA512_256`, `USE_GNUTLS_SHA512_256`), `Curl_sha512_256it`, `Curl_HMAC_SHA512_256`.
- **Dependencies:** TLS backend APIs or local FIPS-180-4 style implementation; `curl_setup.h`, `curl_hmac`.
- **Integration role:** Digest auth/hash pipeline when SHA-512/256 is enabled and needed.
- **Risks/study notes:** Custom fallback crypto code increases verification burden; includes NetBSD OpenSSL bug workaround; careful about constant correctness and endianness paths.

### `sources/base-system/curl/lib/curl_sha512_256.h`
- **Purpose:** Public internal header for SHA-512/256 support.
- **Key symbols/config:** `CURL_HAVE_SHA512_256`, `CURL_SHA512_256_DIGEST_LENGTH`, `Curl_HMAC_SHA512_256`, `Curl_sha512_256it`.
- **Dependencies:** `curl_hmac.h`.
- **Integration role:** Enables callers to bind HMAC and one-shot digest.
- **Risks/study notes:** Guarded by `!CURL_DISABLE_DIGEST_AUTH && !CURL_DISABLE_SHA512_256`.

### `sources/base-system/curl/lib/curl_share.c`
- **Purpose:** Implements share handle lifecycle and shared resource configuration (`curl_share_*`).
- **Key symbols/config:** `curl_share_init`, `curl_share_setopt`, `curl_share_cleanup`, internal refcount/locking helpers, `Curl_share_easy_link/unlink`.
- **Dependencies:** DNS cache, cookie/HSTS/PSL, SSL session cache, connection pool, mutex abstractions, easy handle internals.
- **Integration role:** Cross-transfer shared state manager (DNS/cookies/HSTS/SSL sessions/connections/PSL).
- **Risks/study notes:** Correct lock/refcount sequencing is critical; `CURLSHE_IN_USE` prevents mutating live shares; callback-based lock mode (without mutex) deserves concurrency scrutiny.

### `sources/base-system/curl/lib/curl_share.h`
- **Purpose:** Internal definition of `struct Curl_share` and helper APIs/macros.
- **Key symbols/config:** `CURL_GOOD_SHARE`, `GOOD_SHARE_HANDLE`, `CURL_SHARE_KEEP_CONNECT`, `CURL_SHARE_ssl_scache`.
- **Dependencies:** threading, cookie/psl/conncache/urldata structures.
- **Integration role:** Internal share-handle state container referenced by easy handles.
- **Risks/study notes:** Contains mutable shared pointers; correctness depends on external lock discipline.

### `sources/base-system/curl/lib/curl_sspi.c`
- **Purpose:** Windows SSPI bootstrap and identity construction helpers.
- **Key symbols/config:** global `Curl_pSecFn`, `Curl_sspi_global_init/cleanup`, `Curl_create_sspi_identity`, `Curl_sspi_free_identity`.
- **Dependencies:** `InitSecurityInterface`, TCHAR/UTF conversion helpers (`curlx_convert_UTF8_to_tchar`), Windows SSPI types.
- **Integration role:** Provides auth identity glue for NTLM/Negotiate/etc on Windows.
- **Risks/study notes:** Allocates credential buffers; free path does not explicitly zero sensitive memory in this file (depends on allocator/free semantics).

### `sources/base-system/curl/lib/curl_sspi.h`
- **Purpose:** SSPI declarations and compatibility constants.
- **Key symbols/config:** SPN name macros (`SP_NAME_*`), missing SDK constant fallbacks (`ISC_REQ_USE_HTTP_STYLE`, `SEC_E_*`), `KERB_WRAP_NO_ENCRYPT`.
- **Dependencies:** `<sspi.h>`, Windows-only compile gate.
- **Integration role:** Shared SSPI API surface for Windows auth modules.
- **Risks/study notes:** Carefully avoids `ntsecapi.h` include due to known header conflicts.

### `sources/base-system/curl/lib/curl_threads.c`
- **Purpose:** Cross-platform wrappers for thread/condition primitives.
- **Key symbols/config:** `Curl_thread_create/destroy/join`, `Curl_cond_signal/wait/timedwait`; POSIX and Win32 implementations.
- **Dependencies:** pthreads or Win32 API, `curlx/timeval` helpers.
- **Integration role:** Normalizes thread primitives for resolver and shared-state internals.
- **Risks/study notes:** POSIX thread handle stored as allocated `pthread_t*` (nonstandard style but intentional); timeout mapping relies on platform error codes.

### `sources/base-system/curl/lib/curl_threads.h`
- **Purpose:** Thread/mutex/cond abstraction macros and function declarations.
- **Key symbols/config:** platform typedef/macro layer for `curl_thread_t`, `curl_mutex_t`, `curl_cond_t`, plus API declarations.
- **Dependencies:** `curl_setup.h`.
- **Integration role:** Compile-time indirection used broadly where optional threading is enabled.
- **Risks/study notes:** Macro-heavy API requires strict feature macros (`USE_MUTEX`, `USE_THREADS`) consistency.

### `sources/base-system/curl/lib/curl_trc.c`
- **Purpose:** Verbose/debug trace infrastructure and component-level trace filtering.
- **Key symbols/config:** `Curl_debug`, `Curl_failf`, `Curl_infof`, feature structs (`Curl_trc_feat_*`), `Curl_trc_opt` parser (`all`, categories, +/- tokens).
- **Dependencies:** `Curl_easy`, connection filters, state/timer lists, verbose callback plumbing.
- **Integration role:** Unified diagnostics surface for protocol/network/auth internals.
- **Risks/study notes:** Verbose output can expose sensitive headers/data; trace truncation (`TRC_LINE_MAX`) and ID prefixing are deliberate for usability.

### `sources/base-system/curl/lib/curl_trc.h`
- **Purpose:** Trace API declarations plus logging convenience macros.
- **Key symbols/config:** `infof`, `CURL_TRC_*` macros, verbosity predicates, feature declarations.
- **Dependencies:** compile-time vararg support and verbose-string feature toggles.
- **Integration role:** Front door used throughout codebase for conditional trace logging.
- **Risks/study notes:** Heavy macro indirection means behavior differs substantially by build flags (`CURL_DISABLE_VERBOSE_STRINGS`, vararg support).

### `sources/base-system/curl/lib/cw-out.c`
- **Purpose:** Final client-writer stage that invokes user write/header callbacks and handles callback-induced pauses.
- **Key symbols/config:** `Curl_cwt_out`, `cw_out_do_write/append/flush`, `Curl_cw_out_unpause`, `Curl_cw_out_done`.
- **Dependencies:** writer stack (`cfilters` writer APIs), transfer pause control, dynbuf, progress accounting.
- **Integration role:** Last hop between received data and application callbacks, with replay buffering semantics.
- **Risks/study notes:** Pause buffer capped by `DYN_PAUSE_BUFFER` (`CURLE_TOO_LARGE` on overflow); avoids re-calling callbacks after hard write error (`ctx->errored`) to prevent duplicate side effects.

### `sources/base-system/curl/lib/cw-out.h`
- **Purpose:** Interface for the `cw-out` writer type.
- **Key symbols/config:** `Curl_cwt_out`, `Curl_cw_out_is_paused`, `Curl_cw_out_unpause`, `Curl_cw_out_done`.
- **Dependencies:** `Curl_easy` forward.
- **Integration role:** Used by transfer control paths to flush/release paused output.
- **Risks/study notes:** Minimal API; behavior depends on writer-stack ordering.

### `sources/base-system/curl/lib/cw-pause.c`
- **Purpose:** Writer that buffers outgoing client-write data while transfer is paused.
- **Key symbols/config:** `Curl_cwt_pause`, `cw_pause_write`, `cw_pause_flush`, buffering via `bufq`; chunk constants `CW_PAUSE_BUF_CHUNK`, `CW_PAUSE_DEC_WRITE_CHUNK`.
- **Dependencies:** writer chain APIs, `bufq`, pause state checks, trace logging.
- **Integration role:** Upstream pause buffer layer feeding `cw-out`; preserves type ordering and EOS markers.
- **Risks/study notes:** Buffered memory can grow with prolonged pause; decoding path intentionally writes smaller chunks to reduce pause-buffer pressure.

### `sources/base-system/curl/lib/cw-pause.h`
- **Purpose:** Interface for pause-buffer writer.
- **Key symbols/config:** `Curl_cwt_pause`, `Curl_cw_pause_flush`.
- **Dependencies:** `Curl_easy` forward.
- **Integration role:** Called when unpausing/draining buffered write chain.
- **Risks/study notes:** Thin declaration layer.

### `sources/base-system/curl/lib/dict.c`
- **Purpose:** Implements DICT protocol request construction and command send path.
- **Key symbols/config:** `dict_do`, URI prefixes (`/MATCH:`, `/DEFINE:`, aliases), `unescape_word`, local `sendf`.
- **Dependencies:** URL decode (`Curl_urldecode`), transfer send/recv setup, tracing, dynamic strings.
- **Integration role:** Protocol handler (`Curl_protocol_dict.do_it`) for DICT URLs.
- **Risks/study notes:** Word escaping follows RFC2229 control/quote/backslash handling; generic command path (non-MATCH/DEFINE) forwards transformed path text, so behavior is permissive and should be reviewed for misuse expectations.

### `sources/base-system/curl/lib/dict.h`
- **Purpose:** Exposes DICT protocol descriptor when DICT is enabled.
- **Key symbols/config:** `extern const struct Curl_protocol Curl_protocol_dict;`
- **Dependencies:** `CURL_DISABLE_DICT` gating.
- **Integration role:** Protocol registry linkage.
- **Risks/study notes:** Minimal declaration.

### `sources/base-system/curl/lib/dllmain.c`
- **Purpose:** Optional Windows DLL entrypoint logic for OpenSSL thread cleanup.
- **Key symbols/config:** `DllMain` only under `_WIN32 && !CURL_STATICLIB` and selected OpenSSL variants; calls `OPENSSL_thread_stop()` on `DLL_THREAD_DETACH`.
- **Dependencies:** Windows DLL lifecycle, OpenSSL crypto headers.
- **Integration role:** Runtime hygiene workaround for static OpenSSL thread-local leak scenario.
- **Risks/study notes:** Highly platform/build-specific; intentionally no-op unless exact macro conditions match.

