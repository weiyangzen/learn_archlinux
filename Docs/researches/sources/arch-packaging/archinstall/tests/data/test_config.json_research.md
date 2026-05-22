# Research: sources/arch-packaging/archinstall/tests/data/test_config.json

## Purpose
Primary integration fixture for parsing a full Archinstall user configuration. It exercises many configuration domains in one payload (application, auth, disk, mirrors, network, profile, pacman, etc.).

## Important Symbols / Config
- Top-level keys include: `archinstall-language`, `script`, `app_config`, `auth_config`, `audio_config`, `bootloader_config`, `disk_config`, `mirror_config`, `network_config`, `profile_config`, `parallel_downloads`, `version`, and others.
- `disk_config` uses `config_type: "default_layout"` with sample `device_modifications` and partition descriptors.
- `mirror_config` includes modern keys: `custom_servers`, `mirror_regions`, `optional_repositories`, `custom_repositories`.
- Credentials in this file are hashed placeholders (`enc_password: "password_hash"`).

## Dependencies
- Consumed via `config_fixture` in `tests/conftest.py`.
- Parsed by `ArchConfigHandler` in `tests/test_args.py::test_config_file_parsing`.
- Used for roundtrip output comparison in `tests/test_configuration_output.py::test_user_config_roundtrip`.

## Integration Role
- Serves as the canonical high-coverage config fixture for CLI argument/config parsing.
- Validates mapping from JSON schema to domain models (`ArchConfig`, mirror/profile/network/application models).
- Anchors regression checks for serialization roundtrip behavior.

## Risks
- Fixture drift risk: comments in tests indicate parts are manually normalized (disk device modifications), so fixture realism and parser behavior can diverge.
- Contains profile custom settings where parser expectations may evolve (e.g., profile options).
- Includes both `app_config.audio_config` and top-level `audio_config`; this can hide precedence or backward-compat edge cases.

## Study Notes
- `parallel_downloads: 66` maps to pacman configuration in tests.
- `version` is pinned (`3.0.2`) in fixture but dynamically overridden in some tests due environment constraints.
- Good candidate for schema-versioned fixture strategy if config model changes frequently.
