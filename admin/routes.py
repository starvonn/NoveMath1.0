from flask import Blueprint, render_template, request, redirect, url_for, flash, current_app
from utils.decorators import login_required, admin_required
from services.firestore import firestore_service
from services.pdf_processor import pdf_processor
from werkzeug.utils import secure_filename
import os

admin_bp = Blueprint('admin', __name__)

@admin_bp.route('/')
@admin_required
def dashboard():
    """Admin dashboard"""
    students = firestore_service.get_all_students()
    modules = firestore_service.get_all_modules()
    
    return render_template('admin/dashboard.html', 
                         students=students,
                         modules=modules)

@admin_bp.route('/students')
@admin_required
def students():
    """Manage students"""
    students = firestore_service.get_all_students()
    return render_template('admin/students.html', students=students)

@admin_bp.route('/modules')
@admin_required
def modules():
    """Manage modules"""
    modules = firestore_service.get_all_modules()
    return render_template('admin/modules.html', modules=modules)

@admin_bp.route('/upload-pdf', methods=['GET', 'POST'])
@admin_required
def upload_pdf():
    """Upload PDF and generate content"""
    if request.method == 'POST':
        if 'pdf_file' not in request.files:
            flash('No file uploaded', 'danger')
            return redirect(request.url)
        
        file = request.files['pdf_file']
        
        if file.filename == '':
            flash('No file selected', 'danger')
            return redirect(request.url)
        
        if file and file.filename.endswith('.pdf'):
            filename = secure_filename(file.filename)
            filepath = os.path.join(current_app.config['UPLOAD_FOLDER'], filename)
            file.save(filepath)
            
            # Process PDF
            result = pdf_processor.process_pdf_to_modules(filepath)
            
            if result['success']:
                flash(f"Successfully created {len(result['modules'])} modules!", 'success')
                return redirect(url_for('admin.modules'))
            else:
                flash(f"Error processing PDF: {result['error']}", 'danger')
        else:
            flash('Invalid file type. Please upload a PDF file.', 'danger')
    
    return render_template('admin/upload_pdf.html')

@admin_bp.route('/announcements')
@admin_required
def announcements():
    """Manage announcements"""
    announcements = firestore_service.get_announcements(limit=20)
    return render_template('admin/announcements.html', announcements=announcements)

@admin_bp.route('/create-announcement', methods=['POST'])
@admin_required
def create_announcement():
    """Create new announcement"""
    title = request.form.get('title')
    content = request.form.get('content')
    
    if title and content:
        firestore_service.create_announcement({
            'title': title,
            'content': content
        })
        flash('Announcement created successfully', 'success')
    else:
        flash('Please provide title and content', 'danger')
    
    return redirect(url_for('admin.announcements'))
