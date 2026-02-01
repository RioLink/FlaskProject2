from flask import Flask, render_template, request

app = Flask(__name__)

# Task 1
@app.route("/planets")
def planets():
    planets = [
        {"name": "Mercury", "moons": 0},
        {"name": "Venus", "moons": 0},
        {"name": "Earth", "moons": 1},
        {"name": "Mars", "moons": 2},
        {"name": "Jupiter", "moons": 95},
        {"name": "Saturn", "moons": 146},
        {"name": "Uranus", "moons": 27},
        {"name": "Neptune", "moons": 14},
    ]
    return render_template("planets.html", planets=planets)


# Task 2
@app.route("/quotes")
def quotes():
    quotes = {
        "Сократ": "Я знаю, що нічого не знаю.",
        "Платон": "Початок — найважча частина роботи.",
        "Арістотель": "Ми є тим, що ми постійно робимо."
    }
    return render_template("quotes.html", quotes=quotes)


# Task 3
@app.route("/favorite_celestial", methods=["GET", "POST"])
def favorite_celestial():
    if request.method == "POST":
        name = request.form.get("name")

        if not name:
            return render_template(
                "favorite_result.html",
                message="Please enter a celestial body."
            )

        return render_template(
            "favorite_result.html",
            message=f"Your favorite celestial body is {name}!"
        )

    return render_template("favorite_celestial.html")


# Task 4
@app.route("/discoveries")
def discoveries():
    discoveries = [
        {"name": "Saturn", "year": 1610},
        {"name": "Uranus", "year": 1781},
        {"name": "Neptune", "year": 1846},
        {"name": "Pluto", "year": 1930},
    ]
    return render_template("discoveries.html", discoveries=discoveries)


# Task 5
@app.route("/philosophy_quiz", methods=["GET", "POST"])
def philosophy_quiz():
    if request.method == "POST":
        school = request.form.get("school")

        if not school:
            return render_template(
                "philosophy_result.html",
                message="Please select a school."
            )

        return render_template(
            "philosophy_result.html",
            message=f"You chose {school}. Learn more about its main ideas!"
        )

    return render_template("philosophy_quiz.html")

@app.route("/")
def home():
    return render_template("home.html")

if __name__ == "__main__":
    app.run(debug=True)
