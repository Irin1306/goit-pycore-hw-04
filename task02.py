from pathlib import Path
'''
Написати функцію, яка читає файл та повертає список словників
'''
def get_cats_info(path: str):
    p = Path(path)
    if p.suffix == ".txt":
        try:
            with open(path) as file:
                catsInfo = []
                for line in file: 
                    print(f"{line.rstrip()}")
                    id, name, age = line.rstrip().split(",")
                    catsInfo.append({"id": id, "name": name, "age": age})    
                return catsInfo
        except FileNotFoundError:
            print("File not found or broken") 
            return[]
    else:
        print("File is not .txt") 
        return[]
 
    
assert get_cats_info("cats_file1.txt") == [
    {"id": "60b90c1c13067a15887e1ae1", "name": "Tayson", "age": "3"},
    {"id": "60b90c2413067a15887e1ae2", "name": "Vika", "age": "1"},
    {"id": "60b90c2e13067a15887e1ae3", "name": "Barsik", "age": "2"},
    {"id": "60b90c3b13067a15887e1ae4", "name": "Simon", "age": "12"},
    {"id": "60b90c4613067a15887e1ae5", "name": "Tessi", "age": "5"},
]
assert get_cats_info("cats_file2.txt") == []
assert get_cats_info("cats_file.txt") == []
assert get_cats_info("task01.py") == []

cats_info = get_cats_info("cats_file1.txt")
print(cats_info)