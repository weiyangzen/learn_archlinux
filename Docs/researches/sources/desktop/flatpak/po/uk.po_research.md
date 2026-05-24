# Research: sources/desktop/flatpak/po/uk.po

Source group: `group-009701-9cc1d453157e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/flatpak/po/uk.po`

**Purpose**
- Ukrainian gettext catalog for Flatpak user-facing strings across CLI, runtime/build flows, remote/repo management, portal prompts, and policy/auth messages.
- Maps `msgid` (source English) to `msgstr` (Ukrainian) for localized runtime output.

**Important symbols / configuration**
- Header metadata is key:
  - `Project-Id-Version: flatpak master`
  - `POT-Creation-Date: 2026-04-29`
  - `PO-Revision-Date: 2022-07-24` (stale vs current template)
  - `Language: uk`
  - `Plural-Forms: nplurals=4; ...` (Ukrainian plural logic)
- Uses gettext flags like `#, c-format` (format-string safety) and `#, fuzzy` (needs review).
- Contains active entries plus obsolete history entries (`#~ msgid/...`).

**Dependencies**
- GNU gettext toolchain (`xgettext`, `msgmerge`, `msgfmt`) and locale loading at runtime.
- String source references span many modules: `app/*`, `common/*`, `portal/*`, `system-helper/*`, `oci-authenticator/*`.
- Depends on placeholder/format compatibility with C code (`%s`, `%d`, `%u`, etc.).

**Integration role**
- Central localization layer for Flatpak UX in Ukrainian, including:
  - command help/options,
  - warnings/errors,
  - transactional install/update/uninstall output,
  - authentication/policy prompts.
- Impacts both terminal UX and security-sensitive confirmations.

**Risks**
- Translation drift: template is 2026, translation revision is 2022; likely missing/aged terminology.
- Multiple `fuzzy` and some empty `msgstr` entries indicate incomplete or uncertain translations.
- Format-string mismatch risk in `c-format` messages can cause runtime formatting issues.
- Terminology consistency risk (`ref`, `remote`, `runtime`, `commit`, `collection ID`) across many subsystems.

**Study notes**
- Prioritize review of `fuzzy` and blank translations, especially new OCI/USB/auth/policy strings.
- Validate with strict checks (`msgfmt --check --check-format`) before release.
- Re-run merge with latest POT and re-review high-impact prompts (auth, uninstall, policy, parental controls).

