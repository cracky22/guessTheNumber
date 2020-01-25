flag = True
while flag:
    num = input('Größte Zahl eingeben: ')
    
    if num.isdigit():
        print("spiel startet...")
        num = int(num)
        flag = False
    else:
        print('du sollst ne ZAHL eingeben!')

guess = None
count = 1

print(num)