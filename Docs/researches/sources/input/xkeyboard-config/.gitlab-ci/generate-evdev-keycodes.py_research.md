# Research: sources/input/xkeyboard-config/.gitlab-ci/generate-evdev-keycodes.py

Source group: `group-022795-1308c9bc811c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/input/xkeyboard-config/.gitlab-ci/evdev.in`
- **Purpose:** Template for `xkb_keycodes "evdev"`; defines base XKB keycode names/aliases and leaves a generated insertion point (`@evdevkeys@`) for extended evdev keys.
- **Important symbols/config:**
  - Core X keycode range: `minimum = 8`, `maximum = 255`.
  - Canonical key name mappings (`<AE01>`, `<LCTL>`, `<FKxx>`, keypad, intl keys).
  - Compatibility aliases (`<ALGR>`, `<MENU>`, Solaris aliases, ABNT2 `<KPPT>`).
  - Virtual/fake keys (`<LVL3>`, `<LVL5>`, `<META>`, etc.).
  - Indicator names 1..11 are explicitly noted as hardcoded across multiple components.
- **Dependencies:** Consumed by XKB tooling and synchronized with libxkbcommon / input drivers; generated section depends on CI script output.
- **Integration role:** Source template used to produce `keycodes/evdev`; central bridge from kernel-style evdev codes to XKB keycode namespace.
- **Risks:** Changing indicator indices/names or established aliases can break driver/lib expectations; exceeding X keycode limit (>255) creates non-routable entries.
- **Study notes:** Distinguish “manual stable mappings” vs generated `I###` block; comments document historical compatibility constraints worth preserving.

### FILE: `sources/input/xkeyboard-config/.gitlab-ci/generate-evdev-keycodes.py`
- **Purpose:** Generates `keycodes/evdev` from `.gitlab-ci/evdev.in` plus libevdev key definitions; can compare generated coverage against an existing file.
- **Important symbols/config:**
  - Markers: `replacement_marker="@evdevkeys@"`, section header/footer strings.
  - `evdev_codes()` filters: skips codes `<112`, undefined keys, `BTN_*`, `KEY_MAX`.
  - X offset rule: `xkeycode = kernel_code + 8`.
  - Existing key detection enables aliasing to pre-existing named keys.
  - Exit code behavior: returns `1` when `--compare-with` finds missing generated keycodes.
- **Dependencies:** `python-libevdev` (hard dependency; exits `77` if unavailable), `argparse`, `re`.
- **Integration role:** CI/update utility that keeps `keycodes/evdev` aligned with newer kernel/libevdev key definitions while preserving legacy named mappings.
- **Risks:** Output freshness is bounded by installed libevdev version; compare logic only detects missing-in-oldfile (not removals/renames).
- **Study notes:** Parser intentionally simple and file-shape-dependent; generation order follows libevdev iteration order, so reproducibility depends on that API stability.

### FILE: `sources/input/xkeyboard-config/.gitlab-ci/generate-evdev-keysyms.py`
- **Purpose:** Generates symbols mappings (typically `symbols/inet`) from template `.gitlab-ci/inet.in`, `XF86keysym.h`, and `keycodes/evdev`.
- **Important symbols/config:**
  - Marker: `@evdevsyms@`; generated block wrapped by header/footer comments.
  - Parses alias lines in keycodes file to resolve symbolic-to-`I###` keycode indirection.
  - Reads only `xkb_symbols "evdev"` section from template to detect already-assigned keysyms.
  - Extracts evdev keysyms from `XF86keysym.h` `_EVDEVK(...)` macros and alias comments.
  - Emits commented lines when an assignment already exists (non-destructive suggestion behavior).
- **Dependencies:** Python stdlib + system header `/usr/include/X11/XF86keysym.h` + generated/maintained `keycodes/evdev`.
- **Integration role:** Automates synchronization of XF86 evdev keysyms with XKB symbol map while preserving curated historical mappings in template.
- **Risks:** Regex-based parsing is format-sensitive (single-line assumptions); header format deviations or nonstandard install paths can break extraction.
- **Study notes:** Alias resolution (`I123` style) is a key design detail; this script avoids silently overriding manual `inet(evdev)` mappings.

### FILE: `sources/input/xkeyboard-config/.gitlab-ci/inet.in`
- **Purpose:** Large template/source for `symbols/inet`, containing common multimedia/navigation/ACPI symbol sets and many vendor/model-specific key mappings.
- **Important symbols/config:**
  - Reusable baseline sections: `media_common`, `nav_common`, `acpi_common`, and combinations.
  - Canonical `xkb_symbols "evdev"` section maps named keycodes (`<MUTE>`, `<VOL+>`, `<FK20>`...) and many `I###` codes to XF86 keysyms.
  - Generated insertion point `@evdevsyms@` for auto-added mappings.
  - Extensive per-vendor variant blocks (`acer_*`, `logitech_*`, `microsoft*`, etc.) mostly via `include "inet(...)"` + targeted overrides.
- **Dependencies:** XKB symbol syntax/loader, `keycodes/evdev` namespace consistency, generator script for `@evdevsyms@` expansion.
- **Integration role:** Main compatibility matrix translating raw/extended keycodes into desktop-consumable XF86 keysyms across legacy and modern keyboards.
- **Risks:** High maintenance surface; duplicates and historical quirks can cause conflicting expectations. Incorrect edits in shared/common blocks cascade across many models.
- **Study notes:** Treat `evdev` section + common includes as core API; vendor blocks are mostly additive deltas. Comments encode historical driver behavior constraints.

### FILE: `sources/input/xkeyboard-config/.gitlab-ci/triage-policies-stale.yml`
- **Purpose:** GitLab triage automation rules for stale issues/MRs (close, label, and untag on reopen).
- **Important symbols/config:**
  - YAML anchors define reusable actions/conditions (`&close-stale-issue-actions`, etc.).
  - Age thresholds:
    - Issues: 12 months stale; 2 weeks if labeled `Needs information`.
    - MRs: 6 months stale; 2 weeks if labeled `Needs information`.
  - Opt-out label: `skip: stale triage`.
  - Reopen cleanup rule removes `stale` + `closed by triage`.
  - Rule ordering explicitly places untag rule first.
- **Dependencies:** `gitlab-triage` behavior, pre-existing project labels.
- **Integration role:** Operational hygiene in CI/maintenance workflow; enforces lifecycle policy consistently.
- **Risks:** Label-name drift or missing labels breaks expected automation; aggressive time windows for `Needs information` can close valid but delayed reports.
- **Study notes:** Anchors reduce duplication; ordering is policy-critical because reopen untag must execute before stale-close passes.

### FILE: `sources/input/xkeyboard-config/.gitlab-ci/yaml-to-junit-xml.py`
- **Purpose:** Converts keyboard layout tester YAML results into JUnit XML for CI test reporting.
- **Important symbols/config:**
  - Input: positional YAML file path; optional `--additional-successful-tests`.
  - Output suite metadata: `"XKB layout compilation tests"` with computed `tests/errors/failures`.
  - Status mapping:
    - `status == 0` success.
    - `status == 99` -> `<failure>` (missing keysym class).
    - other nonzero -> `<error>`.
  - Handles both long-form entries (`testcase["rmlvo"]`) and short-form structure.
- **Dependencies:** `PyYAML`, `xml.dom.minidom`, CI consumer expecting JUnit XML.
- **Integration role:** Adapter between domain-specific test runner output and generic CI dashboards/artifacts.
- **Risks:** Missing expected keys (`rules/layout/status/error`) will raise runtime exceptions; nonexistent input exits with code `0` (can mask missing artifact problems).
- **Study notes:** CDATA embeds error + optional command context; classification choice (`99` as failure) is intentional to separate data-quality vs compilation/runtime problems.

