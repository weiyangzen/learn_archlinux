# Research: sources/desktop/gnome-control-center/docs/USERS_FINGERPRINT_MOCKING.md

Source group: `group-010013-319c43c4aa58`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/gnome-control-center/docs/BUILDING_WITH_TOOLBX.md`
- **Purpose:** Standard dev workflow for building/running GNOME Settings in an isolated Toolbx container aligned with CI.
- **Important symbols/config:** `toolbox create ... -i ...:toolbox`, `meson setup _build`, `ninja`, `sudo ninja install`, optional `dnf install` bundle for panel features.
- **Dependencies:** Toolbx, Fedora-based image, Meson/Ninja, panel-specific runtime packages (`rygel`, `gnome-shell`, VPN plugins, etc.).
- **Integration role:** Primary onboarding/build doc; keeps local environment close to project CI image.
- **Risks:** Container image can drift stale; feature testing may silently fail if optional packages are missing; `sudo ninja install` is easy to forget.
- **Study notes:** Cross-check with hardware-mocking docs (Wacom/Fingerprint) because not all tests are container-friendly.

## FILE: `sources/desktop/gnome-control-center/docs/CC_HOSTNAME.md`
- **Purpose:** Describes `CcHostname` singleton API wrapping `org.freedesktop.hostname1` via D-Bus/systemd-hostnamed.
- **Important symbols/config:** `get_display_hostname`, `set_hostname`, `get_chassis_type`, `is_vm_chassis`, `get_property`.
- **Dependencies:** systemd-hostnamed, D-Bus interface `org.freedesktop.hostname1`, hostnamectl semantics.
- **Integration role:** Shared host identity/device-type service for multiple panels.
- **Risks:** Doc has duplicate heading (`get_display_hostname` appears twice; second likely static hostname accessor); runtime behavior depends on hostnamed availability/permissions.
- **Study notes:** Inspect `panels/common/cc-hostname.{h,c}` to confirm exact method names and error handling.

## FILE: `sources/desktop/gnome-control-center/docs/CC_PANEL.md`
- **Purpose:** Defines `CcPanel` base-class behavior and subpage navigation model.
- **Important symbols/config:** XML `<child type="subpage">`, `AdwNavigationPage`, `AdwNavigationView`, APIs `add_static_subpage`, `push_subpage`, `pop_visible_subpage`, `get_visible_subpage`.
- **Dependencies:** Libadwaita navigation widgets and panel template structure.
- **Integration role:** Core panel architecture; enables static and lazy runtime subpages (notably hub panels like Privacy/System).
- **Risks:** Wrong child typing can bypass navigation unexpectedly; lazy-loading complexity in hub panels.
- **Study notes:** Read `shell/cc-panel.c` and panel templates to map real usage patterns.

## FILE: `sources/desktop/gnome-control-center/docs/CODEOWNERS`
- **Purpose:** Review ownership routing by path/panel.
- **Important symbols/config:** GitLab CODEOWNERS syntax; **last matching glob wins**; global `*` maintainers plus panel-specific overrides.
- **Dependencies:** GitLab merge request reviewer assignment behavior.
- **Integration role:** Governs who should review domain changes.
- **Risks:** Stale usernames/globs can misroute reviews; ordering errors change ownership silently.
- **Study notes:** Validate that panel paths in `panels/*` still match current tree layout.

## FILE: `sources/desktop/gnome-control-center/docs/CODE_OF_CONDUCT.md`
- **Purpose:** Community behavior rules, communication norms, and enforcement actions.
- **Important symbols/config:** Prohibited behaviors (threats, hate speech, harassment, impersonation, doxxing, obscene content), reporting/cleanup actions, issue-report quality examples.
- **Dependencies:** GNOME CoC + GitHub community guidelines; Contributor Covenant attribution.
- **Integration role:** Social governance baseline referenced by contributor workflow.
- **Risks:** “No official enforcement” language may be read ambiguously vs. listed sanctions.
- **Study notes:** Pair with `CONTRIBUTING.md` for practical contributor expectations.

## FILE: `sources/desktop/gnome-control-center/docs/CODING_STYLE.md`
- **Purpose:** C/header style and structure rules, centered on `clang-format`.
- **Important symbols/config:** `.clang-format`, 4-space indent, 120-column soft limit, callback naming (`_cb`, `on_<obj>_<signal>_cb`), source/hdr ordering conventions.
- **Dependencies:** `clang-format`, GLib/GObject idioms (`G_DECLARE_*`, `G_BEGIN_DECLS`).
- **Integration role:** Reduces style churn and keeps reviews focused on behavior.
- **Risks:** Minor internal contradiction around EOF newline wording can confuse contributors.
- **Study notes:** Treat formatter as source of truth; use doc for naming/layout semantics formatter cannot enforce.

## FILE: `sources/desktop/gnome-control-center/docs/CONTRIBUTING.md`
- **Purpose:** Contribution process for MRs, commit format, review lifecycle, and design approval requirements.
- **Important symbols/config:** Commit template (`component: summary` + context/solution paragraphs + issue link), “Needs Design” gate for UX changes, 4-week inactivity closure.
- **Dependencies:** GitLab fork/MR workflow, Design Team approvals.
- **Integration role:** Operational policy for landing code.
- **Risks:** Process-heavy path can block UX changes without early design sign-off.
- **Study notes:** Use with `CODEOWNERS` and `MAINTAINERS.md` to plan reviewer/approver path before submitting.

## FILE: `sources/desktop/gnome-control-center/docs/MAINTAINERS.md`
- **Purpose:** Defines shared maintainership model and review authority boundaries.
- **Important symbols/config:** Roles (`General Maintainer`, `Panel Maintainer`), reciprocal review expectations, explicit approval phrase, urgency-commit criteria.
- **Dependencies:** Current maintainer roster in DOAP file.
- **Integration role:** Merge authority and escalation protocol.
- **Risks:** Urgent-commit exception can be misapplied without strict discipline.
- **Study notes:** Useful for understanding why some MRs require specific maintainer pairing.

## FILE: `sources/desktop/gnome-control-center/docs/PRINTERS_TESTING.md`
- **Purpose:** Quick way to test Printers panel without hardware.
- **Important symbols/config:** `sudo lpadmin -p FakePrinter -E -v file:/dev/null`.
- **Dependencies:** CUPS `lpadmin`.
- **Integration role:** Minimal QA bootstrap for printer UI paths.
- **Risks:** Requires root and leaves persistent fake device unless removed.
- **Study notes:** Add cleanup command (`lpadmin -x FakePrinter`) in local notes when running repeated tests.

## FILE: `sources/desktop/gnome-control-center/docs/RESET_LAST_VISITED_PANEL.md`
- **Purpose:** Recovery procedure when startup crashes due to persisted last panel.
- **Important symbols/config:** `gsettings reset org.gnome.Settings last-panel`.
- **Dependencies:** GNOME settings schema and `gsettings`.
- **Integration role:** Debugging/unblock guidance for contributors and testers.
- **Risks:** Reset may remove useful repro state if done before collecting traces.
- **Study notes:** Capture stack trace first when possible, then reset to unblock.

## FILE: `sources/desktop/gnome-control-center/docs/SIDEBAR_PANEL_LIST.md`
- **Purpose:** Notes where sidebar panel order/separators are defined.
- **Important symbols/config:** Array in `shell/cc-panel-list.c` (link near line ~350), special string `"separator"` with rule “cannot be last row”.
- **Dependencies:** Internal panel-list source structure.
- **Integration role:** Single-point hint for navigation ordering changes.
- **Risks:** Hardcoded line link may drift as file evolves.
- **Study notes:** Prefer symbol/array-name lookup in code over relying on fixed line numbers.

## FILE: `sources/desktop/gnome-control-center/docs/USERS_FINGERPRINT_MOCKING.md`
- **Purpose:** Points to tooling for simulating fingerprint device events.
- **Important symbols/config:** External tool `fprintd-mock-runner` link.
- **Dependencies:** Third-party freedesktop project.
- **Integration role:** Enables fingerprint panel testing without physical reader.
- **Risks:** Very sparse instructions; external tool maintenance/version drift risk.
- **Study notes:** Follow up by documenting exact run steps locally once validated.

## FILE: `sources/desktop/gnome-control-center/docs/WACOM_TESTING.md`
- **Purpose:** Full workflow for testing Wacom panel via replayed HID recordings.
- **Important symbols/config:** `hid-replay` setup (binary or Cargo build), recordings repo clone, run `sudo hid-replay <recording>`, container limitation note.
- **Dependencies:** `hid-replay`, Rust/Cargo toolchain, `llvm/clang` dev libs, `wacom-recordings`.
- **Integration role:** Hardwareless QA path for tablet/pen settings.
- **Risks:** Requires privileged input replay; not supported in Toolbx; distro/version assumptions (tested on Fedora 39) can age.
- **Study notes:** Keep a known-good recording list for regression runs.

## FILE: `sources/desktop/gnome-control-center/docs/index.md`
- **Purpose:** Documentation landing page for developer-focused guides.
- **Important symbols/config:** Link index to build/testing/ops docs.
- **Dependencies:** Relative markdown links to docs in same directory.
- **Integration role:** Discovery hub for contributor documentation.
- **Risks:** Can become stale if new docs are added but not indexed.
- **Study notes:** Treat as checklist entrypoint for new contributors and research passes.

