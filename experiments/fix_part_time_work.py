import json

with open("data/chunks.json", "r", encoding="utf-8") as f:
    chunks = json.load(f)

old_table_text = """r Working hours  
  
Degree
Grade
TOPIK or KIIP 
Level or SKA
Working hours 
Week days
(Mon ~ Fri)
Weekend, Vacation
Undergraduate
1st, 2nd year
Level 3
×
10 hours
○
30 hours
Unlimited
3rd , 4th year
Level 4
×
10 hours
○
30 hours
Unlimited
Graduate
full-year
Level 4
×
15 hours
○
35 hours 
Unlimited"""

new_table_text = """r Working hours

NOTE: The "x" and "o" symbols indicate whether the required TOPIK/KIIP language level
is met. "x" = language level NOT met; "o" = language level IS met. Based on the table's
layout, the "x" hour limit applies to the whole week (weekdays and weekends combined),
while the "o" limit applies to weekdays only, with unlimited hours on weekends and vacation.

Undergraduate, 1st-2nd year (requires TOPIK/KIIP Level 3):
- Language level NOT met (x): 10 hours total per week (weekdays and weekends combined)
- Language level IS met (o): up to 30 hours per week on weekdays; unlimited on weekends and vacation

Undergraduate, 3rd-4th year (requires TOPIK/KIIP Level 4):
- Language level NOT met (x): 10 hours total per week (weekdays and weekends combined)
- Language level IS met (o): up to 30 hours per week on weekdays; unlimited on weekends and vacation

Graduate, full-year (requires TOPIK/KIIP Level 4):
- Language level NOT met (x): 15 hours total per week (weekdays and weekends combined)
- Language level IS met (o): up to 35 hours per week on weekdays; unlimited on weekends and vacation"""

found = False
for chunk in chunks:
    if chunk["language"] == "english" and chunk["section_number"] == "10":
        if old_table_text in chunk["text"]:
            chunk["text"] = chunk["text"].replace(old_table_text, new_table_text)
            found = True
            print("Successfully replaced the table text in English section 10.")
        else:
            print("WARNING: old_table_text not found exactly. No changes made.")

if not found:
    print("WARNING: No matching chunk was updated.")

with open("data/chunks.json", "w", encoding="utf-8") as f:
    json.dump(chunks, f, ensure_ascii=False, indent=2)

print("Saved chunks.json.")
