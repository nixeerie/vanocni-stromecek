from flask import Flask, render_template, request

app = Flask(__name__)


@app.route("/")
def index():
    """Render the main HTML5 template for the root route.

    The view reads GET parameters (`chain`, `balls`, `candles`). Their presence
    (for example `?chain=1`) enables the corresponding decoration. These
    booleans are passed to the template so rendering is driven by GET params
    (no JavaScript required to toggle visibility).
    """
    show_chain = 'chain' in request.args
    show_balls = 'balls' in request.args
    show_candles = 'candles' in request.args

    return render_template(
        "index_clean.html",
        show_chain=show_chain,
        show_balls=show_balls,
        show_candles=show_candles,
    )


if __name__ == "__main__":
    # Run a development server when executed directly
    app.run(debug=True)