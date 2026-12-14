def quarter_of(month):
    match month:
        case month if month in [1, 2, 3]:
            return int(1)
        case month if month in [4, 5, 6]:
            return int(2)
        case month if month in [7, 8, 9]:
            return int(3)
        case month if month in [10, 11, 12]:
            return int(4)
​
def main():
    month = input("Enter the month of the year (1 - 12): ")
    result = quarter_of(int(month))
    print(f"{month} is in the {result} quarter of the year.")
​
if __name__ == "__main__":
    main()