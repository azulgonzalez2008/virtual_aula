from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, SubmitField, TextAreaField, FileField
from wtforms.validators import DataRequired, Length

class LoginForm(FlaskForm):
    username = StringField('Usuario', validators=[DataRequired(), Length(min=4, max=80)])
    password = PasswordField('Contraseña', validators=[DataRequired()])
    submit = SubmitField('Iniciar Sesión')

class CourseForm(FlaskForm):
    name = StringField('Nombre del Curso', validators=[DataRequired(), Length(max=100)])
    description = TextAreaField('Descripción', validators=[DataRequired()])
    submit = SubmitField('Crear Curso')

class MaterialForm(FlaskForm):
    title = StringField('Título del Material', validators=[DataRequired(), Length(max=100)])
    file = FileField('Archivo', validators=[DataRequired()])
    submit = SubmitField('Subir Material') 


    