# NoveMath LMS

A comprehensive Grade 9 Mathematics Learning Management System with AWS Skill Builder structure, MathMate UI, and gamification features.

## Features

### For Students
- 📚 Structured module-based learning
- 📝 Knowledge checks after each lesson part
- 📊 Pre-tests and post-tests for each module
- 🎮 Gamification with XP, levels, and badges
- 🏆 Leaderboards (overall, weekly, monthly)
- 📈 Progress tracking and analytics
- 🎯 Daily and weekly challenges
- 🔥 Login streaks
- 👤 Profile customization

### For Admins
- 📤 PDF upload with automatic content generation
- 👥 Student management
- 📚 Module and lesson management
- 📢 Announcements
- 📊 Analytics dashboard
- 🎯 Question bank management

## Tech Stack

- **Backend**: Python, Flask
- **Database**: Google Firestore
- **Authentication**: Firebase Authentication
- **Storage**: Firebase Storage
- **Frontend**: HTML5, CSS3, Bootstrap 5, JavaScript
- **Deployment**: Railway

## Installation

### Prerequisites
- Python 3.8+
- Firebase project with Firestore and Authentication enabled
- Firebase Admin SDK credentials

### Setup

1. Clone the repository:
```bash
git clone <repository-url>
cd NoveMath
```

2. Create a virtual environment:
```bash
python -m venv venv
```

3. Activate the virtual environment:
```bash
# Windows
venv\Scripts\activate

# Linux/Mac
source venv/bin/activate
```

4. Install dependencies:
```bash
pip install -r requirements.txt
```

5. Set up Firebase:
   - Create a Firebase project
   - Enable Firestore Database
   - Enable Firebase Authentication
   - Enable Firebase Storage
   - Download service account credentials as `firebase-credentials.json`
   - Place the file in the project root

6. Configure environment variables:
```bash
cp .env.example .env
```

Edit `.env` and add your configuration:
```
SECRET_KEY=your-secret-key-here
FLASK_ENV=development
FIREBASE_CREDENTIALS_PATH=firebase-credentials.json
FIREBASE_STORAGE_BUCKET=your-project-id.appspot.com
```

7. Create uploads folder:
```bash
mkdir uploads
```

8. Run the application:
```bash
python app.py
```

The application will be available at `http://localhost:5000`

## Project Structure

```
novemath/
├── app.py                  # Application entry point
├── config.py               # Configuration settings
├── requirements.txt        # Python dependencies
├── .env                    # Environment variables
├── .gitignore             # Git ignore rules
├── README.md              # This file
│
├── auth/                   # Authentication blueprint
│   ├── __init__.py
│   └── routes.py
│
├── dashboard/              # Dashboard blueprint
│   ├── __init__.py
│   └── routes.py
│
├── modules/                # Modules blueprint
│   ├── __init__.py
│   └── routes.py
│
├── lessons/                # Lessons blueprint
│   ├── __init__.py
│   └── routes.py
│
├── quizzes/                # Quizzes blueprint
│   ├── __init__.py
│   └── routes.py
│
├── leaderboard/            # Leaderboard blueprint
│   ├── __init__.py
│   └── routes.py
│
├── badges/                 # Badges blueprint
│   ├── __init__.py
│   └── routes.py
│
├── progress/               # Progress tracking blueprint
│   ├── __init__.py
│   └── routes.py
│
├── admin/                  # Admin blueprint
│   ├── __init__.py
│   └── routes.py
│
├── announcements/          # Announcements blueprint
│   ├── __init__.py
│   └── routes.py
│
├── services/               # Business logic services
│   ├── __init__.py
│   ├── firestore.py       # Firestore operations
│   ├── firebase_auth.py   # Authentication service
│   ├── pdf_processor.py   # PDF processing
│   └── analytics.py       # Analytics service
│
├── utils/                  # Utility functions
│   ├── __init__.py
│   ├── decorators.py      # Route decorators
│   └── helpers.py         # Helper functions
│
├── static/                 # Static files
│   ├── css/
│   ├── js/
│   └── images/
│
└── templates/              # HTML templates
    ├── auth/
    ├── dashboard/
    ├── modules/
    ├── lessons/
    ├── quizzes/
    ├── leaderboard/
    ├── badges/
    ├── progress/
    ├── admin/
    ├── announcements/
    ├── errors/
    └── base.html
```

## Usage

### Creating an Admin Account
To create an admin account, you need to manually set the role in Firestore:

1. Register a regular student account
2. Go to Firebase Console > Firestore
3. Find the user document in the `users` collection
4. Edit the document and change `role` from `student` to `admin`

### Uploading Content
1. Login as admin
2. Go to Admin Dashboard > Upload PDF
3. Upload a mathematics PDF document
4. The system will automatically:
   - Extract text from PDF
   - Split into modules
   - Create lessons and lesson parts
   - Generate knowledge checks
   - Create pre-tests and post-tests

### Student Learning Flow
1. Register and login
2. View dashboard
3. Take pre-test for a module
4. Study lessons (must complete in order)
5. Complete knowledge checks after each lesson part
6. Take post-test after completing all lessons
7. Earn XP, coins, and badges
8. Track progress on leaderboard

## Configuration

### XP and Leveling
Modify `config.py` to adjust:
- XP rewards for different activities
- Level requirements
- Coin rewards

### Quiz Settings
- Knowledge check questions count
- Passing percentages
- Test configurations

## Deployment to Railway

1. Install Railway CLI:
```bash
npm install -g @railway/cli
```

2. Login to Railway:
```bash
railway login
```

3. Initialize project:
```bash
railway init
```

4. Add environment variables in Railway dashboard

5. Deploy:
```bash
railway up
```

## Contributing

This is an educational project. Contributions are welcome!

## License

This project is for educational purposes.

## Support

For issues and questions, please create an issue in the repository.
