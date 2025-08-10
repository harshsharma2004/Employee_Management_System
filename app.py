# app.py
from flask import Flask, render_template, request, redirect, url_for, flash
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy import or_

# --- App & Database Configuration ---

# Initialize the Flask application
app = Flask(__name__)

# Configure the database
# Set a secret key for session management
app.config['SECRET_KEY'] = 'your_super_secret_key'
# Set the database URI for SQLite
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///employers.db'
# Silence the deprecation warning
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

# Initialize SQLAlchemy with the Flask app
db = SQLAlchemy(app)


# --- Database Model ---

# Define the Employer model
class Employer(db.Model):
    """Represents an employer in the database."""
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    company = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(100), unique=True, nullable=False)
    phone = db.Column(db.String(20), nullable=True)
    notes = db.Column(db.Text, nullable=True)

    def __repr__(self):
        return f'<Employer {self.name}>'


# --- Web Routes ---

@app.route('/')
def index():
    """Dashboard: Displays all employers and handles search."""
    search_query = request.args.get('search')
    if search_query:
        # Filter employers by name, company, or email
        employers = Employer.query.filter(
            or_(
                Employer.name.ilike(f'%{search_query}%'),
                Employer.company.ilike(f'%{search_query}%'),
                Employer.email.ilike(f'%{search_query}%')
            )
        ).all()
    else:
        # Get all employers from the database
        employers = Employer.query.all()
    return render_template('index.html', employers=employers, search_query=search_query)


@app.route('/add', methods=['GET', 'POST'])
def add_employer():
    """Handles adding a new employer."""
    if request.method == 'POST':
        # Get form data
        name = request.form.get('name')
        company = request.form.get('company')
        email = request.form.get('email')
        phone = request.form.get('phone')
        notes = request.form.get('notes')

        # Basic validation
        if not name or not company or not email:
            flash('Name, Company, and Email are required!', 'danger')
            return redirect(url_for('add_employer'))

        # Create a new employer instance
        new_employer = Employer(
            name=name,
            company=company,
            email=email,
            phone=phone,
            notes=notes
        )

        # Add to the database
        try:
            db.session.add(new_employer)
            db.session.commit()
            flash('Employer added successfully!', 'success')
        except Exception as e:
            db.session.rollback()
            flash(f'Error adding employer: {e}', 'danger')

        return redirect(url_for('index'))

    # Render the add form for GET requests
    return render_template('add.html')


@app.route('/edit/<int:id>', methods=['GET', 'POST'])
def edit_employer(id):
    """Handles editing an existing employer."""
    # Get the employer by ID, or return 404 if not found
    employer = db.get_or_404(Employer, id)

    if request.method == 'POST':
        # Update employer details from the form
        employer.name = request.form.get('name')
        employer.company = request.form.get('company')
        employer.email = request.form.get('email')
        employer.phone = request.form.get('phone')
        employer.notes = request.form.get('notes')

        # Commit changes to the database
        try:
            db.session.commit()
            flash('Employer updated successfully!', 'success')
        except Exception as e:
            db.session.rollback()
            flash(f'Error updating employer: {e}', 'danger')

        return redirect(url_for('index'))

    # Render the edit form with existing data
    return render_template('edit.html', employer=employer)


@app.route('/delete/<int:id>')
def delete_employer(id):
    """Handles deleting an employer."""
    # Get the employer by ID, or return 404 if not found
    employer = db.get_or_404(Employer, id)

    try:
        db.session.delete(employer)
        db.session.commit()
        flash('Employer deleted successfully!', 'success')
    except Exception as e:
        db.session.rollback()
        flash(f'Error deleting employer: {e}', 'danger')

    return redirect(url_for('index'))


# --- Main Execution ---
if __name__ == '__main__':
    # Create the database and tables if they don't exist
    with app.app_context():
        db.create_all()
    # Run the app in debug mode
    app.run(debug=True)
