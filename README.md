# madad

catalog geniza content / powered by pgpv4

______________________________________________________________________

Preliminary proof-of-concept django site that uses the PGPv4 `geniza` codebase as a dependency and installs
the `geniza.common` and `geniza.corpus` apps.

Use `uv` to install dependencies.

Requires a postgresql database — should be similar set up to geniza.

Copy the sample local settings file and then edit to fill in required configurations.

```bash
cp madad/settings/local_settings.sample.py madad/settings/local_settings.py
```

Run migrations and create a db super user account (different from your netid):

```bash
python manage.py migrate
python manage.py createsuperuser
```

The application requires Solr 9.9 even though we aren't using it yet. We recommend using the provisional `docker-compose.yml` configuration. For now, this requires a path to the solr configset in a local checkout of the geniza codebase. The base path to the local checkout of the geniza codebase should be set as environment variable **GENIZA_PATH**. We recommend using [direnv](https://direnv.net/) with a `.env` or `.envrc` file something like this:

```sh
# path to geniza git checkout
GENIZA_PATH=/Users/username/documents/geniza
```

Once you have the path to `geniza` configured, run docker to start the Solr 9.9 server with the geniza solr configset.

```bash
docker compose up -d
```

You will have to create a `madad` solr collection/core the first time you do this.

Start the application with Django runserver, then open the django admin interface - you should see the corpus section with fragments and documents.

## Local development

### Install

Install [uv](https://docs.astral.sh/uv/), then install Python and dependencies (Python version is set in `.python-version`):

```sh
uv sync
```

### Branching model

This project uses classic [git-flow](https://git-flow.sh): `main` holds releases, `develop` is the integration branch, and work happens on `feature/`, `bugfix/`, `release/`, and `hotfix/` branches merged by pull request.

Install [git-flow-next](https://git-flow.sh/docs/installation/) 2.x (`brew install git-flow-next`). Shared git-flow configuration is committed in `.gitflow`; the first git-flow command in a fresh clone offers to activate it. After `.gitflow` changes, re-sync your local config:

```sh
git flow config sync
git flow overview
```

### Checks

Linting, formatting, and other checks run as [pre-commit](https://pre-commit.com/) hooks (configured in `.pre-commit-config.yaml`). Install pre-commit and enable the hooks:

```sh
uv tool install pre-commit --with pre-commit-uv
pre-commit install
```

To run all hooks manually:

```sh
pre-commit run --all-files
```
