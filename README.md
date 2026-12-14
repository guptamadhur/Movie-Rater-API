# Movie Rater API

Use Python 3.12. Back up any existing SQLite database and local settings outside the checkout before upgrading. The repository no longer tracks local databases or virtual environments. Restore your own database before migrating if you want to keep existing records.

```sh
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
export SECRET_KEY="$(python -c 'import secrets; print(secrets.token_urlsafe(64))')"
python manage.py migrate
python manage.py test
python manage.py runserver
```

Set a stable `SECRET_KEY` in the deployment environment. Use `DATABASE_URL` for PostgreSQL or leave it unset for local SQLite. Set `DEBUG=True` only for local development. Run `python manage.py collectstatic --noinput` before serving with Gunicorn and WhiteNoise.

Register at `/api/users/`, obtain a token at `/auth/` and use the `Authorization: Token <token>` header for `/api/movies/` and `/api/ratings/`.
