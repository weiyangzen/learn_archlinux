# Research: sources/graphics/xserver/hw/xfree86/xkb/xkbPrivate.c

Source group: `group-022416-8a5c152432b1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/xserver/hw/xfree86/xkb/meson.build`
- **Purpose**: Defines the `xorg_xkb` static library for XFree86/XKB DDX-side action handlers.
- **Important symbols/configuration**:
  - `srcs_xorg_xkb`: source list (`xkbVT.c`, `xkbPrivate.c`, `xkbKillSrv.c`).
  - `static_library('xorg_xkb', ...)`: builds an internal static archive.
  - `include_directories: [inc, xorg_inc]`, `dependencies: common_dep`, `c_args: xorg_c_args`: inherits server-wide include paths, deps, and compile flags.
- **Dependencies**: Relies on Meson variables defined elsewhere (`inc`, `xorg_inc`, `common_dep`, `xorg_c_args`).
- **Integration role**: Aggregates XKB action backends that bridge XKB actions to `xf86ProcessActionEvent(...)` in the hw/xfree86 layer.
- **Risks**:
  - Build/link failure if shared variables are renamed/removed upstream.
  - Tight coupling to global Xorg build settings.
- **Study notes**: Follow references to where `xorg_xkb` is linked into the server target to confirm call path from XKB core to these handlers.

---

### `sources/graphics/xserver/hw/xfree86/xkb/xkbKillSrv.c`
- **Purpose**: Implements server termination action handler: `XkbDDXTerminateServer`.
- **Important symbols/configuration**:
  - `XkbDDXTerminateServer(DeviceIntPtr dev, KeyCode key, XkbAction *act)`.
  - Calls `xf86ProcessActionEvent(ACTION_TERMINATE, NULL)` when `dev != inputInfo.keyboard`.
- **Dependencies**:
  - X server internals (`inputstr.h`, `scrnintstr.h`, `windowstr.h`, `xkbsrv.h`).
  - XFree86 action dispatcher (`xf86.h`).
  - Global input state (`inputInfo.keyboard`).
- **Integration role**: DDX hook used by XKB to convert a terminate-server key action into an xf86 action event.
- **Risks**:
  - The `dev != inputInfo.keyboard` gate is non-obvious and easy to misread; behavior depends on device identity semantics.
  - `key` and `act` are unused, indicating fixed behavior regardless of action payload.
- **Study notes**: Verify where `XkbDDXTerminateServer` is registered in XKB DDX ops to understand why non-keyboard devices trigger termination path.

---

### `sources/graphics/xserver/hw/xfree86/xkb/xkbPrivate.c`
- **Purpose**: Handles XFree86-private XKB actions via `XkbDDXPrivate`.
- **Important symbols/configuration**:
  - Parses `XkbAnyAction` payload (`xf86act->data`) into `msgbuf`.
  - Supports string commands:
    - `"-vmode"` → `ACTION_PREV_MODE`
    - `"+vmode"` → `ACTION_NEXT_MODE`
  - Uses `strcasecmp` for case-insensitive matching.
- **Dependencies**:
  - XKB action structs/constants (`xkbsrv.h`, `XkbSA_XFree86Private`, `XkbAnyActionDataSize`).
  - xf86 dispatcher (`xf86ProcessActionEvent`).
- **Integration role**: Escape hatch for vendor/private key actions, specifically video mode cycling.
- **Risks**:
  - String-command protocol is implicit and brittle (magic literals in action data).
  - Unknown private commands are silently ignored.
  - Uses `memcpy`/`strcasecmp`; header coverage is indirect, so portability/toolchain strictness may matter.
- **Study notes**: Track who emits `XkbSA_XFree86Private` actions (keymap/tooling path) to assess real command surface.

---

### `sources/graphics/xserver/hw/xfree86/xkb/xkbVT.c`
- **Purpose**: Implements screen-switching action handler: `XkbDDXSwitchScreen`.
- **Important symbols/configuration**:
  - `scrnnum = XkbSAScreen(&act->screen)`.
  - Flag-driven behavior:
    - Requires `XkbSA_SwitchApplication`.
    - `XkbSA_SwitchAbsolute` → `ACTION_SWITCHSCREEN` with `&scrnnum`.
    - Relative mode: negative `scrnnum` → `ACTION_SWITCHSCREEN_PREV`, else `..._NEXT`.
  - Returns `1` (unlike other handlers returning `0`).
- **Dependencies**:
  - XKB screen action macros/flags (`xkbsrv.h`).
  - xf86 action event interface (`xf86ProcessActionEvent`).
- **Integration role**: Maps XKB screen-switch actions to XFree86 VT/screen switching events.
- **Risks**:
  - Passing `(void *)&scrnnum` depends on callee consuming pointer synchronously; unsafe if retained.
  - Return-value convention differs from sibling handlers, so semantics should be confirmed.
- **Study notes**: Inspect `xf86ProcessActionEvent` handlers for `ACTION_SWITCHSCREEN*` to confirm pointer lifetime expectations and absolute/relative behavior.

