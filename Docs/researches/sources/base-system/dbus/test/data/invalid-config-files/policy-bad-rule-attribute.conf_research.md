# Research: sources/base-system/dbus/test/data/invalid-config-files/policy-bad-rule-attribute.conf

Source group: `group-001446-6634fc6e4e30`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/dbus/test/data/invalid-config-files/apparmor-bad-attribute.conf`
- **Purpose:** Negative fixture for invalid `<apparmor>` attribute handling.
- **Important symbols/config:** `<apparmor enforcement_style="Judge Dredd"/>` uses a non-schema attribute.
- **Dependencies:** D-Bus busconfig XML parser plus AppArmor-specific config validation path.
- **Integration role:** Ensures parser rejects unknown AppArmor attributes in otherwise minimal valid config.
- **Risks:** If attribute validation regresses, unsupported security knobs could be silently accepted.
- **Study notes:** Pair with valid AppArmor config tests to confirm strict allowlist behavior.

## `sources/base-system/dbus/test/data/invalid-config-files/apparmor-bad-mode.conf`
- **Purpose:** Negative fixture for invalid AppArmor mode value.
- **Important symbols/config:** `<apparmor mode="plaintive"/>` uses an invalid enum-like value.
- **Dependencies:** Same AppArmor mode parser/validator path.
- **Integration role:** Checks semantic validation beyond XML well-formedness.
- **Risks:** Weak enum checks could map bad values to defaults unexpectedly.
- **Study notes:** Useful to verify error path distinguishes unknown value vs unknown attribute.

## `sources/base-system/dbus/test/data/invalid-config-files/bad-attribute-2.conf`
- **Purpose:** Reject unsupported attributes on core elements.
- **Important symbols/config:** `<listen carefully="yes">...` where `carefully` is invalid.
- **Dependencies:** Core `<listen>` element attribute validator.
- **Integration role:** Guards strict schema adherence for transport listeners.
- **Risks:** Silent acceptance could hide typos in production configs.
- **Study notes:** Good baseline for “unknown attribute on known element” behavior.

## `sources/base-system/dbus/test/data/invalid-config-files/bad-attribute.conf`
- **Purpose:** Validate `<limit>` attribute checking.
- **Important symbols/config:** `<limit wildebeest="gnu">5000</limit>` invalid attribute instead of expected schema.
- **Dependencies:** Limit element parser and attribute checker.
- **Integration role:** Confirms limits are declarative by known keys only.
- **Risks:** Misparsed limits could leave resource controls unset.
- **Study notes:** Contrast with `limit-no-name.conf` and `unknown-limit.conf`.

## `sources/base-system/dbus/test/data/invalid-config-files/bad-element.conf`
- **Purpose:** Ensure unknown top-level elements are rejected.
- **Important symbols/config:** `<bees/>` is not a recognized busconfig child.
- **Dependencies:** Top-level element dispatch in config parser.
- **Integration role:** Schema hardening against arbitrary extensions.
- **Risks:** Accepting unknown nodes can mask user mistakes or unsupported features.
- **Study notes:** Simple fixture for element-name allowlist enforcement.

## `sources/base-system/dbus/test/data/invalid-config-files/bad-limit.conf`
- **Purpose:** Test numeric parsing for limit values.
- **Important symbols/config:** `<limit name="max_names_per_connection">as many as you like</limit>`.
- **Dependencies:** String-to-integer conversion and limit validation.
- **Integration role:** Ensures non-numeric text is rejected.
- **Risks:** Lenient conversion could produce undefined or default values.
- **Study notes:** Works with other numeric-edge fixtures (`negative`, `ludicrous`, `non-numeric`).

## `sources/base-system/dbus/test/data/invalid-config-files/badselinux-1.conf`
- **Purpose:** Validate SELinux-related attribute parsing on `<include>`.
- **Important symbols/config:** `<include selinux_root_relative="jomoma">blah</include>` invalid value/type for SELinux flag.
- **Dependencies:** SELinux conditional-include parser; XML + DTD-aware config load path.
- **Integration role:** Prevents malformed SELinux toggles from passing.
- **Risks:** Incorrect include path behavior under SELinux contexts.
- **Study notes:** Compare with `badselinux-2.conf` for parallel boolean/enum validation.

## `sources/base-system/dbus/test/data/invalid-config-files/badselinux-2.conf`
- **Purpose:** Reject invalid `if_selinux_enabled` value.
- **Important symbols/config:** `<include if_selinux_enabled="moo">blah</include>`.
- **Dependencies:** Conditional include attribute validator.
- **Integration role:** Verifies strict truthy/falsey parsing rules.
- **Risks:** Wrong include activation under SELinux-capable systems.
- **Study notes:** Useful for testing boolean attribute normalization rules.

## `sources/base-system/dbus/test/data/invalid-config-files/circular-1.conf`
- **Purpose:** Circular include detection (self-cycle entry point).
- **Important symbols/config:** `<include>circular-1.conf</include>`.
- **Dependencies:** Include loader with recursion/cycle tracking.
- **Integration role:** Ensures include graph termination safeguards.
- **Risks:** Infinite recursion or stack/resource exhaustion.
- **Study notes:** Direct self-cycle case; complement to indirect cycle files.

## `sources/base-system/dbus/test/data/invalid-config-files/circular-2.conf`
- **Purpose:** Indirect include cycle fixture part A.
- **Important symbols/config:** Includes `circular-3.conf`.
- **Dependencies:** Same include graph cycle detector.
- **Integration role:** With `circular-3.conf`, verifies multi-file cycle handling.
- **Risks:** Detector that only catches self-loops may miss this.
- **Study notes:** Must be evaluated with `circular-3.conf` as a pair.

## `sources/base-system/dbus/test/data/invalid-config-files/circular-3.conf`
- **Purpose:** Indirect include cycle fixture part B.
- **Important symbols/config:** Includes `circular-2.conf`.
- **Dependencies:** Include recursion tracking across file stack.
- **Integration role:** Completes 2-file cycle for negative testing.
- **Risks:** Re-include without visited tracking can loop indefinitely.
- **Study notes:** Confirms canonical path normalization matters in cycle checks.

## `sources/base-system/dbus/test/data/invalid-config-files/double-attribute.conf`
- **Purpose:** Reject duplicate XML attributes on one element.
- **Important symbols/config:** `<limit ... name="..." name="...">`.
- **Dependencies:** XML parser well-formedness rules and/or higher-level config reader.
- **Integration role:** Catches malformed XML that may fail before semantic validation.
- **Risks:** If parser error handling changes, test expectations can drift.
- **Study notes:** Good discriminator between XML-layer vs schema-layer failures.

## `sources/base-system/dbus/test/data/invalid-config-files/impossible-send.conf`
- **Purpose:** Validate policy rule attribute compatibility.
- **Important symbols/config:** `<allow send_broadcast="true" send_destination="com.example.Bees"/>` contradictory combo.
- **Dependencies:** Policy rule semantic validator for send_* fields.
- **Integration role:** Ensures mutually exclusive message-match constraints are enforced.
- **Risks:** Invalid rules could silently broaden/narrow access control.
- **Study notes:** Track as “semantic contradiction” rather than syntax error.

## `sources/base-system/dbus/test/data/invalid-config-files/limit-no-name.conf`
- **Purpose:** Require mandatory `name` on `<limit>`.
- **Important symbols/config:** Bare `<limit/>`.
- **Dependencies:** Limit element required-attribute checker.
- **Integration role:** Prevents anonymous limits that cannot be applied.
- **Risks:** Missing-name fallback behavior could mask config mistakes.
- **Study notes:** Minimal fixture for required attribute enforcement.

## `sources/base-system/dbus/test/data/invalid-config-files/ludicrous-limit.conf`
- **Purpose:** Integer range validation for limit values.
- **Important symbols/config:** Very large `3123123123` value for `max_names_per_connection`.
- **Dependencies:** Numeric parser with bounds checks (int range).
- **Integration role:** Ensures overflow-prone values are rejected.
- **Risks:** Overflow/wrap bugs could create unsafe runtime limits.
- **Study notes:** Comment indicates cross-type boundary intent (int vs long).

## `sources/base-system/dbus/test/data/invalid-config-files/negative-limit.conf`
- **Purpose:** Reject invalid negative resource limits.
- **Important symbols/config:** `<limit ...>-1</limit>`.
- **Dependencies:** Numeric sign/range validation.
- **Integration role:** Enforces non-negative constraints on named limits.
- **Risks:** Negative values might be treated as sentinel/unlimited accidentally.
- **Study notes:** Distinct from overflow and non-numeric cases.

## `sources/base-system/dbus/test/data/invalid-config-files/non-numeric-limit.conf`
- **Purpose:** Another non-numeric limit-value negative case.
- **Important symbols/config:** `<limit ...>bees</limit>`.
- **Dependencies:** String-to-number conversion failure path.
- **Integration role:** Confirms parser consistently rejects arbitrary tokens.
- **Risks:** Inconsistent handling across locales/parsers could appear.
- **Study notes:** Overlaps `bad-limit.conf`; useful for message/coverage variety.

## `sources/base-system/dbus/test/data/invalid-config-files/not-well-formed.conf`
- **Purpose:** XML well-formedness failure fixture.
- **Important symbols/config:** Mismatched closing tag `<user>... </foo>`.
- **Dependencies:** XML parser before D-Bus semantic checks.
- **Integration role:** Verifies early hard-fail on malformed XML.
- **Risks:** If error propagation is weak, diagnostics may be misleading.
- **Study notes:** Useful control separating syntax failure from schema failure.

## `sources/base-system/dbus/test/data/invalid-config-files/policy-bad-at-console.conf`
- **Purpose:** Validate allowed values for `policy at_console`.
- **Important symbols/config:** `at_console="somewhere in the vicinity"` invalid value.
- **Dependencies:** Policy scope attribute parser.
- **Integration role:** Enforces strict policy selector semantics.
- **Risks:** Bad selectors could create unintended access domains.
- **Study notes:** Value-domain test on policy-level attributes.

## `sources/base-system/dbus/test/data/invalid-config-files/policy-bad-attribute.conf`
- **Purpose:** Reject unknown attributes on `<policy>`.
- **Important symbols/config:** `<policy hat="top"/>`.
- **Dependencies:** Policy attribute allowlist.
- **Integration role:** Prevents typo/unsupported policy selectors from being ignored.
- **Risks:** Silent ignore could produce unexpectedly permissive/default policy behavior.
- **Study notes:** Structural counterpart to bad rule-attribute tests.

## `sources/base-system/dbus/test/data/invalid-config-files/policy-bad-context.conf`
- **Purpose:** Validate accepted `context` values.
- **Important symbols/config:** `context="apropos of nothing"` invalid context token.
- **Dependencies:** Policy context enum/parser.
- **Integration role:** Ensures rule blocks bind only to known contexts.
- **Risks:** Unknown context handling may drop or misapply rules.
- **Study notes:** Important for default vs mandatory context targeting correctness.

## `sources/base-system/dbus/test/data/invalid-config-files/policy-bad-rule-attribute.conf`
- **Purpose:** Reject unsupported attributes on policy rules.
- **Important symbols/config:** `<allow species="stoat"/>`.
- **Dependencies:** `<allow>/<deny>` rule attribute validator.
- **Integration role:** Keeps policy rule grammar strict.
- **Risks:** Unknown rule keys might be ignored, creating false sense of enforcement.
- **Study notes:** Good for testing explicit “no valid matcher/action provided” semantics.

## `sources/base-system/dbus/test/data/invalid-config-files/policy-contradiction.conf`
- **Purpose:** Detect invalid combination of policy selectors.
- **Important symbols/config:** `<policy user="root" at_console="true"/>` mixed selectors.
- **Dependencies:** Policy header semantic compatibility checks.
- **Integration role:** Ensures one coherent target scope per policy block.
- **Risks:** Ambiguous selector precedence could alter authorization unexpectedly.
- **Study notes:** Similar class to impossible mixed send/receive rule contradictions.

## `sources/base-system/dbus/test/data/invalid-config-files/policy-member-no-path.conf`
- **Purpose:** Enforce dependent rule fields.
- **Important symbols/config:** `<deny send_member="Reboot"/>` without required complementary path/interface constraints.
- **Dependencies:** Rule semantic validator for send_* combinations.
- **Integration role:** Prevents under-specified member-only matching rules.
- **Risks:** Underconstrained rules can match too broadly or be nonsensical.
- **Study notes:** Check against docs/tests defining required companion attributes.

## `sources/base-system/dbus/test/data/invalid-config-files/policy-mixed.conf`
- **Purpose:** Reject mixing connection-identity and message-rule attributes in one rule.
- **Important symbols/config:** `<allow user="*" own="com.example.Bees"/>`.
- **Dependencies:** Rule-class separation logic (connection admission vs message/name ownership).
- **Integration role:** Preserves clear policy rule typing.
- **Risks:** Mixed semantics can create confusing, non-deterministic policy application.
- **Study notes:** Good fixture for parser-stage classification of rule intent.

## `sources/base-system/dbus/test/data/invalid-config-files/policy-no-attributes.conf`
- **Purpose:** Ensure `<policy>` has a required selector/context attribute.
- **Important symbols/config:** Empty `<policy/>`.
- **Dependencies:** Policy element required-attribute checks.
- **Integration role:** Blocks orphan policy blocks with undefined scope.
- **Risks:** Empty policies might be treated as defaults unexpectedly.
- **Study notes:** Minimal negative case for policy header requirements.

## `sources/base-system/dbus/test/data/invalid-config-files/policy-no-rule-attribute.conf`
- **Purpose:** Require meaningful match/action attributes on `<allow>` rule.
- **Important symbols/config:** Empty `<allow/>` inside default policy.
- **Dependencies:** Rule-level required attribute/matcher validation.
- **Integration role:** Prevents no-op or ambiguous policy rules.
- **Risks:** Empty allow could be misread as global allow if bug exists.
- **Study notes:** Critical for least-privilege policy correctness.

## `sources/base-system/dbus/test/data/invalid-config-files/send-and-receive.conf`
- **Purpose:** Reject combining send and receive match families in one rule.
- **Important symbols/config:** `<allow receive_type="signal" send_destination="com.example.Bees"/>`.
- **Dependencies:** Policy rule semantic consistency checks.
- **Integration role:** Enforces rule directionality (send vs receive).
- **Risks:** Mixed direction rules can bypass intended authorization model.
- **Study notes:** Semantically parallel to `impossible-send.conf`.

## `sources/base-system/dbus/test/data/invalid-config-files/truncated-file.conf`
- **Purpose:** Fixture for abrupt EOF / truncated XML parsing failure.
- **Important symbols/config:** `<include ignore_missing="y` ends mid-attribute/string.
- **Dependencies:** XML tokenizer/parser robustness and error reporting.
- **Integration role:** Validates graceful failure on partial/corrupted files.
- **Risks:** Parser crashes, misleading diagnostics, or partial config acceptance.
- **Study notes:** Important for resilience against filesystem corruption or interrupted writes.

## `sources/base-system/dbus/test/data/invalid-config-files/unknown-limit.conf`
- **Purpose:** Reject unsupported limit names.
- **Important symbols/config:** `<limit name="max_bees">5000</limit>` unknown limit key.
- **Dependencies:** Limit-name registry/allowlist.
- **Integration role:** Ensures only implemented resource controls are accepted.
- **Risks:** Unknown limits being ignored can mislead operators about protection in effect.
- **Study notes:** Distinct from malformed values; this is valid type, invalid key.

