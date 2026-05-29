from flask import Blueprint, render_template, flash, redirect, url_for, request
from flask_login import login_required, current_user
from .models import Course, Application
from .forms import ApplicationForm, ReviewForm, AdminStatusForm
from . import db
from datetime import datetime

views = Blueprint('views', __name__)

@views.route('/')
def home():
    return render_template('index.html')

@views.route('/apply', methods=['GET', 'POST'])
@login_required
def apply():
    form = ApplicationForm()
    form.course.choices = [(c.id, c.course_name) for c in Course.query.all()]
    
    if form.validate_on_submit():
    
        course = Course.query.get(form.course.data)
        

        last_app = Application.query.order_by(Application.id.desc()).first()
        number = (last_app.number + 1) if last_app else 1
        
        application = Application(
            number=number,
            user_id=current_user.id,
            course_id=form.course.data,
            start_date=form.start_date.data,
            payment_method=form.payment_method.data,
            comment=form.comment.data or '',
            status='pending'
        )
        
        try:
            db.session.add(application)
            db.session.commit()
            flash(f'✅ Заявка №{number} успешно подана! Курс: {course.course_name}', 'success')
            return redirect(url_for('views.my_applications'))
        except Exception as e:
            db.session.rollback()
            flash(f'❌ Ошибка: {str(e)}', 'danger')
    
    return render_template('apply.html', form=form)

@views.route('/my-applications')
@login_required
def my_applications():
    applications = Application.query.filter_by(user_id=current_user.id).order_by(Application.application_date.desc()).all()
    return render_template('my_applications.html', applications=applications)

@views.route('/add-review/<int:app_id>', methods=['GET', 'POST'])
@login_required
def add_review(app_id):
    application = Application.query.get_or_404(app_id)
    

    if application.user_id != current_user.id:
        flash('Доступ запрещен', 'danger')
        return redirect(url_for('views.my_applications'))
    
    if application.status != 'completed':
        flash('Отзыв можно оставить только после завершения обучения', 'warning')
        return redirect(url_for('views.my_applications'))
    
    if application.review:
        flash('Вы уже оставляли отзыв на этот курс', 'info')
        return redirect(url_for('views.my_applications'))
    
    form = ReviewForm()
    if form.validate_on_submit():
        application.review = form.review.data
        # Можно добавить поле rating в модель, если нужно
        db.session.commit()
        flash('Спасибо за ваш отзыв!', 'success')
        return redirect(url_for('views.my_applications'))
    
    return render_template('add_review.html', form=form, application=application)