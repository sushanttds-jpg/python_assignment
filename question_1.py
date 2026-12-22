"""Run basic bash commands from Python: pwd, ls, cd, touch, python, mkdir, rm."""
import os

os.system("pwd")
os.system("mkdir -p test_folder")
os.chdir("test_folder")  # os.system("cd ...") would only move a child shell, not this script
os.system("touch myfile.txt")
os.system("ls")
os.system("python3 --version")
os.system("rm myfile.txt")
os.chdir("..")
os.system("rmdir test_folder")
print(f"Current Directory: {os.getcwd()}")
