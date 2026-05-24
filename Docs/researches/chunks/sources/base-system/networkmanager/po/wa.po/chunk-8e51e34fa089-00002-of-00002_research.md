## `sources/base-system/networkmanager/po/wa.po` (chunk `00002-of-00002`)

- **Purpose**
  - Walloon (`wa`) gettext catalog for NetworkManager user-facing text.
  - This chunk is dominated by `nmcli`, `nm-online`, and `nmtui` strings plus embedded property descriptions pulled from `src/libnmc-setting/settings-docs.h.in`.

- **Important symbols / configuration**
  - `msgid` / `msgstr`: source English vs Walloon translation payload.
  - `#:` references map each string to C sources (`src/nmcli/*.c`, `src/nmtui/*.c`, `src/libnmc-setting/settings-docs.h.in`), useful for impact tracing.
  - `#, fuzzy`: translation marked uncertain/outdated; should be reviewed before release-quality locale.
  - `msgid_plural` / `msgstr[0|1]`: pluralization entries present.
  - `msgctxt`: context-qualified strings (e.g., Wi-Fi labels).
  - `#~`: obsolete/deprecated translation entries retained for history.

- **Dependencies**
  - GNU gettext toolchain (`xgettext/msgmerge/msgfmt`) and runtime locale loading.
  - Tight coupling to NetworkManager CLI/TUI source strings; any source string churn invalidates translations and increases fuzzy/empty entries.
  - Includes many protocol/setting constants in docs text (WireGuard, Wi‑Fi security, WEP/WPA/PMF/FILS, routing flags), so translator accuracy depends on networking domain terminology.

- **Integration role**
  - Feeds localized output for:
    - `nmcli` command help, errors, prompts, status labels.
    - `nmtui` forms/menus/buttons and connection editor text.
    - Property documentation surfaced via libnmc setting descriptions.
  - If untranslated, runtime typically falls back to English, affecting UX consistency but not core network behavior.

- **Risks observed in this chunk**
  - Many `msgstr ""` entries indicate untranslated strings; coverage appears incomplete for this region.
  - Numerous `fuzzy` entries suggest stale mappings and possible semantic drift.
  - Large CLI help blocks are high-risk for mistranslation because parameter names/keywords must remain exact.
  - Source comments warn some output is script-parsed (especially with `LANG=C`); localization should avoid altering command literals or placeholders in translated text.

- **Study notes**
  - Prioritize high-frequency operational strings first: activation/deactivation errors, argument-validation failures, device/connection lookup failures.
  - Review all `fuzzy` entries touching security/networking semantics (WPA/WEP/PMF/FILS/WireGuard).
  - Validate formatting placeholders (`%s`, `%d`, `%u`, `%zd`) and plural forms with `msgfmt --check`.
  - Smoke-test with `LANG=wa` for `nmcli connection`, `nmcli device wifi`, and `nmtui` flows to catch broken prompts/wrapped help text.
