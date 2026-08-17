def a_and_b(a,b):
    if a== True:
        prob_stu= 0.3
        if b==True:
            prob_dining= 0.75
        else:
            prob_dining= 0.25

    if a== False:
        prob_stu= 0.7
        if b==True:
            prob_dining= 0.6
        else:
            prob_dining= 4
        

    prob_a_and_b = prob_stu*prob_dining
    return round(prob_a_and_b, 1)

freshman = bool(input("Is student a freshman "))
dining = bool(input("Does student eats at dining "))

print(a_and_b(freshman, dining))

