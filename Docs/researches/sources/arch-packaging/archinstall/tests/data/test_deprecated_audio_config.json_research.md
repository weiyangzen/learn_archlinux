# Research: sources/arch-packaging/archinstall/tests/data/test_deprecated_audio_config.json

## Purpose
Backward-compatibility fixture that validates deprecated audio configuration shape still maps into the current application audio model.

## Important Symbols / Config
- JSON structure: `{ "audio_config": { "audio": "pipewire" } }`.
- Uses top-level `audio_config` key rather than relying only on newer nested app configuration layout.

## Dependencies
- Exposed by `deprecated_audio_config` fixture in `tests/conftest.py`.
- Consumed by `tests/test_args.py::test_deprecated_audio_config_parsing`.

## Integration Role
- Guards migration behavior for legacy config files.
- Ensures parser translates old-style key placement to `ApplicationConfiguration(audio_config=...)`.

## Risks
- Minimal fixture may miss other legacy audio values or invalid spellings.
- If deprecation logic changes, this fixture may pass while broader legacy support regresses.

## Study Notes
- Small, targeted fixture designed for one compatibility assertion instead of full config parsing.
