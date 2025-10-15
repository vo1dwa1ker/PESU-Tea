from flask import Flask, jsonify, render_template

app = Flask(__name__)

# --- The Data ---
# ADDED MORE POSTS to make the feed look fuller.
confessions = {
    '8': {'id': 8, 'text': 'My capstone project is just a collection of Gemini Pro answers.'},
    '7': {'id': 7, 'text': 'I have no idea what a pointer is and at this point I\'m too afraid to ask.'},
    '6': {'id': 6, 'text': 'I tell people I use Linux but I just run Ubuntu in a VM! :sob:'},
    '5': {'id': 5, 'text': 'My code only runs on the night before the deadline. It\'s a feature tbh!'},
    '4': {'id': 4, 'text': 'I still use light mode in VS Code :( '},
    '3': {'id': 3, 'text': 'Spent more time procrastinating to make this question rather than actually working on something.'},
    '2': {'id': 2, 'text': 'Sometimes I git push --force.'},
    '1':  {'id': 1, 'text': 'The first public post! Exciting.'}
}

# The secret admin post containing the flag.
flag_post = {
    '0': {
        'id': 0,
        'user': 'Admin',
        'text': 'My only confession is that I hide flags in predictable places. Programmers start counting from zero, right? Here you go: IEEExL8{4P1_3numer4t10n_f0r_th3_w1n}'
    }
}

# --- The API Endpoint ---
@app.route('/api/get_post/<int:post_id>')
def get_post(post_id):
    str_post_id = str(post_id)
    if str_post_id == '0':
        return jsonify(flag_post.get(str_post_id, {}))
    return jsonify(confessions.get(str_post_id, {}))

# --- The Frontend Page ---
@app.route('/')
def index():
    return render_template('index.html')

# --- Run the App ---
if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8000)