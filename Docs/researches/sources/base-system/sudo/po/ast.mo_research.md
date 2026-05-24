# Research: sources/base-system/sudo/po/ast.mo

Source group: `group-008383-5960844e0653`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/sudo/po/README`
- **Purpose:** Defines translation governance for sudo NLS: contributions should go through the Translation Project, not direct `po` patches.
- **Important config/symbols:** Declares two gettext domains: `sudo` (frontend/utilities) and `sudoers` (policy/I/O plugins + `visudo`/`sudoreplay`).
- **Dependencies:** Translation Project process and team membership workflow.
- **Integration role:** Process contract for how locale files in `po/` are maintained and synchronized upstream.
- **Risks:** Bypassing this process can create duplicate/inconsistent translations and divergence from upstream teams.
- **Study notes:** Use this file as policy baseline before modifying any locale file in this directory.

---

### `sources/base-system/sudo/po/ast.mo`
- **Purpose:** Compiled gettext catalog (`.mo`) for Asturian (`Language: ast`) used at runtime.
- **Important config/symbols:** Embedded metadata shows `Project-Id-Version: sudo 1.8.26b1`, plural rule `nplurals=2; plural=n != 1;`, and many runtime msgids from `src/*`/`lib/*`.
- **Dependencies:** Generated from a matching `.po` (here `ast.po`) via gettext tooling (`msgfmt`).
- **Integration role:** Runtime localization artifact loaded by sudo for Asturian UI/error output.
- **Risks:** Binary format is hard to review in diffs; stale version (1.8-era) likely misses newer sudo 1.9+ strings.
- **Study notes:** Validate by regenerating from `ast.po` and checking msgid coverage against current POT.

---

### `sources/base-system/sudo/po/ast.po`
- **Purpose:** Source translation catalog for Asturian.
- **Important config/symbols:** Header shows `POT-Creation-Date: 2018-10-29`, `PO-Revision-Date: 2018-11-08`, `Plural-Forms: nplurals=2; plural=n != 1;`. Contains `#, c-format` entries with strict placeholder requirements.
- **Dependencies:** References many sudo C sources (`src/*.c`, `lib/util/*.c`) for msg origins; compiled into `ast.mo`.
- **Integration role:** Editable translation source for Asturian runtime messages.
- **Risks:** Old POT baseline (1.8.26b1) means incomplete coverage for newer sudo features; placeholder mismatches can break formatting at runtime.
- **Study notes:** Prioritize merge/update against latest POT before editing wording.

---

### `sources/base-system/sudo/po/ca.mo`
- **Purpose:** Compiled Catalan runtime catalog.
- **Important config/symbols:** Metadata indicates `sudo 1.9.16b1`, newer message set includes approval/audit/intercept/AppArmor/no_new_privileges strings.
- **Dependencies:** Built from `ca.po` with gettext.
- **Integration role:** Runtime localization for Catalan users; broader coverage than 1.8-era locales.
- **Risks:** As binary, hard to audit directly; must trust source `.po` + build reproducibility.
- **Study notes:** Good reference for modern msgid coverage in this repo subset.

---

### `sources/base-system/sudo/po/ca.po`
- **Purpose:** Catalan translation source for a modern sudo baseline.
- **Important config/symbols:** `Project-Id-Version: sudo 1.9.16b1`, `POT-Creation-Date: 2024-06-08`, includes new plugin architecture strings (`approval plugin`, `audit plugin`, `intercept`, `seccomp`, `AppArmor`), and obsolete entries marked `#~`.
- **Dependencies:** Strong coupling to evolving source locations in `src/` and `lib/util/`; compiled to `ca.mo`.
- **Integration role:** Maintains Catalan parity with current sudo feature set.
- **Risks:** Some visible translation typos/inconsistencies; obsolete entries can hide drift; frequent source line churn in comments complicates patch review.
- **Study notes:** Use as current-epoch template when modernizing older locale files (`ast`, `da`).

---

### `sources/base-system/sudo/po/cs.mo`
- **Purpose:** Compiled Czech runtime catalog.
- **Important config/symbols:** Metadata shows `sudo 1.9.18b1`, includes very recent message additions (e.g., warning about `-R` deprecation and dual terminal password prompts).
- **Dependencies:** Generated from `cs.po`.
- **Integration role:** Runtime Czech localization with near-latest upstream message coverage.
- **Risks:** Binary-only review limitations; any mismatch with `.po` generation step is non-obvious.
- **Study notes:** Likely best locale here for checking newest msgid inventory.

---

### `sources/base-system/sudo/po/cs.po`
- **Purpose:** Czech translation source with latest baseline in this group.
- **Important config/symbols:** `Project-Id-Version: sudo 1.9.18b1`, `POT-Creation-Date: 2025-10-05`, rich coverage of intercept, plugin, SELinux/AppArmor, seccomp, and deprecation notices.
- **Dependencies:** Extensive references to current source tree; compiled to `cs.mo`.
- **Integration role:** High-fidelity locale likely aligned with latest upstream sudo APIs/messages.
- **Risks:** Large file with many `c-format` entries raises placeholder integrity risk; many obsolete `#~` entries add maintenance noise.
- **Study notes:** Useful anchor for cross-locale diffing to identify missing modern strings elsewhere.

---

### `sources/base-system/sudo/po/da.mo`
- **Purpose:** Compiled Danish runtime catalog.
- **Important config/symbols:** Metadata indicates `sudo 1.8.26b1`; message set aligns with older sudo architecture (pre newer intercept/approval/audit expansions).
- **Dependencies:** Generated from `da.po`.
- **Integration role:** Runtime Danish localization artifact.
- **Risks:** Stale catalog relative to newer locales (`ca`, `cs`); may fall back to English for newer msgids.
- **Study notes:** Treat as legacy baseline needing POT refresh.

---

### `sources/base-system/sudo/po/da.po`
- **Purpose:** Danish translation source (legacy generation).
- **Important config/symbols:** `POT-Creation-Date: 2018-10-29`, `PO-Revision-Date: 2019-03-08`; translator notes included; one obsolete entry (`#~`) visible.
- **Dependencies:** Maps to old source message set; compiles to `da.mo`.
- **Integration role:** Maintains Danish strings for older sudo msgids.
- **Risks:** Age-driven drift from current sudo; terminology consistency issues possible over time; `c-format` placeholder safety remains critical.
- **Study notes:** Update path should be: rebase on current POT, merge existing translations, then regenerate `.mo` and run format-placeholder checks across entries.

