from flask import Flask, render_template, jsonify, request, flash, redirect, url_for
from models import db, User, Quiz, Question, UserScore, Achievement, UserAchievement, Lesson, UserLesson
from flask_login import LoginManager, login_user, login_required, current_user, logout_user
from forms import RegistrationForm, LoginForm
import os

def create_app():
    # Create Flask app instance
    app = Flask(__name__, template_folder='templates', static_folder='templates/static')
    app.config['SECRET_KEY'] = 'ecoquest-secret-key-2024'
    
    # Configure database
    basedir = os.path.abspath(os.path.dirname(__file__))
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///' + os.path.join(basedir, 'ecoquest.db')
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
    
    # Initialize database with app
    db.init_app(app)
    
    # Setup Flask-Login
    login_manager = LoginManager()
    login_manager.login_view = 'login'  # Using simple login page
    login_manager.init_app(app)
    
    @login_manager.user_loader
    def load_user(user_id):
        return User.query.get(int(user_id))
    
    # Create tables
    with app.app_context():
        db.create_all()
    
    # Landing page
    @app.route('/')
    def index():
        return render_template('index.html')
    
    # Lesson routes
    @app.route('/lesson/<int:lesson_id>')
    @login_required
    def view_lesson(lesson_id):
        lesson = Lesson.query.get_or_404(lesson_id)
        
        # Check if user has already completed this lesson
        completed = UserLesson.query.filter_by(
            user_id=current_user.id, 
            lesson_id=lesson_id
        ).first() is not None
        
        return render_template(f'lesson_{lesson.topic.lower()}.html', 
                             lesson=lesson, 
                             completed=completed)
    
    @app.route('/complete_lesson/<int:lesson_id>', methods=['POST'])
    @login_required
    def complete_lesson(lesson_id):
        lesson = Lesson.query.get_or_404(lesson_id)
        
        # Check if user has already completed this lesson
        existing_completion = UserLesson.query.filter_by(
            user_id=current_user.id, 
            lesson_id=lesson_id
        ).first()
        
        if existing_completion:
            return jsonify({
                'success': False, 
                'message': 'Lesson already completed',
                'xp': current_user.total_xp
            })
        
        # Award XP to user
        current_user.total_xp += lesson.xp_reward
        
        # Record lesson completion
        user_lesson = UserLesson(
            user_id=current_user.id,
            lesson_id=lesson_id,
            xp_earned=lesson.xp_reward
        )
        db.session.add(user_lesson)
        db.session.commit()
        
        return jsonify({
            'success': True, 
            'message': f'You earned {lesson.xp_reward} XP!',
            'xp': current_user.total_xp
        })
    
    # User authentication routes
    
    @app.route('/signup', methods=['GET', 'POST'])
    def signup():
        """User registration route."""
        if current_user.is_authenticated:
            return redirect(url_for('index'))
        
        form = RegistrationForm()
        if form.validate_on_submit():
            # Create new user
            user = User(username=form.username.data, email=form.email.data)
            user.set_password(form.password.data)
            
            # Add user to database
            db.session.add(user)
            db.session.commit()
            
            flash('Registration successful! You can now log in.', 'success')
            return redirect(url_for('login'))
        
        return render_template('signup.html', form=form)
    
    @app.route('/login', methods=['GET', 'POST'])
    def login():
        """User login route."""
        if current_user.is_authenticated:
            return redirect(url_for('index'))
        
        form = LoginForm()
        if form.validate_on_submit():
            # Find user by email
            user = User.query.filter_by(email=form.email.data).first()
            
            if user and user.check_password(form.password.data):
                login_user(user)
                flash('Welcome back to EcoQuest!', 'success')
                
                # Redirect to next page or home
                next_page = request.args.get('next')
                return redirect(next_page) if next_page else redirect(url_for('index'))
            
            flash('Invalid email or password. Please try again.', 'error')
        
        return render_template('login.html', form=form)
    
    @app.route('/logout')
    @login_required
    def logout():
        """User logout route."""
        logout_user()
        flash('You have been logged out successfully.', 'success')
        return redirect(url_for('index'))
    
    # Leaderboard route
    @app.route('/leaderboard')
    def leaderboard():
        """Display user leaderboard ranked by XP."""
        # Query all users and order by total_xp in descending order
        users = User.query.order_by(User.total_xp.desc()).all()
        return render_template('leaderboard.html', users=users)
    
    # Quiz routes
    @app.route('/quiz/<int:quiz_id>')
    @login_required
    def take_quiz(quiz_id):
        quiz = Quiz.query.get_or_404(quiz_id)
        questions = Question.query.filter_by(quiz_id=quiz_id).all()
        
        if not questions:
            return "No questions available for this quiz yet."
        
        return render_template('quiz.html', quiz=quiz, questions=questions)
    
    @app.route('/submit_quiz/<int:quiz_id>', methods=['POST'])
    @login_required
    def submit_quiz(quiz_id):
        quiz = Quiz.query.get_or_404(quiz_id)
        questions = Question.query.filter_by(quiz_id=quiz_id).all()
        
        # Check if user has already completed this quiz
        existing_score = UserScore.query.filter_by(
            user_id=current_user.id, 
            quiz_id=quiz_id
        ).first()
        
        # Calculate score
        correct_answers = 0
        total_questions = len(questions)
        
        for question in questions:
            user_answer = request.form.get(f'question_{question.id}')
            if user_answer == question.correct_answer:
                correct_answers += 1
        
        # Calculate XP (10 XP per correct answer)
        xp_earned = correct_answers * 10
        
        if existing_score:
            # User has already completed this quiz - don't give XP again
            return jsonify({
                'success': True,
                'score': correct_answers,
                'total': total_questions,
                'percentage': round((correct_answers / total_questions) * 100, 1),
                'xp_earned': 0,  # No XP for retaking
                'total_xp': current_user.total_xp,
                'retake': True
            })
        else:
            # First time completing - give XP
            current_user.total_xp += xp_earned
            
            # Record quiz completion
            user_score = UserScore(
                user_id=current_user.id,
                quiz_id=quiz_id,
                score=correct_answers,
                xp_earned=xp_earned
            )
            db.session.add(user_score)
            db.session.commit()
            
            return jsonify({
                'success': True,
                'score': correct_answers,
                'total': total_questions,
                'percentage': round((correct_answers / total_questions) * 100, 1),
                'xp_earned': xp_earned,
                'total_xp': current_user.total_xp,
                'retake': False
            })
    
    return app

if __name__ == '__main__':
    app = create_app()
    app.run(debug=True, host='0.0.0.0', port=5000)