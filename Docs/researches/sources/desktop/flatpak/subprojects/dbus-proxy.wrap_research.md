# Research: sources/desktop/flatpak/subprojects/dbus-proxy.wrap

Source group: `group-009712-bb63fb3cfb31`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/flatpak/subprojects/.gitignore`
- **Purpose:** Keeps local/generated subproject artifacts out of version control.
- **Important entries:** `/.wraplock`, `bubblewrap/`, `dbus-proxy/`.
- **Dependencies/config signals:** Indicates Meson wrap/subproject workflow where sources are fetched into `subprojects/`.
- **Integration role:** Prevents vendored checkout directories and lock artifacts from polluting the main repo history.
- **Risks:** Ignoring `.wraplock` can reduce shared visibility into local wrap-resolution state; relies on wrap pinning for consistency.
- **Study notes:** Cross-check with `*.wrap` pinning to confirm reproducibility boundaries.

### `sources/desktop/flatpak/subprojects/README.md`
- **Purpose:** Maintenance guide for Flatpak subprojects and vendored copylibs.
- **Important symbols/configuration:**
  - System override knobs: `-Dsystem_bubblewrap=bwrap`, `-Dsystem_dbus_proxy=xdg-dbus-proxy`.
  - Update points: edit `bubblewrap.wrap` / `dbus-proxy.wrap`.
  - `libglnx`/`variant-schema-compiler` managed as copylibs; `libglnx` via `git subtree`.
- **Dependencies:** Upstreams explicitly listed for `bubblewrap`, `xdg-dbus-proxy`, `libglnx`, `variant-schema-compiler`.
- **Integration role:** Documents split strategy: optional system binaries for some deps, in-tree copylib vendoring for unstable-API libs.
- **Risks:** Copylib model requires manual sync discipline; subtree merges can drift if update procedure is skipped.
- **Study notes:** Key maintenance commands are provided for compare/merge (`git remote add`, `git fetch`, `git diff`, `git subtree merge`).

### `sources/desktop/flatpak/subprojects/bubblewrap.wrap`
- **Purpose:** Pins Bubblewrap as a Meson wrap git subproject source.
- **Important symbols/configuration:**
  - `[wrap-git]`
  - `url = https://github.com/containers/bubblewrap.git`
  - `revision = 9ca3b05ec787acfb4b17bed37db5719fa777834f` (commented as `v0.11.0`)
  - `depth = 1`
- **Dependencies:** External dependency on Bubblewrap upstream git.
- **Integration role:** Provides fallback/build-time source when not using `-Dsystem_bubblewrap=...`.
- **Risks:** Needs manual revision bumps; shallow clone may limit local history/debugging context.
- **Study notes:** Commented version label should stay aligned with pinned commit.

### `sources/desktop/flatpak/subprojects/dbus-proxy.wrap`
- **Purpose:** Pins `xdg-dbus-proxy` as a Meson wrap git subproject source.
- **Important symbols/configuration:**
  - `[wrap-git]`
  - `url = https://github.com/flatpak/xdg-dbus-proxy`
  - `revision = 6a170fa77e3cbecb48f9dd2478fe5c0a119eb467` (commented as `0.1.7`)
  - `depth = 1`
- **Dependencies:** External dependency on `xdg-dbus-proxy` upstream git.
- **Integration role:** Supplies in-tree source path when system `xdg-dbus-proxy` is not selected (`-Dsystem_dbus_proxy=...` in README).
- **Risks:** Same pin-maintenance burden as Bubblewrap; stale commit can lag security/bug fixes.
- **Study notes:** Keep comment-version and commit pin synchronized during updates.

