## Lab overview
You can use Linux to do many administrative tasks from the terminal, or the Bash command line. Python provides several modules that you can also use to run commands on the command line. In this lab, you will use os.system() and subprocess.run() to run Bash commands from Python.

## In this lab, you will:

Use os.system() to run a Bash command
    Python has several modules to allow you to run Bash commands from Python. In this exercise, you will use os.system() to run the Bash command ls, which shows the directory contents.
Use subprocess.run() to run Bash commands
    Though os.system() is simple to use because it takes a string argument, it is recommended that you use the more powerful subprocess.run() function. You can use the subprocess module to spawn new processes, connect to input/output/error pipes, and obtain error codes. The subprocess.run() function can take many new arguments, but those additional arguments are optional.