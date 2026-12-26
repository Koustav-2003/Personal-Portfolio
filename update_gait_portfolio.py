from pathlib import Path
import re
import sys

source = Path('src/main.jsx')
if not source.is_file():
    sys.exit('Run this from the portfolio folder containing src/main.jsx.')

text = source.read_text(encoding='utf-8')
pattern = r"(?m)^\s*\{id:'04',\s*title:'Gait Recognition System'.*?\}\s*,?\s*$"
replacement = """ {id:'04',title:'Gait Recognition System',category:'COMPUTER VISION',description:'An experimental gait recognition demo using YOLO26 segmentation and a fine-tuned GaitBase model to compare walking videos.',tags:['PyTorch','GaitBase','YOLO26','OpenCV','Streamlit'],github:'https://github.com/Koustav-2003/Gait-Recognition-System',live:'https://gait-recognition-koustav.streamlit.app/',icon:ScanLine,accent:'blue'}"""
updated, count = re.subn(pattern, lambda _: replacement, text)
if count != 1:
    sys.exit('Could not uniquely find the gait project in src/main.jsx. No files were changed.')
source.write_text(updated, encoding='utf-8')
print('Updated the gait project in src/main.jsx.')
