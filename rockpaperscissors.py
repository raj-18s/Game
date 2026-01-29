import random
while(True):
    user=input("rock,paper and scissors me se ek choose karo:").lower()
    choices=["rock","paper","scissors"]
    computer=random.choice(choices)
    print("computer choose kiya hai:",computer) 
    if user==computer:
        print("🤝 Match Tie...")
    
    elif user=="rock" and computer=="scissors":
        print("You Won..🎉")  
    
    elif user=="paper" and computer=="rock":
        print("You Won..🎉")      
      
    elif user=="scissors" and computer=="paper":
        print("You Won..🎉")   
    else:
        print("computer jeet gya..😞")  
           