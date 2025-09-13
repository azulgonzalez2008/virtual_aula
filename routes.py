from flask import Blueprint, render_template, redirect, url_for, flash, request
from flask_login import login_user, logout_user, login_required, current_user
from app import db
from .forms import LoginForm, RegisterForm, CourseForm, MaterialForm, AssignmentForm, CommentForm, EnrollForm
from .models import User, Course, Material, Assignment, Comment, Enrollment

routes = Blueprint('routes', __name__)

@routes.route('/login', methods=['GET', 'POST'])
def login():
    form = LoginForm()
    if form.validate_on_submit():
        user = User.query.filter_by(username=form.username.data).first()
        if user and user.check_password(form.password.data): 
            login_user(user)
            flash('Inicio de sesion exitoso', 'success')
            return redirect(url_for('routes.dashboard'))
        else:
            flash('Usuario o contraseña incorrectos', 'danger')
    return render_template('login.html', form=form)

@routes.route('/register', methods=['GET', 'POST'])
def register():
    form = RegisterForm()
    if form.validate_on_submit():
        new_user = User(username=form.username.data, email=form.email.data)
        new_user.set_password(form.password.data)
        db.session.add(new_user)
        db.session.commit()
        flash('Usuario registrado, inicia sesion', 'success')
        return redirect(url_for('routes.login'))
    return render_template('register.html', form=form)

@routes.route('/dashboard')
@login_required
def dashboard():
    courses = Course.query.all()
    return render_template('dashboard.html', courses=courses)

@routes.route('/course/new', methods=['GET', 'POST'])
@login_required
def new_course():
    form = CourseForm()
    if form.validate_on_submit():
        course = Course(name=form.name.data, description=form.description.data, teacher_id=current_user.id)
        db.session.add(course)
        db.session.commit()
        flash('Curso creado', 'success')
        return redirect(url_for('routes.dashboard'))
    return render_template('course.html', form=form)

@routes.route('/course/<int:course_id>/material', methods=['GET', 'POST'])
@login_required
def upload_material(course_id):
    form = MaterialForm()
    if form.validate_on_submit():
        material = Material(title=form.title.data, filename=form.file.data.filename, course_id=course_id)
        file = form.file.data
        file.save(f'app/static/uploads/{file.filename}')
        db.session.add(material)
        db.session.commit()
        flash('Material subido', 'success')
        return redirect(url_for('routes.dashboard'))
    return render_template('material.html', form=form)

@routes.route('/course/enroll', methods=['GET', 'POST'])
@login_required
def enroll():
    form = EnrollForm()
    if form.validate_on_submit():
        course = Course.query.filter_by(code=form.course_code.data).first()
        if course:
            enrollment = Enrollment(user_id=current_user.id, course_id=course.id)
            db.session.add(enrollment)
            db.session.commit()
            flash('Te inscribiste en el curso', 'success')
        else:
            flash('Codigo de curso no valido ', 'danger')
        return redirect(url_for('routes.dashboard'))
    return render_template('enroll.html', form=form)

@routes.route('/logout')
@login_required
def logout():
    logout_user()
    flash('Sesion cerrada', 'info')
    return redirect(url_for('routes.login'))
