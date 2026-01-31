
#Using os.system
import os
os.system("ls")

#Using subprocess.run with three arguments
import subprocess
subprocess.run(["ls", "-l","README.md"])

#Retrieving system information
command="uname"
commandArgument="-a"
print(f'Gathering system information with command: {command} {commandArgument}')
subprocess.run([command,commandArgument])

#Retrieving information about disk space
command="ps"
commandArgument="-x"
print(f'Gathering active process information with command: {command} {commandArgument}')
subprocess.run([command,commandArgument])