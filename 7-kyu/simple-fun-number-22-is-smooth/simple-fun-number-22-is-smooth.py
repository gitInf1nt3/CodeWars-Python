def is_smooth(arr):
    middleValue = 0
    if arr[0] != arr[-1]:
        return False
​
    middleIndex = ( len(arr) // 2 )
​
    if ( len(arr) % 2 ) == 1:
        middleValue = arr[middleIndex]
    else:
        middleValue = arr[middleIndex - 1] + arr[middleIndex]
​
    return arr[0] == middleValue
​
def main():
    arr = [11,2,3,4,5,6,7,8,9,11]
    result = is_smooth(arr)
    print(f"Is the array smooth? {result}")
​
if __name__ == "__main__":
    main()