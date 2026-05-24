# Research: sources/base-system/shadow/tests/newusers/26_create_user_error_no_remaining_GID/data/newusers.list

Source group: `group-006697-e6a40668d5a4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/newusers/26_create_user_error_no_remaining_GID/data/newusers.err`

- **Purpose:** Expected stderr fixture for a `newusers` negative test where automatic group allocation fails because no GIDs remain.
- **Important symbols/configuration:**  
  - `"Can't get unique GID (no more available GIDs)"` is the primary failure condition.  
  - `"line 3: can't create group"` ties failure to the 3rd input record.  
  - `"error detected, changes ignored"` indicates transactional rollback behavior (no partial apply).
- **Dependencies:** Depends on `newusers` error text format and test harness logic that compares command stderr to this fixture.
- **Integration role:** Acts as an assertion oracle for test `26_create_user_error_no_remaining_GID`; validates both detection of GID exhaustion and abort semantics.
- **Risks:**  
  - Fragile against upstream wording/punctuation changes or localization.  
  - If stderr matching is strict, minor message changes can cause false negatives without behavioral regressions.
- **Study notes:** Confirms expected all-or-nothing behavior under resource exhaustion; useful when auditing account-management safety guarantees.

### FILE: `sources/base-system/shadow/tests/newusers/26_create_user_error_no_remaining_GID/data/newusers.list`

- **Purpose:** Input fixture for `newusers` with three user creation entries intended to drive group creation/allocation paths.
- **Important symbols/configuration:**  
  - Record format appears to follow `login:password:uid:gid:gecos:home:shell`.  
  - `uid` and `gid` fields are empty (`:::`), forcing default/auto allocation behavior.  
  - Three users (`foo1`, `foo2`, `foo3`) are provided; failure reported at line 3 in expected stderr.
- **Dependencies:** Parsed by `newusers`; behavior depends on system/account DB state prepared by the surrounding test harness (specifically exhausted GID space).
- **Integration role:** Scenario driver paired with `newusers.err`; supplies deterministic line-numbered input for failure-path validation.
- **Risks:**  
  - Test outcome is state-sensitive if harness isolation is weak (GID range/setup must be controlled).  
  - Plaintext password placeholders may be harmless in tests but can be misread if reused outside fixture context.
- **Study notes:** Key detail is omission of explicit IDs, which intentionally exercises allocator limits rather than explicit invalid values.

