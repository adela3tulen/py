import random
import sys
import time

def type_text(text, delay=0.03):
    for char in text:
        sys.stdout.write(char)
        sys.stdout.flush()
        time.sleep(delay)
    print()

 
rock = '''
    _______
---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)
'''
 
paper = '''
    _______
---'   ____)____
          ______)
          _______)
         _______)
---.__________)
'''
 
scissors = '''
    _______
---'   ____)____
          ______)
       __________)
      (____)
---.__(___)
'''

gun = '''
             ^
         | |
       @#####@
     (###   ###)-.
   .(###     ###) \\
  /  (###   ###)   )
 (=-  .@#####@|_--" 	
 /\\    \\_|l|_/ (\\   	
(=-\\     |l|    /
 \\  \\.___|l|___/
 /\\      |_|   /
(=-\\._________/\
 \\             /
   \\._________/
     #  ----  #
     #   __   #
     \\########/

         V
             V
           V
'''

all_list = [rock, paper, scissors]

type_text("zahrajeme si jednu takovou jednoduchou hru\n kámen nůžky papír\n chcete si zahrát?\n ano nebo ne")
vyber = input()
print(vyber)

if vyber == "ano":
    type_text("správná to odpověď")
    
else:
    type_text("máš smůlu lol")

try:
    type_text("Co si vyberete? Napište 0 pokud kámen, 1 pro papír a 2 pro nůžky")
    while True:
        try:
            user_choose = int(input())
            if 0 <= user_choose <= 2:
                break
            else:
                type_text("Zadal jsi neplatné číslo. Musíš zadat 0, 1 nebo 2.")
        except ValueError:
            type_text("To není číslo! Musíš zadat 0, 1 nebo 2.")

    user_picture = all_list[user_choose]

    computer_choose = random.randint(0, 2)
    computer_picture = all_list[computer_choose]

    type_text("Uživatel si vybral:")
    print(user_picture)
    type_text("Počítač si vybral:")
    print(computer_picture)

    if user_choose == computer_choose:
        type_text("Remíza")
    elif user_choose == 0 and computer_choose == 1:
        print(gun)
    elif user_choose == 0 and computer_choose == 2:
        type_text("Vyhrál jsi, počítač prohrává")
    elif user_choose == 1 and computer_choose == 0:
        type_text("Vyhrál jsi, počítač prohrává")
    elif user_choose == 1 and computer_choose == 2:
        print(gun)
    elif user_choose == 2 and computer_choose == 0:
        print(gun)
    elif user_choose == 2 and computer_choose == 1:
        type_text("Vyhrál jsi, počítač prohrává")

except ValueError:
    type_text("To není číslo! Musíš zadat 0, 1 nebo 2.")
except KeyboardInterrupt:
    type_text("\nHra byla ukončena.")
    exit()
