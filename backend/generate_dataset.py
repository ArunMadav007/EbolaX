import csv
import random

# Normal Ranges:
# Temp: 36.0 - 37.5
# Platelets: 150000 - 400000
# WBC: 4000 - 11000
# AST: < 40
# Creatinine: 0.6 - 1.2

def generate_patient(has_ebola):
    if has_ebola:
        # Abnormal patterns characteristic of severe viral hemorrhagic fevers
        temp = round(random.uniform(38.5, 41.0), 1)
        platelets = random.randint(20000, 95000)
        wbc = random.randint(1500, 3900)
        ast = random.randint(90, 500)
        creatinine = round(random.uniform(1.3, 3.5), 2)
    else:
        # Healthy or mildly abnormal patterns (e.g., standard viral fevers)
        temp = round(random.uniform(36.0, 38.5), 1)
        platelets = random.randint(110000, 450000)
        wbc = random.randint(3500, 12000)
        ast = random.randint(15, 80)
        creatinine = round(random.uniform(0.5, 1.4), 2)
        
    return [temp, platelets, wbc, ast, creatinine, has_ebola]

data = [["Temperature", "Platelets", "WBC", "AST", "Creatinine", "Has_Ebola"]]

# Generate 500 positive and 500 negative cases to create a balanced dataset
for _ in range(500):
    data.append(generate_patient(1))
for _ in range(500):
    data.append(generate_patient(0))

# Shuffle the rows (excluding the header)
header = data[0]
rows = data[1:]
random.shuffle(rows)
final_data = [header] + rows

with open(r'd:\Projects\EbolaX\data\synthetic_dataset.csv', 'w', newline='') as f:
    writer = csv.writer(f)
    writer.writerows(final_data)

print("Dataset generated successfully at d:\\Projects\\EbolaX\\data\\synthetic_dataset.csv")
