from pathlib import Path
from decimal import Decimal 
'''
Написати функцію, яка повинна аналізувати файл, обчислювати загальну та середню суму заробітної плати
'''
def total_salary(path: str):
    p = Path(path)
    if p.suffix == ".txt":
        try:
            with open(path) as file:
                salaries = []
                for line in file: 
                    _, salary = line.rstrip().split(",")
                    salaries.append(Decimal(salary)) 
                employee_number = len(salaries) 
                if employee_number != 0: 
                    total = sum(salaries)
                    average = total / employee_number 
                    return (total, average)
                else:
                    print("File is empty") 
                    return(0,0)
        except FileNotFoundError:
            print("File not found or broken") 
            return(0,0)
    else:
        print("File is not .txt") 
        return(0,0)
 
    
assert total_salary("salary_file1.txt") == (6000,2000)
assert total_salary("salary_file2.txt") == (0,0)
assert total_salary("salary_file.txt") == (0,0)
assert total_salary("task02.py") == (0,0)

total, average = total_salary("salary_file1.txt") 
print(f"Загальна сума заробітної плати: {total}, Середня заробітна плата: {average}")