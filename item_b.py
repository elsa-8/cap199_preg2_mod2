import pandas as pd
import zipfile
import requests
import io

url = "https://github.com/robintux/Datasets4StackOverFlowQuestions/raw/master/Cancer_Pulmon.zip"

response = requests.get(url)

with zipfile.ZipFile(io.BytesIO(response.content)) as z:
    z.extractall("data")

df = pd.read_csv("data/Cancer_Pulmon.csv")

print(df.head())
