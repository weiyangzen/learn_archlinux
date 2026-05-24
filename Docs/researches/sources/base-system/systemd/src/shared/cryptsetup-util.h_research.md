# Research: sources/base-system/systemd/src/shared/cryptsetup-util.h

Source group: `group-008809-2a8f2b448945`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/systemd/src/shared/cryptsetup-util.h`
- **Purpose:** Optional libcryptsetup integration surface with runtime symbol loading support.
- **Important symbols/config:**
  - `#if HAVE_LIBCRYPTSETUP` gates compile-time availability.
  - `DLSYM_PROTOTYPE(...)` externs define dynamically resolved cryptsetup entry points.
  - Explicit redeclarations of `crypt_set_keyring_to_link` and `crypt_token_set_external_path` handle header/version skew (notably libcryptsetup 2.7+).
  - `crypt_freep` cleanup macro uses `sym_crypt_free`, not direct `crypt_free`.
  - Helper APIs: `cryptsetup_enable_logging`, token JSON helpers, volume-key helpers, `dlopen_cryptsetup`, `mangle_none`.
- **Dependencies:** `dlfcn-util.h`, `shared-forward.h`, `libcryptsetup.h`, `sd_json_variant`.
- **Integration role:** Shared boundary used by higher-level code to call cryptsetup without a hard link-time dependency.
- **Risks:** Calling cleanup/helpers before successful `dlopen_cryptsetup()` can break assumptions; symbol/version mismatches remain possible at runtime.
- **Study notes:** Trace `dlopen_cryptsetup()` implementation/callers and audit call sites for strict load-before-use ordering.

## `sources/base-system/systemd/src/shared/curl-util.c`
- **Purpose:** sd-event-integrated async libcurl “glue” with runtime dlopen symbol resolution.
- **Important symbols/config:**
  - Core types: `CurlGlue` (multi-handle + event wiring), `CurlSlot` (per request lifecycle/refcount).
  - Lifecycle helpers: `curl_slot_disconnect`, `curl_glue_free`, ref/unref macros.
  - Event bridge: socket callback (`CURLMOPT_SOCKETFUNCTION`), timer callback (`CURLMOPT_TIMERFUNCTION`), defer source for queue draining.
  - Public ops: `curl_glue_new`, `curl_glue_make`, `curl_glue_perform_async`.
  - Utility funcs: `curl_slist_new`, `curl_header_strdup`, `curl_parse_http_time`, `curl_append_to_header`.
  - Security-ish defaults in `curl_glue_make`: protocol restrictions (`HTTP,HTTPS,FILE`), redirects limited to HTTP/HTTPS, low-speed timeouts.
- **Dependencies:** `sd-event`, `sd-dlopen`, `dlfcn-util`, `hashmap`, `set`, `time-util`, `version`, libcurl multi/easy APIs.
- **Integration role:** Common async transfer substrate for components needing HTTP/file fetches within systemd event loop semantics.
- **Risks:** Non-trivial ownership model (`floating` slots + glue refs) is easy to misuse; partial-failure behavior in header appends is explicit and must be handled by callers.
- **Study notes:** Review all `curl_glue_perform_async()` callers for cancellation/disconnect expectations and callback error handling.

## `sources/base-system/systemd/src/shared/curl-util.h`
- **Purpose:** Public header for curl glue APIs and dynamic symbol declarations.
- **Important symbols/config:**
  - `easy_setopt(...)` macro logs per-option failures and returns boolean success.
  - Type `curl_finished_t` callback contract.
  - Async API surface (`curl_glue_new/make/perform_async`) and slot/glue ref APIs.
  - Cleanup helpers for `CURL*` and `curl_slist*`.
  - `#if HAVE_LIBCURL` gate plus `dlopen_curl()` fallback entry point.
- **Dependencies:** `curl/curl.h`, `dlfcn-util.h`, `shared-forward.h`.
- **Integration role:** Stable shared interface for consumers; hides dynamic symbol indirection details.
- **Risks:** `easy_setopt` returns bool (not errno), so caller diagnostics/control flow must be deliberate.
- **Study notes:** Check whether consumers consistently log/propagate failure context beyond the macro.

## `sources/base-system/systemd/src/shared/daemon-util.c`
- **Purpose:** Convenience wrappers around `sd_notify*()` for fdstore and reload signaling.
- **Important symbols/config:**
  - FD-store helpers: `notify_remove_fd_warn`, `notify_push_fd`, formatted variants.
  - `close_and_notify_warn` couples fd close with fdstore cleanup.
  - `fdstore_detected()` caches parsed `FDSTORE` env state.
  - `notify_reloading_full()` emits `RELOADING=1` plus monotonic timestamp.
- **Dependencies:** `sd-daemon`, logging, parse/string/time/fd utilities.
- **Integration role:** Shared utility layer for services interacting with systemd manager notifications.
- **Risks:** Cached env-based detection can become stale if environment mutates after first read; several errors are intentionally downgraded to debug/warn.
- **Study notes:** Confirm where fdstore support detection is expected to be immutable during process lifetime.

## `sources/base-system/systemd/src/shared/daemon-util.h`
- **Purpose:** Header for daemon notify helpers and small inline convenience APIs.
- **Important symbols/config:**
  - Constants: `NOTIFY_READY_MESSAGE`, `NOTIFY_STOPPING_MESSAGE`.
  - Inline RAII-style helpers: `notify_start`, `notify_on_cleanup`.
  - Reload wrapper: `notify_reloading()`.
- **Dependencies:** `sd-daemon.h`, `shared-forward.h`.
- **Integration role:** Standardizes common notify message patterns and cleanup behavior across daemons.
- **Risks:** Inline cleanup notification depends on pointer lifetime/content discipline by caller.
- **Study notes:** Inspect `_cleanup_` usage sites for correct pointer initialization/reset.

## `sources/base-system/systemd/src/shared/data-fd-util.c`
- **Purpose:** Create independent data-backed FDs from a source FD, preferring memfd and falling back to temp files.
- **Important symbols/config:**
  - Thresholds: `DATA_FD_MEMORY_LIMIT` (64 KiB), `DATA_FD_TMP_LIMIT` (1 MiB).
  - `copy_data_fd()` strategy: memfd → `/tmp` unlinked tmpfile → `/var/tmp` tmpfile; final reopen as read-only.
  - `memfd_clone_fd()` guarantees memfd output for regular-file cloning, with sealing/exec handling.
- **Dependencies:** `copy_bytes`, memfd helpers, tmpfile/fs/fd utilities.
- **Integration role:** Used when callers need durable/seekable copied content decoupled from original fd lifetime/source mount.
- **Risks:** Copying from pipes/sockets/char devices may block or be unbounded; disk fallback may incur I/O and storage pressure.
- **Study notes:** Verify `copy_bytes()` return contract (`0` vs “limit reached”) since logic depends on it heavily.

## `sources/base-system/systemd/src/shared/data-fd-util.h`
- **Purpose:** API declarations for fd copy/clone helpers.
- **Important symbols/config:** `copy_data_fd(int fd)`, `memfd_clone_fd(int fd, const char *name, int mode)`.
- **Dependencies:** `shared-forward.h`.
- **Integration role:** Small shared façade over complex copy-backend selection in `.c`.
- **Risks:** Header is minimal; mode constraints/semantics are primarily documented in implementation comments.
- **Study notes:** Caller documentation likely needed where APIs are consumed.

## `sources/base-system/systemd/src/shared/dev-setup.c`
- **Purpose:** `/dev` bootstrap helpers (well-known symlinks) and creation of “inaccessible” masking nodes.
- **Important symbols/config:**
  - `dev_setup(...)` creates symlinks like `/dev/fd`, `/dev/stdin`, optional `/dev/core` depending on `/proc/kcore`.
  - `make_inaccessible_nodes(...)` creates 0000 nodes/dirs (`reg/dir/fifo/sock/chr/blk`) under `.../inaccessible` and makes dir `0555`.
  - Uses label-aware fs creation and optional ownership adjustment.
- **Dependencies:** fs/path/stat utilities, labeling, mkdir helpers, umask control.
- **Integration role:** Supports service/container sandboxing and predictable device path setup.
- **Risks:** Many failures are best-effort/logged-only; `mknod` for device types may fail in restricted namespaces (expected by design).
- **Study notes:** Track consumers mounting these inaccessible nodes to understand required completeness guarantees.

## `sources/base-system/systemd/src/shared/dev-setup.h`
- **Purpose:** Public declarations for device setup helpers.
- **Important symbols/config:** `dev_setup(...)`, `make_inaccessible_nodes(...)`.
- **Dependencies:** `shared-forward.h`.
- **Integration role:** Entry points used by early setup / sandbox preparation code.
- **Risks:** No policy knobs in API beyond uid/gid and base dir.
- **Study notes:** Check which callers pass custom `parent_dir` vs default `/run/systemd`.

## `sources/base-system/systemd/src/shared/discover-image.c`
- **Purpose:** Core image discovery and lifecycle management for machine/portable/sysext/confext images across dirs, subvolumes, raw files, block devices, and `.mstack`.
- **Important symbols/config:**
  - Search-path tables: `image_search_path[]`, initrd overrides, root/dirname/class suffix tables.
  - Object lifecycle: `image_new/free`, hash ops, metadata/settings/auxiliary path helpers.
  - Type detection/classification: `image_make`, `extract_image_basename`, handling `.raw`, `.mstack`, `.v` versioned dirs, btrfs subvol detection.
  - Discovery APIs: `image_find`, `image_discover`, `image_find_harder`, `image_from_path`.
  - Mutation APIs: `image_remove`, `image_rename`, `image_clone`, `image_read_only`.
  - Locking: dual lock model (`image_path_lock` local + global inode/dev lock), `image_name_lock`.
  - Pool/quota management: setup/get/set limit/usage for btrfs-backed pools.
  - Metadata extraction: direct fs reads for dir/subvol; loop/dissect/verity pipeline for raw/block images.
  - Serialization/helpers: `image_to_json`, vendor/host checks, root target selection.
- **Dependencies:** Very broad: btrfs, loop/dissect-image, mountfsd/varlink, namespace/userns helpers, path-chasing, locking, xattrs/chattr, env/os-release parsing, sd-json/sd-path.
- **Integration role:** Central backend for image enumeration, validation, locking, state changes, and metadata used by higher-level image/container tooling.
- **Risks:** Explicit symlink-race TODOs in discovery paths; complex destructive operations with partial best-effort cleanup; behavior depends on fs capabilities (btrfs quota/subvol, ioctl support, userns availability).
- **Study notes:** Focus on lock invariants and error-path behavior first; then audit versioned-image selection (`path_pick`) and foreign-UID clone/remove flows.

## `sources/base-system/systemd/src/shared/discover-image.h`
- **Purpose:** Public model/API for image objects and operations defined in `discover-image.c`.
- **Important symbols/config:**
  - `ImageType` enum and `Image` struct fields (identity, usage/limits, metadata, flags).
  - Discovery/mutation/quota/metadata/locking function declarations.
  - Inline policy helpers: `image_is_hidden`, `image_is_read_only` (hidden images forced read-only), extension-release selector.
  - Exported globals: `image_hash_ops`, `image_search_path`.
- **Dependencies:** `sd-id128`, `os-util`, `shared-forward`.
- **Integration role:** Contract used by other shared/system components to manipulate image inventory safely.
- **Risks:** Callers must respect refcount + locking expectations; hidden-image read-only rule can surprise mutation workflows.
- **Study notes:** Map all public API callers and verify they take locks around mutating operations consistently.

