# Research: sources/arch-packaging/archinstall/archinstall/locales/ca/LC_MESSAGES/base.mo

## Purpose
Compiled GNU gettext catalog (`.mo`) for Archinstall Catalan (`ca`) UI/runtime messages. This is the binary artifact consumed at runtime for translated strings.

## Metadata / Provenance
- Path: `sources/arch-packaging/archinstall/archinstall/locales/ca/LC_MESSAGES/base.mo`
- Type: GNU message catalog, little-endian, revision `0.0`
- Size: `63046` bytes
- mtime: `2026-05-22 11:16:33` (local fs stat)
- SHA-256: `aefd9621eafe7d640e521dd93105323dd2f5f1917db01e448d4fb42e4f2b2d4b`
- Header bytes start with `de 12 04 95` (MO magic)

## Important Symbols / Config Signals
- Catalog count in binary header indicates `613` translation entries.
- `msgunfmt` decode also yields `613` `msgid`/`msgstr` pairs.
- No `#, fuzzy` markers are retained in compiled output (expected for `.mo` runtime catalogs).

## Dependencies
- Generated from gettext source catalogs (normally `.po`) via gettext tooling (`msgfmt`).
- Loaded by Archinstall localization flow (Python gettext stack) when `ca` is selected.

## Integration Role
Acts as the runtime translation bundle for installer prompts, labels, warnings, networking/storage dialogs, and profile selection UI in Catalan.

## Risks
- Drift risk: source `.po` currently has more entries than this compiled catalog (`675` vs `613`), so newer source strings may not yet be compiled into this `.mo`.
- Binary-only artifact is hard to review semantically without decompilation; reviewability depends on source `.po` quality.
- Placeholder mismatch risks (`{}` / brace-format strings) can only be indirectly validated at this layer.

## Study Notes
- For translation QA, prefer auditing/editing the paired `.po`, then regenerate `.mo` with gettext build tooling.
- For reproducibility checks, keep hash and entry-count comparisons between `.po` and `.mo` in CI.
