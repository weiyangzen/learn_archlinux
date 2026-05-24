# Research: sources/desktop/qtbase/src/corelib/doc/snippets/qmessageauthenticationcode/main.cpp

Source group: `group-014164-877b52b4768f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/src/corelib/doc/snippets/qmessageauthenticationcode/main.cpp`

### Purpose
Demonstration snippet for Qt Core docs showing how to compute an HMAC (message authentication code) with `QMessageAuthenticationCode` using SHA-256, both incrementally and via the static convenience API.

### Important symbols / configuration
- `QCoreApplication app(argc, argv);`
  - Minimal Qt app bootstrap (required pattern for many Qt examples, though no event loop usage here).
- `QByteArray key`, `QByteArray message`
  - Sample secret and payload.
- `QMessageAuthenticationCode code(QCryptographicHash::Sha256, key);`
  - Configures MAC algorithm (`Sha256`) and secret key.
- `code.addData(message);`
  - Incremental input API (supports streaming/chunked data in real use).
- `code.result().toHex();`
  - Final MAC bytes converted to hex; inline comment gives expected known digest.
- `QMessageAuthenticationCode::hash(message, key, QCryptographicHash::Sha256).toHex();`
  - One-shot equivalent for simple cases.

### Dependencies
- `#include <QtCore>`
  - Pulls in `QCoreApplication`, `QByteArray`, `QMessageAuthenticationCode`, `QCryptographicHash`.
- No external/non-Qt dependencies.

### Integration role
- Lives under `doc/snippets`, so it is documentation/example material, not production runtime code.
- Serves as canonical usage reference for Qt users implementing HMAC in Qt Core.

### Risks / caveats
- Uses hard-coded demo key `"key"`; unsuitable for real security usage.
- Does not check/print return values; intended for snippet brevity, not operational robustness.
- `result()` finalization semantics are not explained here; readers should verify lifecycle behavior when reusing the object for multiple messages.

### Study notes
- Compare incremental API (`addData` + `result`) vs one-shot `hash` for large-stream vs simple-message use cases.
- The expected digest comment is a useful test vector for validating cross-language interoperability.
- Good entry point for tracing Qt HMAC internals from public API to `QCryptographicHash` backend behavior.

