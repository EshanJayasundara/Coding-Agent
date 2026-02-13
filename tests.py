from functions.get_files_info import get_files_info
from functions.get_file_content import get_file_content
from functions.write_file import write_file
from functions.run_python_file import run_python_file

def main():
    working_dir = "calculator"

    # root_contents = get_files_info(working_dir)
    # print(root_contents)
    # pkg_contents = get_files_info(working_dir, "pkg")
    # print(pkg_contents)
    # bin_contents = get_files_info(working_dir, "bin")
    # print(bin_contents)
    # parent_contents = get_files_info(working_dir, "..")
    # print(parent_contents)
    
    # print(get_file_content(working_dir, "lorem.txt"))
    # print(get_file_content(working_dir, "main.py"))
    # print(get_file_content(working_dir, "pkg/calculator.py"))
    # print(get_file_content(working_dir, "bin/cat"))

    # print(write_file(working_dir, "lorem.txt", "Hello World"))
    # print(write_file(working_dir, "pkg/morelorem.txt", "Hello World"))
    # print(write_file(working_dir, "/tmp/temp.txt", "Hello World"))
    # print(write_file(working_dir, "pkg2/temp.txt", "Hello World"))

    # print(run_python_file(working_dir, "main.py", ["3 + 5"]))
    # print(run_python_file(working_dir, "../main.py", ["calculate 3 + 5"]))
    # print(run_python_file(working_dir, "nonexistant.py"))
    # print(run_python_file(working_dir, "../main.py"))
    

if __name__ == "__main__":
    main()
