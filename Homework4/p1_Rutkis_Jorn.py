#random number generator 
#part a) Iterator Class 
class RndSeq:
    '''generates the sequence of n pseudo-random numbers starting with a 
seed value x0, if n < 0 the object generates infinite sequence'''
    def __init__(self, x0, n):
        self.n, self.x0 = n, x0 #numbers requested and seed
        self.count = 0    #numbers alr returned starts at 0

    def __iter__(self):
        return self 

    def __next__(self):
        if self.count >= self.n and self.n >= 0: #raise StopIteration when n is not neg and u have n numbers.
            raise StopIteration

        #implement equation where m = s^32, a = 22695477, c = 1
        #calculate and store next number
        self.x0 = (22695477 * self.x0 + 1) % (2**32) 
        self.count += 1 #num of numbers generated increased 
        return self.x0 #returns next number to next call

#part b generator 
def rnd_gen(x0, n):
    '''takes a positive integer seed x0 and an int n and produces the sequence of the first n pseudo-random numbers if n ≥ 0)
    or an infinite sequence of numbers if n < 0'''
    count = 0 
    while count < n or n < 0: #while there are less nums then requested or n < 0 (infinite)
        x0 = (22695477 * x0 + 1) % (2**32) #calulate and save first number
        count += 1 #inc numbers generated
        yield x0 #produces saved number

def main():
    numbers_a = []
    numbers_b = []

    for number in RndSeq(2,10):
        numbers_a.append(number)

    for number in rnd_gen(2, 10):
        numbers_b.append(number)

    print(numbers_a)
    print(numbers_b)

if __name__ == "__main__":
        main()