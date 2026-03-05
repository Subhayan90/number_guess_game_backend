from messages import msg1,msg2,msg3,msg4


lives = 10

def reset_lives():
    global lives
    lives = 10

def number_check(num, random_number):
    global lives
    
    if num < 0 or num > 1000:
        return msg1,lives

    elif num == random_number:
        return msg2,lives
        
    elif num > random_number:
        lives -= 1
        return msg3,lives
        
    elif num < random_number:
        lives -= 1
        return msg4,lives
    