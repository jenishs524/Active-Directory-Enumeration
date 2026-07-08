This repository contains a simple Python script for Active Directory enumeration, built for educational and authorized security testing purposes. The script is designed to collect basic information about an Active Directory environment by running PowerShell commands on a Windows machine that has the Active Directory module installed. On non-Windows systems, it displays simulated output and provides the relevant commands for use on a domain-joined Windows host.

The main purpose of this project is to demonstrate how basic Active Directory reconnaissance can be performed in a controlled and ethical way. It focuses on common enumeration tasks such as domain information, domain controllers, users, groups, computers, organizational units, trust relationships, and FSMO roles.

What this script does
Detects the operating system
If the script is running on Windows:
checks whether the ActiveDirectory PowerShell module is available
runs AD enumeration commands using PowerShell
prints the results directly in the terminal
If the script is running on Linux or Kali:
does not attempt real AD enumeration
prints simulated example output
shows the PowerShell commands that should be run on a Windows machine
Explanation of each part of the code
1. Imports
The script imports:

platform: to detect whether the system is Windows or not
subprocess: to run PowerShell commands from Python
sys: imported but not actively used in this version
2. run_windows_commands()
This function runs several common Active Directory enumeration commands using PowerShell:

Get-ADDomain
Get-ADDomainController
Get-ADUser
Get-ADGroup
Get-ADComputer
Get-ADOrganizationalUnit
Get-ADTrust
Get-ADForest
Get-ADDomain (for FSMO and role-related info)
It prints each command, executes it with PowerShell, and shows the output.

3. print_simulated_output()
This function prints example output for users on Linux or Kali systems. It is useful for demonstration purposes and shows:

domain information
domain controllers
sample users
sample groups
sample computers
organizational units
trust relationships
FSMO roles
4. main()
The main function controls the program flow:

prints the title banner
checks the current operating system
if Windows, it checks for the ActiveDirectory module
if the module is present, it runs the enumeration commands
if the module is missing, it prints a message and falls back to simulated output
if the system is not Windows, it prints the PowerShell commands for real enumeration and then shows simulated output
5. if name == "main":
This ensures the script runs when executed directly.

Requirements
Python 3
PowerShell on Windows
Active Directory PowerShell module (RSAT-AD-PowerShell) for real enumeration

How to run
On Linux or Kali:
python3 ad_enum.py

On Windows:
python ad_enum.py

Important note
This tool is intended only for:

authorized penetration testing
educational purposes
defensive security training
authorized Active Directory assessment
Do not use it against systems or networks without proper permission.


# Active Directory Enumeration

This project contains a simple Python-based Active Directory enumeration script for educational and authorized security testing purposes. The script attempts to gather basic information about an Active Directory environment by running PowerShell commands on a Windows machine with the Active Directory module installed.

## Overview

The script is designed to demonstrate common Active Directory reconnaissance techniques in a controlled and ethical way. It can retrieve details such as:

- Domain information
- Domain controllers
- Users
- Groups
- Computers
- Organizational units
- Trust relationships
- FSMO roles

## Features

- Detects the current operating system
- Runs Active Directory enumeration commands on Windows
- Uses PowerShell commands such as:
  - Get-ADDomain
  - Get-ADDomainController
  - Get-ADUser
  - Get-ADGroup
  - Get-ADComputer
  - Get-ADOrganizationalUnit
  - Get-ADTrust
  - Get-ADForest
- Shows simulated output for Linux/Kali systems
- Provides the relevant PowerShell commands for real enumeration on a Windows host

## File

- ad_enum.py

## Requirements

- Python 3
- Windows PowerShell
- Active Directory PowerShell module (RSAT-AD-PowerShell) for real enumeration

## Usage

Run the script with:

```bash
python3 ad_enum.py


On Windows, the script will try to use PowerShell and the Active Directory module. On Linux or Kali, it will display simulated output and show the commands to run on a Windows machine.

Notes
This script is intended only for authorized security testing, educational purposes, and defensive evaluation. It should not be used against any system without explicit permission.

Disclaimer
Use this project responsibly and ethically. The author is not responsible for any misuse or unauthorized activity.

