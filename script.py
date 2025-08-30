from tkinter.messagebox import RETRY

from flask import Flask,render_template, url_for,request

base={'about@google':'sssss'}
use={}
app=Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/auth', methods=['GET', 'POST'])#отслеживание главной странички
def authorization():

   if request.method == 'POST':
       Login = request.form.get('Login')

       Password = request.form.get('Password')
       print(Login,Password)
       if Login == "admin" and Password == "admin":
           return "Correct"
       else:
           for key in base:
               if key==Login:
                   if base[key]==Password:
                       return 'You reg'

                   else:
                       return 'your not password'
               else:
                   return "Your not in base"
   return render_template('auth.html')

@app.route('/reg', methods=['GET','POST'])
def register():
    email=request.form.get('log')
    pasw=request.form.get('paswd')
    user=request.form.get('user')

    print(email,pasw,user)
    return render_template('reg.html')

@app.route('/tov1')
def tov1():
    return render_template('tovar.html')

@app.route('/about')
def about():
    return render_template('about.html')

if __name__=='__main__':
    app.run(debug=True)#вывод ошибок на сайте