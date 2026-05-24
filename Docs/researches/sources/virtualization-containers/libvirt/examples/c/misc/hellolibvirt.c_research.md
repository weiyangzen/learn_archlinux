# Research: sources/virtualization-containers/libvirt/examples/c/misc/hellolibvirt.c

Source group: `group-029560-fcf8d63e2b1d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/libvirt/examples/c/misc/event-test.c`

- **Purpose**: Comprehensive libvirt event-loop demo that registers nearly all available `*RegisterAny` callbacks (domain/network/storage pool/node device/secret), prints event payloads, runs until signal/connection close, then deregisters cleanly.
- **Important symbols/configuration**:
  - Global `int run` controls loop lifetime.
  - `connectClose(...)` + `virConnectRegisterCloseCallback` stops loop and classifies close reasons.
  - Many enum-to-string helpers (`eventToString`, `eventDetailToString`, `blockJobTypeToStr`, etc.) normalize raw integer event fields for logs.
  - Callback tables: `domainEvents[]`, `networkEvents[]`, `storagePoolEvents[]`, `nodeDeviceEvents[]`, `secretEvents[]` hold `(event id, callback fn, name, registration id)`.
  - Compile-time guards: `G_STATIC_ASSERT(G_N_ELEMENTS(...) == ..._ID_LAST)` enforce table coverage against libvirt event enum growth.
  - `virEventRegisterDefaultImpl()` + `while (run) virEventRunDefaultImpl()` provide the event backend.
  - Uses `VIR_CONNECT_RO` and keepalive (`virConnectSetKeepAlive(dconn, 5, 3)`).
- **Dependencies**:
  - libvirt core/event/error APIs (`libvirt.h`, `virterror.h`) and many typed callback signatures.
  - Standard C runtime (`signal`, `printf`, `strdup/free`, format macros from `inttypes.h`).
- **Integration role**:
  - Serves as a reference/validation utility for consumers implementing libvirt event handling patterns and callback lifecycle management.
  - Demonstrates opaque payload cleanup via `myFreeFunc` for registration userdata.
- **Risks / caveats**:
  - Logging-only callbacks; no defensive handling of NULLs in many callback fields beyond limited `NULLSTR`.
  - Single-threaded default event loop; no timeout/backoff around repeated `virEventRunDefaultImpl` errors.
  - Callback deregistration checks `id > 0` (not `>= 0`), which could skip deregistration if libvirt ever returns `0` as a valid id.
  - Very broad callback registration can generate noisy output and expose API drift across libvirt versions.
- **Study notes**:
  - Good map of libvirt event surface area and callback signatures.
  - Static-assert pattern is useful to detect new upstream event IDs at compile time.
  - Compare this with production code that typically registers a subset and adds structured error/reconnect strategy.

## `sources/virtualization-containers/libvirt/examples/c/misc/hellolibvirt.c`

- **Purpose**: Minimal “hello world” libvirt client: connect, print hypervisor type/version, list active/inactive domains, disconnect.
- **Important symbols/configuration**:
  - `showHypervisorInfo()` uses `virConnectGetType` and `virConnectGetVersion` then decodes packed version (`major.minor.release`).
  - `showDomains()` uses modern `virConnectListAllDomains` with flags `VIR_CONNECT_LIST_DOMAINS_ACTIVE | VIR_CONNECT_LIST_DOMAINS_INACTIVE`.
  - Main path uses `virConnectOpenAuth(uri, virConnectAuthPtrDefault, 0)` and `virConnectGetURI`.
- **Dependencies**:
  - libvirt connection/domain APIs plus `virGetLastErrorMessage()` for simple error reporting.
  - Standard C allocation (`free`) for URI and returned domain list.
- **Integration role**:
  - Introductory sample for basic connection and inventory workflows.
  - Shows recommended “single list-all call” pattern to reduce races versus older split listing APIs.
- **Risks / caveats**:
  - Domain state print treats only `active == 1` as active; other negative/error states collapse into “non-active”.
  - Error handling is user-readable but not structured; no retry/auth customization.
- **Study notes**:
  - Good baseline for API call order and ownership semantics (`virDomainFree`, `free(nameList)`, `free(uri)`).
  - Useful contrast with `openauth.c` for default vs custom auth callback flow.

## `sources/virtualization-containers/libvirt/examples/c/misc/meson.build`

- **Purpose**: Build/install manifest for misc C examples.
- **Important symbols/configuration**:
  - `example_misc_files = ['event-test', 'hellolibvirt', 'openauth']`.
  - `foreach` creates one executable per `<name>.c`.
  - Uses `include_directories: [libvirt_inc]`, `link_with: [libvirt_lib]`.
  - Installs source files (not binaries) into `example_dir / 'c' / 'misc'` via `install_data`.
- **Dependencies**:
  - Expects parent Meson context to define `libvirt_inc`, `libvirt_lib`, `example_dir`.
- **Integration role**:
  - Hooks these examples into libvirt’s example build and source-install packaging flow.
- **Risks / caveats**:
  - Tight coupling to parent variables; standalone use will fail without surrounding project definitions.
  - Source install is intentional for examples but may surprise if expecting installed executables.
- **Study notes**:
  - Pattern is reusable for small example sets; list-driven executable generation minimizes duplication.

## `sources/virtualization-containers/libvirt/examples/c/misc/openauth.c`

- **Purpose**: Variant of hello example focused on custom authentication via `virConnectOpenAuth` callback.
- **Important symbols/configuration**:
  - `AuthData { username, password }` passed through `auth.cbdata`.
  - `authCallback(...)` handles `VIR_CRED_AUTHNAME` and `VIR_CRED_PASSPHRASE`, filling `cred[i].result` with `strdup`.
  - `credTypes[]` and global `virConnectAuth auth` configure supported credential prompts.
  - `showError()` demonstrates `virConnCopyLastError` and `virResetError`.
  - `main` requires explicit CLI args: `<uri> <username> <password>`.
- **Dependencies**:
  - libvirt auth/error/connection/domain-list APIs.
  - C runtime memory/string handling (`malloc`, `strdup`, `strlen`, `free`).
- **Integration role**:
  - Teaches callback-based credential injection for drivers requiring explicit auth negotiation.
  - Complements `hellolibvirt.c` by showing non-default auth plumbing.
- **Risks / caveats**:
  - Password is passed on command line (visible via process list/history); insecure for real deployments.
  - `showError(conn)` is called even when `conn == NULL` on failed open; behavior depends on libvirt handling.
  - `showDomains()` uses older inactive-domain listing path (`virConnectListDefinedDomains`) and comments note undocumented ownership assumptions.
- **Study notes**:
  - Clear example of credential-type switch handling and required `resultlen`.
  - Good candidate for hardening exercise: secure secret input, broader credential support, and modern list-all domain API alignment.

