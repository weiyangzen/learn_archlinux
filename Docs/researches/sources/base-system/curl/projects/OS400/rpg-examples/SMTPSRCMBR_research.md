# Research: sources/base-system/curl/projects/OS400/rpg-examples/SMTPSRCMBR

Source group: `group-001361-6cfa0c9005c0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/curl/projects/OS400/rpg-examples/HEADERAPI`
- **Purpose:** Demonstrates libcurl “header API” usage on IBM i RPG: perform a transfer, fetch one named header (`Content-Type`), then iterate all response headers.
- **Important symbols/configuration:** `BNDDIR('CURL')`, `/include H,CURL.INC`, `curl_easy_header_ccsid`, `curl_easy_nextheader`, `curl_header` DS `based(hp)`, dummy `in_data_cb` to discard body, shared `trimmed_length`.
- **Dependencies:** Curl IBM i binding helpers (`*_ccsid`, `curl_to_ccsid`, `curl_free`), RPG display (`dsply`), URL input parameter.
- **Integration role:** Example for post-transfer metadata extraction and CCSID-safe header decoding in OS400-specific curl bindings.
- **Risks:** `curl_easy_cleanup(h)` is only in success path; error path after `curl_easy_perform` leaks easy handle. No explicit handling when `curl_easy_init()` returns null beyond default error code.
- **Study notes:** Good reference for header traversal semantics (`hp` cursor pattern) and required string conversion ownership (`curl_to_ccsid` result must be freed).

### `sources/base-system/curl/projects/OS400/rpg-examples/HTTPPOST`
- **Purpose:** Shows HTTP POST using libcurl MIME API with multiple form parts, including an encoded EBCDIC-origin field.
- **Important symbols/configuration:** Constant URL `http://httpbin.org/anything`; `curl_mime_*` calls; `curl_mime_encoder_ccsid('base64')`; per-part header via `curl_slist_append_ccsid` + `curl_mime_headers(...:1)`; `CURLOPT_MIMEPOST`.
- **Dependencies:** Curl MIME and slist APIs, CCSID conversion wrappers, shared `trimmed_length`, external network endpoint (`httpbin`).
- **Integration role:** Canonical sample for building multipart/form-data payloads from RPG fixed-length input with encoding controls.
- **Risks:** Uses plain HTTP (no TLS). Limited failure checks (no null checks for `mime`/`mimepart` allocations). Comment says “display response,” but no write callback is defined (relies on default output behavior).
- **Study notes:** Useful contrast between `curl_mime_data_ccsid` (text conversion path) and raw `curl_mime_data` + explicit encoder/header control.

### `sources/base-system/curl/projects/OS400/rpg-examples/INMEMORY`
- **Purpose:** Fetches URL content in-memory and counts probable HTML opening tags during write-callback processing.
- **Important symbols/configuration:** `countdata` DS (`tagcount`, `tagopen`) passed via `CURLOPT_WRITEDATA`; parser in `in_data_cb`; response conversion `curl_to_ccsid(%str(ptr:size):0)`; `CURLOPT_WRITEFUNCTION`.
- **Dependencies:** Curl easy interface, callback contract, CCSID conversion helpers, shared `trimmed_length`.
- **Integration role:** Example of stateful streaming analysis in callback style rather than writing response to stdout/file.
- **Risks:** Tag detection is heuristic (`'<'` then not `'/'`) and can miscount (`<!...`, comments, scripts). `%str(...)` usage assumes text-like data; embedded nulls or non-HTML bytes can truncate scanning behavior.
- **Study notes:** Demonstrates carrying parser state across callback invocations (`tagopen`) and memory lifecycle in callbacks (`curl_free` per converted chunk).

### `sources/base-system/curl/projects/OS400/rpg-examples/SIMPLE1`
- **Purpose:** Minimal fixed-format RPG curl GET example for a user-supplied URL.
- **Important symbols/configuration:** Classic fixed-format ops (`callp`, `eval`), `curl_easy_setopt_ccsid(CURLOPT_URL)`, `curl_easy_setopt_long(CURLOPT_FOLLOWLOCATION:1)`, shared `trimmed_length`.
- **Dependencies:** `CURL.INC`, CURL bind directory, global init/cleanup sequence, RPG `dsply` for error reporting.
- **Integration role:** Baseline compatibility sample for older fixed-format RPG codebases.
- **Risks:** No explicit output callback customization (defaults only). Error reporting is narrow (only `CURLE_OK` check and message).
- **Study notes:** Good “smallest viable” control-flow reference for init → perform → cleanup in fixed-format style.

### `sources/base-system/curl/projects/OS400/rpg-examples/SIMPLE2`
- **Purpose:** Free-format RPG rewrite of the simple URL request pattern from `SIMPLE1`.
- **Important symbols/configuration:** `ctl-opt ... bnddir('CURL')`; `dcl-proc main`; `curl_easy_setopt` (generic form) and `curl_easy_setopt_ccsid`; same `trimmed_length` helper.
- **Dependencies:** Same curl IBM i wrappers and runtime sequence as `SIMPLE1`.
- **Integration role:** Modern ILE RPG syntax exemplar for teams transitioning from fixed-format source.
- **Risks:** Same operational limitations as `SIMPLE1` (minimal error surface, default response handling).
- **Study notes:** Useful side-by-side with `SIMPLE1` to map fixed-format idioms to free-format declarations/procedures.

### `sources/base-system/curl/projects/OS400/rpg-examples/SMTPSRCMBR`
- **Purpose:** Sends an email via SMTP with multipart MIME body and attaches an RPG source member streamed from local file/member records.
- **Important symbols/configuration:** File `RPGXAMPLES` with `extmbr(program_name)`; sender/recipient constants; recipient input; `CURLOPT_MAIL_FROM`, `CURLOPT_MAIL_RCPT`, `CURLOPT_HTTPHEADER`, `CURLOPT_MIMEPOST`; attachment streaming via `curl_mime_data_cb` + `out_data_cb`; RFC-like date from `mail_date()`.
- **Dependencies:** Curl SMTP/MIME/slist APIs, CCSID conversion helpers (`curl_from_ccsid`), IBM i API `QWCRSVAL` (`QUTCOFFSET`) for timezone in `Date` header, source member schema (`SRCDTA`).
- **Integration role:** End-to-end integration sample combining IBM i data access + curl SMTP transport + custom MIME callback.
- **Risks:** No explicit TLS/auth configuration in code (depends on URL/environment). Minimal allocation/null checks for MIME parts. User-provided recipient address is inserted into headers without validation/sanitization.
- **Study notes:** Strong reference for callback-driven outbound data generation, slist/header lifecycle cleanup ordering, and IBM i-specific mail-date formatting logic.

