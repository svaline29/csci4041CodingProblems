def calc_next_trib(val1, val2, val3):
    '''
    Function that calculates the next Tribonacci number based on the last three numbers. Assumes inputs are integers.
    '''
    return val1+val2+val3


def find_trib_sequence(N):
    answer_array = [0] * N #create answer matrix (just 1D)
    answer_array[0], answer_array[1], answer_array[2] = 0, 1, 1 #enter the base cases

    counter = 4 #start the counter at the 4th entry
    while counter <= N: #until you reach the final value that you wish to find:
        answer_array[counter-1] = calc_next_trib(counter - 2, counter - 3, counter - 4) #fill the next one based on the last three. note that arrays are 0-indexed.
        counter += 1
    return answer_array 

def print_trib_sequence(array):
    for i in range(len(array)):
        print(array[i])








print("Tribonacci Sequence Calculator\n")
print("\n")
print("To which N would you like to calculate the sequence? (Must be greater than 3)")
print("\n")

N = int(input())

print_trib_sequence(find_trib_sequence(N))


