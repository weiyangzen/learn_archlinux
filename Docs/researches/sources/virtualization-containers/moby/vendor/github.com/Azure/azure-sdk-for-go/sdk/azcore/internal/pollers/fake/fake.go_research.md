# Research: sources/virtualization-containers/moby/vendor/github.com/Azure/azure-sdk-for-go/sdk/azcore/internal/pollers/fake/fake.go

Source group: `group-032857-13fde3da16fd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/Azure/azure-sdk-for-go/sdk/azcore/internal/pollers/fake/fake.go`

**Purpose**
- Implements an internal Azure SDK long-running operation (LRO) poller for a “Core-Fake-Poller” protocol, primarily for fake/simulated polling flows.
- Supports both fresh creation from an initial HTTP response and rehydration from serialized state.

**Important symbols / configuration**
- `Applicable(resp *http.Response) bool`: Detects fake poller applicability via `shared.HeaderFakePollerStatus` response header.
- `CanResume(token map[string]any) bool`: Resume discriminator; requires `"fakeURL"` in token.
- `type Poller[T any]`:
  - `APIName` (`json:"apiName"`): captured from context key `shared.CtxAPINameKey{}`.
  - `FakeURL` (`json:"fakeURL"`): synthesized status URL.
  - `FakeStatus` (`json:"status"`): current LRO state.
  - `resp`: last HTTP response (not serialized).
- `const lroStatusURLSuffix = "/get/fake/status"`: appended to request path to build polling endpoint.
- `New[T](pl, resp)`:
  - `resp == nil` path enables empty instance for resume.
  - Validates fake-status header and API name context value.
  - Builds `FakeURL` as `scheme://host/path + suffix + original query`.
- `Done()`: terminal-state check via `poller.IsTerminalState`.
- `Poll(ctx)`: calls `pollers.PollHelper`, validates status code + fake-status header, updates `resp`/`FakeStatus`.
- `Result(ctx, out)`:
  - `204 No Content` => success with no body.
  - failed status => `exported.NewResponseError`.
  - otherwise delegates to `pollers.ResultHelper`.
- `SanitizePollerPath(path)`: removes fake suffix; coupled to `lroStatusURLSuffix`.

**Dependencies**
- Internal Azure SDK packages:
  - `internal/pollers`, `internal/shared`, `internal/log`, `internal/exported`
  - `sdk/internal/poller` for status/state logic.
- Standard lib: `context`, `errors`, `fmt`, `net/http`, `strings`.

**Integration role**
- One poller strategy among azcore internal LRO pollers; selected when fake-status header exists.
- Relies on pipeline execution + API name propagation in context for poll requests.
- Participates in LRO serialization/resume using `apiName`, `fakeURL`, `status` fields.

**Risks / edge cases**
- Hard dependency on `CtxAPINameKey` presence and string type; missing/wrong type fails `New`.
- Missing `Fake-Poller-Status` header in initial or poll responses hard-fails.
- `SanitizePollerPath()` must stay consistent with `lroStatusURLSuffix` (explicit code comment warns about this coupling).
- `Result()` dereferences `p.resp`; calling before any valid response population may panic if `p.resp` is nil.
- `FakeURL` is path/query derived from original request; unusual URL forms could affect polling endpoint correctness.

**Study notes**
- This is intentionally protocol-specific and minimal; most generic LRO mechanics are delegated (`PollHelper`, `ResultHelper`, `poller` state helpers).
- Resume model is simple: token presence of `fakeURL` gates compatibility; actual field rehydration is expected elsewhere in the SDK flow.


