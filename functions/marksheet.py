def calculate_percentage(mark):
    total = sum(mark)
    percentage=total/5
    return percentage

def grade(percentage):
    if percentage >= 90:
        return 'A'
    elif percentage >= 75:
        return 'B'
    elif percentage >= 60:
        return 'C'
    elif percentage >= 40:
        return 'D'
    else:
        return 'fail'
    
