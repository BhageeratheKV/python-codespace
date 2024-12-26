#atm.py
b=500
PIN=1234
chances=3
print('*****WELCOME TO SBI*****')
while chances>=0:
    x=int(input('enter PIN number:'))
    if x==PIN:
        print('*****login successfully*****')
        x=int(input('press 1 to continue:'))
        if x==1:
            print('1.check balance')
            print('2.withdraw amount')
            print('3.exit')
            d=int(input('enter your choice:'))
            if d==1:
                print('your balance is:')
                print(b)
            elif d==2:
                w=int(input('enter amount to withdraw:'))
                if w<b:
                    print('withdraw successfully')
                    b=b-w
                else:
                    print('insufficient funds')
            else:
                    print('successfully loged out')
        else:
                    print('*****Invalid Password*****')
                    chances=chances-1
                    if chances==0:
                        print('****Account Blocked****')
                        break