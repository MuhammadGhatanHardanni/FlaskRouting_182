from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)
    
@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        name = request.form.get('username')
        return redirect(url_for('showData', username=name))
    
    return render_template('index.html')

@app.route('/ShowData')
def showData():
    name = request.args.get('username')
    return render_template('result.html', nama=name)

if __name__ == '__main__':
    app.run(debug=True)