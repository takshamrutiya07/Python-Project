# Project Defination: Mail Merger using Python
# Discription: A desktop GUI or CLI tool to automate sending personalized emails (certificates, invitations, announcements) by reading data from Excel/CSV files and using smtplib and email.mime libraries.
from GenerateCerti import GenerateCertificate
from MailMerger import sendMail

def get_multiline_input(prompt):
    print(prompt)
    print("(Type 'END' on a new line for finish):")
    lines = []
    while True:
        line = input()
        if line.strip().upper() == "END":
            break
        lines.append(line)
    return "\n".join(lines)

print("Enter 1 for send common email to all")
print("Enter 2 for Pesonal certificates and email to all")

choice = int(input("Enter your choice 1 or 2:"))

if(choice == 1):
    subject = input("Enter the subject of the email: ")
    body = get_multiline_input("\nEnter the body of the email:")
    sendMail(subject=subject, body=body, personalized=False)

elif(choice == 2):
    print("if you want to write name from excel file then write name in brackats")
    
    subject = input("Enter the subject of the email: ")
    body = get_multiline_input("\nEnter the body of the email:")
    GenerateCertificate()
    sendMail(subject=subject, body=body, personalized=True)
else:
    print("Invalid input:")



