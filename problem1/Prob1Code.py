def calc_next_trib(val1, val2, val3):
    '''
    Function that calculates the next Tribonacci number based on the last three numbers. Assumes inputs are integers.
    '''
    return val1+val2+val3


def find_trib_sequence(N):
    '''
    function that calculates the Tribonacci sequence up to the Nth place and returns an array of the values. Assumes N is an integer.'''
    answer_array = [0] * N #create answer matrix (just 1D)
    answer_array[0], answer_array[1], answer_array[2] = 0, 1, 1 #enter the base cases

    counter = 4 #start the counter at the 4th entry
    while counter <= N: #until you reach the final value that you wish to find:
        answer_array[counter-1] = calc_next_trib(answer_array[counter-2], answer_array[counter-3], answer_array[counter-4]) #fill the next one based on the last three. note that arrays are 0-indexed.
        counter += 1 #increment counter
    return answer_array 

def print_trib_sequence(array):
    '''
    prints out the sequence, given the answer array.
    '''
    for i in range(len(array)):
        if i == 0:
            print("The sequence is ", end="")
            print(str(array[i]) + ", ", end="") 
        if i == (len(array) - 1):
            print(str(array[i]) + ".")
        else:
            print(str(array[i]) + ", ", end="")











print("Tribonacci Sequence Calculator\n")
print("\n")
print("To which N would you like to calculate the sequence? (Must be greater than 3)")
print("\n")

N = int(input())

print_trib_sequence(find_trib_sequence(N))


