def opposite(number):
  return ( number * -1 )
    
def main():
    myInput = input("Enter a positive number: ")
    result = opposite(int(myInput))
    print(f"The opposite of {myInput} is {result}")
​
if __name__ == "__main__":
    main()