# Research: sources/arch-packaging/archinstall/archinstall/lib/args.py

- Purpose: CLI and config ingestion layer. Defines command-line arguments, loads JSON config/credentials (file or URL), decrypts credentials when needed, and normalizes everything into typed `ArchConfig` and `Arguments` objects.
- Important symbols/config: `Arguments` (pydantic dataclass), `ArchConfigType` enum, `ArchConfig` dataclass (`safe_config`, `unsafe_config`, `from_config`), `ArchConfigHandler` (`_define_arguments`, `_parse_args`, `_parse_config`, `_process_creds_data`). Backward-compat paths exist for deprecated keys (`bootloader`/`uki`, `!users`, `parallel_downloads`, etc.).
- Dependencies: Heavy coupling to model parsers in `archinstall.lib.models.*`, `decrypt()` from `crypt.py`, TUI password prompts, plugin loader (`--plugin`), translation handler, and version provider.
- Integration role: Primary bootstrap for guided and automated runs. Produces canonical install config consumed by menus and installer logic.
- Risks: URL fetch trusts remote config source; malformed/deprecated fields may silently coerce behavior; `--debug` can expose credential-derived values in logs.
- Study notes: Key place to understand migration compatibility and config schema evolution.
