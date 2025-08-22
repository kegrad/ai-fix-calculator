# tests.py

#import unittest
from functions.get_files_info import get_files_info
from functions.get_file_content import get_file_content
from functions.write_file import write_file
from functions.run_python import run_python_file



def test_file_info():
    print ("result for current directory:")
    print(get_files_info("calculator", "."))


    print ("result for 'pkg' directory:")
    print(get_files_info("calculator", "pkg"))
    

    print ("result for '/bin' directory:")
    print(get_files_info("calculator", "/bin"))

    print ("result for '../' directory:")
    print(get_files_info("calculator", "../"))

def test_lorem():
    print(get_files_info("calculator", "."))
    print(">>>>")
    print(get_file_content("calculator", "lorem.txt"))

def test_file_content():
    print(">>>>")
    print(get_file_content("calculator", "main.py"))
    print(">>>>")
    print(get_file_content("calculator", "pkg/calculator.py"))
    print(">>>>")
    print(get_file_content("calculator", "/bin/cat"))
    print(">>>>")
    print(get_file_content("calculator", "pkg/does_not_exist.py"))
    print(">>>>")

def test_write():
    print(write_file("calculator", "lorem.txt", "wait, this isn't lorem ipsum"))
    print(">>>>")
    print(write_file("calculator", "pkg/morelorem.txt", "lorem ipsum dolor sit amet"))
    print(">>>>")
    print(write_file("calculator", "/tmp/temp.txt", "this should not be allowed"))
    print(">>>>")

def test_exec():

    print(">>>>")
    print(run_python_file("calculator", "main.py"))
    print(">>>>")
    print(run_python_file("calculator", "main.py", ["3 + 5"]))
    print(">>>>")
    print(run_python_file("calculator", "tests.py"))
    print(">>>>")
    print(run_python_file("calculator", "../main.py"))
    print(">>>>")
    print(run_python_file("calculator", "nonexistent.py"))
    print(">>>>")



def main():
    test_exec()

if __name__ == "__main__":
    main()