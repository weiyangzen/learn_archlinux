# Research: sources/base-system/glibc/nss/tst-reload1.root/etc/nsswitch.conf2

Source group: `group-002508-3f192e855050`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/glibc/nss/tst-reload1.root/etc/nsswitch.conf`

- **Purpose**: Baseline NSS routing config for the `tst-reload1` test root; directs lookups to a custom backend named `test1`.
- **Important symbols/configuration**:
  - `passwd: test1`
  - `group: test1`
  - `hosts: test1`
  These replace typical `files`, `dns`, or `compat` chains with a single test module.
- **Dependencies**:
  - A loadable NSS module matching `test1` naming conventions (typically `libnss_test1.so*`) available in the test runtime.
  - glibc NSS dispatch behavior for `passwd`, `group`, and `hosts` databases.
- **Integration role**: Acts as one side of a reload/switch scenario; likely paired with `nsswitch.conf2` to verify glibc re-reads config and changes active NSS backends.
- **Risks**:
  - Missing `test1` module causes lookup failures.
  - No fallback sources defined, so any module error is immediately user-visible in test behavior.
- **Study notes**:
  - Compare with `nsswitch.conf2` to confirm test intent is backend transition (`test1` -> `test2`).
  - Check harness logic for when/how this file is swapped or reloaded.

### FILE: `sources/base-system/glibc/nss/tst-reload1.root/etc/nsswitch.conf2`

- **Purpose**: Alternate NSS routing config used to test runtime reload behavior by switching all key databases to backend `test2`.
- **Important symbols/configuration**:
  - `passwd: test2`
  - `group: test2`
  - `hosts: test2`
- **Dependencies**:
  - Corresponding NSS module for `test2` (typically `libnss_test2.so*`).
  - Test harness mechanism that activates this second config (rename/copy/env-controlled root).
- **Integration role**: Provides the “after reload” state in `tst-reload1`; enables assertions that glibc stops using `test1` and starts using `test2`.
- **Risks**:
  - If both modules return similar outputs, reload regressions may be masked.
  - Incomplete swap timing can create flaky outcomes if lookups race config replacement.
- **Study notes**:
  - Validate that test fixtures intentionally make `test1` and `test2` distinguishable.
  - Inspect related test code for explicit cache invalidation or retry behavior.

### FILE: `sources/base-system/glibc/nss/tst-reload1.root/etc/services`

- **Purpose**: Minimal `/etc/services` fixture containing one canonical service mapping.
- **Important symbols/configuration**:
  - `http 80/tcp`
- **Dependencies**:
  - Consumers calling `getservbyname`/`getservbyport` via glibc service database handling.
  - If `services` NSS source is consulted, this file must be visible in the test root.
- **Integration role**: Stabilizes service-resolution environment for the test root; avoids host-system `/etc/services` variability.
- **Risks**:
  - Sparse content may break tests that assume additional service aliases.
  - If NSS pathing accidentally escapes test root, results may differ from fixture expectations.
- **Study notes**:
  - Confirm whether `tst-reload1` actually touches service lookups or this is just standard root fixture scaffolding.
  - If service lookup is tested, ensure expected values only rely on `http 80/tcp`.

