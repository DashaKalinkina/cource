from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, SubmitField, EmailField, SelectField, DateField, TextAreaField
from wtforms.validators import DataRequired, Length, EqualTo, Email

class SignUpForm(FlaskForm):
    email = EmailField('Введите почту', validators=[DataRequired(), Email()])
    username = StringField('Введите имя', validators=[DataRequired(), Length(min=2)])
    surname = StringField('Введите фамилию', validators=[DataRequired(), Length(min=2)])
    patronymic = StringField('Введите отчество')
    login = StringField('Логин', validators=[DataRequired(), Length(min=2)])
    phone = StringField('Введите номер телефона', validators=[DataRequired()])
    password1 = PasswordField('Пароль', validators=[DataRequired(), Length(min=6)])
    password2 = PasswordField('Повторите пароль', validators=[DataRequired(), EqualTo('password1')])
    submit = SubmitField('Зарегистрироваться')

class LoginForm(FlaskForm):
    login = StringField('Логин', validators=[DataRequired()])
    password = PasswordField('Password', validators=[DataRequired()])
    submit = SubmitField('Войти')

class ApplicationForm(FlaskForm):
    course = SelectField('Выберите курс', coerce=int, validators=[DataRequired()])
    start_date = DateField('Дата начала обучения', validators=[DataRequired()], format='%Y-%m-%d')
    payment_method = SelectField('Способ оплаты', choices=[
        ('cash', 'Наличными'),
        ('card', 'Банковской картой')
    ], validators=[DataRequired()])
    comment = TextAreaField('Комментарий к заявке', validators=[Length(max=500)])
    submit = SubmitField('Подать заявку')

class ReviewForm(FlaskForm):
    review = TextAreaField('Ваш отзыв о курсе', validators=[DataRequired(), Length(min=10, max=1000)])
    rating = SelectField('Оценка', choices=[
        (5, 'Отлично (5)'),
        (4, 'Хорошо (4)'),
        (3, 'Средне (3)'),
        (2, 'Плохо (2)'),
        (1, 'Ужасно (1)')
    ], coerce=int, validators=[DataRequired()])
    submit = SubmitField('Отправить отзыв')

class AdminStatusForm(FlaskForm):
    status = SelectField('Статус заявки', choices=[
        ('pending', 'На рассмотрении'),
        ('studying', 'Идет обучение'),
        ('completed', 'Завершено'),
        ('rejected', 'Отклонено')
    ], validators=[DataRequired()])
    submit = SubmitField('Обновить')