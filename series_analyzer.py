def show(serye):
    return serye
def show_rev(serye):
    return serye[::-1]
def buot(serye):
    serye1 = serye
    for i in range(len(serye1)-1):
        booli = True
        for j in range(len(serye1)-i-1):
            if serye1[j] > serye1[j+1]:
                serye1[j],serye1[j+1] = serye1[j+1],serye1[j]
                booli = False
        if booli == True:
            return serye1
    return serye1
def adverge(serye):
    sumi = sum(serye)
    return sumi/len(serye)
def begin():
    listi = []
    numbers = input("please enter a numbers(min 3,not positive,not words)")
    for i in range(len(numbers)):
        if numbers[i] != " ":
            try:
                num = int(numbers[i])
                listi.append(num)
            except  ValueError:
                print("enter numbers not words begin:")
                begin()
    print(listi)
    if len(listi) < 3:
        print("not inugh begin:")
        begin()
    for n in listi:
        if n < 0:
            print("not positive begin:")
            begin()
    print("wondfoll welcome!!")
    return listi
def menu(listi):
    booli = True
    while booli:
       print("enter choise:1. Input a new series 2. Display the series (original order) 3. Display the series (reversed order) 4. Display the series (sorted low→high) 5. Display the Max value 6. Display the Min valu 7. Display the Average value 8. Display the Number of elements 9. Display the Sum of the series 0. Exit")
       choise = int(input())
       if choise == 1:
        begin()
       elif choise == 2:
        print(show(listi))
       elif choise == 3:
        print(show_rev(listi))
       elif choise == 4:
        print(buot(listi))
       elif choise == 5:
        print(max(listi))
       elif choise == 6:
        print(min(listi))
       elif choise == 7:
        print(adverge(listi))
       elif choise == 8:
        print(len(listi))
       elif choise == 9:
        print(sum(listi))
       elif choise == 0:
        booli = False
       else:
        print("choise agein")
def seryes_analyza():
    beg = begin()
    menu(beg)
seryes_analyza()