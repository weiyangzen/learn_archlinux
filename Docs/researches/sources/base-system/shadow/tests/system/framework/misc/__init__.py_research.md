# Research: sources/base-system/shadow/tests/system/framework/misc/__init__.py

Source group: `group-007266-b937dfe8b3ba`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/system/framework/misc/__init__.py`

**Purpose**
- Provides small test-framework utility helpers used across system tests: generic list normalization, string-list conversion, UTC day count since Unix epoch, and a shadow-password regex source.

**Important symbols / configuration**
- `to_list(value)`:
  - Normalizes `None -> []`, `list -> unchanged`, scalar/object -> `[value]`.
  - Useful for APIs that accept single-or-multiple inputs.
- `to_list_of_strings(value)`:
  - Composes `to_list` + `str(...)` conversion for each item.
- `days_since_epoch()`:
  - Computes integer day delta from `1970-01-01T00:00:00Z` to current UTC time.
- `shadow_password_pattern()`:
  - Returns raw regex string: `r"^\$(?:\w)\$[^$]*\$[\w./]+(?:\$[\w./]+)?$"`.

**Dependencies**
- Standard library only: `datetime`, `typing.Any`.
- No third-party or project-local imports beyond this module itself.

**Integration role**
- Serves as shared glue utilities for test code, reducing repeated coercion/parsing logic.
- `shadow_password_pattern()` likely supports assertions against `/etc/shadow`-style hash formatting in system tests.

**Risks / edge cases**
- `to_list` only treats Python `list` specially; tuples/sets/generators become single wrapped elements, which may surprise callers.
- `to_list_of_strings` can silently stringify complex objects (possible loss of semantic intent).
- `days_since_epoch` returns coarse day granularity; timezone-safe (UTC), but unsuitable for sub-day precision checks.
- Regex in `shadow_password_pattern()` appears narrow for modern `crypt` variants:
  - Algorithm ID is limited to a single `\w` character.
  - Optional parameter segment handling is simplistic; may reject valid multi-part formats or accept unintended forms.

**Study notes**
- Verify real hash formats expected by this test suite (e.g., yescrypt / SHA variants) against this regex before relying on strict validation.
- If broader iterable support is needed, consider whether `to_list` should accept `Sequence`/`Iterable` semantics explicitly.

---

## `sources/base-system/shadow/tests/system/framework/misc/errors.py`

**Purpose**
- Defines a framework-specific exception (`ExpectScriptError`) for failures reported by expect-script execution paths.

**Important symbols / configuration**
- `class ExpectScriptError(Exception)`:
  - Constructor stores `self.code`.
  - If `msg` is absent, maps numeric code through `code_to_message`.
- `code_to_message(code)` mapping:
  - `201` → `"Timeout, unexpected output"`
  - `202` → `"Unexpected end of file"`
  - `203` → `"Unexpected code path"`
  - default → `"Unknown error code"`

**Dependencies**
- No external dependencies; pure Python.
- Uses `match` statement (Python 3.10+ requirement).

**Integration role**
- Centralizes translation of expect-runner exit/error codes into readable exception text.
- Likely thrown by process wrappers around Tcl/expect scripts and surfaced in test failures for debugging.

**Risks / edge cases**
- Mapping is hardcoded and partial; newly introduced expect codes will degrade to generic `"Unknown error code"` unless updated.
- `code_to_message` is an instance method though logically static; minor design inconsistency (not functionally harmful).
- Error taxonomy depends on consistent code contract between scripts and Python wrappers.

**Study notes**
- Cross-check all expect scripts for emitted code space and ensure parity with this mapping.
- Consider documenting reserved code ranges or converting mapping to a constant table for easier maintenance/audit.

