GREEN = "\033[92m" 
RED = "\033[91m" 
CYAN = "\033[96m" 
RESET = "\033[0m" 
BOLD = "\033[1m" 
 
questions = [ 
    
    ["Which of the following is a valid Python variable name?", "2var", "var_2", "var-2", "@var", 2], 
    ["What is the output of print(type((1,)))?", "<class 'list'>", "<class 'tuple'>", "<class 'int'>", "<class 'dict'>", 2], 
    ["Which keyword is used to stop a loop in Python?", "end", "exit", "break", "stop", 3], 
    ["Which built-in function returns the length of an object?", "size()", "count()", "length()", "len()", 4], 
    ["What is the correct file extension for Python files?", ".pt", ".py", ".pyt", ".pyn", 2], 
    ["Which of these is an immutable datatype in Python?", "list", "set", "tuple", "dictionary", 3], 
    ["What is the output of print(2 < 3 < 4)?", "True", "False", "Error", "None", 1], 
    ["What does the '//' operator do in Python?", "Division with remainder", "Floor division", "Modulus", "Bitwise AND", 2], 
    ["Which of these creates a set in Python?", "{1,2,3}", "[1,2,3]", "(1,2,3)", "\"1,2,3\"", 1], 
    ["Which of these is used for defining anonymous functions in Python?", "def", "lambda", "func", "define", 2], 
    ["What is the time complexity of searching in a Python dictionary (average case)?", "O(n)", "O(1)", "O(log n)", "O(n log n)", 2], 
    ["Which of the following modules is used for serialization in Python?", "marshal", "pickle", "json", "All of the above", 4], 
    ["What is the output of bool('False') in Python?", "True", "False", "Error", "None", 1], 
    ["Which of these decorators is used for creating a class method?", "@staticmethod", "@classmethod", "@property", "@init", 2], 
    ["Which of the following correctly describes Python's Global Interpreter Lock (GIL)?", "Prevents multithreading entirely","Allows only one thread to execute Python bytecode at a time", "Provides faster parallel execution of threads", "Used only in Python 2, not in Python 3", 2], 
    ["What is the output of: x=[1,2,3]; y=x; y.append(4); print(x)", "[1,2,3]", "[1,2,3,4]", "[4]", "Error", 2], 
    ["In Python, what does the __slots__ attribute in a class do?", "Makes class faster by restricting attribute creation", "Creates dynamic methods", "Enables garbage collection", "Converts class into tuple", 1], 
    ["Which of these statements about Python’s memory management is true?", "Python uses manual memory allocation", "Python uses reference counting with garbage collection", "Python does not have garbage collection", "Python uses only mark-and-sweep", 2], 
    ["Which of the following will result in a deadlock in Python multithreading?", "Two threads waiting for each other’s lock", "Single thread accessing a shared resource", "Using time.sleep() in a thread", "Running threads sequentially", 1] 
] 

levels = [1000, 2000, 3000, 5000, 10000,20000, 40000, 80000, 160000, 320000,640000, 1250000, 2500000, 5000000, 10000000,20000000, 40000000, 50000000, 70000000] 
 
money = 0 
for i in range(0, len(questions)): 
    question = questions[i] 
    
    print(f"\n\n{BOLD}{CYAN}*Question for Rs. {levels[i]}*  {RESET}") 
    print(f"Q{i+1}. {question[0]}")
    print(f"a. {question[1]}          b. {question[2]}") 
    print(f"c. {question[3]}          d. {question[4]}") 
 
    reply = int(input("Enter your answer (1-4) or 0 to quit:\n")) 
    if reply == 0: 
        money = levels[i-1] if i > 0 else 0 
        break 
 
    if reply == question[-1]: 
        print(f"{GREEN}✅Correct answer, you have won Rs. {levels[i]}{RESET}") 
 
        if i == len(questions) - 1: 
            money = 70000000 
            print(f"\n{BOLD}{GREEN} 🎊🎊 CONGRATULATIONS!! You are the KBC Python Crorepati of Rs. 7 Crore!!  {RESET}") 
            break 
    else: 
        print(f"{RED} ❌ Wrong answer!{RESET}") 
        print(f" Correct answer for this question is '{question[-1]}.{question[question[-1]]}'" )
        # Safe level fallback 
        if i >= 14:   # After 1 Crore 
            money = 10000000 
        elif i >= 9:  # After 3.2 Lakh 
            money = 320000 
        elif i >= 4:  # After 10K 
            money = 10000 
        else: 
            money = 0 
        break 
print(f"\n{BOLD} Your take home money is Rs. {money}{RESET}") 