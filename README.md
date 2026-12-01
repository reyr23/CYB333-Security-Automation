# CYB333-Security-Automation
Automated SSH Security Audit and Reporting Tool 
Project Overview 

This Project was developed for CYB333 - Security Automation at National University. The purpose of this project is to demonstrate how Python can automate SSH security auditing, identify potential security concerns, and generate a readable security report. 

Tools and Technologies
>Python 3.9
>SSH-audit 3.3.0
>Visual Studio Code
>Git and GitHub
>JSON
>MacOS

Project Functionality 

The Python program performs the following tasks:

>Validates the user's input.
>Automatically executes an SSH security audit.
>Collects and saves audit results in JSON format.
>Identifies encryptiona nd key exchange security findings.
>Generates a readable text report.
>Handles connection failures, invalid inpurt, and timeouts.

Installation

Install the required SSH auditing tool using:
pip install ssh-audit==3.3.0

Running the Program 

Run the following command from the project directory:

Enter 127.0.0.1 when prompted. An active local SSH service is required for a successful audit. 

Project Files

>>ssh_audit.py: Main Python automation script.
>>ssh_audit_results.json: Results collected fromt he SSH audit.
>>ssh_security_report.txt: Generated security report.
>>README.md: Project documentation
>>.gitignore: Git file exclusions settings.

Testing Reuslts

TTest

Result

Successful SSH connection

Passed

Automated JSON collection

Passed

Security report generation

Passed

Invalid input

Passed

Unavailable SSH service

Passed

During successful testing, the program identified six encryption algorithms, ten key exchange algorithms, and three key exchange security findings reported by SSH-audit.

Limitations

The program is restricted to the local computer for controlled educational testing. Timeout handling is implemented but has not been independently tested. Existing reports are retained if a subsequent audit fails.

Conclusion

This project demonstrates how Python can reduce manual security auditing tasks by automating data collection, analysis, and reporting. It also demonstrates the importance of input validation, error handling, testing, and version control in security automation.
