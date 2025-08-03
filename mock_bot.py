def interview_response(question):
    keywords = {
        'strength': "My strength is problem-solving and quick learning.",
        'weakness': "I try to over-perfect my work sometimes.",
        'team': "I work well both in teams and independently.",
        'why': "I am passionate about learning and growing in this role."
    }

    for key in keywords:
        if key in question.lower():
            return keywords[key]

    return "That's a great question. Let me think more about it."