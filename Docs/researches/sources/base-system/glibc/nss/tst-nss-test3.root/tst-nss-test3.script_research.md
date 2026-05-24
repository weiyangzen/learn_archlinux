# Research: sources/base-system/glibc/nss/tst-nss-test3.root/tst-nss-test3.script

Source group: `group-002505-cd5363d5aa01`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/glibc/nss/tst-nss-test3.root/tst-nss-test3.script`

- **Purpose**: Prepares the test root for `tst-nss-test3` by staging NSS test modules into the runtime library directory with expected SONAME-style filenames.
- **Key symbols/configuration**:
  - Uses environment variables:
    - `$B`: build output root (source of compiled NSS test DSOs).
    - `$L`: target library directory inside test root.
  - Copies:
    - `libnss_test1.so` → `libnss_test1.so.2`
    - `libnss_test2.so` → `libnss_test2.so.2`
- **Dependencies**:
  - Built artifacts must already exist at `$B/nss/libnss_test1.so` and `$B/nss/libnss_test2.so`.
  - Destination directory `$L` must exist and be writable.
  - Standard `cp` utility available in test environment.
- **Integration role**:
  - Enables NSS lookup testing against controlled test backends by placing versioned module filenames where glibc NSS loader expects them.
  - Likely part of a hermetic test-root setup sequence before executing `tst-nss-test3`.
- **Risks/fragility**:
  - No error handling or directory creation; missing files/dirs will fail immediately.
  - Assumes ABI suffix `.2`; if test expectations or module versioning changes, script may break.
  - Blind overwrite behavior could mask stale-state issues if reused test dirs are not cleaned.
- **Study notes**:
  - Verify where `$B`/`$L` are defined in surrounding test harness.
  - Cross-check `tst-nss-test3` config (e.g., `nsswitch.conf` and service names) to confirm these two modules are the intended providers.
  - Confirm whether symlink vs copy semantics matter for this test (currently hard copies).

