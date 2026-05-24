# Research: sources/multimedia/pipewire/po/meson.build

Source group: `group-025541-975f0cc6fe58`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/pipewire/po/ka.po`
- **Purpose:** Georgian (`ka`) gettext catalog for PipeWire UI/CLI/device-profile strings.
- **Important symbols/config:** Header shows `POT-Creation-Date: 2023-08-07`, `Plural-Forms: nplurals=2; plural=(n != 1);`; many `c-format` entries and pluralized ALSA warnings.
- **Dependencies:** GNU gettext runtime/tooling; strings originate from `src/daemon`, `src/tools`, `spa/plugins/alsa/acp`, `spa/plugins/bluez5`, Pulse modules.
- **Integration role:** Localizes daemon help, `pw-cat`/`pw-cli`, ALSA profile labels, Bluetooth roles (A2DP/BAP/HFP), and diagnostic warnings.
- **Risks:** Mixed terminology/transliteration consistency, potential translation quality issues in technical terms, and possible drift as upstream adds new msgids.
- **Study notes:** Compare against newer catalogs (e.g., `kk.po`) for missing post-2023 strings and feature coverage.

### `sources/multimedia/pipewire/po/kk.po`
- **Purpose:** Kazakh (`kk`) translation catalog, notably modern and actively maintained.
- **Important symbols/config:** `POT-Creation-Date: 2026-03-09`, `PO-Revision-Date: 2026-03-17`, `Poedit 3.9`; includes new `pw-cat` capabilities (layout/container/format listing, `--raw`, MIDI force, sample-count) and ASHA/BAP Bluetooth strings.
- **Dependencies:** Same gettext + PipeWire module sources; tightly coupled to newer `pw-cat`, BlueZ, ALSA ACP code paths.
- **Integration role:** High-coverage localization for current CLI and device profile UX.
- **Risks:** Despite freshness, line-wrap splits and long-format strings can be fragile in future msgmerge updates.
- **Study notes:** Use this file as a reference baseline for newer msgids missing in older locales.

### `sources/multimedia/pipewire/po/kn.po`
- **Purpose:** Kannada (`kn`) locale file, largely legacy.
- **Important symbols/config:** Very old revision (`2012`) with `POT-Creation-Date: 2021-04-18`; many empty `msgstr` and many `#, fuzzy` markers.
- **Dependencies:** gettext + historical PipeWire string set (still references `src/examples/media-session/...`).
- **Integration role:** Partial localization; many runtime strings likely fall back to English.
- **Risks:** High untranslated/fuzzy volume, stale phrasing, and feature gaps for newer PipeWire/BlueZ options.
- **Study notes:** Prioritize clearing fuzzy entries, filling blank daemon/tool/Bluetooth strings, then rebase to latest POT.

### `sources/multimedia/pipewire/po/ko.po`
- **Purpose:** Korean (`ko`) translation catalog with substantial but aging coverage.
- **Important symbols/config:** Old metadata (`PO-Revision-Date: 2018-06-21`, POT 2021); multiple fuzzy entries and many empty high-level CLI/Bluetooth profile strings.
- **Dependencies:** gettext; older source tree references including media-session-era paths.
- **Integration role:** Localizes many ALSA profile labels/warnings, but leaves major command help and some Bluetooth descriptors untranslated.
- **Risks:** Outdated terminology and inconsistent completion level across subsystems.
- **Study notes:** Audit empty `msgstr` first (`pipewire`, `pw-cat`, `pw-cli`, BlueZ fidelity modes), then resolve fuzzy items.

### `sources/multimedia/pipewire/po/lt.po`
- **Purpose:** Lithuanian (`lt`) locale file.
- **Important symbols/config:** `PO-Revision-Date: 2019-09-01`, POT 2021; plural rule with 3 forms is correctly defined for Lithuanian.
- **Dependencies:** gettext + ALSA/BlueZ/PipeWire string sources.
- **Integration role:** Good ALSA/profile coverage, but top-level daemon/tool help and several Bluetooth strings remain untranslated.
- **Risks:** Partial translation state and stale source alignment.
- **Study notes:** Update against current POT and complete empty entries to reduce English fallback.

### `sources/multimedia/pipewire/po/meson.build`
- **Purpose:** Build-system hook for i18n processing in `po/`.
- **Important symbols/config:** `i18n.gettext(meson.project_name(), preset: 'glib', args: ['--msgid-bugs-address=...','--width=90'])`; defines `po_dir`.
- **Dependencies:** Meson `i18n` module + gettext tooling in build environment.
- **Integration role:** Controls POT/PO extraction behavior and formatting; bug-report address is embedded in catalogs.
- **Risks:** Hardcoded bug URL and wrapping width can diverge from project policy if upstream moves endpoints/format standards.
- **Study notes:** Verify this matches upstream root `meson.build` i18n expectations and any CI localization checks.

### `sources/multimedia/pipewire/po/ml.po`
- **Purpose:** Malayalam (`ml`) translation catalog, mostly legacy.
- **Important symbols/config:** Revision from 2012; many empty and fuzzy entries; header `Language:` is empty.
- **Dependencies:** gettext and older PipeWire msgids.
- **Integration role:** Provides partial ALSA label localization; major CLI/help and Bluetooth strings largely unresolved.
- **Risks:** Invalid/incomplete metadata (`Language` blank), stale translations, high fallback-to-English behavior.
- **Study notes:** Fix header metadata first, then perform systematic fuzzy cleanup and msgid refresh.

### `sources/multimedia/pipewire/po/mr.po`
- **Purpose:** Marathi (`mr`) locale file with old baseline.
- **Important symbols/config:** Revision date 2012; many empty/fuzzy entries; plural form configured for 2 forms.
- **Dependencies:** gettext + legacy PipeWire source references.
- **Integration role:** Partial ALSA/device-term coverage; poor coverage of CLI and modern Bluetooth/profile strings.
- **Risks:** Aging terminology, untranslated critical UI/help text, and potential formatting issues in some translated diagnostics.
- **Study notes:** Re-sync with current POT and prioritize non-translated command help plus fuzzy cleanup.

### `sources/multimedia/pipewire/po/my.po`
- **Purpose:** Burmese (`my`) translation catalog, relatively recently edited.
- **Important symbols/config:** `PO-Revision-Date: 2025-10-02`; many entries still in English; includes `\r\n` escapes in multiple `msgstr` blocks; uses 1 plural form.
- **Dependencies:** gettext + PipeWire modules including tunnel/zeroconf/ALSA/BlueZ.
- **Integration role:** Mix of translated device/profile labels and pass-through English CLI text.
- **Risks:** CRLF-style escaped newlines may create noisy diffs/tooling inconsistencies; partial localization quality and terminology consistency.
- **Study notes:** Normalize line endings/content style, then translate remaining English `msgstr` values and validate with `msgfmt`.

### `sources/multimedia/pipewire/po/nl.po`
- **Purpose:** Dutch (`nl`) translation catalog.
- **Important symbols/config:** `PO-Revision-Date: 2020-07-11`, POT 2021; mostly translated ALSA/device strings with some blank/fuzzy spots.
- **Dependencies:** gettext + ALSA/BlueZ/daemon/tool string extraction.
- **Integration role:** Provides broad Dutch localization for profile labels and warnings; some command help remains untranslated.
- **Risks:** Partial top-level coverage and stale entries relative to newer PipeWire features.
- **Study notes:** Fill empty help text entries and resolve fuzzies (`Chat`, some warning forms) after msgmerge with latest template.

### `sources/multimedia/pipewire/po/nn.po`
- **Purpose:** Norwegian Nynorsk (`nn`) locale file with high apparent coverage.
- **Important symbols/config:** POT 2021; many translated daemon/tool/ALSA/BlueZ strings, including diagnostics and profile types.
- **Dependencies:** gettext + PipeWire core/tool/plugin sources.
- **Integration role:** Near-complete localization across CLI and device-profile paths.
- **Risks:** Some translation quality/typo issues visible in technical wording; still based on older POT.
- **Study notes:** Run linguistic QA and update to current POT to catch new msgids since 2021.

### `sources/multimedia/pipewire/po/oc.po`
- **Purpose:** Occitan (`oc`) catalog with modern coverage.
- **Important symbols/config:** `POT-Creation-Date: 2024-02-25`, `PO-Revision-Date: 2024-06-24`; includes newer BlueZ/BAP strings and monitor options.
- **Dependencies:** gettext + modern PipeWire subsystems (Pulse tunnel, zeroconf, ALSA ACP, BlueZ5).
- **Integration role:** Strong localization for current feature surface, including advanced Bluetooth profile naming.
- **Risks:** A few apparent translation typos/format oddities (e.g., malformed mode label text) could impact UX polish.
- **Study notes:** Perform targeted proofreading and format-string validation (`c-format`) before treating as gold standard.

### `sources/multimedia/pipewire/po/or.po`
- **Purpose:** Odia (`or`) translation catalog, largely unmaintained.
- **Important symbols/config:** Old revision (2012), POT 2021; many blank sections and fuzzy entries; header contains excessive empty lines.
- **Dependencies:** gettext + legacy PipeWire msgids.
- **Integration role:** Partial ALSA term localization; much of CLI/Bluetooth content likely English fallback.
- **Risks:** Very stale content, incomplete metadata hygiene, and high untranslated ratio.
- **Study notes:** Clean header formatting, update with latest POT, then prioritize translating empty/fuzzy high-visibility strings (daemon/tool help, BlueZ labels).

