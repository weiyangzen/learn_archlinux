# Research: sources/desktop/gnome-shell/po/pt.po

Source group: `group-010286-eb6981182c62`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/gnome-shell/po/pl.po`
- **Purpose:** Polish gettext catalog for GNOME Shell and related subprojects (`extensions-app`, `extensions-tool`, `gvc`). It localizes UI, notifications, auth prompts, settings schema descriptions, CLI help, and error messages.
- **Important symbols/configuration:**  
  - Header metadata (`POT-Creation-Date: 2026-02-24`, `PO-Revision-Date: 2026-03-27`, `Language: pl`).  
  - `Plural-Forms: nplurals=3; ...` (critical for Polish inflection).  
  - Mixed format flags: `javascript-format`, `c-format`, `no-c-format`.  
  - `msgctxt` usage disambiguates same English text by UI context (`search-result`, `title`, `button`, etc.).  
  - Obsolete strings kept as `#~` for history.
- **Dependencies:** GNU gettext toolchain; GNOME Shell JS/C sources; GSettings schema XML; desktop/metainfo/UI files; D-Bus/UI modules that consume these strings.
- **Integration role:** Acts as the language layer across core shell UX and extension management flows, including login/session control, quick settings, screenshot/screencast, networking, accessibility, and extension CLI/app surfaces.
- **Risks:**  
  - Placeholder integrity risk (`%s`, `%d`, `%H:%M`) across many runtime-formatted strings.  
  - Context-sensitive mistranslation risk in security/power/auth dialogs.  
  - Plural-form mistakes can produce grammatically wrong or misleading notifications.  
  - Terminology drift across shell vs extensions subprojects.
- **Study notes:** High-value audit targets are auth/session dialogs, destructive actions (power off/restart/force stop), and extension lifecycle text. Verify plural branches and placeholder parity before merges.

## `sources/desktop/gnome-shell/po/pt.po`
- **Purpose:** Portuguese (`pt_PT`) gettext catalog for the same GNOME Shell + subproject surfaces, covering shell UI, system actions, dialogs, extension app/tool, and status modules.
- **Important symbols/configuration:**  
  - Header metadata (`POT-Creation-Date: 2026-02-24`, `PO-Revision-Date: 2026-02-28`, `Language: pt`, `X-Language: pt_PT`).  
  - `Plural-Forms: nplurals=2; plural=(n != 1);`.  
  - Extensive `msgctxt`, plural pairs, and format flags (`javascript-format`, `c-format`, `no-c-format`).  
  - Contains many `#~` obsolete entries (useful for translation history/regression checks).
- **Dependencies:** Same gettext/GNOME inputs as `pl.po`; tightly coupled to referenced source paths in JS, C, XML schemas, UI definitions, and extension tooling.
- **Integration role:** Provides pt_PT UX text across runtime shell behavior and developer/user extension workflows, including command help and error outputs in `extensions-tool`.
- **Risks:**  
  - Formatting-token mismatch risk in translated runtime strings.  
  - Terminology consistency risk (`palavra-passe`/`password`, action verbs, menu labels).  
  - Visible quality issues likely present (e.g., typo-like `"pasta peaaoal"`; potential semantic mismatch where “brightness down on current monitor” is translated as increasing brightness).  
  - Legacy/obsolete strings can confuse maintenance if reused accidentally.
- **Study notes:** Prioritize QA on security/auth prompts, networking credentials, and command-line help text. Run automated `msgfmt --check` plus targeted linguistic review for high-impact dialogs and known suspicious entries.

