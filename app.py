from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/bmi', methods=['GET', 'POST'])
def bmi():
    result = None
    category = None

    if request.method == 'POST':
        height = float(request.form['height']) / 100
        weight = float(request.form['weight'])
        bmi_value = weight / (height ** 2)
        result = round(bmi_value, 2)

        if bmi_value < 18.5:
            category = "น้ำหนักน้อยเกินไป"
        elif bmi_value < 22.9:
            category = "น้ำหนักปกติ"
        elif bmi_value < 24.9:
            category = "น้ำหนักเกิน"
        elif bmi_value < 29.9:
            category = "โรคอ้วนระดับ 1"
        else:
            category = "โรคอ้วนระดับ 2"

    return render_template('bmi.html', result=result, category=category)

@app.route('/about')
def about():
    return render_template('about.html')

@app.route('/contact')
def contact():
    return render_template('contact.html')

if __name__ == '__main__':
    app.run(debug=True)
