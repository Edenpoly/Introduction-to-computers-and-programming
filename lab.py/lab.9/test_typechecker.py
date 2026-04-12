def process(x: int) -> int | float | str: #רושמים כאן את טיפוס ההחזרה שהפונקציה מחזירה הקו אומר או
    return x+1

x: int = process(1)

print(x + 3)




#לפני שעשינו שינויים

def process(x: int) -> int:
    return x+1

x: str = process(1)

print(x + 3)