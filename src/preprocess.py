import os
import xml.etree.ElementTree as ET
import pandas as pd

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MEDQUAD_DIR = os.path.join(BASE_DIR, "MedQuAD")
OUTPUT_CSV = os.path.join(BASE_DIR, "data", "medquad.csv")

data = []

for root_dir, _, files in os.walk(MEDQUAD_DIR):
    for file in files:
        if file.endswith(".xml"):
            file_path = os.path.join(root_dir, file)
            try:
                tree = ET.parse(file_path)
                root = tree.getroot()

                for qa in root.findall(".//QAPair"):
                    q = qa.findtext("Question")
                    a = qa.findtext("Answer")

                    if q and a:
                        q = q.strip()
                        a = a.strip()
                        if len(q) > 5 and len(a) > 5:
                            data.append([q, a])

            except Exception as e:
                print("Skipped:", file_path)

df = pd.DataFrame(data, columns=["question", "answer"])
df.to_csv(OUTPUT_CSV, index=False)

print(f"✅ Extracted {len(df)} Q&A pairs")
print("✅ Saved to:", OUTPUT_CSV)
