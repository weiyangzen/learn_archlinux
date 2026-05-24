# Research: sources/base-system/curl/docs/libcurl/curl_multi_notify_disable.md

Source group: `group-001322-8e4820c498b4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/curl/docs/libcurl/.gitignore`
- Purpose: Ignore generated doc artifact `libcurl-symbols.md` in this directory.
- Important symbols/config: Single ignore entry `libcurl-symbols.md`.
- Dependencies/integration: Matches build rules in `CMakeLists.txt`/`Makefile.am` that generate this file.
- Risks/study notes: If generation output path changes, ignore rule can become stale and pollute git status.

## `sources/base-system/curl/docs/libcurl/ABI.md`
- Purpose: Project policy for libcurl ABI compatibility and SONAME bump rationale/history.
- Important symbols/config: ABI stability promise, SONAME bump criteria, historical SONAME sequence (0→4).
- Dependencies/integration: Guides release/packaging decisions; explains upgrade vs downgrade expectations to consumers.
- Risks/study notes: Version number alone is not ABI signal; downgrades can fail due to missing newer options/features.

## `sources/base-system/curl/docs/libcurl/CMakeLists.txt`
- Purpose: CMake doc build pipeline for libcurl man pages.
- Important symbols/config: `curl_add_manual_pages()`, `_files_per_batch`, `add_custom_command` for `mksymbolsmanpage.pl` and `cd2nroff`, `curl-man` target, install to `man3`.
- Dependencies/integration: Uses `Makefile.inc` list (`man_MANS`), Perl scripts in `scripts/`, generated `libcurl-symbols.md`, subdir `opts`.
- Risks/study notes: Command batching differs by host shell limits; generated-file special case (`libcurl-symbols.3`) must stay aligned with tooling.

## `sources/base-system/curl/docs/libcurl/Makefile.am`
- Purpose: Autotools doc build/install rules mirroring CMake behavior.
- Important symbols/config: `BUILD_DOCS` gate, `CURLPAGES`, `CLEANFILES`, suffix rule `.md.3`, `libcurl-symbols.md` generation.
- Dependencies/integration: Includes `Makefile.inc`; depends on Perl and `scripts/cd2nroff`; ships m4 macro and docs sources.
- Risks/study notes: Dual build systems must stay in sync (man list, generation steps, clean targets).

## `sources/base-system/curl/docs/libcurl/Makefile.inc`
- Purpose: Shared canonical list of libcurl man pages (`man_MANS`) for CMake + Autotools.
- Important symbols/config: Exhaustive `.3` page inventory (easy/multi/share/url/mime/ws/etc).
- Dependencies/integration: Consumed by both `CMakeLists.txt` and `Makefile.am`.
- Risks/study notes: Missing/extra entries directly break packaging completeness across both build systems.

## `sources/base-system/curl/docs/libcurl/curl_easy_cleanup.md`
- Purpose: Document destruction of easy handle resources.
- Important symbols/config: `curl_easy_cleanup(CURL *handle)`; NULL-safe; callbacks may fire during protocol shutdown.
- Dependencies/integration: Must remove from multi first (`curl_multi_remove_handle`), pairs with `curl_easy_init`.
- Risks/study notes: Use-after-cleanup is illegal; cleanup can trigger protocol-specific final exchanges (FTP/POP3/IMAP).

## `sources/base-system/curl/docs/libcurl/curl_easy_duphandle.md`
- Purpose: Clone easy handle options into a new handle.
- Important symbols/config: `curl_easy_duphandle`; duplicates option state but not live connections/cookies/share state.
- Dependencies/integration: Works with setopt ecosystem; both handles require `curl_easy_cleanup`.
- Risks/study notes: Pointer-based option data is shared by reference; thread-safety requires source handle not concurrently used.

## `sources/base-system/curl/docs/libcurl/curl_easy_escape.md`
- Purpose: URL-encode byte strings.
- Important symbols/config: `curl_easy_escape(curl,string,length)`; `curl` arg ignored since 7.82.0; free via `curl_free`.
- Dependencies/integration: Prefer URL API (`curl_url_set/get`) for composing full URLs.
- Risks/study notes: Encodes bytes, not character semantics; encoding whole URLs is often wrong.

## `sources/base-system/curl/docs/libcurl/curl_easy_getinfo.md`
- Purpose: Retrieve transfer/runtime metadata from easy handle.
- Important symbols/config: Variadic type-sensitive API; huge `CURLINFO_*` surface including deprecated/new timing and ID metrics.
- Dependencies/integration: Used after `curl_easy_perform`; coupled with `curl_easy_setopt`/`CURLOPT_ERRORBUFFER`.
- Risks/study notes: Wrong output type is undefined behavior; many legacy info keys deprecated in favor of `_T`/newer alternatives.

## `sources/base-system/curl/docs/libcurl/curl_easy_header.md`
- Purpose: Structured HTTP header lookup API.
- Important symbols/config: `curl_easy_header(...)`, `struct curl_header`, `origin` bitmask (`CURLH_*`), request index selection.
- Dependencies/integration: Complements/modernizes header extraction vs raw callbacks and some `CURLINFO_*`.
- Risks/study notes: Returned storage is handle-owned and clobbered by subsequent calls; copy if needed.

## `sources/base-system/curl/docs/libcurl/curl_easy_init.md`
- Purpose: Allocate easy handle.
- Important symbols/config: `curl_easy_init()` returns `CURL*` or NULL.
- Dependencies/integration: Start of easy lifecycle with `curl_easy_setopt/perform/cleanup`; interacts with global init behavior.
- Risks/study notes: Implicit global init fallback can be unsafe in multithreaded contexts; explicit `curl_global_init` is recommended.

## `sources/base-system/curl/docs/libcurl/curl_easy_nextheader.md`
- Purpose: Iterate received HTTP headers in scope.
- Important symbols/config: `curl_easy_nextheader(easy,origin,request,prev)`; `prev=NULL` starts iteration.
- Dependencies/integration: Uses same header model/scopes as `curl_easy_header`.
- Risks/study notes: `prev` invalid after new transfer on handle; keep origin/request stable per loop.

## `sources/base-system/curl/docs/libcurl/curl_easy_option_by_id.md`
- Purpose: Introspection lookup for `CURLOPT_*` by ID.
- Important symbols/config: Returns `const struct curl_easyoption*` or NULL.
- Dependencies/integration: Paired with `curl_easy_option_by_name/next`; useful for tooling and dynamic config layers.
- Risks/study notes: Alias resolution returns non-alias canonical option.

## `sources/base-system/curl/docs/libcurl/curl_easy_option_by_name.md`
- Purpose: Introspection lookup for setopt option by case-insensitive name (without `CURLOPT_`).
- Important symbols/config: `curl_easy_option_by_name(const char*)`.
- Dependencies/integration: Works with easy option metadata struct.
- Risks/study notes: Name mismatch returns NULL; caller must handle optional availability across versions.

## `sources/base-system/curl/docs/libcurl/curl_easy_option_next.md`
- Purpose: Iterate all known easy options.
- Important symbols/config: `curl_easy_option_next(prev)`, `curl_easyoption` fields (`name,id,type,flags`), `CURLOT_FLAG_ALIAS`.
- Dependencies/integration: Enables runtime feature discovery/document generation.
- Risks/study notes: Option universe is build/version dependent.

## `sources/base-system/curl/docs/libcurl/curl_easy_pause.md`
- Purpose: Pause/resume transfer directions on active easy handle.
- Important symbols/config: `CURLPAUSE_RECV/SEND/ALL/CONT`; callback-safe call context.
- Dependencies/integration: Interacts with read/write callbacks, low-speed timers, multiplexed HTTP/2/3 behavior.
- Risks/study notes: Not cross-thread safe; can force significant buffering/memory use, especially with compression and multiplexing.

## `sources/base-system/curl/docs/libcurl/curl_easy_perform.md`
- Purpose: Perform blocking transfer for an easy handle.
- Important symbols/config: Reusable handle, single-thread-per-handle execution rule.
- Dependencies/integration: Core easy path after setopt; incompatible while handle is attached to multi.
- Risks/study notes: Parallelism requires multiple handles or multi API.

## `sources/base-system/curl/docs/libcurl/curl_easy_recv.md`
- Purpose: Raw receive on CONNECT_ONLY connections.
- Important symbols/config: `CURLE_AGAIN` nonblocking semantics, `CURLINFO_ACTIVESOCKET`.
- Dependencies/integration: Paired with `curl_easy_send`; requires prior `CURLOPT_CONNECT_ONLY` + perform.
- Risks/study notes: Must loop until drained due to internal SSL buffering; absent socket yields unsupported error.

## `sources/base-system/curl/docs/libcurl/curl_easy_reset.md`
- Purpose: Reset easy options to defaults.
- Important symbols/config: `curl_easy_reset(CURL*)`.
- Dependencies/integration: Keeps connection/session/DNS/cookie/share/alt-svc state; resets option layer only.
- Risks/study notes: Easy to assume full teardown; it is not equivalent to cleanup+reinit.

## `sources/base-system/curl/docs/libcurl/curl_easy_send.md`
- Purpose: Raw send on CONNECT_ONLY connections.
- Important symbols/config: Partial writes and `CURLE_AGAIN`; gets active socket via getinfo.
- Dependencies/integration: Paired with `curl_easy_recv`, connect-only setup.
- Risks/study notes: Writable socket readiness does not guarantee app payload progress (SSL internal sends may consume opportunity).

## `sources/base-system/curl/docs/libcurl/curl_easy_setopt.md`
- Purpose: Primary easy-handle configuration API.
- Important symbols/config: Sticky options, broad `CURLOPT_*` catalog, argument-type correctness requirements.
- Dependencies/integration: Foundation for nearly all transfer behavior; introspection via option metadata APIs.
- Risks/study notes: Mutating during active transfer is undefined; pointer lifetime rules vary by option (notably `CURLOPT_POSTFIELDS`).

## `sources/base-system/curl/docs/libcurl/curl_easy_ssls_export.md`
- Purpose: Export TLS session tickets from easy/share cache.
- Important symbols/config: `curl_easy_ssls_export`, callback payload (`session_key`/`shmac`/`sdata`, metadata).
- Dependencies/integration: Works with `CURLOPT_SHARE` + SSL session shared cache; import via `curl_easy_ssls_import`.
- Risks/study notes: Sensitive metadata leakage risk via `session_key`; backend/version compatibility constraints.

## `sources/base-system/curl/docs/libcurl/curl_easy_ssls_import.md`
- Purpose: Import previously exported TLS session tickets.
- Important symbols/config: Requires `sdata`; either `session_key` or (`shmac`,`shmac_len`).
- Dependencies/integration: Complements export API for cross-instance session reuse.
- Risks/study notes: Expired tickets silently dropped; format compatibility across curl versions/backends may fail.

## `sources/base-system/curl/docs/libcurl/curl_easy_strerror.md`
- Purpose: Map `CURLcode` to static message string.
- Important symbols/config: `curl_easy_strerror(CURLcode)`.
- Dependencies/integration: Common error reporting alongside `CURLOPT_ERRORBUFFER`.
- Risks/study notes: Generic text; runtime-specific details still need error buffer/context.

## `sources/base-system/curl/docs/libcurl/curl_easy_unescape.md`
- Purpose: URL-decode percent-encoded data.
- Important symbols/config: Optional `outlength` handles embedded NUL; `curl` arg ignored since 7.82.0.
- Dependencies/integration: Pair with `curl_easy_escape`, memory freed via `curl_free`.
- Risks/study notes: Returned data may be binary; avoid treating as C string blindly.

## `sources/base-system/curl/docs/libcurl/curl_easy_upkeep.md`
- Purpose: Trigger keepalive/upkeep on existing connections.
- Important symbols/config: Uses `CURLOPT_UPKEEP_INTERVAL_MS`; protocol-specific behavior (HTTP/2 PING, MQTT ping).
- Dependencies/integration: Applies to shared connection cache too (since 8.10.0 behavior note).
- Risks/study notes: Requires explicit periodic calls; no effect without eligible live connections/interval expiry.

## `sources/base-system/curl/docs/libcurl/curl_escape.md`
- Purpose: Legacy URL-encode API.
- Important symbols/config: Deprecated in favor of `curl_easy_escape`.
- Dependencies/integration: Still uses `curl_free` ownership model.
- Risks/study notes: Candidate for eventual removal; new code should avoid.

## `sources/base-system/curl/docs/libcurl/curl_formadd.md`
- Purpose: Legacy multipart form builder.
- Important symbols/config: Variadic `CURLFORM_*` option model; deprecated, replaced by MIME API.
- Dependencies/integration: Historically used with `CURLOPT_HTTPPOST`, cleaned by `curl_formfree`.
- Risks/study notes: Complex lifetime rules and obsolete options; migration to `curl_mime_*` should be prioritized.

## `sources/base-system/curl/docs/libcurl/curl_formfree.md`
- Purpose: Free legacy `curl_httppost` chain.
- Important symbols/config: `curl_formfree(struct curl_httppost*)`; NULL-safe.
- Dependencies/integration: Cleanup counterpart to `curl_formadd`.
- Risks/study notes: Deprecated API family; maintain only for legacy compatibility.

## `sources/base-system/curl/docs/libcurl/curl_formget.md`
- Purpose: Serialize legacy formpost chain via callback.
- Important symbols/config: `curl_formget(form,userp,append_cb)`; deprecated.
- Dependencies/integration: Depends on form API state; `CURLFORM_STREAM` limits pre-transfer serialization.
- Risks/study notes: Legacy-only surface; behavior depends on transfer-time callback context.

## `sources/base-system/curl/docs/libcurl/curl_free.md`
- Purpose: Free memory returned by libcurl allocators/APIs.
- Important symbols/config: `curl_free(void*)`; NULL-safe.
- Dependencies/integration: Required pair for strings/buffers from many libcurl calls.
- Risks/study notes: Mixing with `free()` can be unsafe across CRT/allocator boundaries.

## `sources/base-system/curl/docs/libcurl/curl_getdate.md`
- Purpose: Parse HTTP-style date strings to epoch seconds.
- Important symbols/config: Flexible parser for RFC 822/1123/850/asctime forms; `now` parameter unused.
- Dependencies/integration: Useful with time-condition options.
- Risks/study notes: Not strict for impossible dates; platform `time_t` range limits produce `-1`.

## `sources/base-system/curl/docs/libcurl/curl_getenv.md`
- Purpose: Portable getenv wrapper returning libcurl-allocated copy.
- Important symbols/config: `curl_getenv(name)` + `curl_free`.
- Dependencies/integration: Cross-platform abstraction, especially for Windows behavior consistency.
- Risks/study notes: Allocates even where plain getenv would not; caller must free.

## `sources/base-system/curl/docs/libcurl/curl_global_cleanup.md`
- Purpose: Release global libcurl process-wide resources.
- Important symbols/config: One cleanup per global init; thread-safety conditional on feature bit/version.
- Dependencies/integration: Paired with `curl_global_init`/`curl_global_init_mem`.
- Risks/study notes: Does not join all libcurl-created threads; dynamic unload scenarios can crash.

## `sources/base-system/curl/docs/libcurl/curl_global_init.md`
- Purpose: Initialize global libcurl environment.
- Important symbols/config: `flags` (`CURL_GLOBAL_*`), thread-safety caveats, Windows loader-lock warning.
- Dependencies/integration: Must precede other libcurl APIs in-process.
- Risks/study notes: Incorrect call timing in multithreaded or DLL init contexts can deadlock/corrupt state.

## `sources/base-system/curl/docs/libcurl/curl_global_init_mem.md`
- Purpose: Global init with custom memory allocator callbacks.
- Important symbols/config: Requires all callback pointers; callbacks must be thread-safe.
- Dependencies/integration: Same lifecycle semantics as `curl_global_init`.
- Risks/study notes: High footgun potential if allocator contracts mismatch libcurl expectations.

## `sources/base-system/curl/docs/libcurl/curl_global_sslset.md`
- Purpose: Runtime selection of TLS backend before global init.
- Important symbols/config: `curl_global_sslset(id,name,&avail)` and return enum (`OK`, `UNKNOWN_BACKEND`, `TOO_LATE`, etc.).
- Dependencies/integration: Must run before `curl_global_init`; backend list reflects build capabilities.
- Risks/study notes: One-time selection; late calls fail; naming intentionally collapses OpenSSL-family variants.

## `sources/base-system/curl/docs/libcurl/curl_global_trace.md`
- Purpose: Configure libcurl internal trace component verbosity.
- Important symbols/config: Comma-separated component/group config (`all`, `network`, `http/2`, `ssl`, etc.), `+/-` toggles.
- Dependencies/integration: Effective when transfer debug output is enabled (`CURLOPT_VERBOSE`/debug callback).
- Risks/study notes: Component names are not stable API; call after transfers start is undefined.

## `sources/base-system/curl/docs/libcurl/curl_mime_addpart.md`
- Purpose: Append empty part to MIME structure.
- Important symbols/config: `curl_mime_addpart(curl_mime*) -> curl_mimepart*`.
- Dependencies/integration: Core builder step used with `curl_mime_*` setters.
- Risks/study notes: Requires eventual `curl_mime_free` on top-level MIME.

## `sources/base-system/curl/docs/libcurl/curl_mime_data.md`
- Purpose: Set MIME part body from in-memory data copy.
- Important symbols/config: `datasize` or `CURL_ZERO_TERMINATED`; can clear by passing NULL.
- Dependencies/integration: Used after `curl_mime_addpart`.
- Risks/study notes: Copies payload; large bodies can be memory-heavy (use callback/file variants).

## `sources/base-system/curl/docs/libcurl/curl_mime_data_cb.md`
- Purpose: Stream MIME part data via callbacks.
- Important symbols/config: read/seek/free callbacks, explicit `datasize`, pause/abort semantics.
- Dependencies/integration: Handles large/streamed content; interacts with resend/redirect via seek.
- Risks/study notes: Duplicating easy handles duplicates `arg` pointer semantics; free callback can be double-invoked if not designed carefully.

## `sources/base-system/curl/docs/libcurl/curl_mime_encoder.md`
- Purpose: Apply transfer encoding to MIME part body.
- Important symbols/config: Supported encodings (`binary`, `8bit`, `7bit`, `base64`, `quoted-printable`).
- Dependencies/integration: Adds `Content-Transfer-Encoding`; protocol constraints differ (IMAP rejects quoted-printable unknown-size case).
- Risks/study notes: Not suitable for multipart container parts; may force chunked HTTP transfer.

## `sources/base-system/curl/docs/libcurl/curl_mime_filedata.md`
- Purpose: Source MIME part body from file stream.
- Important symbols/config: Sets remote filename side effect; streams during transfer.
- Dependencies/integration: Works with `curl_mime_name/type/filename`.
- Risks/study notes: File must remain valid during transfer; unknown file size can force chunked mode and break IMAP use.

## `sources/base-system/curl/docs/libcurl/curl_mime_filename.md`
- Purpose: Set remote filename metadata for MIME part.
- Important symbols/config: `curl_mime_filename(part, filename)` copied into part.
- Dependencies/integration: Affects generated `Content-Disposition`; can make memory data appear as file upload.
- Risks/study notes: Metadata-only; ensure consistency with actual content type/source.

## `sources/base-system/curl/docs/libcurl/curl_mime_free.md`
- Purpose: Free MIME structure and owned subparts.
- Important symbols/config: `curl_mime_free(curl_mime*)`; NULL-safe.
- Dependencies/integration: Cleanup counterpart to `curl_mime_init`; tied to `CURLOPT_MIMEPOST`.
- Risks/study notes: Do not separately free attached sub-mime trees after ownership transfer.

## `sources/base-system/curl/docs/libcurl/curl_mime_headers.md`
- Purpose: Attach custom header list to MIME part.
- Important symbols/config: `take_ownership` flag controls slist lifetime.
- Dependencies/integration: Uses `curl_slist` API; part-level header customization.
- Risks/study notes: Ownership mistakes can leak or double-free header lists.

## `sources/base-system/curl/docs/libcurl/curl_mime_init.md`
- Purpose: Create MIME handle bound to easy handle context.
- Important symbols/config: `curl_mime_init(CURL*)`; post via `CURLOPT_MIMEPOST`.
- Dependencies/integration: Root of MIME API lifecycle with addpart/setters/free.
- Risks/study notes: Must free MIME after use; note version behavior change allowing non-final handle for init context.

## `sources/base-system/curl/docs/libcurl/curl_mime_name.md`
- Purpose: Set form field name for MIME part.
- Important symbols/config: Copied string, nullable to clear.
- Dependencies/integration: Essential for HTTP form semantics.
- Risks/study notes: Last assignment wins; absent name changes server-side interpretation.

## `sources/base-system/curl/docs/libcurl/curl_mime_subparts.md`
- Purpose: Make a MIME part multipart by attaching sub-MIME tree.
- Important symbols/config: Ownership transfer of `subparts` on success.
- Dependencies/integration: Enables nested MIME for email/complex payloads.
- Risks/study notes: After attach, caller must not free subparts directly.

## `sources/base-system/curl/docs/libcurl/curl_mime_type.md`
- Purpose: Set MIME content type for part.
- Important symbols/config: Nullable type, default type inference rules by context.
- Dependencies/integration: Works with file/name/subparts to generate protocol-compliant headers.
- Risks/study notes: Wrong type can break server parsing; implicit defaults differ by transport context.

## `sources/base-system/curl/docs/libcurl/curl_mprintf.md`
- Purpose: Curl-provided `printf`-family wrappers.
- Important symbols/config: `curl_mprintf*`, `curl_maprintf`, extended format documentation.
- Dependencies/integration: Uses `curl_free` for allocated variants.
- Risks/study notes: Docs explicitly discourage new usage; behavior may differ from POSIX counterparts.

## `sources/base-system/curl/docs/libcurl/curl_multi_add_handle.md`
- Purpose: Add easy handle to multi stack.
- Important symbols/config: Shared DNS/connection caches under multi; lifecycle ordering guidance.
- Dependencies/integration: Entry point for multi/event-driven transfers.
- Risks/study notes: Easy handle cannot be used with `curl_easy_perform` while attached.

## `sources/base-system/curl/docs/libcurl/curl_multi_assign.md`
- Purpose: Associate app pointer with libcurl-managed socket in multi mode.
- Important symbols/config: `curl_multi_assign(multi,sockfd,sockptr)`.
- Dependencies/integration: Intended for socket-action callback architectures.
- Risks/study notes: Fails if socket unknown to libcurl; one pointer per socket (last wins).

## `sources/base-system/curl/docs/libcurl/curl_multi_cleanup.md`
- Purpose: Destroy multi handle and connection pool.
- Important symbols/config: Required cleanup order: remove easy → cleanup easy → cleanup multi.
- Dependencies/integration: Completes multi lifecycle started by `curl_multi_init`.
- Risks/study notes: Does not free easy handles; callbacks may fire during pool shutdown.

## `sources/base-system/curl/docs/libcurl/curl_multi_fdset.md`
- Purpose: Populate `fd_set`s for `select()` integration.
- Important symbols/config: outputs read/write/except sets and `max_fd`; `-1` special case.
- Dependencies/integration: Legacy event-loop path with `curl_multi_perform` and `curl_multi_timeout`.
- Risks/study notes: `FD_SETSIZE` ceiling can drop sockets; use poll-based APIs when possible.

## `sources/base-system/curl/docs/libcurl/curl_multi_get_handles.md`
- Purpose: Snapshot list of easy handles in multi.
- Important symbols/config: NULL-terminated allocated array, free via `curl_free`.
- Dependencies/integration: Useful for control-plane introspection/removal loops.
- Risks/study notes: Snapshot gets stale immediately after add/remove operations.

## `sources/base-system/curl/docs/libcurl/curl_multi_get_offt.md`
- Purpose: Retrieve multi-level counters as `curl_off_t`.
- Important symbols/config: `CURLMINFO_XFERS_*` keys (current/running/pending/done/added).
- Dependencies/integration: Monitoring/telemetry for multi scheduler state.
- Risks/study notes: Unsupported keys return `CURLM_UNKNOWN_OPTION`.

## `sources/base-system/curl/docs/libcurl/curl_multi_info_read.md`
- Purpose: Drain completion/status messages from multi queue.
- Important symbols/config: `CURLMsg` with `CURLMSG_DONE` and transfer `result`.
- Dependencies/integration: Primary per-transfer completion/error path after perform/socket_action loops.
- Risks/study notes: Returned message memory invalidated by cleanup/remove operations; consume promptly.

## `sources/base-system/curl/docs/libcurl/curl_multi_init.md`
- Purpose: Create multi handle.
- Important symbols/config: `curl_multi_init() -> CURLM*`; default shared caches attached to handle.
- Dependencies/integration: Base object for parallel transfers/event integration.
- Risks/study notes: Must pair with `curl_multi_cleanup`.

## `sources/base-system/curl/docs/libcurl/curl_multi_notify_disable.md`
- Purpose: Disable specific multi notification type dispatch.
- Important symbols/config: `curl_multi_notify_disable(multi, notification)`.
- Dependencies/integration: Works with `CURLMOPT_NOTIFYFUNCTION/NOTIFYDATA` and enable counterpart.
- Risks/study notes: No-op for already-disabled notifications; requires enabled callback+flag for effect.

## `sources/base-system/curl/docs/libcurl/curl_multi_notify_enable.md`
- Purpose: Enable specific multi notification type dispatch.
- Important symbols/config: `curl_multi_notify_enable(multi, notification)`.
- Dependencies/integration: New notification subsystem controlled with notify callback options.
- Risks/study notes: Enabling without installed callback yields no practical delivery.

## `sources/base-system/curl/docs/libcurl/curl_multi_perform.md`
- Purpose: Nonblocking progress engine for all active multi transfers.
- Important symbols/config: updates `running_handles`; global multi error invalidates continuation.
- Dependencies/integration: Called after socket activity or timeout; pair with `curl_multi_info_read`.
- Risks/study notes: `CURLM_OK` does not mean per-transfer success; inspect completion messages.

## `sources/base-system/curl/docs/libcurl/curl_multi_poll.md`
- Purpose: Poll-based wait helper for multi handles (plus optional extra fds).
- Important symbols/config: wakeable by `curl_multi_wakeup`; can sleep even with no fds.
- Dependencies/integration: Preferred loop companion for `curl_multi_perform`.
- Risks/study notes: Internal timeout may shorten requested wait; handle wakeups and zero-fd paths correctly.

## `sources/base-system/curl/docs/libcurl/curl_multi_remove_handle.md`
- Purpose: Detach easy handle from multi, optionally aborting active transfer.
- Important symbols/config: legal during transfer but not from libcurl callback.
- Dependencies/integration: Required before easy cleanup and before reusing easy in easy interface.
- Risks/study notes: Early removal may close connection depending on protocol state.

## `sources/base-system/curl/docs/libcurl/curl_multi_setopt.md`
- Purpose: Configure multi-handle behavior.
- Important symbols/config: `CURLMOPT_*` option family (limits, callbacks, push, notify, resolver threads, etc.).
- Dependencies/integration: Central for event-loop callbacks (`SOCKETFUNCTION`, `TIMERFUNCTION`) and concurrency policy.
- Risks/study notes: Includes deprecated options; unknown options return `CURLM_UNKNOWN_OPTION`.

## `sources/base-system/curl/docs/libcurl/curl_multi_socket.md`
- Purpose: Deprecated socket API shim.
- Important symbols/config: superseded by `curl_multi_socket_action(..., ev_bitmask=0)`.
- Dependencies/integration: Still interacts with socket/timer callbacks.
- Risks/study notes: Keep only for legacy code; migrate to socket_action for current support/perf.

## `sources/base-system/curl/docs/libcurl/curl_multi_socket_action.md`
- Purpose: Event-driven multi engine entrypoint keyed by socket+event mask.
- Important symbols/config: `CURL_CSELECT_IN/OUT/ERR`, `CURL_SOCKET_TIMEOUT` kickoff/timeout path.
- Dependencies/integration: Core for scalable integrations with external event loops.
- Risks/study notes: After multi-level error, transfer state is uncertain; rebuild handle set.

## `sources/base-system/curl/docs/libcurl/curl_multi_socket_all.md`
- Purpose: Deprecated “scan all sockets” convenience.
- Important symbols/config: `curl_multi_socket_all(multi,&running)`.
- Dependencies/integration: Legacy alternative to targeted socket_action calls.
- Risks/study notes: Deprecated for performance; avoid in new event-loop designs.

## `sources/base-system/curl/docs/libcurl/curl_multi_strerror.md`
- Purpose: Convert `CURLMcode` to readable text.
- Important symbols/config: `curl_multi_strerror(CURLMcode)`.
- Dependencies/integration: Used in multi error reporting.
- Risks/study notes: High-level string only; use per-transfer info for detailed diagnosis.

## `sources/base-system/curl/docs/libcurl/curl_multi_timeout.md`
- Purpose: Query recommended max wait before next multi progress call.
- Important symbols/config: `timeout` in ms; `-1` means no stored timeout.
- Dependencies/integration: Legacy select/fdset loops with `curl_multi_perform`/`socket_action`.
- Risks/study notes: Not recommended for multi_socket callback-driven design; timer callback is preferred.

## `sources/base-system/curl/docs/libcurl/curl_multi_wait.md`
- Purpose: Wait on multi fds + optional extra fds.
- Important symbols/config: poll-like `curl_waitfd`; may return immediately when no fds.
- Dependencies/integration: Common with `curl_multi_perform`.
- Risks/study notes: Not wakeable by `curl_multi_wakeup`; `curl_multi_poll` usually better for that behavior.

## `sources/base-system/curl/docs/libcurl/curl_multi_waitfds.md`
- Purpose: Export `curl_waitfd` array for caller-managed polling.
- Important symbols/config: two-call pattern (`size=0` to get `fd_count`, then allocate/fill).
- Dependencies/integration: Alternative to direct `curl_multi_wait/poll`.
- Risks/study notes: Insufficient array size returns `CURLM_OUT_OF_MEMORY`; caller must manage allocation lifecycle.

## `sources/base-system/curl/docs/libcurl/curl_multi_wakeup.md`
- Purpose: Wake a thread blocked in `curl_multi_poll`.
- Important symbols/config: affects current or next poll call; no effect on `curl_multi_wait`.
- Dependencies/integration: Inter-thread control primitive for event-driven multi loops.
- Risks/study notes: Multiple wakeups may coalesce to same poll wake event.

## `sources/base-system/curl/docs/libcurl/curl_pushheader_byname.md`
- Purpose: Access HTTP/2 push request header by name inside push callback.
- Important symbols/config: only valid in `CURLMOPT_PUSHFUNCTION`; returns first match.
- Dependencies/integration: Used to accept/deny pushed streams based on metadata.
- Risks/study notes: Returned pointer lifetime ends with callback return.

## `sources/base-system/curl/docs/libcurl/curl_pushheader_bynum.md`
- Purpose: Enumerate HTTP/2 push request headers by index in push callback.
- Important symbols/config: returns `"name:value"` string or NULL.
- Dependencies/integration: Same push callback scope restrictions as byname API.
- Risks/study notes: Callback-scoped storage; immutable and ephemeral.

## `sources/base-system/curl/docs/libcurl/curl_share_cleanup.md`
- Purpose: Destroy share object.
- Important symbols/config: fails if still in use by easy handles; NULL-safe no-op.
- Dependencies/integration: End of share lifecycle (`init` → `setopt` → `cleanup`).
- Risks/study notes: In multithreaded apps, app-level pointer ownership must be synchronized beyond libcurl handle tracking.

## `sources/base-system/curl/docs/libcurl/curl_share_init.md`
- Purpose: Create share handle for cross-easy shared data.
- Important symbols/config: `curl_share_init() -> CURLSH*`.
- Dependencies/integration: Applied to easy handles via `CURLOPT_SHARE`.
- Risks/study notes: Must cleanup when no users remain; NULL means allocation failure.

## `sources/base-system/curl/docs/libcurl/curl_share_setopt.md`
- Purpose: Configure share object behavior.
- Important symbols/config: `CURLSHOPT_SHARE/UNSHARE/LOCKFUNC/UNLOCKFUNC/USERDATA`.
- Dependencies/integration: Thread-safe sharing requires proper lock callbacks.
- Risks/study notes: Misconfigured locking can corrupt shared caches across threads.

## `sources/base-system/curl/docs/libcurl/curl_share_strerror.md`
- Purpose: Convert `CURLSHcode` to readable text.
- Important symbols/config: `curl_share_strerror(CURLSHcode)`.
- Dependencies/integration: Diagnostics for share init/setopt/cleanup failures.
- Risks/study notes: String alone not enough for race/lifecycle root-cause analysis.

## `sources/base-system/curl/docs/libcurl/curl_slist_append.md`
- Purpose: Append string node to curl linked string list.
- Important symbols/config: returns new head; copies input string; NULL creates list.
- Dependencies/integration: Used heavily for header lists and MIME/custom options.
- Risks/study notes: Use temp pointer pattern to avoid losing original list on allocation failure.

## `sources/base-system/curl/docs/libcurl/curl_slist_free_all.md`
- Purpose: Free entire `curl_slist`.
- Important symbols/config: NULL-safe; list invalid after call.
- Dependencies/integration: Cleanup companion to `curl_slist_append`.
- Risks/study notes: Any post-free reuse is illegal.

## `sources/base-system/curl/docs/libcurl/curl_strequal.md`
- Purpose: Case-insensitive ASCII string equality.
- Important symbols/config: locale-independent comparison semantics.
- Dependencies/integration: Portable replacement for platform-variant `strcasecmp`.
- Risks/study notes: ASCII-only behavior can surprise in non-ASCII text handling.

## `sources/base-system/curl/docs/libcurl/curl_strnequal.md`
- Purpose: Case-insensitive ASCII prefix/length-bounded equality.
- Important symbols/config: compares first `length` bytes.
- Dependencies/integration: Same portability rationale as `curl_strequal`.
- Risks/study notes: Length-bounded semantics can yield “equal” on partial matches by design.

## `sources/base-system/curl/docs/libcurl/curl_unescape.md`
- Purpose: Legacy URL-decode API.
- Important symbols/config: Deprecated; use `curl_easy_unescape`.
- Dependencies/integration: Ownership via `curl_free`.
- Risks/study notes: Deprecated surface likely to disappear; avoid for new code.

## `sources/base-system/curl/docs/libcurl/curl_url.md`
- Purpose: Create URL-handle object for structured URL API.
- Important symbols/config: `CURLU*` object set/get via `curl_url_set/get`.
- Dependencies/integration: Safer URL component composition than manual escaping.
- Risks/study notes: Requires explicit `curl_url_cleanup`; object starts empty.

## `sources/base-system/curl/docs/libcurl/curl_url_cleanup.md`
- Purpose: Free URL handle and components.
- Important symbols/config: NULL-safe, post-call handle invalid.
- Dependencies/integration: Cleanup counterpart of `curl_url`/`curl_url_dup`.
- Risks/study notes: Use-after-free risk if handles shared across layers without ownership clarity.

## `sources/base-system/curl/docs/libcurl/curl_url_dup.md`
- Purpose: Duplicate URL handle state.
- Important symbols/config: `curl_url_dup(const CURLU*) -> CURLU*`.
- Dependencies/integration: Useful for branching URL manipulations without reparsing.
- Risks/study notes: Caller must independently cleanup cloned handle.

