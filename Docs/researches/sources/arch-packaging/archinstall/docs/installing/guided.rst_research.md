# Research: sources/arch-packaging/archinstall/docs/installing/guided.rst

## Purpose
This Sphinx/reStructuredText document is the user-facing guide for Archinstall's default guided installer flow. It explains how to run `archinstall` interactively and non-interactively with pre-seeded JSON configuration and separate credentials input.

## Important Symbols And Config
- Section anchor: `.. _guided:` for cross-references in docs.
- Primary invocation:
  - `archinstall` (default `guided` script)
  - equivalent concept noted as `archinstall guided`
- Script dispatch reference:
  - `archinstall --script <script>`
  - `archinstall --script list`
- Config inputs:
  - `--config <local.json>`: local guided answers/config.
  - `--config-url <remote.json>`: remote guided answers/config.
  - `--dry-run`: generates/validates effective config without destructive install actions.
- Externalized options table:
  - `.. csv-table::` imports `../cli_parameters/config/config_options.csv` as the canonical option matrix.
- Credential split model:
  - separate `--creds` concept for sensitive values (password-related material), keeping secrets apart from general config.
- Embedded JSON example exposes major schema domains:
  - bootloader (`bootloader_config`), disks (`disk_config`), encryption (`disk_encryption`), locale, mirrors (`mirror_config`), package selection, kernel list, timezone, swap, and installer `version`.

## Dependencies
- Documentation toolchain: Sphinx/reStructuredText parser and CSV-table directive support.
- Linked docs/context dependencies:
  - `scripts` source directory reference.
  - Arch Wiki networking page link.
  - sibling CSV data file for option definitions.
- Runtime dependency implied for users: official Arch ISO environment and preconfigured networking (especially Wi-Fi).

## Integration Role
- Serves as the operational bridge between CLI flags and structured JSON automation for repeatable installs.
- Aligns guided installer behavior with source-of-truth option schema (`config_options.csv`).
- Documents a critical behavior contract: if `disk_config` has no entries, guided mode uses existing `/mnt/archinstall` mounts and skips disk operations.

## Risks And Caveats
- The embedded JSON is illustrative and version-tagged (`"version": "2.6.0"`); consumers may incorrectly treat it as stable across releases.
- Mixed human-readable prose and non-JSON snippets (explicitly warned) can cause copy/paste config errors.
- `--config-url` introduces trust/supply-chain risk if remote configs are mutable or untrusted.
- Wi-Fi is not configured by installer preflight; users who miss this warning may fail early.
- Potential drift risk between this page and the imported `config_options.csv` if one updates without the other.

## Study Notes
- Treat this file as workflow-level guidance; use `config_options.csv` for exact key-level validation semantics.
- For automation pipelines, pair `--dry-run` output capture with schema/version checks before running real installs.
- The documented `/mnt/archinstall` fallback behavior is high-impact and worth explicit test coverage in scripted environments.
