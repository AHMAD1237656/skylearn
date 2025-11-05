This document explains how to push this project to GitHub and deploy it to Render (quick path to a live link).

Prerequisites
- A GitHub account
- A Render account (https://render.com) — free-tier works for small apps
- Local git and Python installed

1) Push repository to GitHub
- Create a new repository on GitHub (e.g., SkyLearn).
- From project root (PowerShell):

```powershell
git init
git add .
git commit -m "Prepare for deploy: add Procfile, runtime, gunicorn, render workflow"
git remote add origin https://github.com/AHMAD1237656/<REPO_NAME>.git
git branch -M main
git push -u origin main
```

2) Create a Web Service on Render
- Login to Render and click New -> Web Service.
- Connect your GitHub and choose the repo and `main` branch.
- Environment: Python
- Build Command (recommended):
  - pip install -r requirements.txt
  - python manage.py migrate --noinput
  - python manage.py collectstatic --noinput
  (You can put them together on Render in the Build Command field separated by && or run migrations during deploy via a deploy hook.)
- Start Command:
  - gunicorn config.wsgi --bind 0.0.0.0:$PORT --workers 3

  Note: if you want to use the production-ready settings module added to the
  repo, set the environment variable in Render (or your host):

    DJANGO_SETTINGS_MODULE = config.settings_production

  This module reads sensitive values from env vars (SECRET_KEY, DATABASE_URL,
  ALLOWED_HOSTS) and enables common security settings (SSL redirect, secure
  cookies, HSTS). If you don't set this variable, the project will use the
  default `config.settings`.

3) (Optional) Add a managed Postgres on Render
- Create New -> PostgreSQL in Render dashboard.
- When created, Render provides a DATABASE_URL. Copy it.
- In your Web Service's Environment tab, add `DATABASE_URL` with the value.

4) Set environment variables (two places)
- Render: In your Web Service -> Environment, add values such as:
  - SECRET_KEY (generate a long random string)
  - DEBUG = False
  - ALLOWED_HOSTS = your-render-service.onrender.com,example.com
  - DATABASE_URL (if using managed Postgres)
  - STRIPE_* and EMAIL_* as required

- GitHub (for the Action that triggers deploy):
  - In your repository -> Settings -> Secrets and variables -> Actions -> New repository secret
    - RENDER_API_KEY: Create one in Render (Account -> API Keys)
    - RENDER_SERVICE_ID: The service id for your web service (starts with `srv-...`), found in the service settings or in the URL of the service in the Render dashboard.

5) Triggering deploy
- After adding the secrets above, pushing to `main` will run the GitHub Action created in `.github/workflows/deploy-to-render.yml`, which calls Render's API to trigger a deploy.
- Alternatively, you can let Render build on push directly (no Action required). The Action is only to trigger deploys from GitHub if you prefer.

6) Verify the site
- After deploy finishes, Render will show a live HTTPS URL. Open it — this is the "live link".
- If you see an error, check Render build logs, and check:
  - Are environment variables set (SECRET_KEY, DEBUG=False, ALLOWED_HOSTS)?
  - Did collectstatic succeed? If not, run collectstatic manually in build or enable static files.
  - Are migrations applied? Check database connection.

7) Helpful commands (local)

```powershell
# create & activate venv
python -m venv .venv
.venv\Scripts\Activate

# install deps
pip install -r requirements.txt

# run migrations
python manage.py migrate

# collect static
python manage.py collectstatic --noinput

# run local server
python manage.py runserver
```

Finding your Render service ID
- In Render dashboard, open the service and check the URL. The service details page or API section shows the service ID (srv-...)
- Or use `curl` with your API key to list services and find the id.

Notes & recommendations
- Use Postgres (managed) for production instead of SQLite.
- Keep `DEBUG=False` in production.
- Keep `SECRET_KEY` secret; do not commit it.
- Consider using S3 for media files if the app will store user uploads at scale.

If you want, I can also:
- Add `settings_production.py` that is pre-wired for env variables.
- Add a Dockerfile and Docker-based workflow.
- Add a small Makefile with common commands.

