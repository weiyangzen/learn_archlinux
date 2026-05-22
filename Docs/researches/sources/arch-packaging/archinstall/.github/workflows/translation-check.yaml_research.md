# Research: sources/arch-packaging/archinstall/.github/workflows/translation-check.yaml

## Purpose
Validates localization files and translation consistency when Python or locale assets change.

## Important Symbols / Config
- Workflow name: `Translation validation`.
- Path-scoped triggers for push/PR:
  - `archinstall/**/*.py`
  - `archinstall/locales/**`
  - `.github/workflows/translation-check.yaml`
- Job `translations`:
  - Checkout via pinned action.
  - Install gettext with `sudo apt-get update && sudo apt-get install -y gettext`.
  - Execute `bash archinstall/locales/locales_generator.sh check`.

## Dependencies
- Locale generator script and locale directory structure.
- Ubuntu runner sudo privileges and apt package mirror availability.

## Integration Role
Protects i18n correctness and prevents stale/broken translation artifacts entering mainline.

## Risks
- Script-level assumptions may fail if locale tooling contract changes.
- Uses unpinned apt package versions, which may affect reproducibility.

## Study Notes
- Targeted path filters reduce unnecessary CI runs for unrelated changes.
