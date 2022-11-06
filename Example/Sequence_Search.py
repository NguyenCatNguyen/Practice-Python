letter = input("Enter a string: ")
answer = input(" Do you want a case-sensitive match?: ")
if answer == "y" or answer == "Y":
    sequence = input("Enter a sequence to count: ")
    number = str(letter.count(sequence))
elif answer == "n" or answer == "N":
    sequence = input("Enter a sequence to count: ")
    S = sequence.lower()
    L = letter.lower()
    number = str(L.count(S))
print("In the string " + letter + " the sequence '" + sequence + "' occurs " + number + " time(s).")
