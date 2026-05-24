# Research: sources/desktop/qtbase/src/3rdparty/md4c/qt_attribution.json

Source group: `group-014015-7bb46cf6e0fe`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/src/3rdparty/md4c/LICENSE.md`
- **Purpose:** Declares MD4C is distributed under MIT.
- **Important symbols/config:** Standard MIT grant + warranty disclaimer; requires preserving copyright + license notice.
- **Dependencies:** None (legal metadata only).
- **Integration role:** Governs redistribution/compliance for the vendored MD4C code in Qt.
- **Risks:** Compliance risk if notice is omitted in binary/source redistribution.
- **Study notes:** Cross-check with `qt_attribution.json` and `REUSE.toml` for consistent license metadata.

### FILE: `sources/desktop/qtbase/src/3rdparty/md4c/REUSE.toml`
- **Purpose:** REUSE/SPDX annotation for the md4c subtree.
- **Important symbols/config:** `version = 1`; global annotation on `["**"]`; `SPDX-License-Identifier = "MIT"`; copyright attribution.
- **Dependencies:** REUSE tooling / SPDX-aware scanners.
- **Integration role:** Makes automated license auditing deterministic across all files in this directory.
- **Risks:** If new files are added outside this pattern or copied elsewhere without equivalent tags, audits may fail.
- **Study notes:** Verify this aligns with Qt’s broader compliance pipeline.

### FILE: `sources/desktop/qtbase/src/3rdparty/md4c/md4c.c`
- **Purpose:** Core MD4C parser implementation: Markdown-to-event parser (`md_parse`) with block/inline analysis and callback-driven rendering.
- **Important symbols/config:**
- `MD_CTX`: central parse state (input, buffers, marks, block/container stacks, ref-def table, parser callbacks).
- Compile-time charset modes: `MD4C_USE_UTF8` default, optional `MD4C_USE_UTF16`, ASCII fallback.
- Safety/perf limits: `CODESPAN_MARK_MAXLEN=32`, `TABLE_MAXCOLCOUNT=128`.
- Parser feature flags consumed from `MD_PARSER.flags` (tables, strikethrough, permissive autolinks, task lists, LaTeX math, wikilinks, underline, HTML disabling, whitespace collapse, etc.).
- Event macros wrapping callbacks: `MD_ENTER_BLOCK`, `MD_LEAVE_BLOCK`, `MD_ENTER_SPAN`, `MD_LEAVE_SPAN`, `MD_TEXT`, with abort-on-nonzero behavior.
- Major pipelines:
- Block phase: line analysis (`md_analyze_line`) → block assembly (`md_process_line`) → final block walk (`md_process_all_blocks`).
- Inline phase: mark collection (`md_collect_marks`) → precedence analyzers (`md_analyze_*`) → link resolution (`md_resolve_links`) → output (`md_process_inlines`).
- Unicode helpers: whitespace/punct/folding tables + UTF-8/UTF-16 decoding.
- Reference-definition hashing/lookup: FNV-1a + normalized label compare + bucket/list hybrid table.
- **Dependencies:** C stdlib (`stdlib.h`, `string.h`, `limits.h`, `stdio.h`), public API in `md4c.h`, user-provided callbacks.
- **Integration role:** Functional heart of Markdown parsing used by Qt’s optional Markdown reader path (per attribution metadata).
- **Risks:**
- Security-critical parser surface (complex text parsing, many edge cases, heavy state machine).
- Large Unicode static tables increase maintenance burden and potential stale-data risk.
- Performance can degrade on adversarial inputs, though mitigations exist (caps, scan horizons, stack pruning).
- Behavior changes significantly with permissive extensions; integration must choose flags carefully.
- Memory management is mostly manual with many realloc paths; callback abort paths rely on careful cleanup.
- **Study notes:**
- Start from `md_parse()` → `md_process_doc()` for control flow.
- Then trace two hot paths: block detection (`md_analyze_line`) and inline resolving (`md_collect_marks` + `md_resolve_links`).
- Review hardening constants and `MD_FLAG_*` combinations against product threat model.

### FILE: `sources/desktop/qtbase/src/3rdparty/md4c/md4c.h`
- **Purpose:** Public API/ABI contract for MD4C parser consumers.
- **Important symbols/config:**
- Core types: `MD_CHAR`, `MD_SIZE`, `MD_OFFSET`.
- Event enums: `MD_BLOCKTYPE`, `MD_SPANTYPE`, `MD_TEXTTYPE`, `MD_ALIGN`.
- Detail structs passed via callbacks (`MD_BLOCK_*_DETAIL`, `MD_SPAN_*_DETAIL`, `MD_ATTRIBUTE`).
- Parser config struct `MD_PARSER` with callbacks + flags + `abi_version`.
- Feature flags `MD_FLAG_*` and dialect aliases `MD_DIALECT_COMMONMARK`, `MD_DIALECT_GITHUB`.
- Entry point: `int md_parse(...)`.
- **Dependencies:** Optional Windows `WCHAR` path for `MD4C_USE_UTF16`; otherwise plain `char`.
- **Integration role:** Stable boundary Qt code calls into; determines parsing behavior through flags and callback implementation.
- **Risks:**
- Callback contracts use non-null-terminated slices; misuse can cause consumer bugs.
- `abi_version` must be zero; mismatch causes hard failure.
- Extension flags can alter semantics vs strict CommonMark.
- **Study notes:** Consumers should validate callback lifetime assumptions and entity/null-char handling via `MD_TEXTTYPE`.

### FILE: `sources/desktop/qtbase/src/3rdparty/md4c/qt_attribution.json`
- **Purpose:** Qt third-party attribution and supply-chain metadata for MD4C.
- **Important symbols/config:** `Id=md4c`, `Version=0.5.2`, `LicenseId=MIT`, download URL, PURL/CPE, marked `SecurityCritical: true`, usage note tied to `QTextDocument` + `textmarkdownreader`.
- **Dependencies:** Qt’s attribution/compliance tooling.
- **Integration role:** Connects vendored source to legal, provenance, and security tracking in Qt.
- **Risks:** Version drift between source and metadata; incorrect CPE/PURL can weaken vulnerability management.
- **Study notes:** Confirm source snapshot matches `release-0.5.2` and that security monitoring keys off this metadata.

