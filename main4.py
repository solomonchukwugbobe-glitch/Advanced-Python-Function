name = ["Jack", "Ember", "Brent" "Lexi" "Cam","Ben"]
roll_no = [4, 1, 3, 2]

mapped = zip(name, roll_no)

print(list(mapped))

ages = [12, 4, 28, 26, 29, 28]
for age in ages:
    if age < 18:
        print(age,"not allowed")
        print(exit)
        exit()
    else:
        print(age, "allowed")