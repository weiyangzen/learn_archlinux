# Research: sources/base-system/sudo/plugins/sudoers/regress/corpus/seed/ldif/invalid_b64.ldif

Source group: `group-008366-bc7248180773`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/sudo/plugins/sudoers/regress/corpus/seed/ldif/invalid_b64.ldif`
- **Purpose:** Negative LDIF seed to ensure parser rejects malformed Base64 in `dn::` and `sudoOption::` values.
- **Important symbols/config:** Uses `sudoRole` entries (`defaults`, `root`, `%wheel`) with intentionally corrupted Base64 (`@`, `_`, `!`, bad padding/characters).
- **Dependencies:** LDIF reader and Base64 decode/validation path in sudoers LDAP parsing.
- **Integration role:** Corpus input for regression/fuzz-style parsing tests; should exercise error handling, not policy evaluation success.
- **Risks:** If accepted silently, malformed LDAP policy input could be misparsed; if rejection path is unsafe, could trigger decode/parser bugs.
- **Study notes:** Compare line-for-line with `valid_b64.ldif` to isolate what the decoder treats as invalid vs tolerated whitespace.

### `sources/base-system/sudo/plugins/sudoers/regress/corpus/seed/ldif/pr196.ldif`
- **Purpose:** Minimal repro for PR/issue fix where trailing backslash at EOF caused out-of-bounds read.
- **Important symbols/config:** Single DN line `dn: cn= Manager\` ending in escape with no continuation.
- **Dependencies:** LDIF tokenization/escape handling and end-of-buffer checks.
- **Integration role:** Targeted regression test seed guarding a specific parser memory-safety fix.
- **Risks:** Classic boundary bug recurrence if parser assumes escaped char exists after `\`.
- **Study notes:** Keep as tiny fixture; useful for ASan/UBSan runs because it isolates the exact boundary condition.

### `sources/base-system/sudo/plugins/sudoers/regress/corpus/seed/ldif/sample.ldif`
- **Purpose:** Rich “known-good” LDIF translation of example `sudoers` policy covering broad rule syntax.
- **Important symbols/config:** Many `sudoRole` records with varied `sudoUser`, `sudoHost` (hostnames, CIDR, netmask, negation, netgroups), `sudoRunAsUser/Group`, `sudoCommand` (allow/deny, regex, directory specs, digest form), `sudoOption`, and `sudoOrder`.
- **Dependencies:** Full sudoers LDAP schema interpretation plus ordering/merging semantics in policy evaluation.
- **Integration role:** Baseline corpus seed for functional parser coverage and downstream authorization behavior tests.
- **Risks:** Translation comments indicate unsupported/omitted constructs from source sudoers; consumers must not assume semantic parity with original file.
- **Study notes:** Good map of feature surface; useful to build focused tests by extracting single-role cases from this fixture.

### `sources/base-system/sudo/plugins/sudoers/regress/corpus/seed/ldif/valid_b64.ldif`
- **Purpose:** Positive LDIF seed verifying correct handling of Base64-encoded attribute values.
- **Important symbols/config:** Proper `dn::` and `sudoOption::` encodings for `defaults`, `root`, `%wheel`, plus extra `millert` entry in another domain.
- **Dependencies:** Base64 decode path, UTF-8/string normalization, LDAP attribute parsing.
- **Integration role:** Paired with `invalid_b64.ldif` to confirm strict reject/accept behavior and prevent false positives.
- **Risks:** Decoder permissiveness drift (accepting malformed input) or over-strictness (rejecting legal input) can be caught by this contrast set.
- **Study notes:** Useful canonical fixture when validating any parser refactor around `::` binary/text value handling.

