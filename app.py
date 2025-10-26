from flask import Flask, render_template

app = Flask(__name__)

products = [
    {'name': 'ლეპტოპი', 'price': 1500},
    {'name': 'ტელეფონი', 'price': 800},
    {'name': 'ტაბლეტი', 'price': 500}
]


team = [
    {'name': 'მარიამი', 'role': 'დეველოპერი'},
    {'name': 'გიორგი', 'role': 'დიზაინერი'},
    {'name': 'ნიკა', 'role': 'მენეჯერი'}
]

contacts = [
    {'type': 'ტელეფონი', 'value': '555123456'},
    {'type': 'ელ-ფოსტა', 'value': 'info@mail.ge'},
    {'type': 'მისამართი', 'value': 'ზუგდიდი'}
]

@app.route('/')
def home():
    return render_template('home.html', products=products)

@app.route('/about')
def about():
    return render_template('about.html', team=team, title='About')

@app.route('/contact')
def contact():
    return render_template('contact.html', contacts=contacts, title='Contact')


@app.errorhandler(404)
def page_not_found(e):
    return "araswor adgilas moxvdit"

if __name__ == '__main__':
    app.run(debug=True)