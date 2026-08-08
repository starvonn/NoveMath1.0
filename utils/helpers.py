from datetime import datetime, timedelta
from flask import current_app

def calculate_rank(xp):
    """Calculate rank based on XP"""
    rank_requirements = current_app.config['RANK_XP_REQUIREMENTS']
    rank_order = current_app.config['RANK_ORDER']
    
    current_rank = 'Beginner'
    for rank in rank_order:
        if xp >= rank_requirements[rank]:
            current_rank = rank
        else:
            break
    
    return current_rank

def xp_for_next_rank(current_xp):
    """Calculate XP needed for next rank"""
    rank_requirements = current_app.config['RANK_XP_REQUIREMENTS']
    rank_order = current_app.config['RANK_ORDER']
    current_rank = calculate_rank(current_xp)
    
    # Find current rank index
    current_index = rank_order.index(current_rank)
    
    # Check if at max rank
    if current_index >= len(rank_order) - 1:
        return 0  # Max rank reached
    
    next_rank = rank_order[current_index + 1]
    return rank_requirements[next_rank] - current_xp

def calculate_progress_percentage(current_xp):
    """Calculate progress percentage to next rank"""
    rank_requirements = current_app.config['RANK_XP_REQUIREMENTS']
    rank_order = current_app.config['RANK_ORDER']
    current_rank = calculate_rank(current_xp)
    
    # Find current rank index
    current_index = rank_order.index(current_rank)
    
    # Check if at max rank
    if current_index >= len(rank_order) - 1:
        return 100  # Max rank
    
    current_rank_xp = rank_requirements[current_rank]
    next_rank = rank_order[current_index + 1]
    next_rank_xp = rank_requirements[next_rank]
    
    xp_in_current_rank = current_xp - current_rank_xp
    xp_needed_for_next = next_rank_xp - current_rank_xp
    
    percentage = (xp_in_current_rank / xp_needed_for_next) * 100
    return round(percentage, 1)

def get_rank_info(rank_name):
    """Get rank color and icon information"""
    rank_info = {
        'Beginner': {
            'color': 'secondary',
            'icon': '🌱',
            'description': 'Just starting your math journey'
        },
        'Learner': {
            'color': 'info',
            'icon': '📚',
            'description': 'Making progress in mathematics'
        },
        'Achiever': {
            'color': 'success',
            'icon': '🎯',
            'description': 'Achieving excellence in math'
        },
        'Math Master': {
            'color': 'warning',
            'icon': '👑',
            'description': 'Mastered all mathematical concepts'
        }
    }
    return rank_info.get(rank_name, rank_info['Beginner'])

# Legacy function for backward compatibility (redirects to calculate_rank)
def calculate_level(xp):
    """Calculate level based on XP - Legacy function, use calculate_rank instead"""
    return calculate_rank(xp)

def xp_for_next_level(current_xp):
    """Calculate XP needed for next level - Legacy function, use xp_for_next_rank instead"""
    return xp_for_next_rank(current_xp)

def format_time_ago(timestamp):
    """Format timestamp as time ago"""
    if not timestamp:
        return 'Never'
    
    now = datetime.now()
    if isinstance(timestamp, str):
        timestamp = datetime.fromisoformat(timestamp)
    
    diff = now - timestamp
    
    if diff.days > 365:
        return f"{diff.days // 365} year{'s' if diff.days // 365 > 1 else ''} ago"
    elif diff.days > 30:
        return f"{diff.days // 30} month{'s' if diff.days // 30 > 1 else ''} ago"
    elif diff.days > 0:
        return f"{diff.days} day{'s' if diff.days > 1 else ''} ago"
    elif diff.seconds > 3600:
        return f"{diff.seconds // 3600} hour{'s' if diff.seconds // 3600 > 1 else ''} ago"
    elif diff.seconds > 60:
        return f"{diff.seconds // 60} minute{'s' if diff.seconds // 60 > 1 else ''} ago"
    else:
        return 'Just now'

def calculate_score_percentage(correct, total):
    """Calculate score percentage"""
    if total == 0:
        return 0
    return round((correct / total) * 100, 1)

def is_passing_score(score, passing_percentage):
    """Check if score is passing"""
    return score >= passing_percentage

def allowed_file(filename):
    """Check if file extension is allowed"""
    allowed_extensions = current_app.config['ALLOWED_EXTENSIONS']
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in allowed_extensions

def generate_filename(original_filename):
    """Generate unique filename"""
    timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
    return f"{timestamp}_{original_filename}"

def format_duration(seconds):
    """Format duration in seconds to human readable format"""
    if seconds < 60:
        return f"{seconds} sec"
    elif seconds < 3600:
        minutes = seconds // 60
        return f"{minutes} min"
    else:
        hours = seconds // 3600
        minutes = (seconds % 3600) // 60
        return f"{hours}h {minutes}m"

def get_week_start():
    """Get start of current week (Monday)"""
    today = datetime.now()
    start = today - timedelta(days=today.weekday())
    return start.replace(hour=0, minute=0, second=0, microsecond=0)

def get_month_start():
    """Get start of current month"""
    today = datetime.now()
    return today.replace(day=1, hour=0, minute=0, second=0, microsecond=0)

def calculate_streak(last_login):
    """Calculate login streak"""
    if not last_login:
        return 0
    
    if isinstance(last_login, str):
        last_login = datetime.fromisoformat(last_login)
    
    today = datetime.now().date()
    last_login_date = last_login.date()
    
    days_diff = (today - last_login_date).days
    
    if days_diff == 0:
        return 1  # Logged in today
    elif days_diff == 1:
        return 1  # Continue streak
    else:
        return 0  # Streak broken

def get_badge_info(badge_type):
    """Get badge information"""
    badges = {
        # Speed and completion badges
        'fast_module': {
            'name': 'Speed Runner',
            'description': 'Completed a module in record time',
            'icon': '⚡',
            'color': 'warning'
        },
        'all_modules_fast': {
            'name': 'Lightning Master',
            'description': 'Completed all modules quickly',
            'icon': '🚀',
            'color': 'danger'
        },
        
        # Pre-test badges
        'pretest_complete': {
            'name': 'Ready to Learn',
            'description': 'Completed the pre-test',
            'icon': '📝',
            'color': 'info'
        },
        'pretest_high_score': {
            'name': 'Pre-Test Pro',
            'description': 'Scored 80% or higher on pre-test',
            'icon': '🌟',
            'color': 'success'
        },
        'pretest_perfect': {
            'name': 'Pre-Test Perfect',
            'description': 'Scored 100% on pre-test',
            'icon': '💯',
            'color': 'warning'
        },
        
        # Post-test badges
        'posttest_complete': {
            'name': 'Test Taker',
            'description': 'Completed the post-test',
            'icon': '✅',
            'color': 'info'
        },
        'posttest_high_score': {
            'name': 'Post-Test Pro',
            'description': 'Scored 80% or higher on post-test',
            'icon': '⭐',
            'color': 'success'
        },
        'posttest_perfect': {
            'name': 'Post-Test Perfect',
            'description': 'Scored 100% on post-test',
            'icon': '🏆',
            'color': 'warning'
        },
        
        # Knowledge check badges
        'kc_complete': {
            'name': 'Knowledge Seeker',
            'description': 'Completed a knowledge check',
            'icon': '🎓',
            'color': 'primary'
        },
        'kc_high_score': {
            'name': 'Knowledge Expert',
            'description': 'Scored 90% or higher on knowledge check',
            'icon': '🧠',
            'color': 'success'
        },
        'kc_perfect': {
            'name': 'Perfect Knowledge',
            'description': 'Scored 100% on knowledge check',
            'icon': '💎',
            'color': 'warning'
        },
        'all_kc_perfect': {
            'name': 'Flawless Performance',
            'description': 'Scored 100% on all knowledge checks',
            'icon': '👑',
            'color': 'danger'
        },
        
        # Lesson completion badges
        'first_lesson': {
            'name': 'First Steps',
            'description': 'Completed your first lesson',
            'icon': '🌱',
            'color': 'primary'
        },
        'all_lessons_complete': {
            'name': 'Lesson Legend',
            'description': 'Completed all 4 lessons',
            'icon': '📚',
            'color': 'success'
        },
        
        # Course completion badges
        'course_complete': {
            'name': 'Course Champion',
            'description': 'Completed the entire course',
            'icon': '🎉',
            'color': 'warning'
        },
        'course_perfect': {
            'name': 'Perfect Student',
            'description': 'Completed course with perfect scores',
            'icon': '🌟',
            'color': 'danger'
        },
        
        # Streak badges
        'streak_3': {
            'name': '3 Day Streak',
            'description': 'Maintained a 3-day learning streak',
            'icon': '🔥',
            'color': 'primary'
        },
        'streak_7': {
            'name': '7 Day Warrior',
            'description': 'Maintained a 7-day learning streak',
            'icon': '🔥',
            'color': 'info'
        },
        'streak_14': {
            'name': '2 Week Champion',
            'description': 'Maintained a 14-day learning streak',
            'icon': '🔥',
            'color': 'success'
        },
        'streak_30': {
            'name': 'Monthly Master',
            'description': 'Maintained a 30-day learning streak',
            'icon': '⭐',
            'color': 'warning'
        },
        'streak_100': {
            'name': 'Unstoppable',
            'description': 'Maintained a 100-day learning streak',
            'icon': '💫',
            'color': 'danger'
        },
        
        # Mastery badges
        'rank_learner': {
            'name': 'Learner Rank',
            'description': 'Reached Learner rank',
            'icon': '📖',
            'color': 'info'
        },
        'rank_achiever': {
            'name': 'Achiever Rank',
            'description': 'Reached Achiever rank',
            'icon': '🎯',
            'color': 'success'
        },
        'rank_master': {
            'name': 'Math Master',
            'description': 'Reached Math Master rank',
            'icon': '👑',
            'color': 'warning'
        },
        'xp_50': {
            'name': 'XP Starter',
            'description': 'Earned 50 XP',
            'icon': '💠',
            'color': 'primary'
        },
        'xp_100': {
            'name': 'XP Collector',
            'description': 'Earned 100 XP',
            'icon': '💎',
            'color': 'info'
        },
        'xp_150': {
            'name': 'XP Legend',
            'description': 'Earned 150 XP',
            'icon': '✨',
            'color': 'warning'
        }
    }
    return badges.get(badge_type, {})
