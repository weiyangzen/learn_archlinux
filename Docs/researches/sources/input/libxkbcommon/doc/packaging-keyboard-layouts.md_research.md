# Research: sources/input/libxkbcommon/doc/packaging-keyboard-layouts.md

Source group: `group-022728-3a0752128ecd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/input/libxkbcommon/doc/message-registry.md`
- **Purpose:** Generated reference index for all documented libxkbcommon warnings/errors (`XKB-###`), with summaries, version metadata, and selected examples.
- **Important symbols/config:** Stable message code namespace (`XKB-034`…`XKB-971`), identifier slugs (e.g., `invalid-xkb-syntax`), type (`Error`/`Warning`), `Since` version, Doxygen anchors/refs.
- **Dependencies:** Generated from registry source/template (not hand-edited), uses Doxygen markup, links to API docs and external X11 protocol material.
- **Integration role:** Canonical user-facing troubleshooting map that should align runtime logger codes with docs.
- **Risks:** File is auto-generated (manual edits will be lost); many entries are still sparse/TODO; wording/type mismatches can confuse users if source YAML and runtime behavior diverge.
- **Study notes:** Useful to trace feature evolution (`Since` fields) and compatibility-sensitive areas (ABI checks, layout index limits, rules parsing failures, include path failures).

## FILE: `sources/input/libxkbcommon/doc/message-registry.md.jinja`
- **Purpose:** Jinja template that renders the full message registry markdown page.
- **Important symbols/config:** Inputs like `script`, `entries`; per-entry fields (`message_code`, `id`, `description`, `added`, `removed`, `details`, `examples`); filters `prepend_todo`, `capitalize`.
- **Dependencies:** Jinja engine plus custom filter support; Doxygen-compatible formatting and anchor tricks (`{% raw %}`, special header/anchor spacing).
- **Integration role:** Formatting layer between structured YAML data and published docs.
- **Risks:** Template is sensitive to whitespace/escaping due to Doxygen parser quirks; missing filters or schema drift in entry fields can break generation.
- **Study notes:** Good place to understand global rendering policy (how TODOs are surfaced, how “removed” entries are represented, how examples are wrapped).

## FILE: `sources/input/libxkbcommon/doc/message-registry.yaml`
- **Purpose:** Source-of-truth registry for diagnostic codes and their documentation content.
- **Important symbols/config:** Code assignment policy, `id`/`code`/`type`, `added` semantics (including `ALWAYS` sentinel), optional `visibility`, optional `removed`, rich `details`/`examples`.
- **Dependencies:** Consumed by generator tooling for docs; includes templated constants like `{{XKB_MAX_GROUPS}}`/`{{XKB_MAX_GROUPS_X11}}` indicating pre-render substitution.
- **Integration role:** Maintainer workflow hub for introducing/retiring diagnostics while preserving code stability over time.
- **Risks:** Incomplete entries (`TODO` descriptions/details), typo-level issues in prose can propagate directly to published docs, and accidental code reuse would break long-term stability guarantees.
- **Study notes:** Best file for auditing diagnostic taxonomy quality and consistency; also reveals which diagnostics are newly public vs historically internal.

## FILE: `sources/input/libxkbcommon/doc/packaging-keyboard-layouts.md`
- **Purpose:** Packaging guide for installing custom keyboard layouts via XKB extension directories (post-1.13 mechanism).
- **Important symbols/config:** `XKB_CONFIG_UNVERSIONED_EXTENSIONS_PATH`, `XKB_CONFIG_VERSIONED_EXTENSIONS_PATH`, include-path precedence, `.post` rules overlay convention, package path layout conventions.
- **Dependencies:** Relies on libxkbcommon include-path resolution and xkeyboard-config versioned-root conventions; references RMLVO/rules discovery docs.
- **Integration role:** Operational contract for distro/package maintainers to avoid patching canonical xkeyboard-config directories directly.
- **Risks:** Incorrect directory placement or naming causes layouts/options to be silently undiscoverable; X11-only environments remain a special case and may require legacy handling.
- **Study notes:** Key conceptual model is “versioned overrides first, then unversioned fallback, then canonical root”; this affects multi-package composition behavior.

## FILE: `sources/input/libxkbcommon/doc/quick-guide.md`
- **Purpose:** Practical API walkthrough for common client/server keyboard flows (evdev, X11/XCB, Wayland client, Wayland server).
- **Important symbols/config:** Core lifecycle APIs (`xkb_context_new`, keymap constructors, `xkb_state_*`, `xkb_machine_*`, `xkb_events_*`), formats (`XKB_KEYMAP_FORMAT_TEXT_V1`), state update paths (`update_key` vs `update_mask`).
- **Dependencies:** Requires libxkbcommon headers; X11 path depends on `xkbcommon-x11` + XCB; Wayland sections assume protocol keymap/state event exchange.
- **Integration role:** Onboarding and reference glue between abstract API docs and real integration patterns.
- **Risks:** Snippets are intentionally partial/pseudocode; some sample control-flow details need careful review before production use (e.g., switch-case/break structure, placeholder variables).
- **Study notes:** Strongly contrasts responsibility split: evdev/server side computes state transitions locally; X11/Wayland clients mostly consume server-provided state.

## FILE: `sources/input/libxkbcommon/doc/release-notes.md`
- **Purpose:** Doxygen wrapper page for release notes.
- **Important symbols/config:** `@include{doc} NEWS.md` is the key mechanism.
- **Dependencies:** Requires `NEWS.md` to exist and remain in compatible format for inclusion.
- **Integration role:** Keeps release history in one primary changelog while exposing it in generated docs navigation.
- **Risks:** If `NEWS.md` structure/path changes, rendered release notes page can break or degrade.
- **Study notes:** Minimal by design; actual content authority is `NEWS.md`, not this wrapper.

## FILE: `sources/input/libxkbcommon/doc/rules-format.md`
- **Purpose:** Formal and practical specification of XKB rules-file syntax and RMLVO→KcCGST resolution.
- **Important symbols/config:** Core model terms (RMLVO, MLVO, KcCGST), grammar productions, wildcards (`*`, `<none>`, `<some>`, `<any>`), `%` expansions (`%l`, `%v`, `%i`), qualifiers (`:all`), merge modes.
- **Dependencies:** Tied to libxkbcommon rule parser semantics and keymap compiler behavior; heavily linked to other doc sections/anchors.
- **Integration role:** Normative reference for composing rules, extension overlays (`.pre`/`.post`), and predictable symbol/keycodes resolution outcomes.
- **Risks:** Semantics are version-sensitive (notably extended indices and `%i` restrictions); rule order sensitivity is high; parser/Doxygen escaping edge cases are explicitly called out.
- **Study notes:** Most important operational insight is resolution ordering: include-chain composition + per-ruleset short-circuiting (except options), with option ordering in user config intentionally irrelevant.

