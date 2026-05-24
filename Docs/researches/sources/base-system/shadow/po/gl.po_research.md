# Research: sources/base-system/shadow/po/gl.po

Source group: `group-004520-70b8addd5d16`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/po/fi.po`

- **Purpose**
  - Finnish gettext catalog for `shadow` user/group/account-management tools (`login`, `passwd`, `useradd`, `usermod`, `group*`, etc.).
  - Maps English `msgid` runtime/help/error strings to Finnish `msgstr`.

- **Important symbols/configuration**
  - Header metadata: `Project-Id-Version: shadow 4.0.18.1`, `POT-Creation-Date: 2025-12-30`, but `PO-Revision-Date: 2007-11-24` (very old).
  - `Language: fi`, UTF-8, `Plural-Forms: nplurals=2; plural=(n != 1);`.
  - Heavy use of `#, c-format` and plural blocks (`msgid_plural` + `msgstr[0/1]`).
  - Many `#, fuzzy` entries and many empty `msgstr ""` (untranslated new strings).
  - Contains obsolete historical entries marked `#~`.

- **Dependencies**
  - GNU gettext toolchain/runtime (`msgfmt`, libintl behavior).
  - Source code format placeholders (`%s`, `%ld`, `%ju`, etc.) must stay consistent with upstream C strings.

- **Integration role**
  - Produces Finnish locale catalog (`fi`) used at runtime when locale is Finnish.
  - Touches broad CLI UX: prompts, errors, usage text, security/account-policy diagnostics.

- **Risks**
  - **Staleness risk:** PO revision is far older than POT date; likely incomplete for current shadow.
  - **Quality risk:** fuzzy/untranslated strings can fall back to English, yielding mixed-language output.
  - **Correctness risk:** `c-format` placeholder mismatch can cause runtime format issues.
  - **Operational risk:** security-sensitive messaging (PAM/SELinux/account lockout text) may be unclear/inconsistent if untranslated.

- **Study notes**
  - Prioritize resolving empty/fuzzy entries for high-impact auth/account flows.
  - Run format validation (`msgfmt --check-format`) and plural validation.
  - Review changed/new strings since old revision date before release.

---

### `sources/base-system/shadow/po/gl.po`

- **Purpose**
  - Galician gettext catalog for the same `shadow` command suite and shared library messages.
  - Localizes interactive prompts, help output, and account-management diagnostics into Galician.

- **Important symbols/configuration**
  - Header metadata: `Project-Id-Version: shadow 4.0.18`, `POT-Creation-Date: 2025-12-30`, `PO-Revision-Date: 2006-07-18` (very old).
  - `Language: gl`, UTF-8, `Plural-Forms: nplurals=2; plural=n!=1;`.
  - Extensive `#, c-format`, plural entries, fuzzy markers, and many untranslated `msgstr ""`.
  - Includes substantial obsolete `#~` legacy content.

- **Dependencies**
  - gettext ecosystem and shadow upstream `msgid` stability.
  - Strict placeholder compatibility for formatted strings and plural rules.

- **Integration role**
  - Runtime locale layer for Galician (`gl`) in shadow tools.
  - Affects user-facing behavior in account lifecycle operations and policy/permission errors.

- **Risks**
  - **Aging translation set:** old revision vs modern POT implies drift.
  - **Mixed-language UX:** fuzzy/blank translations likely produce English fallback.
  - **Formatting hazards:** any `%` placeholder mismatch can break message rendering.
  - **Admin usability risk:** untranslated usage/help in privileged tools can slow troubleshooting.

- **Study notes**
  - Treat this as a maintenance-heavy catalog: reconcile with current POT, clear fuzzy flags after review.
  - Validate with gettext checks and focus first on login/password/group-management critical paths.
  - Keep plural and `c-format` entries under stricter review than plain text strings.

