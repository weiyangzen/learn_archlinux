# Research: sources/base-system/systemd/catalog/systemd.be@latin.catalog.in

Source group: `group-008413-a8fe16d1ebc6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/systemd/catalog/meson.build`
- **Purpose:** Build/install localized systemd journal catalog files from `.catalog.in` templates.
- **Important symbols/config:** `in_files` locale list; `support_url = get_option('support-url')`; `support_sed` replaces `%SUPPORT_URL%`; `custom_target(... capture: true, install: true, install_dir: catalogdir)`.
- **Dependencies/integration:** Uses `sed` and Meson `custom_target`; post-install runs `journalctl --update-catalog` (only when `DESTDIR` is empty), wiring catalogs into runtime lookup.
- **Risks/study notes:** Any missing locale in `in_files` is silently excluded from build; placeholder replacement depends on `%SUPPORT_URL%` appearing correctly in templates.

### `sources/base-system/systemd/catalog/systemd.be.catalog.in`
- **Purpose:** Belarusian (Cyrillic) translations for systemd message IDs.
- **Important symbols/config:** UUID-style message IDs, `Subject`, `Defined-By`, `%SUPPORT_URL%`, runtime placeholders like `@UNIT@`, `@JOB_RESULT@`, `@ERRNO@`.
- **Dependencies/integration:** Consumed by Meson rule above; IDs must match canonical catalog IDs used by systemd emitters.
- **Risks/study notes:** Contains obvious header typo `Sibject:` in one entry; translation drift/typos can degrade rendered diagnostics but IDs preserve functional mapping.

### `sources/base-system/systemd/catalog/systemd.be@latin.catalog.in`
- **Purpose:** Belarusian Latin-script variant of the same catalog event set.
- **Important symbols/config:** Same message ID structure and placeholder conventions as Belarusian Cyrillic file.
- **Dependencies/integration:** Parallel locale artifact generated and installed by Meson.
- **Risks/study notes:** Also has `Sibject:` typo for the syslog-forwarding entry; consistency with Cyrillic version should be audited together.

### `sources/base-system/systemd/catalog/systemd.bg.catalog.in`
- **Purpose:** Bulgarian translation; relatively extensive coverage including many newer/advanced IDs.
- **Important symbols/config:** Includes classic boot/journal/unit IDs plus extended entries (TPM, portable services, OOM, SysV compatibility, tainting, etc.).
- **Dependencies/integration:** Same templating path; relies on strict preservation of message IDs and placeholders.
- **Risks/study notes:** Large scope increases maintenance burden; some translations differ structurally from English (expected), so placeholder/token verification is the main correctness check.

### `sources/base-system/systemd/catalog/systemd.catalog.in`
- **Purpose:** Canonical English source catalog; baseline semantics for all translated catalogs.
- **Important symbols/config:** Full ID set, standardized `Subject` text, `Documentation:` links, and many runtime placeholders (`@UNIT@`, `@TAINT@`, `@PCR@`, `@WATCHDOG_DEVICE@`, etc.).
- **Dependencies/integration:** Primary reference for translators; consumed directly as default catalog when locale not matched.
- **Risks/study notes:** Appears to include broad modern coverage; any ID/text changes here should trigger translation sync review across locales.

### `sources/base-system/systemd/catalog/systemd.da.catalog.in`
- **Purpose:** Danish translation with partial ID coverage.
- **Important symbols/config:** Standard catalog fields and placeholders for core lifecycle messages.
- **Dependencies/integration:** Built/installed same as other locales; falls back to English for untranslated IDs.
- **Risks/study notes:** Contains likely string/placeholder typos (e.g., `$SEAT_ID@`, `@UNIT` missing `@` in one `Subject`), worth linting for placeholder integrity.

### `sources/base-system/systemd/catalog/systemd.de.catalog.in`
- **Purpose:** Minimal German catalog snippet (only selected messages).
- **Important symbols/config:** Two IDs present (`coredump`, `time change`) with standard metadata and `%SUPPORT_URL%`.
- **Dependencies/integration:** Works as sparse override; untranslated IDs resolve elsewhere (typically English).
- **Risks/study notes:** Very limited coverage suggests intentionally partial translation or outdated file; track completeness expectations.

### `sources/base-system/systemd/catalog/systemd.fr.catalog.in`
- **Purpose:** French translation with moderate coverage (core lifecycle + selected advanced events).
- **Important symbols/config:** Uses standard placeholders and includes documentation references for some messages.
- **Dependencies/integration:** Locale-specific overlay for shared ID set.
- **Risks/study notes:** Coverage appears smaller than English baseline; ensure missing/new IDs are acceptable for project policy.

### `sources/base-system/systemd/catalog/systemd.hr.catalog.in`
- **Purpose:** Croatian translation for common catalog events.
- **Important symbols/config:** Standard ID/placeholder schema across journal, session, seat, unit, DNSSEC, VM/container messages.
- **Dependencies/integration:** Built as localized catalog artifact.
- **Risks/study notes:** Language quality varies in places (wording/grammar), but technical risk is mainly placeholder and ID correctness.

### `sources/base-system/systemd/catalog/systemd.hu.catalog.in`
- **Purpose:** Hungarian translation covering common lifecycle and diagnostics.
- **Important symbols/config:** Standard message IDs and placeholders; references to `journald.conf(5)` and related docs.
- **Dependencies/integration:** Normal Meson templating/install path.
- **Risks/study notes:** Coverage is partial relative to English; keep parity checks focused on IDs present and placeholder formatting.

### `sources/base-system/systemd/catalog/systemd.it.catalog.in`
- **Purpose:** Italian translation with mid-to-broad coverage (includes newer IDs like truncated core, unit result states, OOM).
- **Important symbols/config:** Retains inline comments mapping English subjects; uses canonical placeholder tokens.
- **Dependencies/integration:** Locale file compiled from template; no code logic beyond text mapping.
- **Risks/study notes:** A few language/typo issues visible (e.g., “memoira”); functional risk low unless placeholders are malformed.

### `sources/base-system/systemd/catalog/systemd.ko.catalog.in`
- **Purpose:** Korean translation for common catalog events and DNSSEC diagnostics.
- **Important symbols/config:** Standard fields with Korean localized body text and shared runtime placeholders.
- **Dependencies/integration:** Same pipeline; participates in journal catalog lookup for `ko` locale.
- **Risks/study notes:** Some phrasing appears awkward but structurally intact; verify placeholders and punctuation around templated tokens.

### `sources/base-system/systemd/catalog/systemd.pl.catalog.in`
- **Purpose:** Polish translation with very broad, modern coverage (TPM, watchdog, ordering cycles, device-name issues, etc.).
- **Important symbols/config:** Extensive use of placeholders and documentation links; mirrors many newer English IDs.
- **Dependencies/integration:** Strong parity with upstream ID surface makes it a key non-English reference.
- **Risks/study notes:** Long complex entries increase chance of subtle token mistakes; this file is a good candidate for automated placeholder linting.

### `sources/base-system/systemd/catalog/systemd.pt_BR.catalog.in`
- **Purpose:** Brazilian Portuguese translation of common events.
- **Important symbols/config:** Standard IDs/placeholders across journal, session, unit, mount, VM/container flows.
- **Dependencies/integration:** Locale output generated via Meson template replacement.
- **Risks/study notes:** Contains visible textual issues and one untranslated English sentence (`The start-up result is @JOB_RESULT@.`); review for consistency and proofreading.

### `sources/base-system/systemd/catalog/systemd.ru.catalog.in`
- **Purpose:** Russian translation with comments mapping original English subjects.
- **Important symbols/config:** Covers common operational IDs plus some extended entries; standard placeholders and docs references.
- **Dependencies/integration:** Same catalog assembly path.
- **Risks/study notes:** Minor typographical issues present (e.g., “индентификатор”, “trust ahcnor” transliteration artifact), but mapping remains readable.

### `sources/base-system/systemd/catalog/systemd.sr.catalog.in`
- **Purpose:** Serbian translation (Cyrillic) for common journal/unit/session/DNSSEC messages.
- **Important symbols/config:** Canonical ID structure and placeholder usage.
- **Dependencies/integration:** Locale-specific catalog built/installed through shared Meson logic.
- **Risks/study notes:** Partial coverage versus English; some wording is colloquial, but core technical binding is ID/token based.

### `sources/base-system/systemd/catalog/systemd.zh_CN.catalog.in`
- **Purpose:** Simplified Chinese translation of core catalog messages.
- **Important symbols/config:** Standard IDs/placeholders and key manpage references.
- **Dependencies/integration:** Built as `zh_CN` catalog artifact and used by journal message presentation.
- **Risks/study notes:** Time unit wording may diverge from English in startup-duration lines (text says milliseconds while source placeholders are microseconds); worth consistency check.

### `sources/base-system/systemd/catalog/systemd.zh_TW.catalog.in`
- **Purpose:** Traditional Chinese translation of core messages.
- **Important symbols/config:** Same field and placeholder conventions as other locales.
- **Dependencies/integration:** Parallel locale install target for `zh_TW`.
- **Risks/study notes:** Contains minor wording/typo artifacts in prose, but structure appears compatible; placeholder validation remains the key technical check.

**Cross-file study takeaway:** this group is a localization surface, not executable logic. Highest-value validation is automated linting for (1) message ID parity with `systemd.catalog.in`, (2) placeholder token integrity, (3) malformed headers (`Subject` typos), and (4) locale coverage drift.

