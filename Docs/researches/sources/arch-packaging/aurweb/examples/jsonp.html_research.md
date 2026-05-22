# Research: `sources/arch-packaging/aurweb/examples/jsonp.html`

## Purpose
Manual browser test page for aurweb RPC JSONP callback behavior. It builds a JSONP request and logs callback data to the developer console.

## Important symbols/config
- `rpcCallback(data)`: JSONP callback sink (`console.log`).
- `createJSONP(event)`: form-submit handler that creates a `<script>` element dynamically.
- Query shape: `?v=5&type=search&arg=<input>&callback=rpcCallback`.
- Default RPC prefix value: `https://localhost:8444/rpc`.
- Inline styles define a fixed-width (`460px`) centered testing form.

## Dependencies
- Browser JavaScript runtime with DOM APIs.
- Reachable aurweb RPC endpoint supporting JSONP callback parameter.
- TLS localhost endpoint expected by default example value.

## Integration role
Developer QA artifact for validating legacy cross-origin JSONP flow in aurweb RPC search responses.

## Risks
- Input value is concatenated without URL encoding; special characters can break query semantics.
- JSONP itself executes remote script in page context; inherently high-risk if endpoint is untrusted/compromised.
- No UI error handling for network or callback failures.

## Study notes
Useful for quick smoke tests and regression checks where JSONP compatibility must be preserved, but modern CORS + JSON should be preferred for new clients.
