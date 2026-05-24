## CHUNK Notes: `sources/base-system/networkmanager/po/sl.po` (partial view, bytes 524288–662602)

- **Purpose**
  - This chunk is part of NetworkManager’s Slovenian gettext catalog (`sl.po`) and localizes user-facing text for `nmcli` and `nmtui`.
  - It mainly covers command help/usage blocks, interactive editor prompts, status labels, warnings, and error messages.

- **Important symbols / configuration**
  - Core gettext entries: `msgid` (source English) and `msgstr` (Slovenian translation).
  - Source mappings (`#:`) point to many call sites, especially `src/nmcli/connections.c`, `devices.c`, `general.c`, `nmcli.c`, and multiple `src/nmtui/*` files.
  - Includes pluralized entries with `msgid_plural` and indexed `msgstr[0..3]` forms.
  - Heavy use of format tokens and positional placeholders: `%s`, `%d`, `%u`, `%lld`, `%1$s`, `%2$s`, `%3$u`.
  - Contains command grammar/help text where literal command tokens appear (`nmcli`, `goto`, `set`, `save`, `help`, `--`, option names).

- **Dependencies**
  - GNU gettext/i18n pipeline (`po` catalogs compiled to `mo` files).
  - Runtime locale selection in NetworkManager/nmcli/nmtui.
  - Tight coupling to upstream source strings in referenced C files; source-string changes require translation sync.

- **Integration role**
  - Provides Slovenian UX for both non-interactive CLI output and interactive text UI flows.
  - Localizes full lifecycle operations: connection add/modify/delete/activate, device operations, Wi-Fi workflows, logging/reload/radio controls, and editor menus.
  - Supports domain consistency across `nmcli` and `nmtui` by reusing translated networking terminology.

- **Risks**
  - Placeholder integrity risk: any mismatch/reordering error in `%` tokens can cause runtime formatting issues.
  - Command-token translation risk: accidentally translating literals/options can mislead users in interactive help.
  - Source drift risk: large help blocks are brittle; upstream changes can leave stale or partially incorrect translations.
  - Quality consistency risk: this chunk shows some likely typos/inconsistencies in translated help text; not fatal to execution but harmful to usability.

- **Study notes**
  - For review, prioritize entries with positional placeholders and plural forms first.
  - Verify that untranslated command literals and option names remain exact where required.
  - Compare long usage/help blocks against current `msgid` for drift after upstream NetworkManager updates.
  - If doing QA, run `msgfmt --check-format` and interactive smoke tests under `LANG=sl_*` for `nmcli`/`nmtui`.
