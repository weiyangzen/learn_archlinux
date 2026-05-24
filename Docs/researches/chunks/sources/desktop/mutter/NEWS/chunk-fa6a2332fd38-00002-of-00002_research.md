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
