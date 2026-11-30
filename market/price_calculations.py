import numpy

def percentage_difference(a,b):
    return ((b-a)/b)*100

def log_return(numbers: list):
    log_set = []
    for i in range(len(numbers)-1):
        if i != 0:
            log_set.append(round(percentage_difference(numbers[i-1],numbers[i]),2))
        else:
            log_set.append(0)
    return log_set

if __name__ == "__main__":
    a = log_return([100, 102, 101, 103])

    print(a)