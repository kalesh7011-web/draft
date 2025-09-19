from app import create_app
from models import db, User, Quiz, Question, Lesson, Achievement
from werkzeug.security import generate_password_hash

app = create_app()

with app.app_context():
    # Clear existing data if any
    db.drop_all()
    db.create_all()
    
    # Create sample users
    users = [
        User(
            username="testuser",
            email="test@example.com",
            password_hash=generate_password_hash("password123"),
            total_xp=0
        ),
        User(
            username="ecohero",
            email="hero@ecoquest.com",
            password_hash=generate_password_hash("password123"),
            total_xp=150
        )
    ]
    
    for user in users:
        db.session.add(user)
    
    # Create sample quizzes
    quizzes = [
        Quiz(topic_name="Recycling Basics", description="Test your knowledge about recycling"),
        Quiz(topic_name="Climate Change", description="Learn about climate change impacts"),
        Quiz(topic_name="Biodiversity", description="Understand biodiversity conservation"),
        Quiz(topic_name="Water Conservation", description="Water conservation techniques")
    ]
    
    for quiz in quizzes:
        db.session.add(quiz)
    
    db.session.commit()
    
    # Create sample questions for the recycling quiz
    questions = [
        Question(
            quiz_id=1,
            question_text="Which of these materials can be recycled?",
            option_a="Plastic bottles",
            option_b="Pizza boxes with grease",
            option_c="Broken glass",
            option_d="All of the above",
            correct_answer="a"
        ),
        Question(
            quiz_id=1,
            question_text="What does the recycling symbol with number 1 mean?",
            option_a="Paper",
            option_b="PET plastic",
            option_c="Glass",
            option_d="Aluminum",
            correct_answer="b"
        ),
        Question(
            quiz_id=2,
            question_text="What is the main cause of climate change?",
            option_a="Solar radiation",
            option_b="Greenhouse gas emissions",
            option_c="Ocean currents",
            option_d="Wind patterns",
            correct_answer="b"
        ),
        Question(
            quiz_id=3,
            question_text="What does biodiversity refer to?",
            option_a="Only animal species",
            option_b="Only plant species",
            option_c="Variety of all life forms",
            option_d="Only endangered species",
            correct_answer="c"
        ),
        Question(
            quiz_id=4,
            question_text="Which uses the most water at home?",
            option_a="Brushing teeth",
            option_b="Taking a shower",
            option_c="Washing dishes",
            option_d="Drinking water",
            correct_answer="b"
        )
    ]
    
    for question in questions:
        db.session.add(question)
    
    # Create sample lessons
    lessons = [
        Lesson(
            title="Recycling Basics",
            topic="recycling",
            content="Learn about recycling processes and benefits",
            xp_reward=15,
            quiz_id=1
        ),
        Lesson(
            title="Understanding Climate Change",
            topic="climate",
            content="Learn about climate change causes and effects",
            xp_reward=15,
            quiz_id=2
        ),
        Lesson(
            title="Biodiversity Conservation",
            topic="biodiversity",
            content="Learn about biodiversity and conservation efforts",
            xp_reward=15,
            quiz_id=3
        ),
        Lesson(
            title="Water Conservation",
            topic="water",
            content="Learn about water conservation techniques",
            xp_reward=15,
            quiz_id=4
        )
    ]
    
    for lesson in lessons:
        db.session.add(lesson)
    
    # Create sample achievements
    achievements = [
        Achievement(
            name="First Steps",
            description="Complete your first lesson",
            icon="fas fa-baby"
        ),
        Achievement(
            name="Eco Warrior",
            description="Complete 5 lessons",
            icon="fas fa-shield-alt"
        ),
        Achievement(
            name="Quiz Master",
            description="Get 100% on any quiz",
            icon="fas fa-trophy"
        )
    ]
    
    for achievement in achievements:
        db.session.add(achievement)
    
    db.session.commit()
    print("Sample data created successfully!")
    print("Users:", len(users))
    print("Quizzes:", len(quizzes))
    print("Questions:", len(questions))
    print("Lessons:", len(lessons))
    print("Achievements:", len(achievements))