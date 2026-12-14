# Movie Rater API

Movie Rater is a Django 6.1.4 REST API for user registration, movie listings, and authenticated movie ratings. It requires Python 3.12 or newer. Dependencies are pinned in `requirements.txt`.

## Local setup

Back up any existing SQLite database and local settings outside the checkout before upgrading. The repository does not track local databases or virtual environments. Restore your database before migrating if you want to keep existing records.

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
export SECRET_KEY="$(python -c 'import secrets; print(secrets.token_urlsafe(64))')"
python manage.py migrate
python manage.py test
python manage.py runserver
```

`SECRET_KEY` is required. Set a stable value in the deployment environment. The API uses SQLite when `DATABASE_URL` is unset. Set `DATABASE_URL` to use PostgreSQL. `DEBUG` defaults to `False`. Set `DEBUG=True` only for local development. Before serving with Gunicorn and WhiteNoise, run the following command to collect static files.

```sh
python manage.py collectstatic --noinput
```

## API usage

Register a user and obtain an authentication token.

```sh
curl -X POST http://127.0.0.1:8000/api/users/ \
  -H 'Content-Type: application/json' \
  -d '{"username":"viewer","password":"choose-a-password"}'

curl -X POST http://127.0.0.1:8000/auth/ \
  -H 'Content-Type: application/json' \
  -d '{"username":"viewer","password":"choose-a-password"}'
```

Include the returned token as `Authorization: Token <token>` for movie and rating endpoints. For example, list movies and rate a movie.

```sh
curl http://127.0.0.1:8000/api/movies/ \
  -H 'Authorization: Token <token>'

curl -X POST http://127.0.0.1:8000/api/movies/1/rate_movie/ \
  -H 'Authorization: Token <token>' \
  -H 'Content-Type: application/json' \
  -d '{"stars":5}'
```

Send a whole number from 1 to 5 for `stars`. A user can update their existing rating by submitting another rating for the same movie.

## Verify the API

Run `python -m pip check`, `python manage.py check` and `python manage.py test api`. The test creates a temporary movie and account, checks authentication and verifies that rating the same movie twice updates a single record.

On a fresh database the movie list is empty. Run `python manage.py createsuperuser` and add a movie in [the admin](http://127.0.0.1:8000/admin/). Replace `1` in the example URL with its actual ID.
