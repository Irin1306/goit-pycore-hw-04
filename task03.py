import sys
from pathlib import Path
from colorama import Fore
'''
Написати скрипт, який приймає шлях до директорії в якості аргументу командного рядка і візуалізує структуру цієї директорії, виводячи імена всіх піддиректорій та файлів
'''
def print_tree(path: Path, space: int):
    # get all files and subdirectories  
    for item in path.iterdir(): 
        if item.is_dir(): 
            print(Fore.BLUE + " " * space + f"{item.name}/")
            # get all files and subdirectories one level down
            print_tree(item, space + 4)
        elif item.is_file():  
            print(Fore.GREEN + " " * space + f"{item.name}") #f"{item.name:>{space}}")
 
def main(): 
    if len(sys.argv) < 2:
        print('Please provide filename')
        sys.exit()
    else: 
        name = sys.argv[1]  
        directory = Path(name) 
        # check if directory is a folder
        if directory.exists() and directory.is_dir():
            print(Fore.BLUE + f"{directory.name}/")
            print_tree(directory, 4)
        else:
            print(f"{directory} is not exist or not a directory")   

if __name__ == "__main__":
    main()