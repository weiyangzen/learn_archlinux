# Research: sources/base-system/systemd/src/import/org.freedesktop.import1.service-for-session

Source group: `group-008656-f9cc15cd0a7c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/systemd/src/import/importd.c`
- **Purpose:** Main daemon for `org.freedesktop.import1`; orchestrates import/export/pull transfers as child tools (`systemd-import`, `systemd-export`, `systemd-pull`, `systemd-import-fs`) and exposes D-Bus + Varlink APIs.
- **Key symbols/config:** `Manager`, `Transfer`, `TransferType`, `TRANSFERS_MAX=64`; per-transfer state includes PidRef, progress, log pipe buffering, and varlink subscribers.
- **API surface:** D-Bus manager methods (`Import*`, `Export*`, `Pull*`, `List*`, `Cancel*`) and transfer object (`Cancel`, `Progress`, `LogMessage`); varlink methods `io.systemd.Import.Pull` and `ListTransfers`.
- **Dependencies:** heavy use of `sd-event`, `sd-bus`, `sd-varlink`, polkit helpers, image discovery/pool setup, URL/OCI validators, and notify socket progress (`X_IMPORT_PROGRESS=`).
- **Integration role:** central control-plane daemon; starts worker binaries, multiplexes logs/progress to clients, enforces policy checks, lifecycle, and idle exit.
- **Risks/notes:** cancellation escalates SIGTERM→SIGKILL after retries; duplicate pull prevention only keys on `(type, remote)`; progress unknown encoded as `-DBL_MAX`; correctness depends on worker tools honoring notify/log conventions.

### FILE: `sources/base-system/systemd/src/import/meson.build`
- **Purpose:** Build/install wiring for import subsystem binaries, tests, dbus/polkit metadata, and OCI registry rule files.
- **Key symbols/config:** gated by `ENABLE_IMPORTD`; shared object extraction from `systemd-importd` into CLI tools (`systemd-pull`, `systemd-import`, `systemd-export`, `importctl`).
- **Dependencies:** `systemd-pull` adds `libopenssl_cflags`; multiple binaries reuse common import objects.
- **Integration role:** defines packaging layout and runtime data (`import-pubring.pgp`, `oci-registry/*.oci-registry` + symlinks).
- **Risks/notes:** defaults for OCI behavior come from installed symlink targets; build-option `default-oci-registry` changes runtime pull normalization behavior.

### FILE: `sources/base-system/systemd/src/import/oci-util.c`
- **Purpose:** OCI reference parsing/validation/normalization and OCI URL/digest helpers.
- **Key symbols/config:** `oci_ref_parse`, `oci_ref_normalize`, `oci_make_manifest_url`, `oci_make_blob_url`, `go_arch_from_string`, `urlescape`.
- **Normalization model:** loads JSON rules from `systemd/oci-registry` (`registry.*`, `image.*`, fallback `default.oci-registry`) supporting `defaultProtocol`, `overrideRegistry`, `defaultRegistry`, `overrideImage`, `shortImagePrefix`, `defaultTag`.
- **Dependencies:** JSON dispatch (`sd-json`), DNS validation, config file search/open, digest hex helpers.
- **Integration role:** consumed by OCI pull path to canonicalize refs before download/auth.
- **Risks/notes:** `oci_registry_is_valid()` appears to parse port from the host substring (`safe_atou16(s, ...)`) instead of text after `:`; likely bug-prone for `host:port`.

### FILE: `sources/base-system/systemd/src/import/oci-util.h`
- **Purpose:** Public interface for OCI helper routines.
- **Key symbols/config:** inline `oci_ref_valid()` converts `-EINVAL` to boolean false; exposes URL builders and architecture mapping.
- **Integration role:** shared contract used by `importd` and pullers (especially `pull-oci`).
- **Risks/notes:** semantics mix boolean and negative errno return patterns; callers must handle both correctly.

### FILE: `sources/base-system/systemd/src/import/org.freedesktop.import1.conf`
- **Purpose:** D-Bus bus policy for who may talk to `org.freedesktop.import1`.
- **Key symbols/config:** root may own/send/receive freely; default context denies by default then allows introspection/properties and specific import manager/transfer methods.
- **Integration role:** first-line access filter before in-daemon polkit checks.
- **Risks/notes:** policy includes broad unprivileged send permissions to sensitive methods, relying on runtime polkit enforcement; one rule allows `send_interface="org.freedesktop.import1.Transfer"` with member `ListImages` (method actually on manager), which looks inconsistent.

### FILE: `sources/base-system/systemd/src/import/org.freedesktop.import1.policy`
- **Purpose:** Polkit action definitions for privileged operations.
- **Key symbols/config:** actions `import`, `export`, `pull`, `cancel`; defaults are admin auth (`auth_admin`, `auth_admin_keep` for active).
- **Integration role:** consumed by `bus_verify_polkit_async`/varlink polkit verification in daemon.
- **Risks/notes:** security posture depends on these action IDs matching code paths exactly.

### FILE: `sources/base-system/systemd/src/import/org.freedesktop.import1.service`
- **Purpose:** System bus activation descriptor.
- **Key symbols/config:** `Name=org.freedesktop.import1`, `User=root`, `SystemdService=dbus-org.freedesktop.import1.service`, `Exec=/bin/false` (handoff to systemd unit).
- **Integration role:** maps bus name requests to service activation.
- **Risks/notes:** activation correctness depends on unit alias wiring (`dbus-org.freedesktop.import1.service`).

### FILE: `sources/base-system/systemd/src/import/org.freedesktop.import1.service-for-session`
- **Purpose:** Session bus activation descriptor variant.
- **Key symbols/config:** same bus name mapping, no explicit `User=root`.
- **Integration role:** enables user-scope `org.freedesktop.import1` for `--user` runtime scope.
- **Risks/notes:** behavior differences across system vs session bus must match daemon `runtime_scope` logic.

### FILE: `sources/base-system/systemd/src/import/pull-common.c`
- **Purpose:** Shared pull utilities: etag file discovery, deterministic pathing, auxiliary verification job setup, checksum/signature verification flow.
- **Key symbols/config:** `pull_find_old_etags`, `pull_make_path`, `pull_make_verification_jobs`, `pull_verify`, fallback restart helpers for checksum/signature URLs.
- **Verification logic:** supports per-file (`*.sha256`) and per-directory (`SHA256SUMS`) styles; optional detached signatures with gpg; retries alternate naming schemes on 404.
- **Dependencies:** `PullJob`, URL component helpers, GPG subprocess via `pidref_safe_fork_full`, keyrings (`USER_KEYRING_PATH`, vendor keyring).
- **Integration role:** reused by raw/tar pull implementations and indirectly by daemon worker binaries.
- **Risks/notes:** temp files in `/tmp` + external `gpg` availability; verification is skipped in several non-fatal cases (etag hit, disabled verify, checksum/signature file self-cases).

### FILE: `sources/base-system/systemd/src/import/pull-common.h`
- **Purpose:** Shared pull helper API and verification/signature style enums.
- **Key symbols/config:** `VerificationStyle`, `SignatureStyle`, job creation/restart helpers, `pull_validate_local`, `pull_url_needs_checksum`.
- **Integration role:** common contract for `pull-raw`, `pull-tar`, `pull-oci`-adjacent flows.
- **Risks/notes:** callers must keep `ImportFlags` semantics consistent with validation helper behavior (`IMPORT_DIRECT` path validation vs image-name validation).

### FILE: `sources/base-system/systemd/src/import/pull-job.c`
- **Purpose:** Generic asynchronous download engine atop curl with compression detection/decompression, checksuming, ETag logic, progress callbacks, and disk finalization.
- **Key symbols/config:** `PullJob` lifecycle (`INIT→ANALYZING→RUNNING→DONE/FAILED`), callbacks (`on_open_disk`, `on_finished`, `on_not_found`, `on_progress`), size limits (default 64 GiB compressed/uncompressed).
- **Dependencies:** curl glue abstraction, decompressor, OpenSSL EVP digest, sparse writes, xattrs/timestamps syncing.
- **Integration role:** foundational primitive used by raw/oci pullers and verification side jobs.
- **Risks/notes:** many failure modes map to synthetic errno; correctness depends on callback implementations; implicit NUL-terminated payload behavior is relied on by JSON consumers.

### FILE: `sources/base-system/systemd/src/import/pull-job.h`
- **Purpose:** `PullJob` type definition and public API.
- **Key symbols/config:** state enum, callback typedefs, transport metadata fields (etag/content-length/checksum/challenge), storage controls (`disk_fd`, `offset`, `force_memory`, `sync`).
- **Integration role:** central data model for all download-oriented import code.
- **Risks/notes:** large mutable struct; invariants are informal and enforced mostly by runtime assertions.

### FILE: `sources/base-system/systemd/src/import/pull-oci.c`
- **Purpose:** End-to-end OCI image pull pipeline (manifest/index resolution, bearer auth flow, layer download/extraction, config translation).
- **Key symbols/config:** `OciPull`, `OciLayerState`, `LAYER_MAX=4096`, `ACTIVE_LAYERS_MAX=5`; state callback chain for manifest/config/layers/auth-token jobs.
- **Flow:** parse+normalize ref → fetch manifest/index → optional auth challenge handling → select platform manifest → fetch config/layers → untar layers into per-layer dirs → emit `.mstack`, `.nspawn`, `.oci-config`.
- **Dependencies:** `pull-job`, OCI helpers, JSON dispatch/validation, architecture mapping, btrfs/mountfsd/userns helpers, tar extraction via `import_fork_tar_x`.
- **Integration role:** backend for `PullOci` in daemon APIs.
- **Risks/notes:** strict media-type/schema checks can reject uncommon registries; only one index redirection allowed (`refuse_index`); platform matching currently linux + native arch only; cleanup complexity is high due to concurrent layer jobs and filesystem side effects.

### FILE: `sources/base-system/systemd/src/import/pull-oci.h`
- **Purpose:** OCI pull public API.
- **Key symbols/config:** `OciPull`, `OciPullFinished`, `oci_pull_new/start/unref`.
- **Integration role:** used by `systemd-pull` OCI code path.
- **Risks/notes:** async callback contract requires caller lifecycle discipline around event loop and userdata.

### FILE: `sources/base-system/systemd/src/import/pull-raw.c`
- **Purpose:** Raw image pull workflow including optional checksum/signature verification, qcow2 conversion, auxiliary artifact handling, and local image installation.
- **Key symbols/config:** `RawPull`, staged progress enum (`DOWNLOADING/VERIFYING/UNPACKING/FINALIZING/COPYING`), multiple coordinated `PullJob`s (main + checksum/signature + `.nspawn/.roothash/.verity` auxiliaries).
- **Dependencies:** `pull-common`, `pull-job`, qcow2 utils, install/copy helpers, sd-notify progress (`X_IMPORT_PROGRESS`).
- **Integration role:** backend for `PullRaw` and related options in import tooling.
- **Risks/notes:** non-fatal treatment of some auxiliary failures may surprise users; behavior changes materially with flags (`IMPORT_DIRECT`, `KEEP_DOWNLOAD`, `CONVERT_QCOW2`, `SYNC`, `READ_ONLY`); many temp/final path transitions increase failure-surface.

### FILE: `sources/base-system/systemd/src/import/pull-raw.h`
- **Purpose:** Raw pull public API.
- **Key symbols/config:** `RawPull`, completion callback type, constructor/start/unref signatures.
- **Integration role:** interface layer used by CLI/daemon-side raw pull command implementation.
- **Risks/notes:** `raw_pull_start()` has dense parameter/flag interactions; misuse can silently alter semantics (direct write vs pool image install, offset behavior, verification mode).

