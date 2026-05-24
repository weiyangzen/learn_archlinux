# Research: sources/input/xkeyboard-config/po/de.po

Source group: `group-022817-e693e3bfa55b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/input/xkeyboard-config/po/da.po`

- **Purpose**
  - Danish localization catalog for `xkeyboard-config` keyboard model/layout/option names.
  - Maps English `msgid` labels from `base.xml`/`base.extras.xml` templates to Danish `msgstr` values used in keyboard selection UIs.

- **Important symbols/configuration**
  - PO header shows older snapshot: `Project-Id-Version: xkeyboard-config-2.25.99`, `POT-Creation-Date: 2019-01-19`.
  - Source references use legacy generated headers (`../rules/base.xml.in.h`, `../rules/base.extras.xml.in.h`), indicating an older extraction pipeline.
  - Extensive translator glossary/comments at top (e.g., decisions around `compose`, `backspace`, `dead keys`, terminology consistency).

- **Dependencies**
  - Depends on stable `msgid` strings from xkeyboard rule XML extraction.
  - Consumed by gettext tooling (`msgfmt`, QA tools) and whatever UI reads translated XKB labels.

- **Integration role**
  - Supplies localized display names for:
    - hardware models (`Generic 105-key PC`, vendor keyboards),
    - layout variants (`English (US, intl., with dead keys)`),
    - behavior options (layout switching, Caps Lock behavior, Compose key position, numeric keypad behavior, etc.).

- **Risks**
  - **Staleness risk:** file tracks a 2019 template; newer upstream strings may be missing.
  - **Terminology drift:** strong custom glossary helps consistency, but may diverge from newer upstream wording.
  - **Quality risk:** visible typos/inconsistencies in some entries suggest need for lint/review (`msgfmt --check`, spellcheck, semantic checks).

- **Study notes**
  - Compare against current POT to identify obsolete/missing entries.
  - Prioritize review of high-impact option strings (switching/modifier behaviors), where mistranslation can confuse system settings.
  - Keep glossary comments; they capture rationale valuable for future maintainers.

---

## `sources/input/xkeyboard-config/po/de.po`

- **Purpose**
  - German localization catalog for `xkeyboard-config`, covering keyboard models, layouts, variants, and XKB option descriptions.

- **Important symbols/configuration**
  - Current metadata: `Project-Id-Version: xkeyboard-config-2.46.99`, `POT-Creation-Date: 2026-02-04`, `PO-Revision-Date: 2026-02-05`.
  - Has `Plural-Forms: nplurals=2; plural=(n != 1)` and `X-Generator: Lokalize 25.12.1`.
  - References point directly to `rules/base.xml` and `rules/base.extras.xml` with line numbers, showing a modern extraction flow.
  - Very broad coverage including new options (e.g., Colemak-DH variants, Manoonchai, custom layout entry, function-key/misc options).

- **Dependencies**
  - Tight coupling to exact `msgid` text in `rules/base.xml` / `rules/base.extras.xml`.
  - Requires gettext QA/compilation in build/release workflows.

- **Integration role**
  - Primary German string source for keyboard-config UIs and tools that expose XKB choices.
  - Translates both end-user labels and technical option descriptions (modifier remaps, level selectors, security-sensitive toggles).

- **Risks**
  - **Regression risk on upstream churn:** frequent upstream option additions can leave untranslated/new entries if not regularly merged.
  - **Terminology consistency risk:** mixed phrasing appears in places (e.g., some labels remain partly English), which can reduce UX coherence.
  - **High-impact mistranslation risk:** behavior/options text is operational; subtle wording errors can mislead users about key remaps/security options.

- **Study notes**
  - This file is a good baseline for current schema coverage (2026-era options).
  - Run PO QA plus targeted review for modifier/level-switch descriptions, since those carry functional meaning.
  - For cross-locale research, use `de.po` as “current template mirror” and older locale files (like `da.po`) as drift indicators.

