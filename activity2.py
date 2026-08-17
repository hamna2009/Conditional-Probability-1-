def a_and_b(a,b,total):
    prob_a = orange/total

    prob_bga = blue/(total-1)

    prob_a_and_b = prob_a*prob_bga
    return round(prob_a_and_b, 2)

orange = int(input("Enter number of orange balls "))
blue = int(input("Enter number of blue balls "))
total = orange + blue

print(a_and_b(orange, blue, total))