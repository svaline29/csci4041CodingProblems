def give_change(cents):
    '''
    calculates and prints the amount of coins and bills needed to make change for a given amount of cents.
    does not return anything, just prints the answer
    '''

    remaining = cents #create a remaining variable so the passed in value doesn't get edited
    change_array = [0]*11 #100$,50$,20$,10$,5$,1$,50c,25c,10c,5c,1c (11 places)
    values_dict = {10000:'Hundred',5000:'Fifty',2000:'Twenty',1000:'Ten',500:'Five',100:'One',50:'Half Dollar',25:'Quarter',10:'Dime',5:'Nickel',1:'Penny'} #values of each one in cents
    values_array = [10000,5000,2000,1000,500,100,50,25,10,5,1]
    while remaining > 0:
        for i,value in enumerate(values_dict): #check each value in the values array 
            if value <= remaining: #if the amount remaining is less than or equal to the coin or bill's value
                remaining = remaining - value #subtract it from the remaining
                change_array[i] += 1 #increment the change array to track what we use
                break #break the loop so that we don't start using smaller coins till we are sure that we've used the biggest possible

    print("The change for your amount of " + str(cents) + " cents is:") #text to tell the user what to expect
    for k in range(len(change_array)): #for each kind of coin
        if change_array[k] != 0: #if it is used at least once
            print("x" + str(change_array[k]) + " " + values_dict[values_array[k]]) #print how many times it's used, in a nice format
    



print("Input the amount of change to be made, in cents:")
input_cents = int(input())
            
give_change(input_cents)
    



