# Research: sources/desktop/qtbase/src/3rdparty/emoji-segmenter/emoji_presentation_scanner.c

Source group: `group-013893-33be72a24a5c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/src/3rdparty/emoji-segmenter/CONTRIBUTING.md`
- **Purpose:** Upstream contribution policy for `emoji-segmenter`.
- **Important symbols/configuration:** Requires Google CLA via `cla.developers.google.com`; all changes go through GitHub PR review; references Google Open Source Community Guidelines.
- **Dependencies:** Process dependency on GitHub PR workflow and CLA system, not code dependencies.
- **Integration role:** Governance doc for vendored third-party code maintenance in Qt.
- **Risks:** External contributors without CLA cannot land changes; Qt-side patch carry may be needed if upstream contribution path is blocked.
- **Study notes:** Useful when deciding whether to upstream Qt fixes vs. maintain downstream patches.

## `sources/desktop/qtbase/src/3rdparty/emoji-segmenter/NEWS`
- **Purpose:** Release delta log up to version `0.4.0`.
- **Important symbols/configuration:** Notes changes affecting behavior: VS15/VS16 segmentation (`0.3.0`), `has_vs` handling for keycap sequences and size tooling (`0.4.0`), Ragel mode `-F1` (`0.2.0`).
- **Dependencies:** Implies reliance on Ragel codegen characteristics and Unicode emoji variation selector handling.
- **Integration role:** Quick compatibility signal for Qt upgrade impact.
- **Risks:** Changelog is terse and has minor typos; does not provide migration details/tests.
- **Study notes:** `0.3.0` and `0.4.0` entries are most relevant for rendering correctness regressions.

## `sources/desktop/qtbase/src/3rdparty/emoji-segmenter/README.md`
- **Purpose:** Defines project scope, scanner API contract, category mapping model, and build/update workflow.
- **Important symbols/configuration:** Core API `scan_emoji_presentation(p, pe, is_emoji, has_vs)`; caller-provided `emoji_text_iter_t`; category mapping to Ragel classes (`EMOJI`, `VS15`, `VS16`, `ZWJ`, `KEYCAP_BASE`, etc.); unknown category treated as “any”.
- **Dependencies:** Ragel required to regenerate C outputs; runtime dependency on caller’s Unicode property classifier (example from Chromium).
- **Integration role:** Primary technical spec for embedding scanner into Qt text/emoji pipeline.
- **Risks:** Correctness depends heavily on caller’s category mapping fidelity; stale generated C if grammar changes but regeneration is skipped.
- **Study notes:** This file is the best reference for expected tokenizer semantics and adapter design.

## `sources/desktop/qtbase/src/3rdparty/emoji-segmenter/REUSE.toml`
- **Purpose:** Repo-wide SPDX licensing annotation.
- **Important symbols/configuration:** `version = 1`; `path = ["**"]`; license `Apache-2.0`; copyright `Copyright 2019 Google LLC`.
- **Dependencies:** REUSE/SPDX tooling ecosystem.
- **Integration role:** Compliance metadata supporting Qt third-party license tracking.
- **Risks:** Blanket annotation may hide per-file exceptions if any appear later.
- **Study notes:** Confirms uniform licensing assumptions unless overridden elsewhere.

## `sources/desktop/qtbase/src/3rdparty/emoji-segmenter/emoji_presentation_scanner.c`
- **Purpose:** Generated DFA scanner implementation (from Ragel) for emoji/text-presentation token segmentation.
- **Important symbols/configuration:**  
  - Linkage macro: `EMOJI_LINKAGE` defaults to `static`.  
  - Entry point: `scan_emoji_presentation(...)`.  
  - Ragel-generated transition/action tables: `_emoji_presentation_*`.  
  - Outputs: `*is_emoji`, `*has_vs`; returns iterator to token end.
- **Dependencies:** `stdbool.h`; caller must provide compatible `emoji_text_iter_t` and category stream values expected by generated machine.
- **Integration role:** Core low-level parser used by higher text rendering/shaping logic to choose emoji vs text presentation runs.
- **Risks:** Generated-table code is hard to audit/modify manually; subtle bugs likely if category encoding mismatches caller mapping; fallback “should not be reached” path indicates undefined/unsupported input-state combinations should be treated cautiously.
- **Study notes:** Behavior is action-driven (immediate return on recognized token), with specific branches for VS-containing vs non-VS tokens; best debug path is through Ragel source, not this generated C.

## `sources/desktop/qtbase/src/3rdparty/emoji-segmenter/qt_attribution.json`
- **Purpose:** Qt third-party attribution and supply-chain metadata for this vendored component.
- **Important symbols/configuration:** `Id`, `Version: 0.4.0`, homepage/download URLs, `LicenseId: Apache-2.0`, `QDocModule: qtgui`, `QtUsage` includes `-emojisegmenter` option, `SecurityCritical: true`.
- **Dependencies:** Qt attribution/compliance pipeline and build/config feature exposure.
- **Integration role:** Connects source import to QtGui usage, licensing, and security classification.
- **Risks:** `SecurityCritical: true` raises maintenance/audit expectations; version pin implies potential drift from upstream fixes.
- **Study notes:** Treat as authoritative for Qt packaging/compliance context and feature toggling reference.

