"""User Profile Card Generator — VirtualWorks Task 3.

A form-based Flask application: the user enters a name, bio and image URL,
the backend receives the data with a POST request and returns a formatted
profile card on the frontend.
"""

from flask import Flask, render_template, request

app = Flask(__name__)


@app.route("/")
def index():
    """Show the input form."""
    return render_template("index.html")


@app.route("/generate", methods=["POST"])
def generate():
    """Handle the form POST and return the profile card."""
    name = request.form.get("name", "").strip()
    bio = request.form.get("bio", "").strip()
    image_url = request.form.get("image_url", "").strip()

    if not name:
        return render_template(
            "index.html", error="Please enter a name to generate a card."
        )

    # Fallback avatar: initials of the name when no image URL is given.
    initials = "".join(word[0] for word in name.split()[:2]).upper()

    return render_template(
        "profile.html",
        name=name,
        bio=bio,
        image_url=image_url,
        initials=initials,
    )


if __name__ == "__main__":
    app.run(debug=True)
