# Research: `sources/arch-packaging/aurweb/aurweb/captcha.py`

## Purpose
Implements aurweb CAPTCHA generation/verification helpers and registers Jinja filters used by templates.

## Important Symbols / Config
- `get_captcha_salts()`: derives six salts from current user count (`aurweb-{count-i}`).
- `get_captcha_token(salt)`: 3-char token from MD5(salt).
- `get_captcha_challenge(salt)`: command-line style challenge string referencing pacman output transform.
- `get_captcha_answer(token)`: deterministic answer based on templated pacman banner MD5 hash.
- Jinja filters:
- `captcha_salt` -> latest salt.
- `captcha_cmdline` -> challenge string.

## Dependencies
- `hashlib`, `jinja2.pass_context`, SQLAlchemy `func`.
- Internal: `aurweb.db.query`, `aurweb.models.User`, `aurweb.templates.register_filter`.

## Integration Role
Bridges backend CAPTCHA logic with frontend rendering via template filters.

## Risks
- Uses MD5 and short tokens/answers by design; security relies on challenge obscurity rather than cryptographic strength.
- Salts tied to global user count may be somewhat predictable around registration activity.

## Study Notes
Review the matching verification call-sites in account registration routes to confirm full challenge-response flow and replay resistance.
