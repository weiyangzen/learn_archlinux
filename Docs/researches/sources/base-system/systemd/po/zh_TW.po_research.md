# Research: sources/base-system/systemd/po/zh_TW.po

Source group: `group-008567-df7516c0c0db`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/systemd/po/uk.po`

- **Purpose**: Ukrainian gettext catalog for systemd user-facing/authentication strings, especially polkit actions and `pam_systemd_home` prompts/errors.
- **Important symbols/config**:
  - Standard PO header fields: `POT-Creation-Date: 2026-05-18`, `PO-Revision-Date: 2026-05-19`, `Language: uk`.
  - `Plural-Forms: nplurals=3; ...` (Ukrainian plural logic is explicit and nontrivial).
  - Many `#, c-format` entries with `%s`; multiple runtime placeholders like `$(unit)`.
- **Dependencies**:
  - Upstream source message IDs from systemd components (`src/core`, `src/home`, `src/login`, `src/network`, `src/resolve`, etc.).
  - GNU gettext toolchain (`msgfmt`/merge/update workflows).
- **Integration role**:
  - Provides localized text shown by polkit dialogs, PAM auth flows, and D-Bus unit management operations.
  - Maps directly to action descriptions in `org.freedesktop.*.policy` files and runtime C strings.
- **Risks**:
  - Placeholder integrity risk (`%s`, `$(unit)`) if mistranslated/edited incorrectly.
  - Terminology consistency risk across broad domains (home area, seat/session, suspend/hibernate).
  - Security UX risk: auth prompts must remain clear to avoid user mistakes.
- **Study notes**:
  - This file appears actively maintained and current against POT date (revision is one day after template creation).
  - Good reference locale for completeness/coverage across newly added policy strings.

## `sources/base-system/systemd/po/zh_CN.po`

- **Purpose**: Simplified Chinese localization catalog for the same systemd auth/policy/runtime strings.
- **Important symbols/config**:
  - Header shows `PO-Revision-Date: 2026-03-10` while POT is `2026-05-18` (possible lag vs template).
  - `Plural-Forms: nplurals=1; plural=0;` (Chinese no plural inflection in gettext form).
  - Includes translator guidance comments (e.g., “seat” concept notes).
- **Dependencies**:
  - Same systemd source domains and gettext pipeline as other locales.
  - Relies on exact preservation of format placeholders and policy semantics.
- **Integration role**:
  - Used for zh_CN desktop/server prompts in polkit, login/session control, network/resolve management, sysupdate, timedate, and unit operations.
- **Risks**:
  - **Observed gaps**: untranslated empty `msgstr` entries exist (e.g., “Inspect local virtual machines and containers” and related auth lines).
  - Drift risk due to POT/PO date mismatch.
  - Mixed lexical choices (“认证” vs “身份验证”) may reduce consistency.
- **Study notes**:
  - Prioritize checking untranslated entries and running `msgfmt --check` in CI/localization QA.
  - Keep domain terms stable (`seat`, `home area`, `portable image`) across policy families.

## `sources/base-system/systemd/po/zh_TW.po`

- **Purpose**: Traditional Chinese localization catalog for systemd policy/auth/runtime messages.
- **Important symbols/config**:
  - Header: `PO-Revision-Date: 2025-04-09`, significantly older than POT `2026-05-18`.
  - `Plural-Forms: nplurals=2; plural=n != 1;`.
  - Contains `#, fuzzy` markers and several empty `msgstr` values; also has obsolete `#~` entries.
- **Dependencies**:
  - Same gettext + systemd source references; depends on policy/C-string churn tracking.
- **Integration role**:
  - Supplies zh_TW strings for polkit and PAM/UI-facing authentication workflows across systemd subsystems.
- **Risks**:
  - Highest staleness risk among the three files (older revision date plus fuzzy/untranslated entries).
  - Fuzzy translations can silently ship lower-quality or semantically off text.
  - Placeholder-sensitive strings (`%s`, `$(unit)`) require strict validation after edits.
- **Study notes**:
  - Likely needs a sync pass with latest POT before release.
  - Focus review on fuzzy blocks and untranslated lines in `machine1`, `network1`, `resolve1`, and `dbus-unit`-related entries.


