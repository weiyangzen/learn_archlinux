# Research: sources/desktop/mutter/NEWS

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/desktop/mutter/NEWS`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/desktop/mutter/NEWS/chunk-fa6a2332fd38-00001-of-00002_research.md` |
| 2 | 262144-357161 | `Docs/researches/chunks/sources/desktop/mutter/NEWS/chunk-fa6a2332fd38-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-fa6a2332fd38-00001-of-00002`

## `sources/desktop/mutter/NEWS` (chunk `00001-of-00002`)

### Purpose
This file is Mutter’s long-form release changelog.  
This chunk spans a very large historical range (from `50.1` down into early `2.27.x`), documenting feature additions, regressions, crash fixes, protocol support, and API changes. It is primarily a **maintenance and evolution ledger**, not executable logic.

### Important symbols / configuration surfaced in this chunk
Frequent user- or integrator-visible knobs and interfaces include:

- Env vars / runtime flags:
  - `MUTTER_DEBUG`
  - `MUTTER_DISABLE_FALLBACK_COLOR`
  - `MUTTER_WM_CLASS_FILTER`
- Public API / ABI evolution:
  - Repeated “Expose/Add public API” entries for `Meta*`, `Clutter*`, and Wayland/X11 integration points.
  - Notes on symbols being made public/private again (e.g., maximize flags APIs).
- Protocols and standards:
  - Extensive Wayland protocol work: `xdg-*`, `wp_color_management`, `fractional_scale`, `presentation-time`, `linux-drm-syncobj`, pointer warp, activation, input capture, etc.
  - KMS/DRM capability evolution: atomic modesetting, modifiers, color/HDR properties, VRR, scanout paths.
- Backend/platform transitions:
  - X11 backend deprecation/removal trajectory, headless/native backend growth, Xwayland behavior changes.

### Dependencies and external integration signals
The notes repeatedly reference core ecosystem dependencies and integration boundaries:

- Graphics/input stack: KMS/DRM, GBM/EGL/EGLStream, libinput, Xwayland.
- Media/capture/remoting: PipeWire screencast and remote-desktop paths.
- UI/rendering libs: Clutter/Cogl internals, Pango text handling.
- Desktop stack tie-ins: gnome-settings-daemon, gnome-desktop (optional in some releases), libdisplay-info, libadwaita, glycin.
- Accessibility and i18n/translations are continuously maintained and called out per release.

### Integration role in the repository
For repository-wide research, this file is valuable as:

- A **chronological map of architectural shifts** (rendering paths, protocol enablement, backend defaults).
- A **regression/risk index** (many entries are performance regressions, freezes, cursor/input edge cases, NVIDIA/secondary-GPU quirks).
- A **feature provenance source**: MR/issue IDs (`!####`, `#####`) anchor changes to upstream discussions and patches.

### Risks when using this file as a source
- It is descriptive, not normative: behavior details may differ from current code.
- Entries are concise and sometimes typo-prone; they can omit edge conditions.
- Version-era context matters: old entries may describe removed APIs/backends.
- MR/bug IDs require upstream access for exact implementation details.

### Study notes
- Use this chunk to build a timeline by theme:
  1. Wayland protocol maturity
  2. KMS/scanout/HDR/VRR pipeline changes
  3. Input/focus/grab correctness work
  4. Multi-GPU and NVIDIA-specific mitigations
- When validating a behavior change, jump from NEWS entry to its MR ID, then to touched modules/tests.
- Treat repeated “fixed crash/leak/perf regression” clusters as hotspots for historically fragile subsystems.

### Chunk 2: `chunk-fa6a2332fd38-00002-of-00002`

### [sources/desktop/mutter/NEWS](/home/sansha/Github/learn_archlinux/sources/desktop/mutter/NEWS) (chunk `fa6a2332fd38-00002-of-00002`)

**Purpose**
- Historical release log, mostly “Older Metacity News” entries (roughly 2.26.0 back to 2.4.x), plus a short Mutter-era bugfix tail.
- Serves as provenance for behavior changes, regressions, and compatibility decisions across window management/compositing evolution.

**Important symbols/configuration surfaced in this chunk**
- X11/EWMH protocol symbols repeatedly referenced: `_NET_WM_*` (e.g. `_NET_WM_USER_TIME`, `_NET_ACTIVE_WINDOW`, `_NET_MOVERESIZE_WINDOW`, `_NET_WM_ALLOWED_ACTIONS`, `_NET_WM_FULLSCREEN_MONITORS`).
- Core internal APIs and files called out in notes: `meta_window_move_resize_internal()`, `meta_window_delete(timestamp)`, `ensure_work_areas_validated()`, `constraints.c`, `edge-resistance.[ch]`, `boxes.[ch]`, `testboxes.c`.
- Config/build toggles and prefs: `--disable-gconf`, compositor enable/disable, `--enable-xinerama`, `--sync`, `focus_new_windows`, `raise_on_click`, keybinding schema changes.
- Historical mention of environment-variable based compositor control (`doc/compositor-control.txt`).

**Dependencies and platform surface (as documented)**
- Strong coupling to X11 stack: Xinerama, XRandR, XComposite, XRender, XSync.
- Desktop stack touchpoints: GTK, GConf, libwnck, session manager behavior, gnome-panel/control-center interactions.
- Build portability themes: Solaris/C89/64-bit fixes, compiler warning hardening.

**Integration role**
- Non-executable documentation, but high value for archaeology: explains why focus/stacking/placement/compositor code is complex and where behavior contracts came from.
- Useful for tracing long-lived feature lines: focus-stealing prevention, workspace/task switchers, edge resistance, multihead placement, theme/compositor transitions.

**Risks / caveats**
- Not normative spec: release notes can be incomplete, duplicated, or superseded (e.g., repeated `2.23.34` blocks).
- Very noisy for automated mining due to translator lists and informal prose.
- Contains historical terminology and implementation details that may no longer match current Mutter code paths.

**Study notes**
- Prioritize recurring themes: focus logic, stacking order, constraints/placement, compositor lifecycle.
- Use bug IDs and function names here as entry points into source history/blame.
- Treat this chunk as timeline context; validate any behavioral assumption against current code before implementation decisions.
