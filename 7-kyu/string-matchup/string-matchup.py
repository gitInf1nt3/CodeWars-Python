#!/usr/bin/env python3.14
​
def solve(a,b):
    result = []
    for x in b:
        counter = 0
        for y in a:
            if x == y:
                counter += 1
        else:
            pass
        result.append(counter)
    return result
​
def main():
    array1 = ['abc', 'abc', 'xyz', 'cde', 'uvw']
    array2 = ['abc', 'cde', 'uap']
    result = solve(array1, array2)
    print(f"Result {result}")
    main()
    
if __name__ == "__main__":
    main()