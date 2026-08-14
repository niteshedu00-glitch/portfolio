# Django Portfolio Site

A full portfolio site built with Django: About, Projects, Blog, resume download, and a working contact form — all editable from the Django admin without touching code.

## Features

- **Home** — hero intro, skills list, featured projects, latest blog posts
- **About** — bio, photo, social links, resume/CV download
- **Projects** — list + detail pages, tagged by technology, GitHub/live links
- **Blog** — list + detail pages, tags, draft/published status
- **Contact** — form saves to the database *and* emails you (email is optional; without config it just prints to the console)
- Dark, code-editor-inspired design — no generic template look
- Ready to deploy to [Render](https://render.com) with one file (`render.yaml`)

## Project structure

```
portfolio_site/
├── portfolio_site/     # project settings, root urls
├── core/                # Profile, Skill, ContactMessage models + home/about/contact views
├── projects/             # Project, Technology models
├── blog/                 # Post, Tag models
├── templates/            # all HTML templates
├── static/                # CSS, JS
├── media/                 # uploaded images/resume (created at runtime)
├── requirements.txt
├── Procfile               # for Render/Heroku-style hosts
├── build.sh                # Render build command
├── render.yaml              # one-click Render blueprint
├── seed_data.py             # optional sample content
└── .env.example
```

## Local setup

1. **Create a virtual environment and install dependencies**

   ```bash
   python -m venv venv
   source venv/bin/activate   # Windows: venv\Scripts\activate
   pip install -r requirements.txt
   ```

2. **Run migrations**

   ```bash
   python manage.py migrate
   ```

3. **Create an admin user**

   ```bash
   python manage.py createsuperuser
   ```

4. **Load the content** (already filled in with your resume — profile, skills, projects, and resume file):

   ```bash
   python manage.py shell < seed_data.py
   ```

   This is safe to re-run any time — it clears and re-creates the same rows. Edit `seed_data.py` directly, or just use the admin at `/admin/` going forward, whichever's easier. Your resume PDF is already included at `media/resume/Nitesh_Verma_Resume.pdf` and linked from your Profile.

5. **Run the dev server**

   ```bash
   python manage.py runserver
   ```

   Visit `http://127.0.0.1:8000/` for the site and `http://127.0.0.1:8000/admin/` to manage content.

## Adding your content

Everything is managed from the Django admin (`/admin/`) — no code changes needed:

- **`Core → Profile`** — add one row: your name, tagline, bio, email, social links, profile photo, and resume PDF.
- **`Core → Skills`** — add each skill you want listed (they render as a JS array on the home/about pages).
- **`Projects → Technologies`** then **`Projects → Projects`** — add technologies first, then create a project and select which technologies it uses. Mark up to 3 as "featured" to show them on the home page.
- **`Blog → Tags`** then **`Blog → Posts`** — write posts, set status to "Published" when ready.
- **`Core → Contact messages`** — every contact form submission lands here (and is emailed to you if email is configured).

## Configuring the contact form's email

By default, submitted messages are saved to the database and "sent" emails just print to your terminal. To actually send email, set these environment variables (see `.env.example`):

```
DJANGO_EMAIL_BACKEND=django.core.mail.backends.smtp.EmailBackend
EMAIL_HOST=smtp.gmail.com
EMAIL_PORT=587
EMAIL_USE_TLS=True
EMAIL_HOST_USER=you@gmail.com
EMAIL_HOST_PASSWORD=your-app-password
DEFAULT_FROM_EMAIL=you@gmail.com
CONTACT_EMAIL_RECIPIENT=you@gmail.com
```

For Gmail, use an [App Password](https://myaccount.google.com/apppasswords), not your regular password.

## Deploying to Render

### Option A: One-click blueprint (recommended)

1. Push this project to a GitHub repository.
2. Go to [render.com](https://render.com) → **New** → **Blueprint**.
3. Connect your repo. Render will read `render.yaml` and automatically:
   - Create a free web service running `build.sh` then `gunicorn`
   - Create a free Postgres database and wire up `DATABASE_URL`
   - Generate a secure `DJANGO_SECRET_KEY`
4. Click **Apply**. First deploy takes a few minutes.
5. Once live, create your admin user by opening the **Shell** tab on the Render service and running:
   ```bash
   python manage.py createsuperuser
   ```

### Option B: Manual web service

1. Push to GitHub.
2. Render → **New** → **Web Service** → connect your repo.
3. Settings:
   - **Build command:** `./build.sh`
   - **Start command:** `gunicorn portfolio_site.wsgi:application --bind 0.0.0.0:$PORT`
4. Add environment variables (Render dashboard → Environment):
   - `DJANGO_SECRET_KEY` — any long random string
   - `DJANGO_DEBUG` — `False`
   - `DJANGO_ALLOWED_HOSTS` — `.onrender.com`
   - Optionally add a free Postgres database and set `DATABASE_URL` to its connection string (otherwise it'll use SQLite, which resets on every deploy — fine for testing, not for real content)
5. Deploy. Then use the **Shell** tab to run `python manage.py createsuperuser`.

### Deploying to PythonAnywhere instead

PythonAnywhere works well for Django too, but its setup (WSGI file paths, static file mapping) is done through their dashboard rather than a build script. Their official [Django deployment guide](https://help.pythonanywhere.com/pages/DeployExistingDjangoProject/) walks through it — the short version is: upload/clone this project, create a virtualenv and `pip install -r requirements.txt` in a Bash console, point their WSGI config at `portfolio_site.wsgi`, and map `/static/` to the `staticfiles` folder after running `collectstatic`.

## Uploading media (resume, images) in production

Render's disk is *not* persistent across deploys on the free plan — files uploaded through the admin (resume, project thumbnails) will be wiped on redeploy. For a real production setup, use a cloud storage backend like [django-storages](https://django-storages.readthedocs.io/) with S3, Cloudflare R2, or Backblaze B2. This is a good next step once you're ready to go fully live; happy to help wire it up when you get there.

## Customizing the design

All styling lives in `static/css/style.css`, using CSS custom properties defined at the top (`:root`) — change `--bg`, `--accent-blue`, `--accent-green`, etc. to shift the palette without touching the rest of the file.
