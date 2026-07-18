# Django Starter

A Django boilerplate for quickly bootstrapping new projects, with a fully built-out user account system (auth, profiles, avatars, onboarding, email management) so you don't have to build it again from scratch.

## Tech Stack

- **Django 6.0**
- **django-allauth** — authentication backend (login, signup, email verification, password reset, Google social login)
- **django-htmx** — partial page updates for a smoother UX with minimal JavaScript
- **django-cleanup** — deletes old media files automatically when a file field changes or a model is deleted
- **Pillow** — image processing (avatar compression/resizing)
- **widget-tweaks** — easier styling of Django form widgets in templates
- **requests** — for outbound HTTP calls
- **jwt** — token support, for exposing authenticated API endpoints alongside session-based login

## Project Structure

```
Django-starter/
├── core/                 # Project settings, root urls, wsgi/asgi
├── home/                 # Landing page app
├── users/                # Full user account system (see below)
├── templates/
│   ├── account/          # allauth login/signup/email-confirm templates
│   ├── registration/     # password reset templates
│   ├── users/            # profile, profile settings, onboarding, htmx partials
│   └── base.html
├── static/                # CSS, images, favicon
├── manage.py
└── requirements.txt
```

## Authentication & User System

This is the core of the starter. Auth isn't just "django-allauth installed and left default" — it's wired up end to end with a real profile system on top.

### Account lifecycle (via django-allauth)
- Signup, login, logout, email verification, and password reset all work out of the box.
- Sign-in accepts **either username or email** (`ACCOUNT_LOGIN_METHODS = {"username", "email"}`).
- Emails must be unique (`ACCOUNT_UNIQUE_EMAIL = True`).
- Google social login is enabled (`allauth.socialaccount.providers.google`).
- Login/signup/password-reset forms are **overridden with custom Django forms** (`CustomLoginForm`, `CustomSignupForm`, `CustomPasswordResetForm`, `CustomSetPasswordForm` in `users/forms.py`) purely to attach Tailwind-style CSS classes and placeholders — so the auth pages match the rest of the site instead of looking like default allauth forms.
- The password reset form blocks a subtle edge case: if a user signed up via Google (no usable password), attempting a password reset tells them to use Google sign-in instead of silently failing.

### Profile system (the `users` app)
- Every `User` automatically gets a matching `Profile` the moment they're created, via a **post_save signal** (`users/signals.py`) — no manual profile-creation step anywhere in the codebase.
- `Profile` extends the built-in Django `User` via a one-to-one relationship, so the core auth model stays untouched while still supporting custom fields (`displayname`, `info` bio text, `image` avatar).
- **Avatar uploads are automatically compressed**: on save, `Profile.compress_image()` converts the uploaded image to RGB, resizes it to a max of 800×800, and re-encodes it as an optimized JPEG — so users can't upload huge unoptimized images.
- `django-cleanup` handles deleting the old avatar file from disk whenever a user replaces or removes it, preventing orphaned media.
- If no avatar is set, `Profile.avatar` falls back to a bundled default avatar image rather than a broken link.

### Onboarding flow
- New users are guided through a one-time **onboarding step** to set up their profile before reaching the rest of the site.
- `HomeView` checks `profile.onboarding_completed` on every request and redirects incomplete profiles to `/profile/onboarding/`.
- The same `ProfileEditView` class powers both the onboarding form and the regular "edit profile" form later — it just checks the URL name to decide whether to mark onboarding complete and which template to render.

### Profile pages & settings
- `/profile/you/` — the logged-in user's own profile (creates a `Profile` if one is somehow missing).
- `/profile/@<username>/` — public profile page for any user.
- `/profile/settings/` — account settings, including current email status.
- `/profile/email-change/` — change email address inline; blocks duplicate emails and re-triggers verification when the email changes (handled in the signal too, in case the email changes elsewhere).
- `/profile/send-verification/` — resend the confirmation email on demand.
- All of these forms and edit actions are **HTMX-aware**: `ProfileEditView` detects `request.htmx` to return just the partial template and trigger an `HX-Refresh` instead of a full page redirect, so editing your profile or email feels instant with no custom JS.

### Password reset
- Custom `PasswordResetView` / `PasswordResetConfirmView` flow using the styled forms above, with dedicated templates under `templates/registration/`.

## Getting Started

### Prerequisites
- Python 3.10+
- pip

### Installation

```bash
git clone https://github.com/Inder0/Django-starter.git
cd Django-starter

python -m venv venv
source venv/bin/activate      # Windows: venv\Scripts\activate

pip install -r requirements.txt

python manage.py migrate
python manage.py createsuperuser   # optional
python manage.py runserver
```

Then visit `http://127.0.0.1:8000/`.

> Note: `requirements.txt` doesn't pin `widget-tweaks`, even though it's used in `INSTALLED_APPS` — add `django-widget-tweaks` to your requirements if you hit an `ImproperlyConfigured` error on first run. Google social login also needs a configured `SocialApp` (client ID/secret) in the Django admin before it will work.

## Configuration Notes

Before using this beyond local development:

- Replace `SECRET_KEY` in `core/settings.py` with a unique, secret value and load it from an environment variable.
- Set `DEBUG = False` and configure `ALLOWED_HOSTS` properly (currently `['*']`).
- Swap the console `EMAIL_BACKEND` for a real SMTP/transactional email provider so verification and password-reset emails actually get delivered.
- Move to a production-grade database (Postgres, MySQL, etc.) instead of SQLite.
- Set up real static/media file storage and serving for production (the `static()` URL helper in `core/urls.py` is dev-only).
- Add and configure a Google `SocialApp` in the admin, or remove the Google provider if you don't need it.

## License

No license file is currently included. Add one (e.g. MIT) if you plan to accept contributions or distribute this publicly.
