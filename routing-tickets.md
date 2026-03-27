# Agent 6 Full-System QA Review & Routing Tickets
**System Status:** `REJECTED ❌` (Conditional resubmission required)
**Test Coverage:** 84.5% (PASS)
**Failed Tests:** 0 (PASS)

---

## TICKET #001
**TARGET AGENT:** Agent 3 (Full-Stack Code)
**VIOLATION:** Input Validation Bypass in REST API
**FILE:** `app/routes/*.py`
**ROOT CAUSE HYPOTHESIS:** The implementation accesses `request.json` directly and passes it to the `**data` SQLAlchemy object bindings without utilizing Marshmallow schema validation mapping as strictly defined in the technical requirements.
**REQUIRED FIX:**
1. Define standard marshmallow schema classes in `app/schemas/`.
2. Intercept `request.json` through `schema.load()` before injecting it into models.
3. Catch `ValidationError` exceptions and return strict HTTP 400 mapping via `error_response()`.

---

## TICKET #002
**TARGET AGENT:** Agent 3 (Full-Stack Code)
**VIOLATION:** Thread-Safety Risk in Background SQL SQLite
**FILE:** `app/config.py`
**ROOT CAUSE HYPOTHESIS:** Since Flask routes run inside a `daemon=True` background `threading.Thread`, but SQLite enforces strict thread-locking by default relative to the initial cursor origin, the URI connections must explicitly allow multithreading.
**REQUIRED FIX:**
1. Expand the SQLAlchemy configuration in config classes: `SQLALCHEMY_ENGINE_OPTIONS = {'connect_args': {'check_same_thread': False}}`.

---

## TICKET #003
**TARGET AGENT:** Agent 2 (UX/UI Design)
**VIOLATION:** Missing Visual Inline Error States
**FILE:** `frontend/templates/*.html` (All static forms)
**ROOT CAUSE HYPOTHESIS:** While `.form-error-msg` is available in `design-system.css`, the actual HTML mockups fail to display visual required asterisks (*) comprehensively or render a pre-populated inline error state for Agent 3 developers to reference natively.
**REQUIRED FIX:**
1. Consistently inject hard-coded `<span style="color:var(--danger)">*</span>` into required `label` DOM elements.
2. Statically construct at least one mock representation of `.form-control.error` visually mapped with `<div class="form-error-msg">` below it.
