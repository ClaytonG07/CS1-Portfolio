#NBAProspects
print("welcome to the NBA Draft Pick decider.")
position = input("what is the players position? (center, forward, or guard)")
position = position.upper()

if position == "GUARD":
    ppg = float(input("What was their points per game?"))
    apg = float(input("What was their assists per game?"))
    threeShotP = float(input("What was their shooting percentage from the 3pt line?"))
    
    if ppg < 18:
        
        if apg >= 7:
            print("Prospect is a Pass-First Prospect.")
        
        if apg < 7:
            print("Prospect needs more development.")
    
    if ppg >= 18:
        
        if apg < 6:
            print("Prospect is a Scoring Specialist.")
        
        if apg >= 6:
            
            if threeShotP < 38:
                print("Prospect is a First Round Pick.")
            
            if threeShotP >= 38:
                print("Prospect is a Lottery Pick")
                
if position == "FORWARD":
    ppg = float(input("What was their points per game?"))
    rebound = float(input("What was their rebounds per game?"))
    fieldP = float(input("What was their shooting percentage from the field?"))
    
    if ppg < 15:
        
        if rebound < 9:
            print("Prospect needs more development")
        
        if rebound >= 9:
            print("Prospect is a Defensive/Rebounding Prospect")
            
    if ppg >= 15:
        
        if rebound < 7:
            print("Prospect is a Offensive Specialist.")
        
        if rebound >= 7:
            
            if fieldP < 50:
                print("Prospect is a First Round Pick.")
            
            if fieldP >= 50:
                print("Prospect is a Lottery Pick")
    
if position == "CENTER":
    rebound = float(input("What was their rebounds per game?"))
    block = float(input("What was their blocks per game?"))
    fieldP = float(input("What was their shooting percentage from the field?"))
    
    if rebound < 10:
        
        if block < 2.5:
            print("Prospect needs more development")
        
        if block >= 2.5:
            print("Prospect is a Defensive Specialist")
            
    if rebound >= 10:
        
        if block < 2:
            print("Prospect is a Rebounding Specialist.")
        
        if block >= 2:
            
            if fieldP < 55:
                print("Prospect is a First Round Pick.")
            
            if fieldP >= 55:
                print("Prospect is a Lottery Pick")
    
    
    
    
    
