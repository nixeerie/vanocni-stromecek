from flask import Flask, render_template

app = Flask(__name__)


@app.route("/")
def index():
    """Render the main HTML5 template for the root route."""
    return render_template("index.html")


if __name__ == "__main__":
    # Run a development server when executed directly
    app.run(debug=True)