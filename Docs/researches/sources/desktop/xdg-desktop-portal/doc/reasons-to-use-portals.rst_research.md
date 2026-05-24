# Research: sources/desktop/xdg-desktop-portal/doc/reasons-to-use-portals.rst

Source group: `group-017745-15257f3e53a6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/xdg-desktop-portal/doc/api-reference.rst`
- **Purpose**: Top-level API reference entry for app-facing portals.
- **Important symbols/config**: Canonical bus name `org.freedesktop.portal.Desktop`, object path `/org/freedesktop/portal/desktop`; special host registration interface `org.freedesktop.host.portal.Registry`.
- **Dependencies**: D-Bus session bus, Flatpak sandbox model, cgroup app-identification conventions.
- **Integration role**: Connects app developers to all portal interface docs via `toctree`.
- **Risks**: Host app registry is explicitly marked for future deprecation/removal; callers must tolerate missing interface/methods.
- **Study notes**: This file defines API surface discovery and compatibility expectations more than API behavior itself.

## `sources/desktop/xdg-desktop-portal/doc/architecture.rst`
- **Purpose**: Entry page for internal architecture docs.
- **Important symbols/config**: `toctree` currently points to `documents-and-fuse`.
- **Dependencies**: Sphinx docs structure.
- **Integration role**: Contributor-facing index for deeper internals.
- **Risks**: Narrow coverage if only one architecture subpage exists.
- **Study notes**: Architecture documentation is intentionally split into focused subpages.

## `sources/desktop/xdg-desktop-portal/doc/building-and-running.rst`
- **Purpose**: Contributor instructions for build, run, test, and docs generation.
- **Important symbols/config**: `meson setup . _build`, `meson compile -C _build`, runtime `--replace`, optional `--prefix /usr`, backend restart via `systemctl --user restart xdg-desktop-portal-[name].service`.
- **Dependencies**: Meson/Ninja, D-Bus activation environment, Flatpak tools (`flatpak-spawn` in toolbox), Fedora package set for docs.
- **Integration role**: Operational playbook for local development and CI-aligned checks.
- **Risks**: Prefix mismatch (`/usr/local` vs distro `/usr`) can break backend config discovery; forgetting backend restart can create stale runtime behavior.
- **Study notes**: Distinguishes service replacement and backend restart as separate steps.

## `sources/desktop/xdg-desktop-portal/doc/common-conventions.rst`
- **Purpose**: Hub for cross-cutting D-Bus conventions.
- **Important symbols/config**: Hidden `toctree` entries (`terminology`, `requests`, `sessions`, `window-identifiers`, `icons`) plus tiled visual navigation.
- **Dependencies**: Sphinx `cssclass`, static tile images.
- **Integration role**: Normalizes protocol patterns shared by app and backend docs.
- **Risks**: Broken tile assets/targets reduce discoverability.
- **Study notes**: Documents nonstandard portal D-Bus patterns as first-class concepts.

## `sources/desktop/xdg-desktop-portal/doc/conf.py`
- **Purpose**: Sphinx build configuration.
- **Important symbols/config**: `html_theme="furo"`, extensions `sphinxext.opengraph`, `sphinx_copybutton`, custom CSS `xdg.css`, OpenGraph site URL/image, permalink icon.
- **Dependencies**: Sphinx + those extensions; static assets (`favicon.ico`, `_static/card.png`).
- **Integration role**: Controls documentation rendering, metadata, and social preview behavior.
- **Risks**: Extension/package absence causes doc build failures; hardcoded site URL must match publishing location.
- **Study notes**: Minimal config with branding and OG integration.

## `sources/desktop/xdg-desktop-portal/doc/configuration-file.rst`
- **Purpose**: Explains backend-selection config model at a high level.
- **Important symbols/config**: `[preferred]` group example, `default`, per-interface overrides (`org.freedesktop.impl.portal.Access`, `...Secret`).
- **Dependencies**: Backend interface names and `portals.conf` man page for full syntax.
- **Integration role**: Bridges desktop integrator guidance to formal config reference.
- **Risks**: Wrong backend ordering/override entries can route interfaces to incorrect providers.
- **Study notes**: Emphasizes multi-DE coexistence as reason for config-based matching.

## `sources/desktop/xdg-desktop-portal/doc/convenience-libraries.rst`
- **Purpose**: Lists client libraries that wrap raw portal D-Bus APIs.
- **Important symbols/config**: ASHPD, libportal, Go `portal`, Stargate (Kotlin), Dart `xdg_desktop_portal`.
- **Dependencies**: External upstream projects/toolkits.
- **Integration role**: Reduces direct D-Bus usage burden for app developers.
- **Risks**: External links/library capabilities can drift from portal features.
- **Study notes**: Language/toolkit breadth is a key adoption strategy.

## `sources/desktop/xdg-desktop-portal/doc/copy-subdir.py`
- **Purpose**: Meson helper to copy one file from source subdir to build subdir.
- **Important symbols/config**: Uses env vars `MESON_SUBDIR`, `MESON_SOURCE_ROOT`, `MESON_BUILD_ROOT`; args: input relative path, output relative path.
- **Dependencies**: Python stdlib (`os`, `sys`, `shutil`), Meson environment.
- **Integration role**: Supports doc asset staging in build directory.
- **Risks**: No argument validation/error handling; missing env vars or bad paths fail hard.
- **Study notes**: Creates parent output directory before `copyfile`.

## `sources/desktop/xdg-desktop-portal/doc/copy-subtree.py`
- **Purpose**: Meson helper to copy a whole directory tree into build output.
- **Important symbols/config**: Same env-vars/args model as `copy-subdir.py`, but uses `shutil.copytree`.
- **Dependencies**: Python stdlib, Meson env.
- **Integration role**: Copies doc image subtree (`img` → `_static/img`).
- **Risks**: `copytree` behavior can fail if destination exists, depending on call context.
- **Study notes**: Simple build-time utility without safety wrappers.

## `sources/desktop/xdg-desktop-portal/doc/documents-and-fuse.rst`
- **Purpose**: Internal architecture notes for document portal + FUSE filesystem behavior.
- **Important symbols/config**: Executable `xdg-document-portal`; mount paths `/run/user/[UID]/doc` and sandbox `/run/flatpak/doc`; domains (`XDP_DOMAIN_ROOT`, `...BY_APP`, `...APP`, `...DOCUMENT`); globals `root_inode`, `by_app_inode`, `physical_inodes`, `all_inodes`; xattr `user.document-portal.host-path`.
- **Dependencies**: FUSE, Flatpak runtime mapping, inode/devino tracking.
- **Integration role**: Explains how frontend mediates file exposure into sandbox via virtual fs hierarchy.
- **Risks**: Domain/inode bookkeeping errors would impact access isolation; custom xattr is read-only and must be enforced.
- **Study notes**: App-sharing model is explicit (`docN` ids reused across app domains).

## `sources/desktop/xdg-desktop-portal/doc/favicon.ico`
- **Purpose**: Browser/favicon asset for generated docs site.
- **Important symbols/config**: Binary ICO content; referenced by `conf.py` via `html_favicon`.
- **Dependencies**: Sphinx HTML output pipeline.
- **Integration role**: Branding/identity in browser tabs and bookmarks.
- **Risks**: Binary asset corruption is hard to diff-review textually.
- **Study notes**: Treat as opaque static artifact.

## `sources/desktop/xdg-desktop-portal/doc/fix-rst-dbus.py`
- **Purpose**: Post-processes `gdbus-codegen --generate-rst` output for better docs.
- **Important symbols/config**: `adjust_title()` strips prefixes (`org.freedesktop.portal.*`, `org.freedesktop.impl.portal.*`, `org.freedesktop.host.portal.*`, special-case `org.freedesktop.background.Monitor`), CamelCase splitting with exceptions `OpenURI`/`ScreenCast`; `fix_title_template_string()` patches `.. _{title}:`.
- **Dependencies**: Generated RST structure assumptions, temporary GLib bug workaround note (2.78.4-era issue).
- **Integration role**: Normalizes interface page titles/anchors used throughout docs navigation.
- **Risks**: Assumes `lines[3]` title location; generator format changes could break script silently/incorrectly.
- **Study notes**: Marked non-general-purpose; tightly coupled to project output conventions.

## `sources/desktop/xdg-desktop-portal/doc/for-app-developers.rst`
- **Purpose**: Audience-specific landing page for app developers.
- **Important symbols/config**: Hidden `toctree` to `reasons-to-use-portals`, `convenience-libraries`, `api-reference`; tile navigation.
- **Dependencies**: Referenced subpages and tile image assets.
- **Integration role**: Guides app developers from motivation to implementation.
- **Risks**: Navigation freshness depends on synchronized tile targets.
- **Study notes**: Framing emphasizes sandbox-safe integration and permission mediation.

## `sources/desktop/xdg-desktop-portal/doc/for-contributors.rst`
- **Purpose**: Landing page for contributors.
- **Important symbols/config**: Hidden `toctree` includes build/run, PR process, merge requirements, architecture.
- **Dependencies**: Contributor policy/process pages.
- **Integration role**: Central onboarding surface for project contribution workflow.
- **Risks**: If linked governance pages drift, contributor expectations become inconsistent.
- **Study notes**: Security-sensitive framing sets review rigor expectations.

## `sources/desktop/xdg-desktop-portal/doc/for-desktop-developers.rst`
- **Purpose**: Desktop/backend developer guide entry.
- **Important symbols/config**: Frontend/backend split explanation; hidden `toctree` for backend writing/config/system integration; sections for backend D-Bus interfaces and background monitor API.
- **Dependencies**: Backend interface docs, config docs, background monitor RST.
- **Integration role**: Primary map for implementers of desktop-specific portal backends.
- **Risks**: Layered backend behavior can be misconfigured if interface ownership assumptions are wrong.
- **Study notes**: Explicitly documents partial-interface implementations across multiple backend components.

## `sources/desktop/xdg-desktop-portal/doc/icons.rst`
- **Purpose**: Defines icon validation constraints for portal APIs that accept icon payloads.
- **Important symbols/config**: Validator `xdg-desktop-portal-validate-icon`; requirements: square shape, raster max edge 512 px, SVG size <= 4096 bytes, raster size <= 4 MiB.
- **Dependencies**: Portal APIs accepting icon bytes/memfd; validation tool behavior.
- **Integration role**: Contract for app-provided icon assets.
- **Risks**: Non-compliant icons fail portal requests; limits may surprise callers if not prevalidated client-side.
- **Study notes**: Distinguishes raster and SVG constraints clearly.

## `sources/desktop/xdg-desktop-portal/doc/impl-dbus-interfaces.rst`
- **Purpose**: Index of backend-facing D-Bus interfaces (`org.freedesktop.impl.portal.*`).
- **Important symbols/config**: `toctree` enumerates all backend interface docs.
- **Dependencies**: Generated/manual RST pages per interface.
- **Integration role**: Authoritative navigation surface for backend implementers.
- **Risks**: Missing/stale interface entries can hide required implementation contracts.
- **Study notes**: Clarifies these interfaces are not accessible to sandboxed apps.

## `sources/desktop/xdg-desktop-portal/doc/index.rst`
- **Purpose**: Documentation root and audience-oriented overview.
- **Important symbols/config**: Top-level sections: common conventions, app development, desktop integration, contributing; logo variants for light/dark.
- **Dependencies**: All major doc entry pages and static branding assets.
- **Integration role**: Main information architecture node for published docs.
- **Risks**: Broad claims should track actual API/feature coverage elsewhere.
- **Study notes**: Positions portals as containment-framework integration layer beyond Flatpak.

## `sources/desktop/xdg-desktop-portal/doc/merge-requirements.rst`
- **Purpose**: Contribution governance and ACK/review requirements.
- **Important symbols/config**: Rules by change type; additional ACK policy for API/config/XdpAppInfo-subclass-impacting changes; lists of committers/representatives/specialists.
- **Dependencies**: Social/process governance rather than code.
- **Integration role**: Defines merge gate expectations for maintainers/contributors.
- **Risks**: Named-role lists can become stale; ambiguity remains (“strong guidelines” wording).
- **Study notes**: Useful for planning review paths before large interface changes.

## `sources/desktop/xdg-desktop-portal/doc/meson.build`
- **Purpose**: Build orchestration for docs/manpages and generated D-Bus interface docs.
- **Important symbols/config**: Conditional `rst2man` flow; `portals.conf` manpage generation; `gdbus-codegen --generate-rst`; post-fix target `fix-rst-dbus.py`; static file copy via `copy-subdir.py`/`copy-subtree.py`; Sphinx target with optional `-W --keep-going` on `werror`.
- **Dependencies**: Meson, `rst2man`, `gdbus-codegen`, Sphinx, source interface XML lists (`portal_sources`, etc.).
- **Integration role**: Connects code/interface definitions to published documentation artifacts.
- **Risks**: Build graph is sensitive to tool availability and generated-file ordering; custom scripts assume specific output shapes.
- **Study notes**: `build_documentation` gate cleanly separates docs pipeline from core build.

## `sources/desktop/xdg-desktop-portal/doc/portals.conf.rst.in`
- **Purpose**: Manpage template for `portals.conf` format, lookup precedence, and semantics.
- **Important symbols/config**: Search-path precedence across `XDG_CONFIG_HOME`, `XDG_CONFIG_DIRS`, `sysconfdir`, `XDG_DATA_HOME`, `XDG_DATA_DIRS`, `datadir`; desktop-specific filename resolution from `XDG_CURRENT_DESKTOP`; `[preferred]` keys `default` and `org.freedesktop.impl.portal.*`; special values `none`, `*`.
- **Dependencies**: Build-time substitution (`@SYSCONFDIR@`, `@DATADIR@`), XDG base dir conventions.
- **Integration role**: Normative operational reference for backend selection behavior.
- **Risks**: Misunderstanding precedence/order causes hard-to-debug backend routing.
- **Study notes**: Explicitly allows user/admin overrides and per-DE specialization.

## `sources/desktop/xdg-desktop-portal/doc/pull-requests.rst`
- **Purpose**: Lightweight PR/issue process guidance.
- **Important symbols/config**: GitHub discussions/issues/pulls links; checklist (non-main branch, tested code, clean commit history, docs updates).
- **Dependencies**: GitHub workflow.
- **Integration role**: Day-to-day contribution hygiene page.
- **Risks**: High-level checklist may omit stricter rules documented elsewhere.
- **Study notes**: Complements (does not replace) merge-requirement policy page.

## `sources/desktop/xdg-desktop-portal/doc/reasons-to-use-portals.rst`
- **Purpose**: Motivation page for app developers.
- **Important symbols/config**: Key arguments: sandbox safety, single desktop-agnostic code path, native integration, user permission control; examples via `FileChooser` and `ScreenCast` portal refs.
- **Dependencies**: Specific portal interfaces for examples.
- **Integration role**: Justification layer before API adoption.
- **Risks**: Statements depend on backend quality/availability per desktop.
- **Study notes**: Also frames portals as required path for some Wayland features.

## `sources/desktop/xdg-desktop-portal/doc/redirect.html`
- **Purpose**: Immediate HTML redirect to published docs URL.
- **Important symbols/config**: `<meta http-equiv="refresh" content="0; url = https://flatpak.github.io/xdg-desktop-portal/">`.
- **Dependencies**: Static hosting behavior and target URL validity.
- **Integration role**: Compatibility shim for old docs location.
- **Risks**: Instant refresh can be blocked in some contexts; typo “documentations” in body copy.
- **Study notes**: Simple fallback page with direct link.

## `sources/desktop/xdg-desktop-portal/doc/requests.rst`
- **Purpose**: Explains portal request lifecycle and async signaling pattern.
- **Important symbols/config**: `Request` objects and `Response` signal; rationale against standard async timeout limits and heavy property use.
- **Dependencies**: D-Bus object-path handles, request-interface contract.
- **Integration role**: Core protocol convention used across many portals.
- **Risks**: Client race conditions if signal subscription ordering is wrong; object lifetime handling is critical.
- **Study notes**: Calls out pre-established object-path convention to avoid subscribe/emit race.

## `sources/desktop/xdg-desktop-portal/doc/sessions.rst`
- **Purpose**: Session object pattern for multi-step portal flows.
- **Important symbols/config**: `CreateSession`, `Close()`, `::Closed` signal, `Session` object path reuse across subsequent calls.
- **Dependencies**: Session interface semantics shared by specific portals.
- **Integration role**: State-carrying mechanism for sequenced operations.
- **Risks**: Resource leaks or stale state if sessions are not properly closed/observed.
- **Study notes**: Symmetric close paths (app-initiated and service-initiated) are explicit.

## `sources/desktop/xdg-desktop-portal/doc/system-integration.rst`
- **Purpose**: Documents runtime environment requirements for D-Bus activation and desktop packaging.
- **Important symbols/config**: Activation environment propagation (`dbus-update-activation-environment`, `systemctl --user import-environment`); key vars (`DISPLAY`, `WAYLAND_DISPLAY`, `XDG_CURRENT_DESKTOP`, etc.); DE responsibilities for config and backend deps.
- **Dependencies**: `systemd --user` or `dbus-daemon`, display manager/DE setup, distro packaging.
- **Integration role**: Operational glue ensuring portal and backends start with correct environment.
- **Risks**: Missing env propagation breaks backend selection/display integration in custom setups.
- **Study notes**: Clearly separates integrated-DE behavior from user-assembled environments.

## `sources/desktop/xdg-desktop-portal/doc/terminology.rst`
- **Purpose**: Defines core terms used across docs.
- **Important symbols/config**: Frontend, backend, host system, URI (RFC 3986).
- **Dependencies**: None beyond referenced RFC.
- **Integration role**: Shared vocabulary baseline to reduce ambiguity.
- **Risks**: Low; short glossary.
- **Study notes**: Good first read before API/backend pages.

## `sources/desktop/xdg-desktop-portal/doc/usb-portal.md`
- **Purpose**: Design/behavior notes for USB portal (non-RST internal narrative).
- **Important symbols/config**: Flatpak visibility inputs (`--usb`, `--nousb`), dynamic permissions (blanket + per-device), methods (`EnumerateDevices`, `CreateSession`, `AcquireDevices`, `FinishAcquireDevices`), FD-based access handoff, library integration (`libusb_wrap_sys_device`, `hid_libusb_wrap_sys_device`).
- **Dependencies**: Flatpak metadata, permission store, udev property subset, D-Bus FD passing limits, libusb/libhidapi, potential future logind `TakeDevice`.
- **Integration role**: Specifies trust/permission model and acquisition flow between sandboxed apps and host USB devices.
- **Risks**: Device-property exposure scope is intentionally limited/hardcoded; current acquisition path acknowledged as non-ideal versus logind approach; revocation limitations noted.
- **Study notes**: Strong source for understanding USB portal threat model and current tradeoffs.

## `sources/desktop/xdg-desktop-portal/doc/window-identifiers.rst`
- **Purpose**: Defines `parent_window` encoding conventions for portal dialogs.
- **Important symbols/config**: X11 format `x11:<XID>` (hex), Wayland format `wayland:<HANDLE>` from `xdg_foreign`, empty string fallback.
- **Dependencies**: Window-system-specific handle acquisition APIs/protocols.
- **Integration role**: Enables proper transient-parenting/placement of portal UI prompts.
- **Risks**: Invalid/missing identifiers can degrade UX (misplaced dialogs).
- **Study notes**: Explicitly supports graceful fallback when no handle is available.

## `sources/desktop/xdg-desktop-portal/doc/writing-a-new-backend.rst`
- **Purpose**: Practical checklist for creating and registering a new portal backend.
- **Important symbols/config**: Required pieces: D-Bus-activatable backend executable, `.portal` file under `{DATADIR}/xdg-desktop-portal/portals`, matching config file selection; `.portal` keys `DBusName`, `Interfaces`, `UseIn` (deprecated but recommended for legacy).
- **Dependencies**: Backend interface implementation docs, desktop config selection (`portals.conf`).
- **Integration role**: Onboarding path for new desktop/backend ecosystems.
- **Risks**: Misdeclared interfaces or missing config prevents frontend from routing requests; deprecated `UseIn` may cause confusion across old/new systems.
- **Study notes**: Highlights modern selection authority as config file, not `UseIn`.

