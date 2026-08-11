import PyPDF2
import pdfplumber
import re
from typing import List, Dict
from services.firestore import firestore_service

class PDFProcessor:
    """Service for processing PDF files and generating content"""
    
    @staticmethod
    def extract_text_from_pdf(pdf_path):
        """Extract text from PDF file"""
        text = ""
        try:
            with pdfplumber.open(pdf_path) as pdf:
                for page in pdf.pages:
                    text += page.extract_text() + "\n\n"
            return text
        except Exception as e:
            print(f"Error extracting text from PDF: {e}")
            return None
    
    @staticmethod
    def split_into_modules(text):
        """Split text into modules based on major headings"""
        # Look for module patterns like "Module 1:", "MODULE 1", etc.
        module_pattern = r'(?:Module|MODULE|module)\s+(\d+)[:.]?\s*([^\n]+)'
        matches = list(re.finditer(module_pattern, text, re.IGNORECASE))
        
        if not matches:
            # If no modules found, treat entire content as one module
            return [{
                'title': 'Mathematics Module',
                'content': text,
                'order': 1
            }]
        
        modules = []
        for i, match in enumerate(matches):
            module_num = match.group(1)
            module_title = match.group(2).strip()
            
            start_pos = match.end()
            end_pos = matches[i + 1].start() if i + 1 < len(matches) else len(text)
            
            module_content = text[start_pos:end_pos].strip()
            
            modules.append({
                'title': f"Module {module_num}: {module_title}",
                'content': module_content,
                'order': int(module_num)
            })
        
        return modules
    
    @staticmethod
    def split_into_lessons(module_content):
        """Split module content into lessons"""
        # Look for lesson patterns
        lesson_pattern = r'(?:Lesson|LESSON|lesson)\s+(\d+)[:.]?\s*([^\n]+)'
        matches = list(re.finditer(lesson_pattern, module_content, re.IGNORECASE))
        
        if not matches:
            # If no lessons found, create default lessons by splitting content
            return PDFProcessor._split_content_by_paragraphs(module_content)
        
        lessons = []
        for i, match in enumerate(matches):
            lesson_num = match.group(1)
            lesson_title = match.group(2).strip()
            
            start_pos = match.end()
            end_pos = matches[i + 1].start() if i + 1 < len(matches) else len(module_content)
            
            lesson_content = module_content[start_pos:end_pos].strip()
            
            lessons.append({
                'title': f"Lesson {lesson_num}: {lesson_title}",
                'content': lesson_content,
                'order': int(lesson_num)
            })
        
        return lessons
    
    @staticmethod
    def _split_content_by_paragraphs(content, max_parts=3):
        """Split content into parts by paragraphs"""
        paragraphs = content.split('\n\n')
        
        # Group paragraphs into roughly equal parts
        total_paragraphs = len(paragraphs)
        paragraphs_per_part = max(1, total_paragraphs // max_parts)
        
        parts = []
        for i in range(0, total_paragraphs, paragraphs_per_part):
            part_content = '\n\n'.join(paragraphs[i:i + paragraphs_per_part])
            if part_content.strip():
                parts.append(part_content.strip())
        
        return parts[:max_parts]  # Limit to max_parts
    
    @staticmethod
    def split_lesson_into_parts(lesson_content):
        """Split lesson into multiple parts"""
        # Look for section headers or split by major topics
        section_pattern = r'(?:###|##|\*\*)\s*([^\n]+)'
        matches = list(re.finditer(section_pattern, lesson_content))
        
        if len(matches) >= 2:
            # Split by sections
            parts = []
            for i, match in enumerate(matches[:3]):  # Max 3 parts
                start_pos = match.start()
                end_pos = matches[i + 1].start() if i + 1 < len(matches) else len(lesson_content)
                
                part_content = lesson_content[start_pos:end_pos].strip()
                parts.append({
                    'title': match.group(1).strip(),
                    'content': part_content,
                    'order': i + 1
                })
            return parts
        else:
            # Split by paragraphs
            parts_content = PDFProcessor._split_content_by_paragraphs(lesson_content, 3)
            return [{
                'title': f"Part {i + 1}",
                'content': content,
                'order': i + 1
            } for i, content in enumerate(parts_content)]
    
    @staticmethod
    def generate_knowledge_check_questions(content):
        """Generate knowledge check questions from content"""
        # This is a placeholder - in a real application, you would use
        # AI/ML to generate questions or have predefined question templates
        
        questions = [
            {
                'type': 'multiple_choice',
                'question': 'Based on the lesson content, which concept is most important?',
                'options': [
                    'Understanding the fundamentals',
                    'Memorizing formulas',
                    'Skipping examples',
                    'Avoiding practice'
                ],
                'correct_answer': 0,
                'explanation': 'Understanding fundamentals is crucial for building a strong foundation in mathematics.'
            },
            {
                'type': 'multiple_choice',
                'question': 'What is the best approach to solving mathematical problems?',
                'options': [
                    'Guess randomly',
                    'Read the problem carefully and identify what is given',
                    'Skip difficult problems',
                    'Only memorize solutions'
                ],
                'correct_answer': 1,
                'explanation': 'Reading carefully and identifying given information helps in understanding and solving problems effectively.'
            },
            {
                'type': 'true_false',
                'question': 'Practice is essential for mastering mathematical concepts.',
                'correct_answer': True,
                'explanation': 'Regular practice helps reinforce concepts and improve problem-solving skills.'
            }
        ]
        
        return questions[:3]  # Return 3 questions for knowledge check
    
    @staticmethod
    def generate_test_questions(module_content, num_questions=10):
        """Generate test questions from module content"""
        # Placeholder for test question generation
        # In production, this would use AI or a question bank
        
        questions = []
        for i in range(num_questions):
            questions.append({
                'type': 'multiple_choice',
                'question': f'Test question {i + 1} about the module content',
                'options': [
                    'Option A',
                    'Option B',
                    'Option C',
                    'Option D'
                ],
                'correct_answer': 0,
                'explanation': 'Detailed explanation for the correct answer.',
                'order': i + 1
            })
        
        return questions
    
    @staticmethod
    def process_pdf_to_modules(pdf_path, module_title=None):
        """Process PDF and create modules in Firestore"""
        # Extract text
        text = PDFProcessor.extract_text_from_pdf(pdf_path)
        if not text:
            return {'success': False, 'error': 'Failed to extract text from PDF'}
        
        # Split into modules
        modules_data = PDFProcessor.split_into_modules(text)
        
        created_modules = []
        
        for module_data in modules_data:
            # Create module
            module_id = firestore_service.create_module({
                'title': module_data['title'],
                'description': f"Module covering {module_data['title']}",
                'order': module_data['order'],
                'is_published': True
            })
            
            # Split module into lessons
            lessons = PDFProcessor.split_into_lessons(module_data['content'])
            
            for lesson_idx, lesson_data in enumerate(lessons):
                # Create lesson
                lesson_id = firestore_service.create_lesson({
                    'module_id': module_id,
                    'title': lesson_data['title'],
                    'content': lesson_data.get('content', ''),
                    'order': lesson_idx + 1
                })
                
                # Split lesson into parts
                lesson_parts = PDFProcessor.split_lesson_into_parts(lesson_data.get('content', ''))
                
                for part in lesson_parts:
                    # Create lesson part
                    part_id = firestore_service.create_lesson_part({
                        'lesson_id': lesson_id,
                        'title': part['title'],
                        'content': part['content'],
                        'order': part['order']
                    })
                    
                    # Generate knowledge check for this part
                    kc_questions = PDFProcessor.generate_knowledge_check_questions(part['content'])
                    
                    firestore_service.create_knowledge_check({
                        'lesson_part_id': part_id,
                        'lesson_id': lesson_id,
                        'questions': kc_questions
                    })
            
            # Generate pre-test and post-test (same questions, separate collections)
            test_questions = PDFProcessor.generate_test_questions(module_data['content'])
            
            # Create pre-test
            firestore_service.create_pretest({
                'module_id': module_id,
                'title': f"Pre-Test: {module_data['title']}",
                'questions': test_questions
            })
            
            # Create post-test (same questions as pre-test)
            firestore_service.create_posttest({
                'module_id': module_id,
                'title': f"Post-Test: {module_data['title']}",
                'questions': test_questions  # Same questions as pre-test
            })
            
            created_modules.append({
                'module_id': module_id,
                'title': module_data['title']
            })
        
        return {
            'success': True,
            'modules': created_modules
        }

pdf_processor = PDFProcessor()
