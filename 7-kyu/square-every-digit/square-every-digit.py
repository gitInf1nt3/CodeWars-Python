def square_digits(num):
    result = ""
    listOfNumbers = [int(number) for number in str(num)]
    for number in listOfNumbers:
        result += str( number ** 2 )
    return int(result)
​
def main():
    number = input("Enter a number: ")
    result = square_digits(number)
    print(f"Result: {result}")
​
if __name__ == "__main__":
    main()