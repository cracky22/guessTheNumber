import random

flag = True
while flag:
    num = input('Größte Zahl eingeben: ')
    
    if num.isdigit():
        print("spiel startet...")
        num = int(num)
        flag = False
    else:
        print('du sollst ne ZAHL eingeben!')
        
secret = random.randint(1,num)

guess = None
count = 1

while guess != secret:
    guess = input('Gib eine Zahl zwischen 1 und ' + str(num) + ": ")
    if guess.isdigit():
        guess = int(guess)
        
    if guess == secret:
        print('richtig')
    else:
        print('falsch, versuche es erneut')
        count += 1
        
print ('Du hast', count,'Versuche gebraucht')