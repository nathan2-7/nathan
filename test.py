def print_lyrics():
    print("I'm a lumberjack, and I'm okay.")
    print("I sleep all night and I work all day.")
    
print_lyrics()

def print_twice(string):
    print(string)
    print(string)
    
print_twice("God is Good")

letter = "f"
print(letter)
print(letter)

def repeat(word,n):
    print(word*n)
    
repeat("Grace, ",4)
print("Grace, "*4)

def first_two_lines():
    repeat("Grace, ", 3)
    repeat("Grace, ", 3)
    
first_two_lines()


def last_three_lines():
    repeat("Grace,", 2)
    print('(love grace, wonderful grace)')
    repeat("Grace,", 2)

last_three_lines()


def print_verse():
    first_two_lines()
    last_three_lines()
print_verse()


def print_lyrics():
    print("the boy is good."  *4)
    print("that is the girl."  *3)
    
    
print_lyrics()


def print_twice(string):
    print(string)
    
print_twice('joy is good,')
    