import os

# Revised: trim to fit 140 with the support-human turn.
text = "My AI knows my calendar, passwords and excuses — I'm basically its emotional support human now."
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(text + "\n")
print(text)
