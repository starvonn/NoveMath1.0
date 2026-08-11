"""Check the number of questions in the pre-test"""
import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from dotenv import load_dotenv
load_dotenv()

from services.firestore import firestore_service

def main():
    module_id = 'fFqEport4Ed5lpyPAguf'
    
    print("=" * 70)
    print("  CHECKING PRE-TEST QUESTIONS")
    print("=" * 70)
    
    test = firestore_service.get_pretest(module_id)
    
    if not test:
        print("❌ Pre-test not found for this module.")
        return
    
    questions = test.get('questions', [])
    print(f"\nPre-Test ID: {test.get('id', 'N/A')}")
    print(f"Title: {test.get('title', 'Untitled')}")
    print(f"Total Questions: {len(questions)}")
    print(f"Passing Score: {test.get('passing_score', 'N/A')}%")
    print(f"Time Limit: {test.get('time_limit_minutes', 'N/A')} minutes")
    print(f"Affects Progression: {test.get('affects_progression', True)}")
    
    if len(questions) > 0:
        print(f"\nFirst 3 questions:")
        for i in range(min(3, len(questions))):
            q = questions[i]
            print(f"\n{i+1}. {q.get('question', 'No question text')}")
            print(f"   Type: {q.get('type', 'N/A')}")
            if q.get('options'):
                print(f"   Options: {len(q.get('options', []))} choices")
    
    print("\n" + "=" * 70)

if __name__ == '__main__':
    main()
