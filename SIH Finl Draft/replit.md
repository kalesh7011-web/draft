# EcoQuest - Environmental Education Platform

## Overview
EcoQuest is a Flask-based web application focused on environmental education. Users can learn about sustainability topics through interactive lessons and quizzes while earning XP points for progress tracking.

## Project Architecture
- **Backend**: Flask with SQLAlchemy ORM
- **Database**: SQLite (local file: ecoquest.db)  
- **Frontend**: Jinja2 templates with Bootstrap styling
- **Authentication**: Flask-Login with mock authentication for demo

## Key Features
- Educational lessons on recycling, climate change, biodiversity, and water conservation
- Interactive quizzes with scoring system
- User XP progression system  
- Achievement system for milestones
- Responsive design with Bootstrap

## Setup Completed (Sept 2025)
1. ✅ Python 3.11 environment installed
2. ✅ Flask and dependencies installed from requirements.txt
3. ✅ Database initialized with sample data (2 users, 4 quizzes, 5 questions, 4 lessons, 3 achievements)
4. ✅ Configured for Replit with host 0.0.0.0:5000
5. ✅ Flask Server workflow configured and running
6. ✅ Deployment settings configured for autoscale

## Current State
- Application is fully functional and accessible via web preview
- Database contains sample users: testuser, ecohero
- Mock login available at /mock_login/1 for testing
- Lessons cover 4 key environmental topics
- Quizzes are functional with XP rewards

## User Preferences
- No specific coding style preferences documented yet

## Recent Changes (Sept 18, 2025)
- Fresh import from GitHub completed successfully
- Database schema and sample data populated
- Application configured for Replit environment
- All core functionality verified working

## Files Structure
```
├── app.py (main Flask application)
├── models.py (database models)
├── requirements.txt (dependencies)
├── initialize_data.py (database setup script)
├── templates/ (Jinja2 templates)
├── templates/static/ (CSS, JS assets)
└── ecoquest.db (SQLite database)
```