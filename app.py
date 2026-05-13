from flask import Flask, render_template, request, jsonify

from domain_checker import check_domain

from json_manager import add_domain

from scheduler import start_scheduler


app = Flask(__name__)


start_scheduler()


@app.route("/")
def home():

    return render_template("index.html")


@app.route("/check-domain", methods=["POST"])
def check_domain_route():

    data = request.get_json()

    domain = data.get("domain")

    available = check_domain(domain)

    return jsonify({
        "available": available
    })


@app.route("/listen", methods=["POST"])
def listen_domain():

    data = request.get_json()

    domain = data.get("domain")

    email = "mohammedafsal265@gmail.com"

    add_domain(domain, email)

    return jsonify({
        "message": "Listening started successfully"
    })


if __name__ == "__main__":

    app.run(debug=True)