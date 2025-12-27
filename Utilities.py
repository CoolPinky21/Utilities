# HW1
# REMINDER: The work in this assignment must be your own original work and must be completed alone.

def get_path(file_name):
    """
        Returns a string with the absolute path of a given file_name located in the same directory as this script

        # Do not modify this function in any way

        >>> get_path('words.txt')   # HW1.py and words.txt located in HW1 folder
        'G:\My Drive\CMPSC132\HW1\words.txt'
    """
    import os
    target_path = os.path.join(os.path.dirname(__file__), file_name)
    return target_path
#determine sides of rectangle from perimeter and area
def rectangle(perimeter,area):
    """
        >>> rectangle(14, 10)
        5
        >>> rectangle(12, 5)
        5
        >>> rectangle(25, 25)
        False
        >>> rectangle(50, 100)
        20
        >>> rectangle(11, 5)
        False
        >>> rectangle(11, 4)
        False
    """
    #- YOUR CODE STARTS HERE
    #p = 2w + 2h
    #p/2 = w + h
    #p/2 - w = h
    #a = w * (p/2 - w)
    #0 = w^2 + -(p/2)w + a (both sides got multiplied by -1)
    #w1 = ((p/2) + sqrt((p/2)^2) - (4 * 1 * a))/ 2 * 1
    #w2 = ((p/2) - sqrt((p/2)^2) - (4 * 1 * a))/ 2 * 1
    #Above won't work
    startSide = 1 #smallest side possible
    while (startSide**2) <= area: #largest possible area possible
        otherSide = (perimeter // 2) - startSide #p/2 - w = h
        if (startSide * otherSide == area) and ((2*startSide) + (2*otherSide) == perimeter):
            return otherSide
        startSide += 1
    return False


#converts an octal base to decimal
def to_decimal(oct_num):
    """
        >>> to_decimal(237) 
        159
        >>> to_decimal(35) 
        29
        >>> to_decimal(600) 
        384
        >>> to_decimal(420) 
        272
    """
    #- YOUR CODE STARTS HERE
    exponentCount = 0 
    num = 0
    while oct_num != 0:
        remainder = oct_num % 10 #isolating rightmost number
        num += remainder *(8**exponentCount) #this is how you convert base 8 to base 10. Plus the exponent changes with every digit by one
        exponentCount += 1 
        oct_num = oct_num // 10
    return num

    pass


#checks for repeating numbers
def has_hoagie(num):
    """
        >>> has_hoagie(737) 
        True
        >>> has_hoagie(35) 
        False
        >>> has_hoagie(-6060) 
        True
        >>> has_hoagie(-111) 
        True
        >>> has_hoagie(6945) 
        False
    """
    #- YOUR CODE STARTS HERE
    if num < 0:
        num = num * -1 #making sure no negatives
    while num > 0:
        totalRemiander = num % 1000 # isolates 3 numbers
        if totalRemiander > 100: #makes sure there is three numbers
            rightRemiander = totalRemiander % 10 # right number
            leftRemiander = totalRemiander // 100 # left number
            if rightRemiander == leftRemiander:
                return True
        num = num // 10
    return False
    pass

#checks if numbers are identical after removing duplicates
def is_identical(num_1, num_2):
    """
        >>> is_identical(51111315, 51315)
        True
        >>> is_identical(7006600, 7706000)
        True
        >>> is_identical(135, 765) 
        False
        >>> is_identical(2023, 20) 
        False
    """
    #- YOUR CODE STARTS HERE
    num1Check = num_1
    newNum1 = 0
    digitPlace = 0
    while num1Check > 0:
        num_1Remiander = num1Check % 100 #isolating two numbers
        if num_1Remiander > 9:# making sure there is two numbers
            rightReminader = num_1Remiander % 10
            leftRemiander = num_1Remiander // 10
            if rightReminader != leftRemiander:
                if digitPlace == 0: #first num don't got to be raised to anything
                    newNum1 += rightReminader
                    digitPlace += 1
                else:
                    newNum1 = (rightReminader * (10**digitPlace)) + newNum1
                    digitPlace += 1
        elif num1Check > 9: #zeros to left of number don't show up on remainders so this fixes it
            rightReminader = num_1Remiander
            leftRemiander = 0
            if rightReminader != leftRemiander:
                if digitPlace == 0:
                        newNum1 += rightReminader
                        digitPlace += 1
                else:
                        newNum1 = (rightReminader * (10**digitPlace)) + newNum1
                        digitPlace += 1

        num1Check = num1Check // 10
        if num1Check < 10: #checks leftmost number
            rightReminader = num_1Remiander % 10
            if num1Check != rightReminader:
                newNum1 = (num1Check * (10**digitPlace)) + newNum1
    # repeated everything done to num1 to num2
    num2Check = num_2
    newNum2 = 0
    digitPlace = 0
    while num2Check > 0:
            num_2Remiander = num2Check % 100
            if num_2Remiander > 9:
                rightReminader = num_2Remiander % 10
                leftRemiander = num_2Remiander // 10
                if rightReminader != leftRemiander:
                    if digitPlace == 0:
                        newNum2 += rightReminader
                        digitPlace += 1
                    else:
                        newNum2 = (rightReminader * (10**digitPlace)) + newNum2
                        digitPlace += 1
            elif num2Check > 9:
                rightReminader = num_2Remiander
                leftRemiander = 0
                if rightReminader != leftRemiander:
                    if digitPlace == 0:
                            newNum2 += rightReminader
                            digitPlace += 1
                    else:
                            newNum2 = (rightReminader * (10**digitPlace)) + newNum2
                            digitPlace += 1

            num2Check = num2Check // 10
            if num2Check < 10:
                    newNum2 = (num2Check * (10**digitPlace)) + newNum2
    
    

    if newNum1 == newNum2:
        return True
    else:
        return False        

    pass

#generates the Collatz (hailstone) sequence for a positive integer
def hailstone(num):
    """
        >>> hailstone(10)
        [10, 5, 16, 8, 4, 2, 1]
        >>> hailstone(1)
        [1]
        >>> hailstone(27)
        [27, 82, 41, 124, 62, 31, 94, 47, 142, 71, 214, 107, 322, 161, 484, 242, 121, 364, 182, 91, 274, 137, 412, 206, 103, 310, 155, 466, 233, 700, 350, 175, 526, 263, 790, 395, 1186, 593, 1780, 890, 445, 1336, 668, 334, 167, 502, 251, 754, 377, 1132, 566, 283, 850, 425, 1276, 638, 319, 958, 479, 1438, 719, 2158, 1079, 3238, 1619, 4858, 2429, 7288, 3644, 1822, 911, 2734, 1367, 4102, 2051, 6154, 3077, 9232, 4616, 2308, 1154, 577, 1732, 866, 433, 1300, 650, 325, 976, 488, 244, 122, 61, 184, 92, 46, 23, 70, 35, 106, 53, 160, 80, 40, 20, 10, 5, 16, 8, 4, 2, 1]
        >>> hailstone(7)
        [7, 22, 11, 34, 17, 52, 26, 13, 40, 20, 10, 5, 16, 8, 4, 2, 1]
        >>> hailstone(19)
        [19, 58, 29, 88, 44, 22, 11, 34, 17, 52, 26, 13, 40, 20, 10, 5, 16, 8, 4, 2, 1]
    """
    #- YOUR CODE STARTS HERE
    if num <= 0: #negatives don't work here
        print("List is not possible")
        return
    lst = []
    lst.append(num)
    while num != 1: #continously divides on evens
        if (num % 2) == 0:
            num = num // 2
        else:
            num = (num * 3) + 1 #multiplies on odds then adds
        lst.append(num) #put the new numbers into a list
    return lst
    pass


#adds a key-value pair to a dictionary, converting the value into a list if the key already exists
def overloaded_add(d, key, value):
    """
        Adds the key value pair to the dictionary. If the key is already in the dictionary, the value is made a list and the new value is appended to it.
        >>> d = {"Alice": "Engineer"}
        >>> overloaded_add(d, "Bob", "Manager")
        >>> overloaded_add(d, "Alice", "Sales")
        >>> d == {"Alice": ["Engineer", "Sales"], "Bob": "Manager"}
        True
    """
    #- YOUR CODE STARTS HERE
    if key in d:
        #adds the new value if it is not already in the dictionary
        originalValue = d[key]
        if originalValue != value:
            lst = []
            lst.append(originalValue)
            lst.append(value)
            d[key] = lst
    else: #happens if the key is not in there so is added to dictionary
        d[key] = value
        

#reorganizes employee data by department, producing a dictionary where each key is a department and values are lists of employee info
def by_department(d):
    """
        >>> employees = {
        ...    1: {'name': 'John Doe', 'position': 'Manager', 'department': 'Sales'},
        ...    2: {'position': 'Budget Advisor', 'name': 'Sara Miller', 'department': 'Finance'},
        ...    3: {'name': 'Jane Smith', 'position': 'Engineer', 'department': 'Engineering'},
        ...    4: {'name': 'Bob Johnson', 'department': 'Finance', 'position': 'Analyst'},
        ...    5: {'position': 'Senior Developer', 'department': 'Engineering', 'name': 'Clark Wayne'}
        ...    }

        >>> by_department(employees)
        {'Sales': [{'emp_id': 1, 'name': 'John Doe', 'position': 'Manager'}], 'Finance': [{'emp_id': 2, 'name': 'Sara Miller', 'position': 'Budget Advisor'}, {'emp_id': 4, 'name': 'Bob Johnson', 'position': 'Analyst'}], 'Engineering': [{'emp_id': 3, 'name': 'Jane Smith', 'position': 'Engineer'}, {'emp_id': 5, 'name': 'Clark Wayne', 'position': 'Senior Developer'}]}
    """
    #- YOUR CODE STARTS HERE
    changingD = d.copy()
    idList = []
    for key in changingD: #list of keys
        idList.append(key)
    infoList = []
    count = 0
    for item in idList:
        infoList.append(changingD[item].copy()) #keeps the list from changing original dictionary
        infoList[count]["emp_id"] = idList[count]
        infoList[count] = sortDict(infoList[count])
        count += 1
    departmentList = []
    for num in idList: #List of departments in dictionary(no repeats)
        if changingD[num]["department"] not in departmentList:
            departmentList.append(changingD[num]["department"])
    
    newD = {}
    for department in departmentList:
        newD[department] = []
        for i in range(len(infoList)):
            checkDepartment = infoList[i]["department"]
            if checkDepartment == department: #adds information to the new department key
                newD[department].append(infoList[i])
    for department in departmentList:
        for i in range(len(newD[department])): #removes department that is not a key
            newD[department][i].pop("department")
    return newD

def sortDict(d): #doc test gets unhappy if the dictionary is not in this order
    sortedD = {}
    sortedD["emp_id"] = d["emp_id"]
    sortedD["name"] = d["name"]
    sortedD["position"] = d["position"]
    sortedD["department"] = d["department"]
    return sortedD


#uilds a dictionary mapping each word in a text file to the list of words that follow it, effectively creating a word succession map.
def successors(file_name):
    """
        >>> expected = {'.': ['We', 'Maybe'], 'We': ['came'], 'came': ['to'], 'to': ['learn', 'have', 'make'], 'learn': [',', 'how'], ',': ['eat'], 'eat': ['some'], 'some': ['pizza'], 'pizza': ['and', 'too'], 'and': ['to'], 'have': ['fun'], 'fun': ['.'], 'Maybe': ['to'], 'how': ['to'], 'make': ['pizza'], 'too': ['!']}
        >>> returnedDict = successors('items.txt')
        >>> expected == returnedDict
        True
        >>> returnedDict['.']
        ['We', 'Maybe']
        >>> returnedDict['to']
        ['learn', 'have', 'make']
        >>> returnedDict['fun']
        ['.']
        >>> returnedDict[',']
        ['eat']
    """
    file_path = get_path(file_name)
    with open(file_path, 'r') as file:   
        contents = file.read()  # You might change .read() for .readlines() if it suits your implementation better
    # --- YOU CODE STARTS HERE
        wordList = []
        contentList = contents.split()
        for index in range(len(contentList)):
            word = contentList[index]
            if word != " ":
                if word.isalnum() == True:
                    wordList.append(word)
                elif len(word) == 1:
                    wordList.append(word)
                else:
                    singleList = list(word)
                    itemCount = 0
                    for item in singleList:
                        if item.isalnum() == False:
                            itemCount += 1
                            if itemCount == 1:
                                splitList = word.split(item)
                                for words in splitList:
                                    if words.isalnum() == True: #keeps blank spaces away
                                        wordList.append(words)
                                    if item not in wordList:
                                        wordList.append(item)
                            else:
                                wordList.append(item)                  
        noRepeatList = []
        noRepeatList.append(".")
        for item in wordList:
            if item not in noRepeatList:
                noRepeatList.append(item)
        d = {} # my dictionary
        for item in noRepeatList:
            if item != noRepeatList[len(noRepeatList) - 1]:
                d[item] = []
                if item == ".":
                    d[item].append(wordList[0])
                for index in range(len(wordList) - 1):
                    leadingWord = wordList[index]
                    followingWord = wordList[index + 1]
                    if leadingWord == item:
                        count = 0
                        for indez in range(len(d[item])):
                            if d[item][indez] == followingWord:
                                count += 1
                        if count < 1:
                            d[item].append(followingWord)
        #for key in d: #pop no allowed here
         #   if len(d[key]) == 0:
          #      d.pop(key)
        return d
        


                    
            



#inserts a word into a trie data structure
def addToTrie(trie, word):
    """
        The following dictionary represents the trie of the words "A", "I", "Apple":
            {'a' : {'word' : True, 'p' : {'p' : {'l' : {'e' : {'word' : True}}}}, 'i' : {'word' : True}}}
       
        >>> trie_dict = {'a' : {'word' : True, 'p' : {'p' : {'l' : {'e' : {'word' : True}}}}, 'i' : {'word' : True}}} 
        >>> addToTrie(trie_dict, 'art')
        >>> trie_dict
        {'a': {'word': True, 'p': {'p': {'l': {'e': {'word': True}}}}, 'i': {'word': True}, 'r': {'t': {'word': True}}}}
        >>> addToTrie(trie_dict, 'moon') 
        >>> trie_dict
        {'a': {'word': True, 'p': {'p': {'l': {'e': {'word': True}}}}, 'i': {'word': True}, 'r': {'t': {'word': True}}}, 'm': {'o': {'o': {'n': {'word': True}}}}}
    """
    #- YOUR CODE STARTS HERE
    for letter in word:
        if letter in trie:
            trie = trie[letter] #eleminated the letter nesting
        else:
            trie[letter] = {} #added the letter to dictionary and removed its nesting
            trie = trie[letter]
    trie["word"]= True
        

        
    
    pass


#reads a text file of words and builds a trie for all words
def createDictionaryTrie(file_name):
    """        
        >>> trie = createDictionaryTrie("words.txt")
        >>> trie == {'b': {'a': {'l': {'l': {'word': True}}, 't': {'s': {'word': True}}}, 'i': {'r': {'d': {'word': True}},\
                     'n': {'word': True}}, 'o': {'y': {'word': True}}}, 't': {'o': {'y': {'s': {'word': True}}},\
                     'r': {'e': {'a': {'t': {'word': True}}, 'e': {'word': True}}}}}
        True
    """
    file_path = get_path(file_name)
    with open(file_path, 'r') as file:   
        contents = file.read()  # You might change .read() for .readlines() if it suits your implementation better
    #- YOUR CODE STARTS HERE
        contentsList = contents.split()
        trie = {}
        for word in contentsList:
            word.lower()
            addToTrie(trie, word)
        return trie
            
      
        


#checks whether a word exists in a given trie
def wordExists(trie, word):
    """
        >>> trie_dict = {'a' : {'word' : True, 'p' : {'p' : {'l' : {'e' : {'word' : True}}}}, 'i' : {'word' : True}}} 
        >>> wordExists(trie_dict, 'armor')
        False
        >>> wordExists(trie_dict, 'apple')
        True
        >>> wordExists(trie_dict, 'apples')
        False
        >>> wordExists(trie_dict, 'a')
        True
        >>> wordExists(trie_dict, 'as')
        False
        >>> wordExists(trie_dict, 'tt')
        False
    """
    
    #- YOUR CODE STARTS HERE
    for letter in word:
        if letter in trie:
            trie = trie[letter] #eleminated the letter nesting
        else:
            return False
    return True
    




def run_tests():
    
    #successors("items.txt")
    import doctest
    # Run start tests in all docstrings
    # doctest.testmod(verbose=True)
    
    # Run start tests per function - Uncomment the next line to run doctest by function. Replace rectangle with the name of the function you want to test
    doctest.run_docstring_examples(overloaded_add, globals(), name='HW1',verbose=True)   

if __name__ == "__main__":
    run_tests()
