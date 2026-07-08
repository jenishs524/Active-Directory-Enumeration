#!/usr/bin/env python3
import platform
import subprocess
import sys

def run_windows_commands():
    """Run PowerShell commands on a Windows machine."""
    commands = [
        "Get-ADDomain",
        "Get-ADDomainController -Filter *",
        "Get-ADUser -Filter * -Properties SamAccountName,Name,Enabled,LastLogonDate | Select-Object -First 10",
        "Get-ADGroup -Filter * -Properties Name,GroupCategory | Select-Object -First 10",
        "Get-ADComputer -Filter * -Properties Name,OperatingSystem | Select-Object -First 10",
        "Get-ADOrganizationalUnit -Filter *",
        "Get-ADTrust -Filter *",
        "Get-ADForest | Select-Object SchemaMaster,DomainNamingMaster",
        "Get-ADDomain | Select-Object PDCEmulator,RIDMaster,InfrastructureMaster"
    ]
    print("[*] Running AD enumeration commands on Windows...")
    for cmd in commands:
        print(f"\n> {cmd}")
        try:
            result = subprocess.run(
                ["powershell", "-Command", cmd],
                capture_output=True,
                text=True,
                timeout=10
            )
            print(result.stdout if result.stdout else result.stderr)
        except Exception as e:
            print(f"[!] Error: {e}")

def print_simulated_output():
    """Print simulated AD enumeration output for Kali/Linux users."""
    print("""
====================================================
  ACTIVE DIRECTORY ENUMERATION (Simulated Output)
====================================================

[+] Domain Information:
    Name: example.com
    DNS Root: example.com
    Domain Controllers: DC01.example.com, DC02.example.com
    PDC Emulator: DC01.example.com
    Forest: example.com

[+] Domain Controllers:
    DC01.example.com - 192.168.1.10
    DC02.example.com - 192.168.1.11

[+] Users (Top 10):
    Administrator (admin) - Enabled: True - Last Logon: 2026-06-26
    jdoe (jdoe) - Enabled: True - Last Logon: 2026-06-27
    asmith (asmith) - Enabled: True - Last Logon: 2026-06-25
    ...

[+] Groups (Top 10):
    Domain Admins - Security - Global
    Domain Users - Security - Global
    Enterprise Admins - Security - Universal
    ...

[+] Computers (Top 10):
    WS01 - Windows 10 Pro - Enabled: True
    WS02 - Windows 10 Pro - Enabled: True
    SRV01 - Windows Server 2022 - Enabled: True
    ...

[+] Organizational Units:
    Finance
    HR
    IT
    Sales

[+] Trust Relationships:
    example.com - TrustType: Forest - Direction: Incoming/Outgoing

[+] FSMO Roles:
    Schema Master: DC01.example.com
    Domain Naming Master: DC01.example.com
    PDC Emulator: DC01.example.com
    RID Master: DC01.example.com
    Infrastructure Master: DC02.example.com
====================================================
    """)

def main():
    print("=" * 60)
    print("  ACTIVE DIRECTORY ENUMERATION")
    print("=" * 60)
    print("[*] Running on:", platform.system())

    if platform.system() == 'Windows':
        # Try to import ActiveDirectory module first
        try:
            # Check if ActiveDirectory module is available
            subprocess.run(
                ["powershell", "-Command", "Get-Module -ListAvailable -Name ActiveDirectory"],
                capture_output=True,
                check=True
            )
            run_windows_commands()
        except:
            print("[!] ActiveDirectory module not found. Please install RSAT-AD-PowerShell.")
            print_simulated_output()
    else:
        print("[*] Non‑Windows system detected. Printing simulated output.")
        print("[*] For real enumeration, run the following PowerShell commands on a domain‑joined Windows machine:")
        print("""
        Import-Module ActiveDirectory
        Get-ADDomain
        Get-ADDomainController -Filter *
        Get-ADUser -Filter * -Properties SamAccountName,Name,Enabled,LastLogonDate | Select-Object -First 10
        Get-ADGroup -Filter * -Properties Name,GroupCategory | Select-Object -First 10
        Get-ADComputer -Filter * -Properties Name,OperatingSystem | Select-Object -First 10
        Get-ADOrganizationalUnit -Filter *
        Get-ADTrust -Filter *
        Get-ADForest | Select-Object SchemaMaster,DomainNamingMaster
        Get-ADDomain | Select-Object PDCEmulator,RIDMaster,InfrastructureMaster
        """)
        print_simulated_output()

if __name__ == "__main__":
    main()
