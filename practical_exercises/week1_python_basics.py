"""NVIDIA Week 1: Five Beginner Python & Data Literacy Exercises."""

# Exercise 1: Variables and Data Types
student_name = "Jegan Udhaya S."
year = 2
gpa_target = 8.5
is_biotech = True
print("Ex 1 - Types:", type(student_name).__name__, type(year).__name__, type(gpa_target).__name__, type(is_biotech).__name__)

# Exercise 2: Formatted Output
print(f"Ex 2 - Student: {student_name}, Year: {year}, Biotech: {is_biotech}")

# Exercise 3: Conditional Statement (if / else)
sample_ph = 7.2
if sample_ph < 7.0:
    ph_status = "Acidic"
elif sample_ph > 7.0:
    ph_status = "Basic"
else:
    ph_status = "Neutral"
print(f"Ex 3 - Sample pH {sample_ph} is {ph_status}")

# Exercise 4: For Loop
sequences = ["ATGC", "CGTA", "TTAA"]
print("Ex 4 - Sequence lengths:")
for seq in sequences:
    print(f"  {seq}: {len(seq)} bases")

# Exercise 5: Basic Data Literacy (Checking Missing Values & Duplicates)
raw_readings = [10, 12, None, 12, 15]
missing_count = raw_readings.count(None)
valid_readings = [x for x in raw_readings if x is not None]
duplicate_count = len(valid_readings) - len(set(valid_readings))
print(f"Ex 5 - Raw: {raw_readings} | Missing: {missing_count} | Duplicates: {duplicate_count}")
