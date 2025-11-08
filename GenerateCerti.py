import os
import pandas as pd
from PIL import Image, ImageDraw, ImageFont
from config import excelpath, fontpath, fontsize, newfolder
def GenerateCertificate():
    print("\nGenerating personalized certificates")
    data = pd.read_excel(excelpath)
    #it will genrate Certificates name folder which contains all the certificates in same folder where this python code is saved
    font = ImageFont.truetype(fontpath, fontsize)
    os.makedirs(newfolder, exist_ok=True)

    for index, row in data.iterrows():
        name = row['name']
        basecerti = row['Certificate']#Reading the basecertificate path

        #Opening the base certificate and writing the name on certificate from excel file
        img = Image.open(basecerti)
        draw = ImageDraw.Draw(img)
        draw.text((750, 550), name, fill="blue", font=font, anchor="mm")#mm=middle middle

         # Saving certificate of each students
        filename = f"{newfolder}/{name}_certificate.jpg"
        img.save(filename)
    print("All certificates generated successfully!")
