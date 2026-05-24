# Research: sources/security/gnutls/tests/cert-tests/data/selfsigs/alice-mallory-irrelevantsig.pub

Source group: `group-026715-c7e52469fcd0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/security/gnutls/tests/cert-tests/data/selfsigs/alice-mallory-badsig18.pub`
- Purpose: Negative OpenPGP self-signature fixture for subkey-binding validation (`badsig18` suggests a broken `0x18` binding signature case).
- Important symbols/config:
  - Primary key: DSA1024, keyid `73059E2E2B76749E`, UID `"test client key <test@test>"`.
  - Subkey: DSA1024, keyid `31913F50B204E3F8` (Mallory variant, differs from baseline `alice.pub` subkey).
  - Includes a subkey binding signature packet `sigclass 0x18` plus embedded signature subpacket 32 (`class 0x19`).
- Dependencies: OpenPGP packet parsing/signature verification logic (GnuTLS test-side), and test data packaging via `tests/cert-tests/Makefile.am` (`EXTRA_DIST` entry).
- Integration role: Repo-shipped corpus input for cert/OpenPGP tests; likely loaded by a compiled/binary test path rather than direct shell script reference (no direct filename hits beyond `Makefile.am`).
- Risks: If verifier incorrectly accepts this malformed/bad binding, subkey trust could be escalated improperly.
- Study notes: `gpg --list-packets` confirms packet layout matches “has sig18, but suspicious binding context”; file hash `19912cd9...`.

## FILE: `sources/security/gnutls/tests/cert-tests/data/selfsigs/alice-mallory-irrelevantsig.pub`
- Purpose: Negative fixture where a non-binding/irrelevant signature appears where subkey binding evidence is expected.
- Important symbols/config:
  - Same primary key/UID as Alice (`73059E2E2B76749E`).
  - Same Mallory subkey id as above: `31913F50B204E3F8`.
  - Final signature packet is `sigclass 0x13` (certification-style) instead of `0x18` binding; no embedded subpacket 32 binding chain.
- Dependencies: Same OpenPGP signature classification logic + `EXTRA_DIST` packaging.
- Integration role: Ensures parser/validator distinguishes signature classes and does not treat unrelated cert signatures as subkey binding proof.
- Risks: Signature-class confusion bug could accept unauthorized subkeys.
- Study notes: Size (`1071`) is between `nosig18` and full fixtures, consistent with “one signature present but wrong type”; hash `b1eda900...`.

## FILE: `sources/security/gnutls/tests/cert-tests/data/selfsigs/alice-mallory-nosig18.pub`
- Purpose: Strong negative fixture for missing subkey-binding signature (`nosig18`).
- Important symbols/config:
  - Primary key + UID self-cert (`0x13`) present.
  - Mallory subkey packet present (`31913F50B204E3F8`).
  - No trailing `0x18` subkey binding signature packet at all.
- Dependencies: OpenPGP keyblock structural validation and test harness data distribution.
- Integration role: Checks that subkeys are rejected when binding signature is absent, even if other key material looks valid.
- Risks: Missing-signature acceptance would permit key injection/substitution attacks.
- Study notes: Smallest variant (`971` bytes), exactly matching omission of final signature packet; hash `4743ef52...`.

## FILE: `sources/security/gnutls/tests/cert-tests/data/selfsigs/alice.pub`
- Purpose: Baseline “good” reference OpenPGP public keyblock for comparison against Mallory variants.
- Important symbols/config:
  - Primary key: `73059E2E2B76749E` with UID and valid self-cert `sigclass 0x13`.
  - Legitimate subkey: `7C8F7A84BDF0CBC4`.
  - Includes valid `sigclass 0x18` subkey binding and embedded `0x19` signature subpacket.
- Dependencies: Same parser/verification path; fixture is listed in `tests/cert-tests/Makefile.am`.
- Integration role: Control sample to assert expected acceptance behavior before/alongside negative cases.
- Risks: If this baseline starts failing, tests may incorrectly report broad OpenPGP regression rather than targeted negative-case issues.
- Study notes: Same size as `badsig18` (`1118`) but different subkey packet content; hash `f0d06c44...`.



