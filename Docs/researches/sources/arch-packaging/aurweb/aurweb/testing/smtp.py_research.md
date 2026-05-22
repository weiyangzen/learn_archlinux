# Research: sources/arch-packaging/aurweb/aurweb/testing/smtp.py

## Purpose
Provides fake SMTP client classes (`FakeSMTP`, `FakeSMTP_SSL`) for deterministic email-sending tests without network dependency.

## Important Symbols / Config
- `FakeSMTP` state fields:
  - `emails` list of `(sender, to, decoded_message)` tuples
  - counters: `count`, `ehlo_count`, `quit_count`, `set_debuglevel_count`
  - auth capture: `user`, `passwd`
  - flags: `starttls_enabled`, `use_ssl`
- Methods: `ehlo`, `starttls`, `set_debuglevel`, `login`, `sendmail`, `quit`.
- `__call__` returns `self`, enabling use as drop-in callable factory.
- `FakeSMTP_SSL` sets `use_ssl = True`.

## Dependencies
- Pure Python; no external imports beyond module docstring context.

## Integration Role
Used to monkeypatch `smtplib.SMTP` / `SMTP_SSL` in tests so assertions can inspect outbound email content and connection behavior.

## Risks
- `sendmail` decodes bytes with default UTF-8 and no error handling; non-UTF-8 payloads would fail.
- Class-level flags (`starttls_enabled`, `use_ssl`) may be confusing versus instance-level state.
- Simplified behavior omits exceptions and protocol nuances from real SMTP clients.

## Study Notes
- Counters provide straightforward assertions for transport lifecycle (`ehlo`, `quit`, debuglevel).
- `__call__` design aligns with code paths expecting constructor-like callables.
