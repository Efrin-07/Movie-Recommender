from flask import Flask, request, render_template
from recommend import recommend  # Import the function you already wrote

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def home():
    recommendations = []
    movie = ""

    if request.method == 'POST':
        movie = request.form.get('movie')
        recommendations = recommend(movie)

    return render_template('index.html', movie=movie, recommendations=recommendations)

if __name__ == '__main__':
    app.run(debug=True)
