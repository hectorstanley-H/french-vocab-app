from flask import Flask, render_template

app = Flask(__name__)

# French vocabulary database
vocabulary = [
    {"french": "bonjour", "english": "hello", "pronunciation": "bohn-zhoor"},
    {"french": "merci", "english": "thank you", "pronunciation": "mehr-see"},
    {"french": "s'il vous plaît", "english": "please", "pronunciation": "seel voo play"},
    {"french": "au revoir", "english": "goodbye", "pronunciation": "oh ruh-vwahr"},
    {"french": "oui", "english": "yes", "pronunciation": "wee"},
    {"french": "non", "english": "no", "pronunciation": "nohn"},
    {"french": "amour", "english": "love", "pronunciation": "ah-moor"},
    {"french": "chat", "english": "cat", "pronunciation": "shah"},
    {"french": "chien", "english": "dog", "pronunciation": "sheh-ehn"},
    {"french": "maison", "english": "house", "pronunciation": "meh-zohn"},
    {"french": "arbre", "english": "tree", "pronunciation": "ahb-ruh"},
    {"french": "eau", "english": "water", "pronunciation": "oh"},
    {"french": "pain", "english": "bread", "pronunciation": "pan"},
    {"french": "fromage", "english": "cheese", "pronunciation": "fro-mahzh"},
    {"french": "livre", "english": "book", "pronunciation": "lee-vruh"},
]

@app.route('/')
def home():
    return render_template('index.html', vocabulary=vocabulary)

@app.route('/learn')
def learn():
    return render_template('learn.html', vocabulary=vocabulary)

@app.route('/quiz')
def quiz():
    return render_template('quiz.html', vocabulary=vocabulary)

if __name__ == '__main__':
    app.run(debug=True, port=5000)





























