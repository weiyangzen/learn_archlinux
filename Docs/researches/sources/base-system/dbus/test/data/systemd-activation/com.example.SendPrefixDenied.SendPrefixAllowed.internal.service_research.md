# Research: sources/base-system/dbus/test/data/systemd-activation/com.example.SendPrefixDenied.SendPrefixAllowed.internal.service

Source group: `group-001450-5e77d7deafc0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/dbus/test/data/systemd-activation/com.example.ReceiveDenied.service`
- **Purpose:** Test fixture for a bus name expected to be blocked on **receive** policy paths.
- **Important symbols/config:** `Name=com.example.ReceiveDenied`, `Exec=/bin/false ReceiveDenied`, `SystemdService=dbus-com.example.ReceiveDenied.service`.
- **Dependencies:** D-Bus `.service` parsing; systemd activation mapping via `SystemdService=`.
- **Integration role:** Negative-case activation identity used in policy/authorization tests.
- **Risks:** If test logic accidentally executes `Exec`, `/bin/false` guarantees failure; this is useful but can mask wrong activation path if assertions are weak.
- **Study notes:** Pattern indicates “should not run payload; only validate routing/policy outcome”.

## `sources/base-system/dbus/test/data/systemd-activation/com.example.ReceiveDeniedByAppArmorLabel.service.in`
- **Purpose:** Template fixture for receive denial tied to an AppArmor label.
- **Important symbols/config:** Adds `AssumedAppArmorLabel=@DBUS_TEST_EXEC@/test-apparmor-activation//com.example.ReceiveDeniedByAppArmorLabel`.
- **Dependencies:** Build/test substitution for `@DBUS_TEST_EXEC@`; AppArmor-aware D-Bus behavior.
- **Integration role:** Exercises label-based receive policy decisions under systemd-activatable naming.
- **Risks:** Incorrect placeholder substitution or profile path mismatch can cause false negatives.
- **Study notes:** `.in` file means generated artifact is environment-dependent.

## `sources/base-system/dbus/test/data/systemd-activation/com.example.SendDenied.service`
- **Purpose:** Fixture for a name expected to be blocked on **send** policy.
- **Important symbols/config:** `Name=com.example.SendDenied`, `Exec=/bin/false SendDenied`, `SystemdService=dbus-com.example.SendDenied.service`.
- **Dependencies:** D-Bus service activation metadata and policy engine.
- **Integration role:** Baseline send-denial case without AppArmor label indirection.
- **Risks:** Same `/bin/false` caveat; assertions must distinguish policy denial vs activation failure.
- **Study notes:** Useful control against AppArmor-specific denial variants.

## `sources/base-system/dbus/test/data/systemd-activation/com.example.SendDeniedByAppArmorLabel.service.in`
- **Purpose:** Template for send denial gated by AppArmor label.
- **Important symbols/config:** `AssumedAppArmorLabel=@DBUS_TEST_EXEC@/test-apparmor-activation//com.example.SendDeniedByAppArmorLabel`.
- **Dependencies:** AppArmor label semantics + template substitution.
- **Integration role:** Verifies label-scoped send restrictions in systemd activation context.
- **Risks:** Label/profile drift can invalidate expected deny behavior.
- **Study notes:** Mirrors receive-label variant; useful for send/receive symmetry checks.

## `sources/base-system/dbus/test/data/systemd-activation/com.example.SendDeniedByAppArmorName.service`
- **Purpose:** Send-denied case keyed by bus **name** (not explicit label field in file).
- **Important symbols/config:** Standard `Name/Exec/SystemdService`, no `AssumedAppArmorLabel`.
- **Dependencies:** D-Bus/AppArmor policy matching by destination/service identity.
- **Integration role:** Separates name-based policy behavior from label-based behavior.
- **Risks:** Ambiguity if test environment does not enforce AppArmor policy path for this case.
- **Study notes:** Good comparator against `...ByAppArmorLabel` fixtures.

## `sources/base-system/dbus/test/data/systemd-activation/com.example.SendDeniedByNonexistentAppArmorLabel.service.in`
- **Purpose:** Negative fixture using a deliberately nonexistent AppArmor label.
- **Important symbols/config:** Comment explicitly states label is undefined; includes `AssumedAppArmorLabel=@DBUS_TEST_EXEC@/test-apparmor-activation-com.example.SendDeniedByNonexistentAppArmorLabel`.
- **Dependencies:** Parser handling of label metadata even when no real profile exists.
- **Integration role:** Tests behavior when policy references unknown labels.
- **Risks:** Environment differences in strictness could alter expected result.
- **Study notes:** Distinguishes “label exists but denied” from “label absent/unknown”.

## `sources/base-system/dbus/test/data/systemd-activation/com.example.SendPrefixDenied.SendPrefixAllowed.internal.service`
- **Purpose:** Prefix-policy edge-case fixture for a deeper dotted name.
- **Important symbols/config:** `Name=com.example.SendPrefixDenied.SendPrefixAllowed.internal`.
- **Dependencies:** Name-prefix matching logic in D-Bus policy evaluation.
- **Integration role:** Validates precedence/specificity when denied and allowed prefixes overlap.
- **Risks:** Prefix matching regressions can silently broaden or narrow access.
- **Study notes:** Should be interpreted together with sibling `SendPrefixDenied*` fixtures.

## `sources/base-system/dbus/test/data/systemd-activation/com.example.SendPrefixDenied.internal.service`
- **Purpose:** Intermediate dotted-name fixture for prefix-denial tests.
- **Important symbols/config:** `Name=com.example.SendPrefixDenied.internal`.
- **Dependencies:** Same prefix matching machinery.
- **Integration role:** Helps test hierarchical policy boundaries at mid-level depth.
- **Risks:** Off-by-one style prefix checks (exact vs subtree) are common failure mode.
- **Study notes:** Complements root and deeper descendant entries.

## `sources/base-system/dbus/test/data/systemd-activation/com.example.SendPrefixDenied.service`
- **Purpose:** Root-level prefix-denied fixture.
- **Important symbols/config:** `Name=com.example.SendPrefixDenied`.
- **Dependencies:** D-Bus name-policy prefix handling.
- **Integration role:** Base node for a family of prefix-related policy tests.
- **Risks:** If this case is misinterpreted as exact-only, subtree behavior tests become misleading.
- **Study notes:** Read jointly with the two `.internal` variants for full matrix.

## `sources/base-system/dbus/test/data/systemd-activation/com.example.SystemdActivatable1.service`
- **Purpose:** Generic systemd-activatable service fixture (variant 1).
- **Important symbols/config:** `Name=com.example.SystemdActivatable1`, `Exec=/bin/false 1`, `SystemdService=dbus-com.example.SystemdActivatable1.service`.
- **Dependencies:** systemd activation bridge from D-Bus.
- **Integration role:** Baseline activatable entry used for multi-service activation tests.
- **Risks:** Wrongly invoking `Exec` directly would fail by design.
- **Study notes:** Numbered variants likely test selection/routing among multiple activatable names.

## `sources/base-system/dbus/test/data/systemd-activation/com.example.SystemdActivatable2.service`
- **Purpose:** Second generic systemd-activatable fixture.
- **Important symbols/config:** Same pattern with `...2` identifiers and `Exec=/bin/false 2`.
- **Dependencies:** Same as variant 1.
- **Integration role:** Enables comparative assertions across multiple activatable units.
- **Risks:** Name/unit mismatch can cause activation misrouting.
- **Study notes:** Useful paired-control with `SystemdActivatable1` and `3`.

## `sources/base-system/dbus/test/data/systemd-activation/com.example.SystemdActivatable3.service.in`
- **Purpose:** Third activatable fixture with explicit AppArmor label metadata.
- **Important symbols/config:** Includes comment that label need not exist; `AssumedAppArmorLabel=@DBUS_TEST_EXEC@/test-apparmor-activation-com.example.SystemdActivatable3`.
- **Dependencies:** Template substitution; handling of permissive send-to-label semantics.
- **Integration role:** Confirms that nonexistent assumed label may still be acceptable for messaging path in this test model.
- **Risks:** Behavioral expectation is subtle and policy-engine dependent.
- **Study notes:** Comment is key: nonexistent label is intentionally non-failing here, unlike denial fixtures.

## `sources/base-system/dbus/test/data/systemd-activation/org.freedesktop.systemd1.service`
- **Purpose:** Stub fixture for the well-known systemd D-Bus name.
- **Important symbols/config:** `Name=org.freedesktop.systemd1`, `Exec=/bin/false`, no `SystemdService=`.
- **Dependencies:** D-Bus service lookup for canonical systemd bus name.
- **Integration role:** Likely prevents real systemd activation side effects during tests by shadowing with a fail-fast stub.
- **Risks:** In environments where real systemd is expected, this stub could alter behavior if leaked outside test scope.
- **Study notes:** Absence of `SystemdService=` is intentional contrast with other fixtures.

