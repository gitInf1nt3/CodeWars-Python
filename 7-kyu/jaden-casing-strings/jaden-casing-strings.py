def to_jaden_case(string):
    result = []
    for word in string.split():
        result.append(word.upper()[0] + word[1:].lower())
    return " ".join(result)
​
def main():
    jadenString = input("Enter a string to print in Jaden Case: ")
    result = to_jaden_case(jadenString)
    print(f"Result: {result}")
​
if __name__ == "__main__":
    main()