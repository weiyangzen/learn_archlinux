## `sources/desktop/gnome-control-center/po/ko.po` (chunk `89a3ae462ced-00002-of-00002`)

- **Purpose**
  - Korean localization catalog for GNOME Control Center, covering user management, accessibility, Wacom, wellbeing, WWAN/mobile networking, shell/app metadata, and some subproject audio strings.
  - This chunk is the later portion of the `.po` file and includes active plus obsolete (`#~`) translations.

- **Important symbols/configuration in this chunk**
  - Gettext primitives: `msgid`, `msgstr`, `msgctxt`, `msgid_plural`, `msgstr[0]`.
  - Format-sensitive entries marked `#, c-format` (must preserve placeholders like `%s`, `%u`, `%1$u`).
  - UI accelerator markers (`_`) in translated labels must stay valid and non-conflicting per dialog/page.
  - Translator constraints for search keywords in `.desktop.in` entries: semicolon-separated list must end with `;` and semicolons must not be localized.
  - Obsolete translations are retained as `#~` history and are not currently active at runtime.

- **Dependencies and linkage**
  - Strings are linked to many source/UI files via references (e.g., `*.c`, `*.blp`, `*.desktop.in`, `*.gschema.xml`, `*.policy.in`).
  - Runtime integration depends on GNOME i18n/gettext loading and panel code consuming these keys.
  - Cross-module coupling is visible through shared UI wording (Users, Universal Access, WWAN, shell metadata/help, GVC audio).

- **Integration role**
  - Provides end-user Korean text for system settings workflows: authentication, fingerprint enrollment, password quality hints, accessibility toggles, SIM unlock/network modes, and panel discovery via search terms.
  - Also localizes accessibility narration text and chart descriptions in wellbeing views, which affects usability and assistive-tech clarity.

- **Risks observed in this chunk**
  - Potential semantic mismatch: `msgid "2G, 4G, 5G (Preferred)"` is translated as `3G, 4G, 5G (기본값)` in one entry.
  - Typo risk: `잘못된 압호를 입력했습니다.` appears where `암호` is expected.
  - Placeholder safety risk across many `c-format` lines; any placeholder loss/reordering break can cause runtime formatting issues.
  - Terminology consistency risk across domains (`Zoom`/`Reduced Motion`/`screen limits`, WWAN vocabulary, tablet terms) may affect UX clarity.
  - Search-term quality risk: duplicated/awkward keywords can reduce discoverability relevance.

- **Study notes**
  - Prioritize QA on high-impact flows in this chunk: Users auth/fingerprint, WWAN SIM unlock/network mode, accessibility settings labels.
  - Run automated checks (`msgfmt --check-format`) plus targeted linguistic review for:
    - placeholder/index preservation,
    - accelerator collisions,
    - domain-specific correctness (network mode combinations, security/policy messages).
  - Treat obsolete `#~` entries as historical context only; avoid reviewing them as active regressions unless reintroduced.
