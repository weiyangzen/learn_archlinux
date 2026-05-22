# Research: sources/arch-packaging/archinstall/archinstall/lib/configuration.py

- Purpose: Serializes selected install configuration for preview, confirmation, and persistence (`user_configuration.json` and `user_credentials.json`).
- Important symbols/config: `ConfigurationOutput` (`user_config_to_json`, `user_credentials_to_json`, `as_summary`, `save*` methods), async `save_config()` flow (selection UI, destination prompt, optional credentials encryption).
- Dependencies: `ArchConfig`/`ArchConfigType`, `TypeAdapter`, `encrypt()` from `crypt.py`, TUI menu components (`Confirmation`, `Selection`), translations, logger path.
- Integration role: Final checkpoint/IO stage between interactive selection and execution; also supports reproducibility by exporting replayable config files.
- Risks: Destination validation is basic (must be existing directory). Credential file encryption is optional; plaintext credential export is possible and can be unsafe if misused.
- Study notes: Safe/unsafe split mirrors `ArchConfig.safe_config()` vs `unsafe_config()`, useful for security auditing and UX decisions.
