---
name: python-web
description: Traps and good habits for Python web projects with Django, FastAPI or Flask: async, sessions, validation and migrations. Use for Python servers.
---

# Python web

Official: https://docs.djangoproject.com, https://fastapi.tiangolo.com, https://flask.palletsprojects.com

## Python

- Use the project's tool for packages (uv, poetry, pip-tools, pip) and its virtual environment. Never install into the system.
- No changeable default values: `def f(items=None)`.
- Catch the exact error. `except Exception: pass` hides bugs.
- Use time with time zone, `Decimal` for money, `pathlib` for paths, `with` for files.
- Never use `pickle`, `eval` or `yaml.load` on outside data.

## FastAPI

- In an `async def` route every slow call must be async. Blocking code there stops all requests. With a blocking library use a normal `def`.
- Know the Pydantic version: v1 has `.dict()` and `@validator`, v2 has `.model_dump()` and `@field_validator`.
- Use separate models for input, saved data and output. Set the output model so private fields can not leak.
- One database session per request, through a dependency. Load related data on purpose, since lazy loading fails in async sessions.
- Background tasks end with the process. Important work belongs in a queue.

## Django

- `select_related` for one, `prefetch_related` for many. Watch the number of queries.
- Make migrations with every model change and read them. Set the custom user model at the very start.
- Permission checks per object: filter by the user, `get_object_or_404(Order, pk=pk, user=request.user)`.
- `F()` and `select_for_update()` for counters and stock. `transaction.on_commit` to start jobs.
- `DEBUG = False`, exact `ALLOWED_HOSTS`, and `manage.py check --deploy` before release.
- In Django REST Framework set default permissions to closed. Never use `fields = "__all__"` for input.

## Flask

Use the application factory and blueprints. Turn on CSRF protection for forms. Never run the built-in server or debug mode live.

## Check

`pytest`, type check and lint as the project does, and a test that no migration is missing (`makemigrations --check`).

## Always

Check the exact installed version first and read the official guide for **that** version. The project's own style wins over this page. Changing a version or adding a library is the user's decision.
