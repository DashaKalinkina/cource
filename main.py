from website import create_app,db
from website.models import User, Application, Course

app = create_app()

with app.app_context():
    # Очищаем старые курсы
    Course.query.delete()
    
    # Добавляем новые
    courses = [
        Course(course_name='Python для начинающих', description='Изучите Python с нуля',  price=15000),
        Course(course_name='Веб-разработка Flask', description='Создание сайтов на Flask',  price=20000),
        Course(course_name='JavaScript', description='Фронтенд разработка',  price=18000),
    ]
    
    for course in courses:
        db.session.add(course)
    
    db.session.commit()
    print(f"✅ Добавлено {len(courses)} курсов")
    
if __name__ == '__main__':
    app.run(debug=True)