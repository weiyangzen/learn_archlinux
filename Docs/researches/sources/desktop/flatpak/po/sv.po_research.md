# Research: sources/desktop/flatpak/po/sv.po

Source group: `group-009699-44f624396111`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/flatpak/po/sv.po`

- **Purpose**
  - Swedish (`sv`) gettext catalog for Flatpak CLI/core messages.
  - Localizes user-facing text across command help, prompts, warnings, errors, policy dialogs, and transaction progress.
  - Acts as a language-pack input for build/release i18n, not runtime logic.

- **Important symbols/configuration**
  - Header metadata: `Project-Id-Version: flatpak main`, language `sv`, charset `UTF-8`, generator `Poedit 3.8`.
  - Plural rule: `Plural-Forms: nplurals=2; plural=(n != 1);` (critical for `%d`/count messages).
  - Source mapping via `#:` comments ties each `msgid` to concrete C sources (`app/*`, `common/*`, `portal/*`, `system-helper/*`, `oci-authenticator/*`).
  - Contains `#, fuzzy` entries (e.g., some `app/flatpak-builtins-run.c` strings), translator TODO notes, and obsolete entries (`#~`) at end.

- **Dependencies**
  - GNU gettext toolchain (`xgettext/msgmerge/msgfmt`) and PO editors.
  - Flatpak upstream POT template; this file must stay synchronized with extracted `msgid`s.
  - Strong coupling to option names/placeholders (`%s`, `%d`, `--flags`, `KEY=VALUE`, `FD`, etc.), which must remain structurally exact.

- **Integration role**
  - Loaded when Flatpak runs under Swedish locale; affects CLI UX, error comprehension, and policy/auth prompts.
  - Covers nearly full command surface: install/update/uninstall, remotes, repo maintenance, sandbox/run, permissions, history, OCI, and portal flows.
  - Also localizes security/polkit policy strings, influencing privileged operation dialogs.

- **Risks**
  - **Staleness risk:** `POT-Creation-Date` (`2026-04-29`) is newer than `PO-Revision-Date` (`2026-02-23`), suggesting template updates may be pending merge.
  - **Fuzzy/unfinished risk:** fuzzy entries can ship less accurate text if not reviewed.
  - **Format-string risk:** any mismatch in placeholders/order can break runtime formatting or produce confusing output.
  - **Terminology consistency risk:** mixed terms for runtime/app/ref/sandbox/auth can reduce clarity across commands.
  - **Translator-note debt:** inline “TODO/how translated?” comments indicate unresolved wording decisions.

- **Study notes**
  - Prioritize QA on `#, fuzzy`, TODO-commented entries, and security-sensitive/prompt strings.
  - Validate with `msgfmt --check --check-format` and a Swedish-locale CLI smoke run.
  - Review high-frequency workflows first (`install`, `update`, `run`, `remote-*`, `transaction` messages).
  - Check consistency for key technical tokens that should remain literal (`--options`, refs, IDs, URLs, `FD`, `PATH`, format placeholders).

