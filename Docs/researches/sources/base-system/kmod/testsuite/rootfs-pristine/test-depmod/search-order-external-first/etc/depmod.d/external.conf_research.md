# Research: sources/base-system/kmod/testsuite/rootfs-pristine/test-depmod/search-order-external-first/etc/depmod.d/external.conf

Source group: `group-003499-4830c1abc8aa`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `external.conf` (`sources/base-system/kmod/testsuite/rootfs-pristine/test-depmod/search-order-external-first/etc/depmod.d/external.conf`)

**Purpose**
- Defines an `external` module source mapping for `depmod` test data: kernel versions matching `4\.4\..*` should use `/lib/modules/external` as an external module directory.

**Important symbols / configuration**
- `external 4\.4\..* /lib/modules/external`
- `4\.4\..*` is a regex-like kernel version selector (escaped dots indicate literal `.`).
- `/lib/modules/external` is the configured external module tree path.

**Dependencies**
- Parsed by `depmod` config loader (via `depmod.d` files).
- Depends on kernel version matching behavior and existence/contents of the external module directory in the test rootfs.

**Integration role**
- Supplies the named source (`external`) referenced by search-order config.
- Enables the test case to validate that external modules can be prioritized before other sources for matching kernels.

**Risks**
- Regex mismatch (version not matching `4.4.x`) makes mapping inactive.
- Path assumptions (`/lib/modules/external`) can break if test fixture layout changes.
- Escaping/format sensitivity in config parsing may cause silent fallback behavior.

**Study notes**
- Read together with `search.conf`; this file defines *where* `external` points, while search config defines *when/priority*.
- Verify in tests which kernel release string is injected to ensure this rule actually applies.

---

### `search.conf` (`sources/base-system/kmod/testsuite/rootfs-pristine/test-depmod/search-order-external-first/etc/depmod.d/search.conf`)

**Purpose**
- Sets module lookup precedence for `depmod` in this fixture, explicitly placing `external` first.

**Important symbols / configuration**
- `search external foobar foo built-in`
- Ordered search tokens: `external` → `foobar` → `foo` → `built-in`.

**Dependencies**
- Depends on corresponding source definitions (like `external` in `external.conf`; possibly others elsewhere for `foobar`/`foo`).
- Uses `depmod` search directive semantics to control module resolution order.

**Integration role**
- Core knob for the `search-order-external-first` test scenario.
- Works with `external.conf` to assert that external modules are preferred over other candidate sources and built-ins.

**Risks**
- Undefined source tokens (`foobar`, `foo`) may produce warnings or fallback behavior depending on parser/test harness expectations.
- If `external` mapping is inactive for kernel version, intended “external-first” behavior is not exercised.
- Order changes can alter dependency resolution outcomes in subtle ways.

**Study notes**
- Confirm whether `foobar`/`foo` are intentional dummy entries or defined in other fixture files.
- For debugging, compare generated depmod outputs with and without this ordering to isolate precedence effects.

