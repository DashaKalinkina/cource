from flask import Blueprint, render_template, flash, redirect, url_for, request
from flask_login import login_required, current_user
from .models import Application, Course
from .forms import AdminStatusForm
from . import db

admin = Blueprint('admin', __name__)

@admin.route('/admin')
@login_required
def admin_panel():
    # Проверка, что пользователь админ (id=1)
    if current_user.id != 1:
        flash('Доступ запрещен', 'danger')
        return redirect(url_for('views.home'))
    
    applications = Application.query.order_by(Application.application_date.desc()).all()
    courses = Course.query.all()
    
    return render_template('admin_panel.html', applications=applications, courses=courses)

@admin.route('/admin/update-status/<int:app_id>', methods=['POST'])
@login_required
def update_status(app_id):
   
    if current_user.id != 1:
        flash('Доступ запрещен', 'danger')
        return redirect(url_for('views.home'))
    
    application = Application.query.get_or_404(app_id)
    
   
    new_status = request.form.get('status')
    
    if new_status:
        application.status = new_status
        db.session.commit()
        
        
        status_names = {
            'pending': 'На рассмотрении',
            'studying': 'Идет обучение',
            'completed': 'Завершено',
            'rejected': 'Отклонено'
        }
        
        flash(f'✅ Статус заявки #{application.number} обновлен на "{status_names.get(new_status, new_status)}"', 'success')
    else:
        flash('❌ Ошибка: статус не выбран', 'danger')
    
    return redirect(url_for('admin.admin_panel'))

@admin.route('/admin/add-course', methods=['POST'])
@login_required
def add_course():
    if current_user.id != 1:
        flash('Доступ запрещен', 'danger')
        return redirect(url_for('views.home'))
    
    course_name = request.form.get('course_name')
    description = request.form.get('description')
    price = request.form.get('price')
    duration = request.form.get('duration')
    
    if course_name and price:
        course = Course(
            course_name=course_name,
            description=description,
            price=float(price),
            duration=duration
        )
        db.session.add(course)
        db.session.commit()
        flash(f'✅ Курс "{course_name}" добавлен', 'success')
    else:
        flash('❌ Ошибка: название и цена обязательны', 'danger')
    
    return redirect(url_for('admin.admin_panel'))