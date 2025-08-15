#MAIN POINT---1----pip install flask-wtf
from flask import Flask, render_template
from flask_wtf import FlaskForm
from wtforms import StringField, SubmitField
from wtforms.validators import DataRequired

app = Flask(__name__)
app.config['SECRET_KEY'] = 'csrftoken'  # Needed for CSRF protection

# Define the form
class NameForm(FlaskForm):
    name = StringField('Enter your name', validators=[DataRequired()])
    submit = SubmitField('Submit')

# Define the route
@app.route('/webforms', methods=['GET', 'POST'])
def webforms():
    form = NameForm()
    if form.validate_on_submit():
        # Access the form data
        name_value = form.name.data
        print(f"Received name: {name_value}")  # For debugging/logging
        return f"Hello, {name_value}! Form submitted successfully."
    
    return render_template('webforms.html', form=form)

# Run the app
if __name__ == '__main__':
    app.run(debug=True) #vk---default method
