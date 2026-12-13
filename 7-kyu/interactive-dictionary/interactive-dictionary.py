#!/usr/bin/env python3.14
class Dictionary():
    def __init__(self, name = "", description = ""):
        self.name = name
        self.description = description
        self.entries = {}
​
        
    def newentry(self, word, definition):
        self.entries[word] = definition
        
    def look(self, key):
        return self.entries.get(key,f"Can't find entry for {key}")
​
def main():
    myDictionary = Dictionary()
    myDictionary.newentry('Apple', 'A fruit that grows on trees')
    print(myDictionary.look('Apple'))
    print(myDictionary.look('Banana'))
if __name__ == "__main__":
    main()