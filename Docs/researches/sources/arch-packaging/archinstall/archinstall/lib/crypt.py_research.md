# Research: sources/arch-packaging/archinstall/archinstall/lib/crypt.py

- Purpose: Password hashing and credential-file encryption/decryption utilities.
- Important symbols/config: `crypt_yescrypt()` (uses `libcrypt` and `YESCRYPT_COST_FACTOR` from `/etc/login.defs`), `_get_fernet()` (Argon2id KDF), `encrypt()`/`decrypt()` format `$argon2id$<salt>$<token>`.
- Dependencies: `cryptography` (`Fernet`, `Argon2id`), `ctypes` binding to `libcrypt.so`, OS randomness, logging.
- Integration role: Supports secure user password handling and encrypted `user_credentials.json` workflows used by argument/config ingestion.
- Risks: Hard dependency on `libcrypt.so` and expected file format; parsing of encrypted string is strict and can throw on malformed input. Disabling encryption at caller level leaves credentials exposed.
- Study notes: Two crypto domains coexist: system-compatible yescrypt hashes for account setup and Argon2id+Fernet for file-at-rest secrets.
