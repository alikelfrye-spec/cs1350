def grade_counts(scores) :
    counts = {}
    
    for score in scores:
        if score >= 90:
            grade = "A"
            
        elif score >= 80:
            grade = "B"
            
        elif score >= 70:
            grade = "C"
        
        elif score >= 60:
            grade = "D"
            
        else:
            grade ="F"
            
        counts[grade] = counts.get(grade, 0) +1
        
    return counts

print(grade_counts([95, 82, 71, 88, 6, 90, 55]))
print(grade_counts([100, 93]))
print(grade_counts([]))