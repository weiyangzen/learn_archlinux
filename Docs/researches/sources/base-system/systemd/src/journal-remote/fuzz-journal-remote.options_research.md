# Research: sources/base-system/systemd/src/journal-remote/fuzz-journal-remote.options

Source group: `group-008681-96fcf29da7dc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/systemd/src/journal-remote/browse.html`
- **Purpose:** Browser UI for `systemd-journal-gatewayd`; lists journal entries, shows entry details, and provides paging/filter controls.
- **Important symbols/config:** `entriesLoad*()`, `onMessageClick()`, `onFilter*()`, `getNEntries()/setNEntries()`, `localStorage` keys (`cursor`, `n_entries`, `filter`, `boot`), `Range: entries=...` header usage.
- **Dependencies:** Backend endpoints `/entries`, `/entries?discrete`, `/fields/_SYSTEMD_UNIT`, `/machine`; expects newline-delimited JSON for entry lists.
- **Integration role:** Frontend companion to `journal-gatewayd.c`; maps keyboard/mouse navigation to gateway range queries and query params.
- **Risks:** Uses deprecated `escape/unescape` and `keyCode`; inline `onclick` includes raw cursor string; very old-style DOM/XHR patterns and limited error UX.
- **Study notes:** Range grammar here is the clearest client-side reference for backend pagination semantics.

## `sources/base-system/systemd/src/journal-remote/fuzz-journal-remote.c`
- **Purpose:** libFuzzer harness for journal-remote ingestion and subsequent journal rendering paths.
- **Important symbols/config:** `LLVMFuzzerTestOneInput`, `journal_remote_server_init`, `journal_remote_add_source`, `journal_remote_handle_raw_source`, `show_journal` across all `OutputMode`.
- **Dependencies:** `memfd` helpers, temp journal creation, `sd_journal_open_files`, remote server/write/read logic.
- **Integration role:** Validates parser/writer robustness and readback/display code on adversarial inputs.
- **Risks:** Assertions allow only selected failures; behavior intentionally strict and may miss non-fatal degradations.
- **Study notes:** Good end-to-end reference from raw input bytes to persisted `.journal` and output formatting.

## `sources/base-system/systemd/src/journal-remote/fuzz-journal-remote.options`
- **Purpose:** Fuzzer runtime config.
- **Important symbols/config:** `max_len = 65536`.
- **Dependencies:** Consistent with harness `outside_size_range(..., 65536)`.
- **Integration role:** Caps fuzz case size to expected parser surface.
- **Risks:** Larger-structure edge cases beyond 64 KiB are not explored here.
- **Study notes:** Keep in sync with harness limits to avoid wasted fuzz cycles.

## `sources/base-system/systemd/src/journal-remote/journal-compression-util.c`
- **Purpose:** Parses and normalizes compression configuration lists.
- **Important symbols/config:** `CompressionConfig`, `compression_config_put`, `compression_configs_mangle`, `config_parse_compression`; special marker `COMPRESSION_NONE`.
- **Dependencies:** `OrderedHashmap`, compression enum/string helpers, config parser helpers.
- **Integration role:** Shared by remote receiver and uploader for algorithm selection and defaulting.
- **Risks:** Unsupported algorithms are silently ignored with warnings; order of configured algorithms affects q-values elsewhere.
- **Study notes:** Key behavior: empty value clears; boolean `no` disables; unspecified => populate supported defaults.

## `sources/base-system/systemd/src/journal-remote/journal-compression-util.h`
- **Purpose:** Public interface for compression config parsing/mangling.
- **Important symbols/config:** `CompressionConfig`, `compression_configs_mangle`, `CONFIG_PARSER_PROTOTYPE(config_parse_compression)`.
- **Dependencies:** `compress.h`, config parser forward declarations.
- **Integration role:** Contract consumed by `journal-remote-main.c` and `journal-upload.c`.
- **Risks:** `level` semantics are caller-enforced; header itself does not constrain ranges.
- **Study notes:** Minimal API surface; behavior lives in `.c`.

## `sources/base-system/systemd/src/journal-remote/journal-gatewayd.c`
- **Purpose:** HTTP(S) read gateway exposing journal entries, metadata, field indexes, boots, and static browser page.
- **Important symbols/config:** `RequestMeta`; handlers for `/entries`, `/fields/<field>`, `/machine`, `/boots`, `/browse`; parsers for `Accept`, `Range`, and query args (`follow`, `discrete`, `boot`, match pairs).
- **Dependencies:** libmicrohttpd, `sd_journal`, systemd bus (`Virtualization`), output serializers (`show_journal_entry`, JSON sequence).
- **Integration role:** Server counterpart for `browse.html` and external journal consumers.
- **Risks:** Strict `Accept` matching (no media-range parsing), complex range grammar, per-request temp file buffering, thread-per-connection mode may scale poorly.
- **Study notes:** `request_reader_entries()` is the core streaming/pagination logic and best place to understand cursor/skip/follow semantics.

## `sources/base-system/systemd/src/journal-remote/journal-header-util.c`
- **Purpose:** Validates and stores custom HTTP headers from config.
- **Important symbols/config:** `header_name_is_valid`, `header_value_is_valid`, `header_put`, `config_parse_header`; limits `HEADER_NAME_LENGTH_MAX=40`, `HEADER_VALUE_LENGTH_MAX=8000`.
- **Dependencies:** charset checks, `OrderedHashmap`, config parser logging helpers.
- **Integration role:** Used by uploader to append validated custom request headers.
- **Risks:** Validation charset policy is intentionally strict and not full RFC header grammar; may reject some otherwise legal header patterns.
- **Study notes:** Parser accepts `name: value`, supports escaped config strings, empty value resets all headers.

## `sources/base-system/systemd/src/journal-remote/journal-header-util.h`
- **Purpose:** Header validation/parser API.
- **Important symbols/config:** prototypes for name/value validators, `header_put`, `config_parse_header`.
- **Dependencies:** config/shared forward headers.
- **Integration role:** Shared interface consumed by uploader and tests.
- **Risks:** None beyond API-level assumptions.
- **Study notes:** Keep in sync with test expectations in `test-journal-header-util.c`.

## `sources/base-system/systemd/src/journal-remote/journal-remote-main.c`
- **Purpose:** Main daemon for receiving remote journals via sockets/HTTP/getter/url/files and writing journal output.
- **Important symbols/config:** extensive CLI/config parsing; `create_remoteserver`, `setup_microhttpd_*`, source spawning (`curl`/custom getter), split mode, compression list, TLS/trust handling.
- **Dependencies:** `journal-remote.*`, microhttpd, gnutls, sd-event/socket activation, config parsing.
- **Integration role:** Top-level orchestrator for ingestion paths into `RemoteServer` and writer pipeline.
- **Risks:** Many mutually exclusive input modes and option constraints; trust settings can intentionally disable verification; global server pointer used by callbacks.
- **Study notes:** Parse order matters: config file first, CLI overrides, then `compression_configs_mangle()` normalization.

## `sources/base-system/systemd/src/journal-remote/journal-remote-parse.c`
- **Purpose:** Remote source lifecycle and entry processing from importer to writer.
- **Important symbols/config:** `source_new`, `source_free`, `process_source`.
- **Dependencies:** `JournalImporter`, `Writer`, sd-event sources.
- **Integration role:** Core per-connection parser used by raw and HTTP ingestion flows.
- **Risks:** Invalid entries are dropped with warnings; repeated malformed streams can churn logs.
- **Study notes:** `process_source()` distinguishes soft-invalid (`-EBADMSG`, `-EADDRNOTAVAIL`) from fatal write errors.

## `sources/base-system/systemd/src/journal-remote/journal-remote-parse.h`
- **Purpose:** Defines `RemoteSource` and parser/write handoff API.
- **Important symbols/config:** `RemoteSource` fields (`importer`, `writer`, event handles, `compression`, `encoding`).
- **Dependencies:** compression, importer, writer headers.
- **Integration role:** Shared struct across HTTP request metadata and raw socket event handlers.
- **Risks:** Ownership conventions (fd/name/writer) are critical and mostly documented in implementation.
- **Study notes:** `compression`/`encoding` are HTTP-upload-specific extensions in this shared type.

## `sources/base-system/systemd/src/journal-remote/journal-remote-write.c`
- **Purpose:** Writer creation, journal append, rotation, and vacuuming.
- **Important symbols/config:** `writer_new`, `writer_write`, `do_rotate`, `writer_unref` path; sequence number tracking.
- **Dependencies:** journal-file APIs, mmap cache, vacuum helpers, server metrics.
- **Integration role:** Final persistence stage for parsed remote entries.
- **Risks:** On write failure it rotates then retries; persistent storage faults still bubble up; vacuum policy tied to metrics correctness.
- **Study notes:** Rotation can be triggered proactively (`journal_file_rotate_suggested`) or reactively after append failure.

## `sources/base-system/systemd/src/journal-remote/journal-remote-write.h`
- **Purpose:** Writer type/API and split-mode enum definitions.
- **Important symbols/config:** `Writer`, `writer_new`, `writer_write`, `JournalWriteSplitMode` (`none`, `host`).
- **Dependencies:** journal file types and metrics.
- **Integration role:** Contract used by server/parser modules.
- **Risks:** Split mode choice impacts filename routing and hashmap keying elsewhere.
- **Study notes:** `output` in `Writer` is directory context for vacuuming, not always final file path.

## `sources/base-system/systemd/src/journal-remote/journal-remote.c`
- **Purpose:** `RemoteServer` core: writer lookup, source registration, event dispatch, accept loop, lifecycle.
- **Important symbols/config:** `journal_remote_server_init/destroy`, `journal_remote_get_writer`, `journal_remote_add_source`, `journal_remote_handle_raw_source`; default path `/var/log/journal/remote`.
- **Dependencies:** sd-event, socket utils, writer/parse modules, hashmap.
- **Integration role:** Central runtime state machine for active sources and listeners.
- **Risks:** Global `journal_remote_server_global` for callback access; active source indexing by FD requires careful bounds handling.
- **Study notes:** Handles EPOLL and fallback defer mode (`-EPERM`) for blocking-like sources.

## `sources/base-system/systemd/src/journal-remote/journal-remote.conf.in`
- **Purpose:** Sample/default config template for `systemd-journal-remote`.
- **Important symbols/config:** `[Remote]` keys: `Seal`, `SplitMode`, TLS file paths, storage limits, `Compression`.
- **Dependencies:** Rendered via Meson/Jinja with `CERTIFICATE_ROOT`.
- **Integration role:** Documents operator-facing defaults and drop-in strategy.
- **Risks:** Commented defaults may be misread as active settings by new users.
- **Study notes:** Compression default list here mirrors code fallback intent.

## `sources/base-system/systemd/src/journal-remote/journal-remote.h`
- **Purpose:** Public server struct and API for remote ingestion subsystem.
- **Important symbols/config:** `RemoteServer` layout, `JOURNAL_SERVER_MEMORY_MAX` (128 KiB), init/add/handle/destroy APIs.
- **Dependencies:** shared forward types, parse/write headers.
- **Integration role:** Shared contract across main daemon and helpers.
- **Risks:** Exposed struct fields imply tighter coupling across translation units.
- **Study notes:** Memory cap is reused for HTTP connection memory and header parsing safety limits.

## `sources/base-system/systemd/src/journal-remote/journal-upload-journal.c`
- **Purpose:** Serializes local journal entries into upload stream format and feeds libcurl callback.
- **Important symbols/config:** `write_entry` state machine (`ENTRY_*`), `journal_input_callback`, `open_journal_for_upload`, `check_journal_input`.
- **Dependencies:** `sd_journal`, compression helpers, watchdog notify, uploader struct/state.
- **Integration role:** Journal-backed input path for `systemd-journal-upload`.
- **Risks:** Complex partial-buffer state transitions; malformed/partial journal entries cause early exit to waiting behavior.
- **Study notes:** Explicitly suppresses duplicate `_BOOT_ID` field by emitting in metadata header only once.

## `sources/base-system/systemd/src/journal-remote/journal-upload.c`
- **Purpose:** CLI program to upload journal data/files/stdin to remote gateway over HTTP(S) via libcurl.
- **Important symbols/config:** `Uploader` setup/destroy, `start_upload`, `perform_upload`, state-file cursor persistence, custom header handling, accept-encoding negotiation, config/argv parsing.
- **Dependencies:** libcurl, sd-event, journal open helpers, compression/header utilities.
- **Integration role:** Sender counterpart to remote/gateway receiver.
- **Risks:** TLS trust can be disabled (`--trust=all`/`-`); upload loop combines event and blocking curl perform semantics; header composition must remain valid.
- **Study notes:** Compression can be dynamic based on server `Accept-Encoding` unless force mode is enabled.

## `sources/base-system/systemd/src/journal-remote/journal-upload.conf.in`
- **Purpose:** Sample/default config template for `systemd-journal-upload`.
- **Important symbols/config:** `[Upload]` keys: URL, cert/key/trust paths, `Compression`, `ForceCompression`.
- **Dependencies:** Meson/Jinja substitution.
- **Integration role:** Operator baseline for uploader service configuration.
- **Risks:** Missing `URL` remains a hard runtime error unless CLI provides it.
- **Study notes:** Compression policy here feeds `config_parse_compression` with level support.

## `sources/base-system/systemd/src/journal-remote/journal-upload.h`
- **Purpose:** Shared uploader types and API declarations.
- **Important symbols/config:** `entry_state` enum, `Uploader` struct fields, `JOURNAL_UPLOAD_POLL_TIMEOUT`.
- **Dependencies:** curl, journal/compression/systemd forward types.
- **Integration role:** Bridge between upload main logic and journal-input implementation.
- **Risks:** State machine correctness depends on strict transitions across modules.
- **Study notes:** `compression` is pointer to selected `CompressionConfig`, not copied value.

## `sources/base-system/systemd/src/journal-remote/log-generator.py`
- **Purpose:** Generates synthetic journal-export-like records for testing/perf.
- **Important symbols/config:** args `n`, `--message-size`, `--data-size`, `--data-type`, `--dots`; fixed template with cursor/timestamps/fields.
- **Dependencies:** `/dev/urandom`, Python stdlib.
- **Integration role:** Utility input producer for remote/upload testing and fuzz-like manual runs.
- **Risks:** Uses variable name `bytes` shadowing built-in; output is synthetic and not canonical for all journal edge cases.
- **Study notes:** `data_type=simple` creates non-repeating deterministic blobs useful for compression behavior checks.

## `sources/base-system/systemd/src/journal-remote/meson.build`
- **Purpose:** Build wiring for gatewayd/remote/upload binaries, tests, fuzz target, and config/data installation.
- **Important symbols/config:** source groupings, feature conditions (`ENABLE_REMOTE`, `HAVE_MICROHTTPD`, `HAVE_LIBCURL`), install rules for `browse.html` and config templates.
- **Dependencies:** microhttpd/curl/gnutls/lz4/xz/zstd flags and common object extraction.
- **Integration role:** Encodes which artifacts build/install under feature combinations; ensures fuzz target still builds even with remote disabled.
- **Risks:** Conditional complexity can hide missing-coverage build paths; object reuse ties module visibility.
- **Study notes:** Notable exception: `systemd-journal-remote` always builds (for OSS-Fuzz), but may not install.

## `sources/base-system/systemd/src/journal-remote/test-journal-header-util.c`
- **Purpose:** Unit test for header insertion/validation behavior.
- **Important symbols/config:** `TEST(header_put)` assertions for insert/update/no-op/invalid cases.
- **Dependencies:** `journal-header-util`, test framework macros.
- **Integration role:** Guards config header parser assumptions used by uploader.
- **Risks:** Focused scope only; does not test parser (`config_parse_header`) end-to-end.
- **Study notes:** Confirms duplicate same value returns zero, invalid names/null values return `-EINVAL`.

