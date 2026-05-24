# Research: sources/desktop/qtbase/tests/auto/gui/image/qicon/icons/themeparent/icon-theme.cache

Source group: `group-016132-11fe4bfb54a4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/auto/gui/image/qicon/icons/themeparent/icon-theme.cache`

- **Purpose**
  - Binary cache file for icon-theme lookup in the `qicon` autotest fixture.
  - Exists to speed or stabilize icon discovery behavior when tests exercise theme loading.

- **Important symbols / configuration visible in chunk**
  - Embedded icon names: `address-book-new`, `appointment-new`.
  - Embedded themed subdirs: `16x16/actions`, `22x22/actions`, `32x32/actions`, `scalable/actions`.
  - Binary header/offset tables are present but not human-readable in this view.

- **Dependencies**
  - Consumed by icon-theme loaders that understand freedesktop-style `icon-theme.cache` (Qt’s theme resolution path in this test area).
  - Semantically tied to the directory structure and `index.theme` content.

- **Integration role**
  - Test data artifact under `tests/auto/gui/image/qicon`, likely paired with real icon files and `index.theme` to validate lookup precedence and cache-aware resolution.

- **Risks**
  - **Staleness risk:** cache can diverge from actual files or `index.theme`.
  - **Portability/debuggability:** binary format is opaque in code review; mismatches are hard to diagnose without regeneration tooling.

- **Study notes**
  - Treat as generated fixture data unless tests explicitly validate cache parsing.
  - When icon set changes, verify whether cache regeneration is required to keep tests deterministic.

---

## FILE: `sources/desktop/qtbase/tests/auto/gui/image/qicon/icons/themeparent/index.theme`

- **Purpose**
  - Freedesktop icon theme manifest for the `themeparent` test theme (`[Icon Theme]`, `_Name=Test`).
  - Defines theme metadata and a large matrix of fixed/scalable icon directories used by QIcon tests.

- **Important symbols / configuration**
  - `[Icon Theme]`:
    - `Example=x-directory-normal`
    - KDE-specific keys (`DisplayDepth`, `LinkOverlay`, `DesktopSizes`, etc.) included in fixture.
    - `Directories=` enumerates all size/context buckets.
  - Per-directory sections:
    - Fixed buckets (`16x16`…`128x128`) with `Type=Fixed`, `Size=<n>`, and context (`Actions`, `Applications`, etc.).
    - Scalable buckets with `Type=Scalable`, `Size=48`, `MinSize=32`, `MaxSize=256`.
  - Notable detail: `[scalable/emotes]` uses `Minsize=32` (lowercase `s`) unlike other sections (`MinSize`).

- **Dependencies**
  - Parsed by Qt icon theme code in `qicon` tests.
  - Depends on matching on-disk directory tree and icon files under listed directories.
  - Potentially co-used with `icon-theme.cache` for lookup behavior.

- **Integration role**
  - Core fixture driving theme resolution scenarios (size matching, context selection, fixed vs scalable fallback) in Qt GUI image/icon autotests.

- **Risks**
  - **Fixture drift:** huge `Directories` list can get out of sync with real test assets.
  - **Parser-sensitivity edge case:** `Minsize` typo/case-variant may be intentional coverage or accidental inconsistency; behavior depends on parser key handling.
  - KDE-only fields may be ignored by some consumers, so tests must avoid assuming cross-implementation use of those keys.

- **Study notes**
  - Compare this manifest against actual folder contents when diagnosing icon lookup failures.
  - Validate whether tests rely on strict freedesktop key casing or tolerant parsing for the `Minsize` entry.

