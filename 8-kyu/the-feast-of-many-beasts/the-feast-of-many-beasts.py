def feast(beast, dish):
    if beast[0] == dish[0] and beast[-1] == dish[-1]:
        return True
    else:
        return False
​
def main():
    beast = input("Enter the name of the beast: ")
    dish = input("Enter the name of the dish: ")
    result = feast(beast, dish)
    print(f"Result: {result}")
​
if __name__ == "__main__":
    main()