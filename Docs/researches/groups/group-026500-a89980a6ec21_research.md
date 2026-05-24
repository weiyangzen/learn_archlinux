## `sources/security/gnupg/tests/openpgp/key-selection/0.asc`
- **Purpose:** Test fixture key for OpenPGP key-selection ranking; represents a key that *has* an encryption subkey but is already expired at test time.
- **Important symbols/config:**  
  `fpr=D7388651A1B7466D03B538428178E04B0BAA385B`, UID `Acejlnu Acdipr <acdipr@example.org>`, RSA 2048 primary + RSA 2048 subkey, self-sig key flags `03` (certify/sign), subkey binding flags `0C` (encryption), key/subkey expiry `2001-12-31`.
- **Dependencies:** Parsed/imported by `gpg`; used by `tests/openpgp/key-selection.scm`; shipped via `tests/openpgp/Makefile.am`.
- **Integration role:** Corresponds to key number `0` in `key-selection.scm`; expected to rank below currently valid encryption-capable keys.
- **Risks:** Time-sensitive fixture; any change to fake time or expiry metadata changes expected ordering.
- **Study notes:** Good example of “encryption-capable but stale” material.

## `sources/security/gnupg/tests/openpgp/key-selection/1.asc`
- **Purpose:** Fixture for a valid encryption-capable key with medium recency.
- **Important symbols/config:**  
  `fpr=DDEF1BEC66C8BAC8D69CED2AEABED840EC98B024`, same UID, RSA 2048 primary + RSA 2048 encryption subkey, primary/subkey expiry `2006-12-30`, created `2001-12-31`.
- **Dependencies:** Same harness path (`key-selection.scm` + `Makefile.am`).
- **Integration role:** Key number `1`; should beat expired key material but lose to newer valid candidates.
- **Risks:** If imported alongside unexpected duplicate UIDs outside harness control, locate-key behavior can appear nondeterministic.
- **Study notes:** Baseline “valid but older” comparator in selection ranking.

## `sources/security/gnupg/tests/openpgp/key-selection/2.asc`
- **Purpose:** Fixture for a newer valid encryption-capable key than `1.asc`.
- **Important symbols/config:**  
  `fpr=03FCFEDE014027DD897AD2F23D32670A96A9C2BF`, same UID, RSA 2048 primary + RSA 2048 encryption subkey, created `2002-12-31`, expires `2005-12-30`.
- **Dependencies:** Same test harness and packaging path.
- **Integration role:** Key number `2`; expected to outrank `1.asc` under fixed time (`2004-01-01`) due to recency while still valid.
- **Risks:** Expiry boundary drift can flip expected outcomes if fake time changes.
- **Study notes:** Demonstrates recency preference among still-valid keys.

## `sources/security/gnupg/tests/openpgp/key-selection/3.asc`
- **Purpose:** Highest-relevance fixture in this set; models a key with multiple valid encryption subkeys, including a newer one.
- **Important symbols/config:**  
  `fpr=B95BD6175CB6339244355BA160B8117E6119CED6`, same UID, RSA 2048 primary, two RSA 2048 encryption subkeys:  
  `B15C99B5A1613526` (created `2002-12-31`, exp `2005-12-30`) and `90499EEEA33B9DD8` (created `2003-05-31`, exp `2005-05-30`).
- **Dependencies:** Same harness; ranking explicitly described in `key-selection.scm`.
- **Integration role:** Key number `3`; intended final winner when present because it has the newest usable encryption-capable subkey.
- **Risks:** Most sensitive fixture for selection heuristics; regenerating subkey timestamps/expiries can break expected “best key” outcome.
- **Study notes:** Core fixture for testing subkey recency influence in `--locate-key`.

## `sources/security/gnupg/tests/openpgp/key-selection/4.asc`
- **Purpose:** Negative fixture: key with no encryption-capable subkey.
- **Important symbols/config:**  
  `fpr=ED087E9D3394340738E20A244892A3CF8F65EBAC`, same UID, only primary RSA 2048 key (flags `03`), no subkey packets.
- **Dependencies:** Same harness and packaging path.
- **Integration role:** Key number `4` and explicitly least relevant in `key-selection.scm`; verifies that cert/sign-only keys should not win encryption target selection.
- **Risks:** If selection logic regresses to allow primary-only non-encryption keys, this fixture exposes it.
- **Study notes:** Useful control case for capability filtering before recency sorting.
