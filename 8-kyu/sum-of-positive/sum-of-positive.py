def positive_sum(arr):
    counter = 0
    for number in arr:
        if number <= 0:
            pass
        else:
            counter += number
    return counter
​
def main():
    arr = [-1, 5, -4, 34, 38, 0, 3, 10, -11]
    result = positive_sum(arr)
    print(f"Result: {result}")
​
if __name__ == "__main__":
    main()