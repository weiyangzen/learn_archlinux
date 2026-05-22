# Research: sources/arch-packaging/aurweb/util/sendmail

## Purpose
`sendmail` is a test double for mail delivery. Instead of sending mail, it writes raw mail content from stdin into files under `test-emails/`, producing deterministic per-test artifacts for automated test inspection.

## Important Symbols / Config
- `dir='test-emails'`: output spool directory.
- `filename='email.txt'`: fallback basename when not running under pytest.
- `PYTEST_CURRENT_TEST`: when present, used to derive a test-specific basename.
- Sanitization pipeline: `cut -d ' ' -f 1 | sed -r 's/(\/|\.|,|:)/_/g'`.
- `serial_file="${path}.serial"`: persistent counter tracking file sequence per basename.
- Output email file format: `${path}.${serial}.txt`.

## Dependencies
- Shell runtime: Bash.
- Core utilities: `mkdir`, `echo`, `cat`, `cut`, `sed`.
- Environment dependency: `PYTEST_CURRENT_TEST` variable semantics from pytest.

## Integration Role
- Provides a local mail sink used by tests that invoke a sendmail-compatible command.
- Ensures repeated sends in one test are preserved by serial numbering instead of overwrite.
- Allows assertions over exact generated message payloads without SMTP/network integration.

## Risks / Edge Cases
- Unquoted variable uses (`$PYTEST_CURRENT_TEST`, `$serial_file`) can break on unexpected whitespace/special chars.
- `sed -r` is GNU-style flag; portability to BSD/macOS sed may vary in some environments.
- Concurrent invocations can race on `.serial` updates (no file lock), causing duplicate/missed sequence numbers.
- Sanitization is partial; characters outside `(/ . , :)` are not normalized and may still affect filenames.

## Study Notes
- Script intentionally returns `0` regardless of content, mimicking a successful transport for test isolation.
- Serialization strategy is simple and transparent for debugging, but not atomic.
- Useful fixture pattern when application expects a sendmail binary path.
