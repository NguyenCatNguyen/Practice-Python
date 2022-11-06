print("OUTBREAK!")
n = int(input("What day do you want a sick count for?: "))
def sick_day(n):
    if n <= 0:
        return print("Invalid day")
    if n == 1:
        return 1
    if n == 2:
        return 8
    if n == 3:
        return 22
    else:
        return sick_day(n-1) + sick_day(n-2) + sick_day(n-3)

print("Total people with flu:", str(sick_day(n)))

