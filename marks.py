class_strenth = int(input('Enter Number of Students: '))
i=1
while i<=class_strenth:
    a=int(input('Enter marks of A: '))
    b=int(input('Enter marks of B: '))
    c=int(input('Enter marks of C: '))
    if a>b and a>c:
        print('A is First Rank')
    elif c>a and c>b:
        print('C is First Rank')
    elif b>a and b>c:
        print('B is First Rank')
        
