# marketplace/services.py
# ------------------------------------
# Simulated "Fowler Book Service" that returns textbook info
# for a given course code. No external APIs needed.
# ------------------------------------

def get_textbooks_for_course(course_code: str):
    code = (course_code or '').strip().upper()
    catalog = {
        'COMP346': [
            {'title': 'Operating System Concepts', 'author': 'Silberschatz', 'edition': '10th', 'year': 2018},
            {'title': 'Modern Operating Systems', 'author': 'Tanenbaum',     'edition': '4th',  'year': 2014},
        ],
        'SOEN341': [
            {'title': 'Software Engineering', 'author': 'Ian Sommerville', 'edition': '10th', 'year': 2015},
        ],
        'COMP348': [
            {'title': 'Programming Language Concepts', 'author': 'Scott', 'edition': '5th', 'year': 2010},
        ],
        'ELEC275': [
            {'title': 'Digital Logic Design', 'author': 'Morris Mano', 'edition': '5th', 'year': 2016},
        ],
    }
    return catalog.get(code, [])
