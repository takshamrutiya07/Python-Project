import os
import smtplib
import pandas as pd
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from email.mime.base import MIMEBase
from email import encoders
from config import admin, password, excelpath, newfolder, commonfilepath

def sendMail(subject, body, personalized=False):
    data = pd.read_excel(excelpath)
    server = smtplib.SMTP('smtp.gmail.com', 587)#smtp.gmail.com is Gmail's mail serever address and 587 is port number to send email securly
    server.starttls()#tls=Transfer layer security it will protect our password and message and make it incrypted and safe
    server.login(admin, password)

    for index, row in data.iterrows():
        receveremail = row['To']
        name = row['name']

        msg = MIMEMultipart()#creating an object
        msg['From'] = admin
        msg['To'] = receveremail

        # Personalized email
        if(personalized):
            msg['Subject'] = subject.replace("{name}", name)
            Newbody = body.replace("{name}", name)
            msg.attach(MIMEText(Newbody, 'plain'))#adds the text body in email in plain text format

            certificatepath = f"{newfolder}/{name}_certificate.jpg"#making path of generated certificates
            
            if(os.path.exists(certificatepath)):
                with open(certificatepath, "rb") as attachment:#open=open the file,rb=readin binary
                    #part=MIMEBase()  created the object
                    part = MIMEBase("application", "octet-stream")#generic binary file type
                    part.set_payload(attachment.read())#loads the binary file data into part object
                    
                encoders.encode_base64(part)#convert the file data in base64 so it can easily sent on email
                part.add_header("Content-Disposition", f"attachment; filename={os.path.basename(certificatepath)}")#email header of attached file 
                msg.attach(part)
            else:
                print(f"Certificate for {name} not found.")

        # Common email to all
        else:
            msg['Subject'] = subject
            msg.attach(MIMEText(body, 'plain'))
            msg.attach(MIMEText(body, 'plain'))
            if(commonfilepath and os.path.exists(commonfilepath)):
                with open(commonfilepath, "rb") as attachment:
                    part = MIMEBase("application", "octet-stream")
                    part.set_payload(attachment.read())
                encoders.encode_base64(part)
                part.add_header("Content-Disposition", f"attachment; filename={os.path.basename(commonfilepath)}")
                msg.attach(part)

        # it will send the email
        server.send_message(msg)
        print(f"Mail sent to {name} ({receveremail})")
    server.quit()
    print("\n All emails sent successfully!")
