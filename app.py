from flask import Flask, render_template, request, jsonify
import pickle

movies = pickle.load(open('movies.pkl','rb'))
similarity = pickle.load(open('similarity.pkl','rb'))

app = Flask(__name__)

def recommend(movie):
    movie = movie.lower()
    try:
        index = movies[movies['title'].str.lower()==movie].index[0]
    except:
        return ["Movie Not Found 😢"]

    distances = similarity[index]
    movie_list = sorted(list(enumerate(distances)), reverse=True, key=lambda x:x[1])[1:6]

    return movies.iloc[[i[0] for i in movie_list]]['title'].values.tolist()

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/recommend", methods=["POST"])
def rec():
    movie = request.form['movie']
    result = recommend(movie)
    return jsonify(result)

if __name__ == "__main__":
    app.run(debug=True)
