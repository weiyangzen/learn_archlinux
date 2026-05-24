# Research: sources/graphics/xserver/miext/sync/misyncstr.h

Source group: `group-022512-4f354036b274`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/xserver/miext/sync/meson.build`
- **Purpose:** Builds the MI sync static library (`libxserver_miext_sync`) and exports sync headers for Xorg SDK installs.
- **Important config:** `misyncshm.c` is conditionally compiled when `build_dri3` or `build_xwayland` or `xshmfence_dep.found()`.
- **Dependencies:** Always links `common_dep` and `xshmfence_dep` (even if SHM source is omitted).
- **Integration role:** Central build glue for fence core (`misync*`) plus optional SHM-backed fence support used by DRI3/Xwayland paths.
- **Risks/study notes:** Conditional source inclusion vs unconditional dependency can hide configuration mismatches; verify target configs where `xshmfence` is unavailable.

### `sources/graphics/xserver/miext/sync/misync.c`
- **Purpose:** Core machine-independent fence lifecycle and trigger dispatch implementation.
- **Important symbols:** `miSyncScreenPrivateKey`, default screen funcs (`miSyncScreenCreateFence/DestroyFence`), fence funcs (`SetTriggered/Reset/CheckTriggered/Add/DeleteTrigger`), `miSyncInitFence`, `miSyncDestroyFence`, `miSyncTriggerFence`, `miSyncSetup`.
- **Dependencies:** Uses DIX private-key/object-private APIs, `ScreenPtr` hooks (`CloseScreen` wrapping), and internal structs from `misyncstr.h`.
- **Integration role:** Base layer every screen uses; drivers/backends can override screen funcs after `miSyncSetup`.
- **Risks:** Trigger firing loop (`do/while`) can spin if trigger callbacks keep rearming work; correctness depends on callback behavior. Cleanup order in `miSyncDestroyFence` is critical (callbacks while tearing down trigger list).
- **Study notes:** Read together with sync trigger/counter code outside this directory to understand `CheckTrigger/TriggerFired/CounterDestroyed` contract.

### `sources/graphics/xserver/miext/sync/misync.h`
- **Purpose:** Public MI sync fence API and function table definitions for screen/fence operations.
- **Important symbols/config:** `SyncScreenFuncsRec`, `SyncFenceFuncsRec`, exported APIs (`miSyncInitFence`, `miSyncDestroyFence`, `miSyncTriggerFence`, `miSyncSetup`, FD helpers).
- **Dependencies:** Relies on X server core types (`ScreenPtr`, `DrawablePtr`, `Bool`) and internal fence/trigger forward declarations.
- **Integration role:** Contract used by drivers/backends to plug fence behavior and FD import/export support.
- **Risks/study notes:** FD helpers are declared here but implementation availability depends on screen init path (`miSyncFdScreenInit`); callers must handle `BadMatch`/`-1` failure paths.

### `sources/graphics/xserver/miext/sync/misyncfd.c`
- **Purpose:** Adds per-screen indirection for fence FD import/export operations.
- **Important symbols:** `syncFdScreenPrivateKey`, `SyncFdScreenPrivateRec`, `miSyncInitFenceFromFD`, `miSyncFDFromFence`, `miSyncFdScreenInit`.
- **Dependencies:** Builds on `miSyncSetup`; uses DIX screen privates and function table from `misyncfd.h`.
- **Integration role:** Intermediate layer between generic sync fences and concrete FD-capable backend (e.g., SHM fence implementation).
- **Risks:** No explicit version check despite `.version` field comment; ABI/struct evolution could break silently if mixed versions occur.
- **Study notes:** Failure semantics differ by API (`BadMatch` vs `-1`); verify caller-side error translation to protocol errors.

### `sources/graphics/xserver/miext/sync/misyncfd.h`
- **Purpose:** Declares screen-level FD fence function signatures and registration API.
- **Important symbols/config:** `SYNC_FD_SCREEN_FUNCS_VERSION` (=1), `SyncFdScreenFuncsRec` with `version`, `CreateFenceFromFd`, `GetFenceFd`, and `miSyncFdScreenInit`.
- **Dependencies:** Requires core X server types and `SyncFence`.
- **Integration role:** Backend capability interface for FD-backed fence sharing.
- **Risks/study notes:** Header defines versioning but core code currently copies funcs without validating `version`; future-proofing is incomplete unless enforced elsewhere.

### `sources/graphics/xserver/miext/sync/misyncshm.c`
- **Purpose:** Implements xshmfence-backed fence behavior, including FD import/export and per-fence private state.
- **Important symbols:** `syncShmFencePrivateKey`, `SyncShmFencePrivateRec { fence, fd }`, SHM fence ops (`miSyncShmFence*`), screen hooks (`miSyncShmScreenCreateFence/DestroyFence`), FD bridge funcs (`miSyncShmCreateFenceFromFd`, `miSyncShmGetFenceFd`), `miSyncShmScreenInit`.
- **Dependencies:** `X11/xshmfence.h`, `os_move_fd`, POSIX `close`, `mmap`-related APIs, plus MI sync core and FD layer.
- **Integration role:** Concrete backend used when SHM fences are available; overrides generic fence funcs and wires FD ops via `miSyncFdScreenInit`.
- **Risks:** FD lifetime ownership is delicate (import/export, close on error, close on destroy); wrong ownership assumptions can leak or double-close. `miSyncInitFence` is called in `CreateFenceFromFd`, so callers must avoid double init.
- **Study notes:** Follow `os_move_fd` semantics in this tree to understand why FDs are remapped before storing/transferring.

### `sources/graphics/xserver/miext/sync/misyncshm.h`
- **Purpose:** Exposes SHM backend initializer.
- **Important symbols:** `miSyncShmScreenInit(ScreenPtr)`.
- **Dependencies:** Requires sync core types and xserver export macros.
- **Integration role:** Entry point used by platform/driver setup code to enable SHM-backed fence behavior per screen.
- **Risks/study notes:** Initialization order matters: this path depends on successful `miSyncFdScreenInit` and private-key registration.

### `sources/graphics/xserver/miext/sync/misyncstr.h`
- **Purpose:** Internal data model for sync objects (counter/fence/trigger) and screen-private sync state.
- **Important symbols/config:** `SYNC_COUNTER`/`SYNC_FENCE`, `SyncObject`, `SyncCounter`, `SyncFence` (includes `devPrivates`), `SyncTrigger`, `SyncTriggerList`, `miSyncScreenPrivateKey`, `SYNC_SCREEN_PRIV`, `SyncScreenPrivRec`.
- **Dependencies:** DIX internals (`dix.h`, private APIs), screen internals (`scrnintstr.h`), protocol constants (`syncconst.h`), stdint.
- **Integration role:** Shared internal contract across MI sync source files; enables generic object handling plus fence-specific private extension.
- **Risks:** Heavily tied to X server internals and callback discipline; misuse of `beingDestroyed`/`initialized` or trigger list ownership can cause hard-to-debug lifecycle bugs.
- **Study notes:** Treat as non-ABI internal header; changes ripple across all sync implementation units.

