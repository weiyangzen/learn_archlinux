# Folder Research: sources/arch-packaging/archinstall/tests/data

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 7
- Recursive files: 10
- Direct child folders: 1

## Direct Child Folders

- `sources/arch-packaging/archinstall/tests/data/mirrorlists`

## Direct File Signals

### `sources/arch-packaging/archinstall/tests/data/__init__.py`

- Status: `OK`
- Empty package marker for the `tests/data` directory. It ensures the directory can participate in Python package/module resolution in environments that still rely on explicit package files.
- - No code, imports, constants, or executable content.

### `sources/arch-packaging/archinstall/tests/data/test_config.json`

- Status: `OK`
- Primary integration fixture for parsing a full Archinstall user configuration. It exercises many configuration domains in one payload (application, auth, disk, mirrors, network, profile, pacman, etc.).
- - Top-level keys include: `archinstall-language`, `script`, `app_config`, `auth_config`, `audio_config`, `bootloader_config`, `disk_config`, `mirror_config`, `network_config`, `profile_config`, `parallel_downloads`, `...

### `sources/arch-packaging/archinstall/tests/data/test_creds.json`

- Status: `OK`
- Credential fixture for standard (non-encrypted-container) credentials parsing and credentials roundtrip save tests.
- - `root_enc_password`: string hash placeholder.

### `sources/arch-packaging/archinstall/tests/data/test_deprecated_audio_config.json`

- Status: `OK`
- Backward-compatibility fixture that validates deprecated audio configuration shape still maps into the current application audio model.
- - JSON structure: `{ "audio_config": { "audio": "pipewire" } }`.

### `sources/arch-packaging/archinstall/tests/data/test_deprecated_creds_config.json`

- Status: `OK`
- Legacy credentials fixture to verify deprecated plaintext-style credential keys are still accepted and converted.
- - Deprecated keys: `!root-password`, `!users`, and nested `!password`.

### `sources/arch-packaging/archinstall/tests/data/test_deprecated_mirror_config.json`

- Status: `OK`
- Legacy mirror configuration fixture that validates compatibility mapping from old mirror keys to current mirror/repository model.
- - Deprecated top-level key: `additional-repositories`.

### `sources/arch-packaging/archinstall/tests/data/test_encrypted_creds.json`

- Status: `OK`
- Encrypted credentials payload fixture used to test decryption flow when credentials are supplied as an encrypted blob.
- - Entire file is a single serialized ciphertext-like string beginning with `$argon2id$...` and followed by a long encoded payload.


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
