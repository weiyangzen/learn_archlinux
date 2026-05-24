# Research: sources/base-system/systemd/src/portable/org.freedesktop.portable1.service-for-session

Source group: `group-008767-2a70e0a004fc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/systemd/src/portable/meson.build`
- **Purpose:** Build/install wiring for portable service components (`systemd-portabled` daemon + `portablectl` CLI) and their D-Bus/polkit/profile assets.
- **Key config/symbols:** `ENABLE_PORTABLED` gate; `link-portabled-shared` selects shared vs static link set; executable templates define `systemd-portabled` (dbus-enabled) and `portablectl`.
- **Dependencies:** Compile-time cflags for cryptsetup, libmount, SELinux.
- **Integration role:** Installs D-Bus policy/service files and default/nonetwork/strict/trusted profiles for both system/user scopes.
- **Risks:** Build option mismatches can silently exclude feature; static vs shared link choice affects footprint/ABI behavior.
- **Study notes:** Start here to see feature gates and all runtime policy/profile artifacts shipped.

## `sources/base-system/systemd/src/portable/org.freedesktop.portable1.conf`
- **Purpose:** D-Bus bus-level access control for service name `org.freedesktop.portable1`.
- **Key config:** Root may own/send/receive freely; default context denied globally then allowlisted for introspection/peer/properties and specific Manager/Image methods.
- **Dependencies:** D-Bus daemon policy engine; method names must match exported vtables.
- **Integration role:** First authorization layer before polkit checks in service methods.
- **Risks:** Missing allowlist entry breaks client calls; over-broad allow increases attack surface.
- **Study notes:** Compare method allowlist with `manager_vtable`/`image_vtable` for drift.

## `sources/base-system/systemd/src/portable/org.freedesktop.portable1.policy`
- **Purpose:** Polkit action definitions for portable operations.
- **Key config:** Three actions: `inspect-images`, `attach-images`, `manage-images`; default requires admin auth (`auth_admin`, active `auth_admin_keep`).
- **Dependencies:** polkit daemon; service code requests these action IDs.
- **Integration role:** Fine-grained privilege policy beyond D-Bus allowlist.
- **Risks:** Action ID mismatch between policy and code causes authorization failures.
- **Study notes:** `attach-images` implies `org.freedesktop.systemd1.reload-daemon`.

## `sources/base-system/systemd/src/portable/org.freedesktop.portable1.service`
- **Purpose:** System bus activation descriptor for `org.freedesktop.portable1`.
- **Key config:** `Exec=/bin/false`, `User=root`, `SystemdService=dbus-org.freedesktop.portable1.service`.
- **Integration role:** Delegates activation to systemd unit rather than direct exec.
- **Risks:** Unit name mismatch would break activation.
- **Study notes:** `Exec=/bin/false` is intentional for systemd-managed D-Bus activation.

## `sources/base-system/systemd/src/portable/org.freedesktop.portable1.service-for-session`
- **Purpose:** Session-bus variant of the same D-Bus service mapping.
- **Key config:** Same `Name`, `Exec=/bin/false`, `SystemdService=...`; no explicit `User=`.
- **Integration role:** Installed as session service file (renamed to same canonical service name).
- **Risks:** Session/system behavior divergence if files drift.
- **Study notes:** Installed separately via Meson rename step.

## `sources/base-system/systemd/src/portable/portable.c`
- **Purpose:** Core portable-image logic: metadata extraction, attach/detach/reattach, state inspection, drop-in generation, image linking/copying, extension validation.
- **Important symbols/configuration:**
  - Metadata model + helpers: `PortableMetadata`, `portable_metadata_hashmap_to_sorted_array`.
  - Extraction pipeline: `portable_extract_by_path`, `extract_image_and_extensions`, `portable_extract`.
  - Lifecycle ops: `portable_attach`, `portable_detach`, `portable_get_state`.
  - Drop-in marker contract: `PORTABLE_DROPIN_MARKER_BEGIN/END`, `20-portable.conf`.
  - Flags drive behavior: runtime, force, copy/symlink/mixed, reattach.
- **Dependencies:** Heavy internal systemd stack (image discovery/dissection, mount namespaces/userns, loop/verity, sd-bus, SELinux, conf/profile helpers, unit lookup).
- **Integration role:** Backend implementation used by both bus-layer daemon handlers and CLI flows.
- **Risks:**
  - Security-sensitive path/mount/userns handling and policy enforcement.
  - Marker parsing/matching correctness is critical for safe detach.
  - Complex fork/socket metadata transport paths are failure-prone.
  - Extension compatibility and prefix filtering mistakes can cause invalid or unsafe attaches.
- **Study notes:** Best read in flow order: extract → attach/detach → drop-in composition → state; then cross-check flags with `portable.h`.

## `sources/base-system/systemd/src/portable/portable.h`
- **Purpose:** Public internal API/types for portable subsystem.
- **Key symbols:** `PortableMetadata`, `PortableFlags`, `PortableState`, `PortableChange`; API entrypoints (`portable_extract/attach/detach/get_state/get_profiles`).
- **Dependencies:** Shared runtime scope, image policy/image map types via forward headers.
- **Integration role:** Contract between core logic (`portable.c`) and bus/CLI layers.
- **Risks:** `_PORTABLE_MASK_PUBLIC` must stay aligned with D-Bus flags validation.
- **Study notes:** Enum/string table mappings in `portable.c` depend on these definitions.

## `sources/base-system/systemd/src/portable/portablectl.c`
- **Purpose:** CLI frontend for inspecting and managing portable images via D-Bus.
- **Important symbols/configuration:**
  - Arg state: `--profile`, `--copy`, `--runtime`, `--enable`, `--now`, `--extension`, `--force`, `--clean`, `--user/--system`.
  - Verbs: list/inspect/attach/detach/reattach/is-attached/read-only/remove/set-limit.
  - Helper flows: `determine_image`, `determine_matches`, `attach_extensions_to_message`.
- **Dependencies:** sd-bus, bus job-wait utilities, polkit agent, env parsing, table formatting.
- **Integration role:** User-facing orchestration layer over `org.freedesktop.portable1` and systemd manager methods.
- **Risks:**
  - Subtle behavior matrix (`--enable/--now/--no-block/--clean`) can produce surprising sequencing.
  - Remote transport disallows path-based images.
  - Method signature branching (legacy vs `WithExtensions`) must remain consistent with daemon.
- **Study notes:** Inspect `attach_reattach_image()` and `maybe_stop_disable_clean()` for lifecycle orchestration logic.

## `sources/base-system/systemd/src/portable/portabled-bus.c`
- **Purpose:** D-Bus Manager object implementation for `/org/freedesktop/portable1`.
- **Important symbols/configuration:**
  - Properties: pool path/usage/limit, available profiles.
  - Methods: Get/List/Attach/Detach/Reattach/Remove/MarkReadOnly/Set*Limit (+ extension-aware variants).
  - Reply helpers: `reply_portable_changes`, `reply_portable_changes_pair`.
- **Dependencies:** portable core APIs, image cache/discovery, polkit async verification, bus object/vtable APIs.
- **Integration role:** Main daemon RPC surface; bridges client calls to `portable_*` and `bus_image_common_*`.
- **Risks:** Flag validation and method branching must match client expectations and D-Bus policy.
- **Study notes:** `manager_vtable` is authoritative method/property schema for Manager interface.

## `sources/base-system/systemd/src/portable/portabled-bus.h`
- **Purpose:** Declarations for manager vtable and portable-change reply helpers.
- **Integration role:** Shared by manager/image bus implementation files.
- **Risks:** Low; mostly interface consistency.
- **Study notes:** Useful entrypoint for locating reply serialization helpers.

## `sources/base-system/systemd/src/portable/portabled-forward.h`
- **Purpose:** Forward declarations (`Manager`, `Operation`, `PortableChange`) to reduce include coupling.
- **Integration role:** Shared lightweight header for bus/image/operation modules.
- **Risks:** Low; stale forward decl/type renames can break builds.
- **Study notes:** IWYU/export hint indicates intended include hygiene.

## `sources/base-system/systemd/src/portable/portabled-image-bus.c`
- **Purpose:** D-Bus Image object implementation and shared image-operation handlers.
- **Important symbols/configuration:**
  - Shared handlers: `bus_image_common_get_*`, `attach/detach/reattach/remove/mark_read_only/set_limit`.
  - Object exposure: `image_vtable`, `bus_image_path`, `bus_image_acquire`.
  - Extension-aware metadata/state methods and public-flag validation.
- **Dependencies:** portable core, image discovery/policy, polkit, async operation framework.
- **Integration role:** Per-image RPC path (`/org/freedesktop/portable1/image/...`) plus reusable logic for manager-level methods.
- **Risks:**
  - `bus_image_acquire` is security-critical (name vs path auth modes).
  - Reattach normalization compares by basename; collisions across dirs could be ambiguous.
  - Async remove path relies on child/pipe error propagation.
- **Study notes:** Read `bus_image_acquire()` carefully; it centralizes path validation + auth policy.

## `sources/base-system/systemd/src/portable/portabled-image-bus.h`
- **Purpose:** API declarations for image bus handlers/object wiring and `ImageAcquireMode`.
- **Key config:** Acquire modes encode auth semantics (`REFUSE_BY_PATH`, `AUTHENTICATE_BY_PATH`, `AUTHENTICATE_ALL`).
- **Integration role:** Contract between manager bus layer and image bus implementation.
- **Risks:** Any mismatch in mode use can become a privilege boundary bug.
- **Study notes:** Header comments clearly document security intent; treat as design spec.

## `sources/base-system/systemd/src/portable/portabled-image.c`
- **Purpose:** In-memory image cache management for manager.
- **Important symbols:** `manager_image_cache_get/add/discover`, deferred cache flush callback.
- **Dependencies:** `sd-event` defer source, image discovery/hashmap infra.
- **Integration role:** Performance/consistency layer so repeated method calls reuse image objects during event-loop iteration.
- **Risks:** Cache lifecycle bugs could cause stale metadata or leaks if flush scheduling regresses.
- **Study notes:** Cache keys include path and (if discoverable) short name.

## `sources/base-system/systemd/src/portable/portabled-image.h`
- **Purpose:** Public declarations for image cache helpers.
- **Integration role:** Small interface used by bus layers.
- **Risks:** Low; API drift risk only.
- **Study notes:** Minimal header, straightforward.

## `sources/base-system/systemd/src/portable/portabled-operation.c`
- **Purpose:** Async child-operation tracking and D-Bus completion/error reply handling.
- **Important symbols:** `Operation`, `operation_new`, `operation_done`, `operation_free`.
- **Dependencies:** `sd-event` child watchers, pidref utilities, bus reply APIs.
- **Integration role:** Used for long-running/forked operations (e.g., remove) to reply later.
- **Risks:** Incorrect child/error-fd handling can misreport failures or leak resources.
- **Study notes:** Default completion behavior is “empty success reply or mapped bus error”; custom `done` hook supported.

## `sources/base-system/systemd/src/portable/portabled-operation.h`
- **Purpose:** Operation struct/API declaration and `OPERATIONS_MAX` limit.
- **Integration role:** Shared async-operation contract between manager and operation implementation.
- **Risks:** Concurrency/backpressure: hard cap (`64`) can reject new operations under load.
- **Study notes:** `extra_fd` + callback field indicate extensible async completion patterns.

