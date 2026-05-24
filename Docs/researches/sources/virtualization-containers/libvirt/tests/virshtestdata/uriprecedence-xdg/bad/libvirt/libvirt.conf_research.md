# Research: sources/virtualization-containers/libvirt/tests/virshtestdata/uriprecedence-xdg/bad/libvirt/libvirt.conf

Source group: `group-032241-b97b157e1a5e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/virshtestdata/uriprecedence-xdg/bad/libvirt/libvirt.conf`

**Purpose**
- Test fixture for `virsh` URI precedence behavior in an XDG-config scenario.
- Marked under `bad/`, so this config is intentionally malformed/invalid for negative-path testing.

**Important symbols / configuration**
- `uri_default="test:///default?bad_uri"`
- `uri_default` is the key signal: it sets a default libvirt connection URI.
- Value includes query text `?bad_uri`, likely intended to trigger URI parsing/validation failure.

**Dependencies**
- Consumed by libvirt/virsh test harness in `tests/virshtestdata`.
- Depends on URI parsing/precedence logic in virsh/libvirt config loader.
- Path placement under `.../xdg/.../libvirt/libvirt.conf` implies XDG config discovery is part of test setup.

**Integration role**
- Provides a deterministic “bad default URI” input for precedence tests.
- Helps verify that when XDG `libvirt.conf` contributes an invalid URI, the system either rejects it cleanly or correctly prefers higher-precedence URI sources (per test expectation).

**Risks**
- If parser behavior changes, this fixture may stop representing a “bad” URI and weaken negative coverage.
- Ambiguity risk: without adjacent test assertions, it is unclear whether expected outcome is hard failure vs fallback to another URI source.

**Study notes**
- Cross-read corresponding `good/` and other precedence fixtures to map exact expected order and fallback behavior.
- Confirm how `test:///...` URIs are validated in this codepath and whether query components are allowed in normal cases.

