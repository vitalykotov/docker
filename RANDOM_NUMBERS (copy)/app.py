from flask import Flask, render_template
import os
import random

app = Flask(__name__)

# list of cat images
images = [
    "https://media4.giphy.com/media/UFTw2JCyc7z7Uc6Eqp/giphy.webp",
    #"https://media.giphy.com/media/8OrxRG679hMpJJuBH0/giphy.gif",
    "https://media.giphy.com/media/dMxXOV4pnWTz8Wryns/giphy.gif",
    #"https://media.giphy.com/media/Hkuz5swRQbBtoGiYxn/giphy.gif",
    "https://media.giphy.com/media/PB0Wo2QJ1rUNsAhHrP/giphy.gif",
    "https://media.giphy.com/media/9xquvSEdu5I06X978i/giphy.gif",
    "https://media.giphy.com/media/nlKFQbltGXmH4Toowb/giphy.gif",
    "https://media.giphy.com/media/3Yywch9SWTFq1jjDMI/giphy.gif",
    "https://media.giphy.com/media/VwWhhubMxDYk1L4INh/giphy.gif",
    #"https://media.giphy.com/media/KdnXlBtPHN7934I1D4/giphy.gif",
]


@app.route("/")
def index():
    url = random.choice(images)
    return render_template("index.html", url=url)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)))
