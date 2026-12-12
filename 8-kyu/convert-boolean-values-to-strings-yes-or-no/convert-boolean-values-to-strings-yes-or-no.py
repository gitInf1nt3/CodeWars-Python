def bool_to_word(boolean):
    if (str(boolean) == "True"):
        return "Yes"
    elif (str(boolean) == "False"):
        return "No"
​
def main():
    testValue = True
    resultValue = bool_to_word(testValue)
    print(f"Result: {resultValue}")
​
if __name__ == "__main__":
    main()