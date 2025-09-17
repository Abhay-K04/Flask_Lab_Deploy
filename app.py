from flask import Flask, render_template, request
import csv

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/form', methods=['GET', 'POST'])
def form():
    submitted_data = None
    if request.method == 'POST':
        name = request.form.get('name')
        email = request.form.get('email')
        number = request.form.get('number')
        submitted_data = {'name': name, 'email': email, 'number': number}
    return render_template('form.html', submitted_data=submitted_data)

@app.route('/data')
def data():
    products = []
    with open('data.csv', newline='') as csvfile:
        reader = csv.DictReader(csvfile)
        for row in reader:
            products.append(row)
    return render_template('data.html', products=products)

if __name__ == '__main__':
    app.run(debug=True)
