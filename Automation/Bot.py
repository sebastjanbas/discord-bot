import subprocess
import os

def open_cmd_with_command(command, path):
    subprocess.Popen(['cmd.exe', '/k', command], cwd=path)

def create_batch_file(command, path):
    batch_content = f'@echo off\nchdir /D "{path}"\n{command}'
    with open('temp_batch_file.bat', 'w') as file:
        file.write(batch_content)

def open_cmd_with_batch_file(batch_file):
    subprocess.Popen(['start','cmd', '/k', batch_file], shell=True)

# Specify the commands and paths for the CMD windows
command1 = 'java -jar Lavalink.jar'  
path1 = r'..\Bot Testing\Olympy\openjdk-13.0.2_windows-x64_bin\jdk-13.0.2\bin'  

command2 = 'py -3.8 .\launcher.py'  
path2 = r'..\Bot Testing\Olympy'  

# Create the batch files
open_cmd_with_command(command1, path1)
create_batch_file(command2, path2)

# Open the CMD windows with the batch files
open_cmd_with_batch_file('temp_batch_file.bat')
