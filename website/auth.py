from flask import Blueprint,redirect,flash,render_template,url_for
from .models import User
from .forms import LoginForm,SignUpForm
from . import db 
from flask_login import login_user,logout_user, login_required, current_user

auth = Blueprint ('auth',__name__)

@auth.route('/sign_up', methods=['GET', 'POST'])
def sign_up():

    if current_user.is_authenticated:
       return redirect (url_for('views.home'))


    form = SignUpForm()
    if form.validate_on_submit():
        email = form.email.data
        username = form.username.data
        surname = form.surname.data 
        patronymic = form.patronymic.data
        login = form.login.data
        phone = form.phone.data  
        password1 = form.password1.data 
        password2 = form.password2.data


        if password1 == password2:
            new_user = User()
            new_user.email = email
            new_user.phone = phone
            new_user.patronymic = patronymic
            new_user.login = login
            new_user.username = username
            new_user.surname = surname
            new_user.password = password2
        try:
            db.session.add(new_user)
            db.session.commit()
            flash('account created')
            return redirect ('/login')
        except Exception as e:
            print(e)
            flash('account not created')


        form.email.data = ''
        form.phone.data = ''
        form.patronymic.data = ''
        form.login.data = ''
        form.username.data = ''
        form.surname.data = ''
        form.password1.data = ''
        form.password2.data = ''

    return render_template('signup.html', form=form)

@auth.route('/login', methods = ['GET','POST'])
def login():
    
    if current_user.is_authenticated:
       return redirect (url_for('views.home'))



    form = LoginForm()
    if form.validate_on_submit():
        login = form.login.data
        password = form.password.data
        
        user = User.query.filter_by(login=login).first()

        if user:
          if user.verify_password(password=password):
            login_user(user)
            return redirect('/')
          else:
            flash('Incorrect email or password')

        else:
         flash('plese sign up')

    return render_template('login.html', form=form)

@auth.route('/logout', methods=['GET', 'POST'])
@login_required
def log_out():
    logout_user()
    return redirect ('/')



    



































        

