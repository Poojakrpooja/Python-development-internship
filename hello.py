husband_age=(input('enter the husband age'))
wife_age=int(input('enter the wife age'))
husband_salary=float(input('enter the husband salary'))
wife_salary=float(input('enter the wife salary'))
if(husband_age<=60):
    print('eligible')
else:
    print('not')
    if(wife_age<=55):
        print('eligible')
    else:
        print('not')
        if(husband_salary<100000):
            print('eligible')
        else:
            print('not')
            if(wife_salary<=50000):
                print('eligible for loan')
            else:
                print('not eligible')
                 