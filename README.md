# User Profile Card Generator — VirtualWorks Task 3

A form-based application where you enter a name, bio and image URL. The
backend receives the data with a POST request and returns a formatted
profile card on the frontend.

## How it works

- Frontend: a form (`templates/index.html`) with name, bio and image URL.
  It submits with `POST` to `/generate`.
- Backend: Flask (`app.py`):
  - `GET /` — shows the form
  - `POST /generate` — reads `request.form`, then renders the profile
    card (`templates/profile.html`) with the submitted data
- If no image URL is given, the card shows the initials of the name
  instead of a photo.

## Run it

```bash
python -m venv .venv
.venv/bin/pip install -r requirements.txt
.venv/bin/python app.py
```

Then open http://127.0.0.1:5000 in a browser.

## Files

- `app.py` — Flask backend, form handling and card rendering
- `templates/index.html` — the input form
- `templates/profile.html` — the generated profile card
- `static/style.css` — styling for the form and the card
- `requirements.txt` — Flask dependency

## Submitting to VirtualWorks

Push this folder to a GitHub repo and submit that repo link in the
VirtualWorks workspace under Task 3, "User Profile Card Generator".
(A video walkthrough link is also accepted instead.)
