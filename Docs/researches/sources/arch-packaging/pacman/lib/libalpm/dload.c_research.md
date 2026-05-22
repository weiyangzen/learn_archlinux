# dload.c Research

## Purpose
Implements package/file download orchestration: libcurl transfer management, retry policy, server blacklisting, optional sandboxed child execution, signature side-download, and cache finalization.

## Important Symbols And Config
- Public/internal entries: `_alpm_download`, `alpm_fetch_pkgurl`, `_alpm_dload_payload_reset`.
- Curl orchestration: `curl_add_payload`, `curl_download_internal`, `curl_check_finished_download`, `curl_retry_next_server`.
- Retry policy: per-host soft/hard error tracking (`server_error_limit`, `server_soft_error`, `server_hard_error`).
- Parallelism: payload sorting by size and concurrent streams via `handle->parallel_downloads`.
- Optional sandbox path: `curl_download_internal_sandboxed` with callback pipe forwarding.
- Signature retrieval: sidecar `.sig` downloads with optional/required behavior.

## Dependencies
- Libcurl multi API, POSIX process/signal/fs/network primitives.
- Handle callbacks (`dlcb`, `eventcb`, `fetchcb`, `logcb`) and sandbox helpers.
- File cache/directory helpers for resumable and finalized storage.

## Integration Role
- Core retrieval backend for package URLs and repository artifacts.
- Emits download progress/completion callbacks and retrieve events.
- Bridges high-level fetch requests into deterministic cache outcomes.

## Risks
- High complexity with many state transitions and conditional paths.
- Optional-file behavior (`errors_ok`, `signature_optional`) can mask failures if misconfigured.
- Host blacklisting persists for transaction duration and may suppress later successful attempts.

## Study Notes
- `dload_payload` is the critical mutable transfer state; reset discipline is essential.
- Supports both direct `fileurl` mode and server+filepath iterative mode.
- Sandboxed flow forwards callback events from child to parent over pipe.
