def extract_skills(resume_text):
    known_skills = ['python', 'java', 'sql', 'html', 'css', 'javascript', 'machine learning', 'deep learning']
    resume_words = resume_text.lower().split()
    return list(set(resume_words) & set(known_skills))

def suggest_career(skills):
    career_map = {
        'Web Developer': ['html', 'css', 'javascript', 'django', 'flask'],
        'Data Scientist': ['python', 'machine learning', 'deep learning'],
        'Backend Developer': ['python', 'sql', 'django'],
        'AI Engineer': ['machine learning', 'deep learning', 'python'],
        'Frontend Developer': ['html', 'css', 'javascript']
    }

    best_match = None
    max_match = 0

    for role, required_skills in career_map.items():
        match = len(set(skills) & set(required_skills))
        if match > max_match:
            max_match = match
            best_match = role

    return best_match if best_match else "IT Fresher Role"