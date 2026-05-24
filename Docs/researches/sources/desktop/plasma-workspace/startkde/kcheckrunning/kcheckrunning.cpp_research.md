# Research: sources/desktop/plasma-workspace/startkde/kcheckrunning/kcheckrunning.cpp

Source group: `group-013153-a9d0ab038da7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-workspace/startkde/kcheckrunning/kcheckrunning.cpp`

**Purpose**
- Implements `kCheckRunning()` to detect whether a Plasma/KDE session is already active on X11.

**Important symbols / configuration**
- `kCheckRunning()`: returns `CheckRunningState`.
- Uses X11 session marker atom: `"_KDE_RUNNING"`.
- Return mapping (from comment + code):
  - `PlasmaRunning` if selection owner for `"_KDE_RUNNING"` exists.
  - `NoPlasmaRunning` if X is reachable but marker is not owned.
  - `NoX11` if `XOpenDisplay(nullptr)` fails.

**Dependencies**
- Internal header: `"kcheckrunning.h"`.
- External: `<X11/Xlib.h>` (`Display`, `XOpenDisplay`, `XInternAtom`, `XGetSelectionOwner`, `Atom`, `None`).

**Integration role**
- Lightweight startup/preflight probe likely used by `startkde` logic to avoid duplicate Plasma startup or branch behavior when no X server is available.

**Risks / caveats**
- `Display*` is opened but not explicitly closed (`XCloseDisplay` missing); likely tiny leak for short-lived process, but still a resource-handling issue.
- X11-only detection path; does not cover Wayland-native session detection.
- Relies on convention that a running Plasma session owns `"_KDE_RUNNING"` selection.

**Study notes**
- Confirm where `"_KDE_RUNNING"` ownership is established in Plasma startup/session code.
- Check all call sites to ensure `NoX11` is handled distinctly from `NoPlasmaRunning`.
- Consider whether this code path is intentionally legacy/X11-only in modern Plasma startup flow.

---

## `sources/desktop/plasma-workspace/startkde/kcheckrunning/kcheckrunning.h`

**Purpose**
- Declares the public API for runtime session-state probing.

**Important symbols / configuration**
- `enum CheckRunningState`:
  - `PlasmaRunning`
  - `NoPlasmaRunning`
  - `NoX11`
- Function declaration: `CheckRunningState kCheckRunning();`
- `#pragma once` include guard style.

**Dependencies**
- No direct external includes; kept minimal and C++-friendly for broad reuse.

**Integration role**
- Shared interface for components that need a simple tri-state result before starting or attaching to a Plasma session.

**Risks / caveats**
- Enum is unscoped (`enum` vs `enum class`), so identifiers leak into namespace and implicit conversions are possible.
- API naming references “running” generally, while concrete implementation is X11 + `_KDE_RUNNING` convention.

**Study notes**
- Verify ABI/API constraints before modernizing to `enum class`.
- If Wayland support is required, this header may need expanded state semantics or backend-specific probes.

