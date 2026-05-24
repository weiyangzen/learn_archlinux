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
