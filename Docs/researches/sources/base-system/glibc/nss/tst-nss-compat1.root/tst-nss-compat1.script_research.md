# Research: sources/base-system/glibc/nss/tst-nss-compat1.root/tst-nss-compat1.script

Source group: `group-002496-807086fedfce`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/glibc/nss/tst-nss-compat1.root/tst-nss-compat1.script`

- **Purpose**
  - Stages a test NSS module into the test root so the `tst-nss-compat1` environment can load it at runtime.

- **Important symbols / configuration**
  - `cp $B/nss/libnss_test1.so $L/libnss_test1.so.2`
  - `$B`: source/build location (inferred from usage).
  - `$L`: target runtime root/library location (inferred from usage).
  - Target name `libnss_test1.so.2` matches glibc NSS soname-style loading expectations.

- **Dependencies**
  - Requires `cp` from coreutils.
  - Requires built artifact at `$B/nss/libnss_test1.so`.
  - Assumes destination directory for `$L/libnss_test1.so.2` exists and is writable.

- **Integration role**
  - Part of test setup scripting under the test-root tree.
  - Connects the compiled test NSS backend to runtime name-service resolution behavior exercised by the associated NSS compat test.

- **Risks**
  - If `$B`/`$L` are unset or wrong, copy fails or writes to unintended path.
  - Missing source `.so` causes hard setup failure.
  - ABI/name mismatch (if loader expects different soname) would cause runtime test failures even if copy succeeds.

- **Study notes**
  - This script is intentionally minimal: it is a fixture-prep step, not test logic.
  - Useful follow-up is checking where `$B`/`$L` are defined and how `libnss_test1.so.2` is referenced by the test’s NSS configuration.

