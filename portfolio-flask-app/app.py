from flask import Flask, render_template, request, redirect

app = Flask(__name__)

@app.route('/')
def home():
    return render_template("index.html", name="Dipak Prajapati")

@app.route('/contact', methods=['GET', 'POST'])
def contact():
    if request.method == 'POST':
        username = request.form['name']
        email = request.form['email']
        message = request.form['message']
        print(username, email, message)
        return redirect('/')
    return render_template("contact.html")

if __name__ == '__main__':
    app.run(debug=True)