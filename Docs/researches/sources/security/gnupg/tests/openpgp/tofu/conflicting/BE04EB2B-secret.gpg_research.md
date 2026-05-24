# Research: sources/security/gnupg/tests/openpgp/tofu/conflicting/BE04EB2B-secret.gpg

Source group: `group-026504-0d45875a24eb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/gnupg/tests/openpgp/tofu/conflicting/1C005AF3-1.txt`
- **Purpose:** Detached test message signed by key `1C005AF3` for TOFU conflict scenarios.
- **Important symbols/config:** One-pass + literal + signature packet; signer keyid `CC8D32F31C005AF3`; issuer fingerprint `16045E5FD8572D7C44AA6DCECC8D32F31C005AF3`; decrypted payload is `1\n` (`310a`).
- **Dependencies/integration role:** Consumed by GnuPG OpenPGP test harness to verify trust behavior when same UID appears on multiple keys.
- **Risks/study notes:** Binary fixture; accidental newline/encoding edits break signatures. Verify with `gpg --decrypt` and `gpg --list-packets`.

### `sources/security/gnupg/tests/openpgp/tofu/conflicting/1C005AF3-2.txt`
- **Purpose:** Same as above, second message instance.
- **Important symbols/config:** Signer `CC8D32F31C005AF3`; same issuer fingerprint; payload `2\n` (`320a`).
- **Dependencies/integration role:** Provides repeated valid signatures for same key/UID to build TOFU history.
- **Risks/study notes:** Treat as opaque binary; packet order (`onepass_sig` -> `literal` -> `signature`) is intentional.

### `sources/security/gnupg/tests/openpgp/tofu/conflicting/1C005AF3-3.txt`
- **Purpose:** Third signed message for key `1C005AF3`.
- **Important symbols/config:** Signer `CC8D32F31C005AF3`; issuer fpr `16045E...5AF3`; payload `3\n` (`330a`).
- **Dependencies/integration role:** Used to confirm stable verification under conflicting-UID keyring conditions.
- **Risks/study notes:** Any normalization/canonicalization in tooling can invalidate fixture semantics.

### `sources/security/gnupg/tests/openpgp/tofu/conflicting/1C005AF3-4.txt`
- **Purpose:** Fourth signed message for the same key.
- **Important symbols/config:** Same signer/fpr; payload `4\n` (`340a`).
- **Dependencies/integration role:** Supports message-count progression in trust computation tests.
- **Risks/study notes:** Keep exact bytes; do not open/save in text editors that may re-encode.

### `sources/security/gnupg/tests/openpgp/tofu/conflicting/1C005AF3-5.txt`
- **Purpose:** Fifth signed message for key `1C005AF3`.
- **Important symbols/config:** Same signer/fpr; payload `5\n` (`350a`).
- **Dependencies/integration role:** Completes 1..5 fixture set for this key.
- **Risks/study notes:** Signature MPIs differ per message by design; only payload/issuer identity must match expectations.

### `sources/security/gnupg/tests/openpgp/tofu/conflicting/1C005AF3-secret.gpg`
- **Purpose:** Secret key material for key set `1C005AF3` used to generate/validate fixtures.
- **Important symbols/config:** V4 RSA 2048 primary secret key `CC8D32F31C005AF3`, subkey `0FF7FBB18C5B5AE9`, UID `"Joke Factory <joke.factory@example.com>"`, self-sig class `0x13`, subkey binding `0x18`, key flags `03` (primary) and `0C` (subkey), prefs/features present.
- **Dependencies/integration role:** Imported in tests requiring signing capability or full key material.
- **Risks/study notes:** README states no passphrase protection; high sensitivity fixture that should never be repurposed outside tests.

### `sources/security/gnupg/tests/openpgp/tofu/conflicting/1C005AF3.gpg`
- **Purpose:** Public certificate for key `1C005AF3`.
- **Important symbols/config:** V4 RSA 2048 primary key `CC8D32F31C005AF3`, subkey `0FF7FBB18C5B5AE9`, same UID, same self-signature preference set.
- **Dependencies/integration role:** Public-key import path for TOFU conflict tests with shared UID across different fingerprints.
- **Risks/study notes:** Integrity of self-sig packets matters; truncation silently changes trust semantics.

### `sources/security/gnupg/tests/openpgp/tofu/conflicting/B662E42F-1.txt`
- **Purpose:** Signed message fixture for second conflicting key identity.
- **Important symbols/config:** Signer keyid `2A16A78FB662E42F`; issuer fpr `6F343BADCC2ABE3C5A2E295B2A16A78FB662E42F`; payload `1\n`.
- **Dependencies/integration role:** Counterpart to `1C005AF3-*` under same UID, driving TOFU conflict detection.
- **Risks/study notes:** Must remain byte-identical to preserve signature validity.

### `sources/security/gnupg/tests/openpgp/tofu/conflicting/B662E42F-2.txt`
- **Purpose:** Second signed payload for `B662E42F`.
- **Important symbols/config:** Same signer/fpr; payload `2\n`.
- **Dependencies/integration role:** Helps establish per-key message history distinct from other conflicting keys.
- **Risks/study notes:** Binary “data” file despite `.txt` extension.

### `sources/security/gnupg/tests/openpgp/tofu/conflicting/B662E42F-3.txt`
- **Purpose:** Third signed payload for `B662E42F`.
- **Important symbols/config:** Same signer/fpr; payload `3\n`.
- **Dependencies/integration role:** Part of 1..5 progression for trust model exercises.
- **Risks/study notes:** Packet parsing is the reliable way to inspect; plain text view is misleading.

### `sources/security/gnupg/tests/openpgp/tofu/conflicting/B662E42F-4.txt`
- **Purpose:** Fourth signed payload for `B662E42F`.
- **Important symbols/config:** Same signer/fpr; payload `4\n`.
- **Dependencies/integration role:** Additional verified sample under same conflicting UID.
- **Risks/study notes:** Avoid auto-formatters or line-ending conversion tools.

### `sources/security/gnupg/tests/openpgp/tofu/conflicting/B662E42F-5.txt`
- **Purpose:** Fifth signed payload for `B662E42F`.
- **Important symbols/config:** Same signer/fpr; payload `5\n`.
- **Dependencies/integration role:** Completes second key’s message set.
- **Risks/study notes:** Any alteration forces fixture regeneration and test expectation updates.

### `sources/security/gnupg/tests/openpgp/tofu/conflicting/B662E42F-secret.gpg`
- **Purpose:** Secret key bundle for key ID suffix `B662E42F`.
- **Important symbols/config:** V4 RSA 2048 primary `2A16A78FB662E42F`, subkey `65A720D48A12B5BB`, UID `"Joke Factory <joke.factory@example.com>"`, matching self-sig/subkey-binding structure and prefs.
- **Dependencies/integration role:** Used when tests require private key operations for this conflicting identity.
- **Risks/study notes:** Unprotected secret material per README; fixture handling should stay strictly local to test corpus.

### `sources/security/gnupg/tests/openpgp/tofu/conflicting/B662E42F.gpg`
- **Purpose:** Public cert for second conflicting key.
- **Important symbols/config:** Primary `2A16A78FB662E42F`, subkey `65A720D48A12B5BB`, shared UID, standard self-sig prefs/features.
- **Dependencies/integration role:** Imported alongside other `*.gpg` to create same-UID/multi-fingerprint trust conflict.
- **Risks/study notes:** Changes to UID/self-sig packets alter TOFU conflict behavior materially.

### `sources/security/gnupg/tests/openpgp/tofu/conflicting/BE04EB2B-1.txt`
- **Purpose:** Signed message fixture for third conflicting identity.
- **Important symbols/config:** Signer keyid `EE7C7DA4BE04EB2B`; issuer fpr `97D68CB9B03F8137EB884940EE7C7DA4BE04EB2B`; payload `1\n`.
- **Dependencies/integration role:** Third branch in conflicting-UID matrix.
- **Risks/study notes:** Binary OpenPGP packet stream, not human text content.

### `sources/security/gnupg/tests/openpgp/tofu/conflicting/BE04EB2B-2.txt`
- **Purpose:** Second signed payload for `BE04EB2B`.
- **Important symbols/config:** Same signer/fpr; payload `2\n`.
- **Dependencies/integration role:** Supports repeated observations for this key in TOFU DB.
- **Risks/study notes:** Preserve exact fixture bytes to keep deterministic verification.

### `sources/security/gnupg/tests/openpgp/tofu/conflicting/BE04EB2B-3.txt`
- **Purpose:** Third signed payload for `BE04EB2B`.
- **Important symbols/config:** Same signer/fpr; payload `3\n`.
- **Dependencies/integration role:** Parallel to `*-3.txt` files for other keys under same UID.
- **Risks/study notes:** Don’t infer meaning from garbled rendering; inspect via packet tools only.

### `sources/security/gnupg/tests/openpgp/tofu/conflicting/BE04EB2B-4.txt`
- **Purpose:** Fourth signed payload for `BE04EB2B`.
- **Important symbols/config:** Same signer/fpr; payload `4\n`.
- **Dependencies/integration role:** More evidence points for trust/conflict policy checks.
- **Risks/study notes:** Line-ending conversion is a common accidental breakage vector.

### `sources/security/gnupg/tests/openpgp/tofu/conflicting/BE04EB2B-5.txt`
- **Purpose:** Fifth signed payload for `BE04EB2B`.
- **Important symbols/config:** Same signer/fpr; payload `5\n`.
- **Dependencies/integration role:** Completes third key’s message series.
- **Risks/study notes:** Keep aligned with corresponding keypair fixtures (`BE04EB2B.gpg` / `-secret.gpg`).

### `sources/security/gnupg/tests/openpgp/tofu/conflicting/BE04EB2B-secret.gpg`
- **Purpose:** Secret key bundle for third conflicting identity.
- **Important symbols/config:** V4 RSA 2048 primary `EE7C7DA4BE04EB2B`, subkey `73C970E81D63F2D5`, shared Joke Factory UID, same self-sig/subkey-binding packet classes and preference subpackets.
- **Dependencies/integration role:** Enables signing/decryption paths in tests for this identity.
- **Risks/study notes:** Contains unencrypted private material; should remain strictly test-only and access-limited.

### `sources/security/gnupg/tests/openpgp/tofu/conflicting/BE04EB2B.gpg`
- **Purpose:** Public key certificate for third identity.
- **Important symbols/config:** Primary `EE7C7DA4BE04EB2B`, subkey `73C970E81D63F2D5`, same UID as the other two keys.
- **Dependencies/integration role:** Imported with the other two public certs to produce UID collision in TOFU tests.
- **Risks/study notes:** Packet-level metadata (key flags/preferences/features) is part of realistic fixture behavior; avoid editing/regenerating casually.

### `sources/security/gnupg/tests/openpgp/tofu/conflicting/README`
- **Purpose:** Fixture contract for the directory.
- **Important symbols/config:** Defines three conflicting keys (`1C005AF3`, `B662E42F`, `BE04EB2B`) sharing UID `"Joke Factory <joke.factory@example.com>"`; `KEYID.gpg` = public, `KEYID-secret.gpg` = secret; `KEYID-N.txt` contains signed message `"N\n"`.
- **Dependencies/integration role:** Canonical mapping used by researchers/tests to interpret binary fixtures correctly.
- **Risks/study notes:** Documentation and fixtures must stay synchronized; if fixtures are regenerated, README expectations must be revalidated.

