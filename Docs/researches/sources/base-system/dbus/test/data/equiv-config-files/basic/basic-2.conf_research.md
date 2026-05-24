# Research: sources/base-system/dbus/test/data/equiv-config-files/basic/basic-2.conf

Source group: `group-001441-02896c694fb7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/dbus/test/data/equiv-config-files/basic/basic-1.conf`

**Purpose**
- Canonical “basic” D-Bus bus configuration fixture used in config-equivalence tests.
- Exercises a broad set of busconfig directives in one file (identity, transports, include behavior, policy, limits).

**Important symbols / configuration**
- `<user>mybususer</user>`: bus daemon user identity.
- `<listen>`:
  - `unix:path=/foo/bar`
  - `tcp:port=1234`
- Include-related:
  - `<includedir>basic.d</includedir>`
  - `<servicedir>/usr/share/foo</servicedir>`
  - `<include ignore_missing="yes">nonexistent.conf</include>` (explicit optional include behavior).
- Policy:
  - `<policy context="default"><allow user="*"/></policy>` (very permissive default user allow rule).
- Limit knobs set explicitly:
  - `max_incoming_bytes`, `max_outgoing_bytes`, `max_message_size`
  - `service_start_timeout`, `auth_timeout`
  - `max_completed_connections`, `max_incomplete_connections`, `max_connections_per_user`
  - `max_pending_service_starts`, `max_names_per_connection`

**Dependencies**
- D-Bus busconfig DTD: `http://www.freedesktop.org/standards/dbus/1.0/busconfig.dtd`
- Relative include directory `basic.d` and referenced optional file `nonexistent.conf` (intentionally absent is plausible from `ignore_missing="yes"` behavior).

**Integration role**
- Serves as the full baseline config that other fixtures can reference/include to verify parser/normalization equivalence.

**Risks / edge cases**
- Contains intentionally permissive policy (`allow user="*"`) not production-safe, but useful for test simplification.
- Optional missing include could hide accidental path issues unless tests assert behavior explicitly.
- Mixed transports (`unix` + `tcp`) and many limit values can expose ordering/merge differences in parsers.

**Study notes**
- Good file for mapping which directives are considered in equivalence comparison.
- Check whether tests treat numeric limits as semantic values only (not whitespace/order sensitive).


## FILE: `sources/base-system/dbus/test/data/equiv-config-files/basic/basic-2.conf`

**Purpose**
- Minimal wrapper fixture that includes `basic-1.conf`, likely to prove that inline config vs included config are equivalent.

**Important symbols / configuration**
- Single directive: `<include>basic-1.conf</include>` inside `<busconfig>`.

**Dependencies**
- Depends directly on sibling file `basic-1.conf`.
- Same D-Bus busconfig DTD declaration as baseline.

**Integration role**
- Paired with `basic-1.conf` in “equiv-config-files” test data to validate include resolution and semantic equivalence.

**Risks / edge cases**
- Relative-path resolution for `basic-1.conf` is critical; test environment must execute with expected working/base directory.
- If include handling differs by parser stage, this file catches those regressions.

**Study notes**
- Use this pair to confirm equivalence logic expands includes before comparing effective configuration.


