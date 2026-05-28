"""
list_student = ["okabe", "mayuri", "daru", "kurisu", "moeka", "ruka", "rumiho", "suzuha", "nae"]
list_score = [100, 99, 98, 97, 96, 95, 94, 93, 92]

####################################################################################

total_score = 0
for score in list_score:
    total_score = total_score + score

number_of_student = len(list_student)
average_score = total_score / number_of_student

print(f"The Average Student Score is: {average_score}")

####################################################################################

highest_score = list_score[3]

for score in list_score:
    if score > highest_score:
        highest_score = score

print(f"The highest score now is : {highest_score}")

####################################################################################

highest_score_position = list_score.index(highest_score)
highest_score_student = list_student[highest_score_position]

print(f"Student with the highest score is : {highest_score_student}")

####################################################################################

lowest_score = min(list_score)
lowest_score_position = list_score.index(lowest_score)
lowest_score_student = list_student[lowest_score_position]

print(f"Student with the lowest score is : {lowest_score_student} = {lowest_score}")

####################################################################################

Storing data in a list.
Calculates the average (using a loop).
Finds the highest value (using loop).
Finds the lowest score (using min()).
Finds the student with the highest score (using index()).
Finds the student with the lowest score (using min() and index()).

days_of_week = ["Senin", "Selasa", "Rabu", "Kamis", "Jumat", "Sabtu", "Minggu"]
daily_temperatures = [28, 30, 29, 31, 30, 32, 29] # Contoh suhu harian

highest_temperatures = max(daily_temperatures)
lowest_temperatures = min(daily_temperatures)

1
total_temperatures = 0
for temperature in daily_temperatures:
    total_temperatures = total_temperatures + temperature

avg_temperatures = total_temperatures / len(daily_temperatures)

print(f"Average temperatures is : {avg_temperatures}")

2-3
highest_temperatures = daily_temperatures[0]
lowest_temperatures = daily_temperatures[0]

for temperatures in daily_temperatures:
    if temperature > highest_temperatures:
        highest_temperatures = temperatures
    elif temperature < lowest_temperatures:
        lowest_temperatures = temperatures

print(f"Highest temperature is {highest_temperatures} & Lowest temperature is {lowest_temperatures}")

4-5
highest_temperatures_position = daily_temperatures.index(highest_temperatures)
highest_day_temperatures = days_of_week[highest_temperatures_position]


lowest_temperatures_position = daily_temperatures.index(lowest_temperatures)
lowest_day_temperatures = days_of_week[lowest_temperatures_position]

print(f"Highest day temperature is {highest_day_temperatures} & Lowest day temperature is {lowest_day_temperatures}")

####################################################################################
"""


"""
days_of_week = ["Senin", "Selasa", "Rabu", "Kamis", "Jumat", "Sabtu", "Minggu"]
daily_temperatures = [28, 30, 29, 31, 30, 32, 29] # Contoh suhu harian

def avg_temp(temps):

    total_temp = 0
    for temp in temps :
        total_temp = total_temp + temp

    number_of_items = len(temps)
    
    if number_of_items == 0:
        return 0

    avg = total_temp / number_of_items

    return avg

def highest_temp(temperature_list):

    if not temperature_list:
        pass
    
    highest = max(temperature_list)
    return highest

def highest_day(days_list, temperature_list):

    highest_position = temperature_list.index(highest_temp(temperature_list))
    
    day = days_list[highest_position]
    return day

def lowest_temp(temperature_list):

    if temperature_list : 
        pass

    lowest = min(temperature_list)
    return lowest

def lowest_day(days_list, temperature_list):
    
    lowest_position = temperature_list.index(min(temperature_list))

    day = days_list[lowest_position]
    return day

print("\n--- Laporan Analisis Data Cuaca ---")
print(f"Daily average temperature: {avg_temp(daily_temperatures)}")
print(f"The highest temperature is: {highest_temp(daily_temperatures)} on {highest_day(days_of_week, daily_temperatures)})")
print(f"The lowest temperature is: {lowest_temp(daily_temperatures)} on {lowest_day(days_of_week, daily_temperatures)})")

print("---------------------------------")
"""

# Dictionary: { KEY : VALUE } (string : integer)
student_scores = {
    "okabe": 100,
    "mayuri": 99,
    "daru": 98,
    "kurisu": 97,
    "moeka": 96,
    "ruka": 95,
    "rumiho": 94,
    "suzuha": 93,
    "nae": 92
} # 

"""
# starting point / loop variable initiation
first_student_name, first_score = list(student_scores.items())[0]

highest_score_found = first_score
student_with_highest_score = first_student_name

# Loop through each key-value pair (item) in the student_scores dictionary
# .items() returns a view of key-value pairs as tuples
for student_name, score in student_scores.items():
    
    if score > highest_score_found:
        # If current score is higher, update both tracking variables
        highest_score_found = score                 # Update with the new highest score
        student_with_highest_score = student_name   # Update with the name of the student who has this score

print(f"  Current highest: {highest_score_found} ({student_with_highest_score})\n")

# After the loop finishes, print the final result
print(f"Student with the highest score: {student_with_highest_score} (Score: {highest_score_found})")

lowest_score_found = first_score
student_with_lowest_score = first_student_name

for student_name, score in student_scores.items():
    if score < lowest_score_found:
        lowest_score_found = score
        student_with_lowest_score = student_name

print(f"  Current lowest: {lowest_score_found} ({student_with_lowest_score})\n")

# After the loop finishes, print the final result
print(f"Student with the lowest score: {student_with_lowest_score} (Score: {lowest_score_found})")
"""

"""
# After the dictionary student_data_objects is defined:

# --- Using the Objects ---
print("\n--- Displaying Student Information ---")
# Display info for Okabe
print("Okabe's Info:")
student_data_objects["okabe"].display_info() # Call the method on the 'okabe' object
# Display info for Mayuri
print("\nMayuri's Info:")
student_data_objects["mayuri"].display_info() # Call the method on the 'mayuri' object

# You can also loop through the dictionary to display all students
print("\n--- Displaying All Students ---")
for key, student_obj in student_data_objects.items():
    print(f"Key: {key}")
    student_obj.display_info() # Call the method on each student object
    print("-" * 10) # Separator for better readability
"""

"""
# 1. Define the 'Student' Class (Blueprint)
class Student:
    # Constructor method to initialize object attributes
    def __init__(self, name, score):
        self.name = name    # Assign 'name' parameter to the object's 'name' attribute
        self.score = score  # Assign 'score' parameter to the object's 'score' attribute

    # Method to display student information
    def display_info(self):
        print(f"Student Name: {self.name}, Score: {self.score}")


# 2. Create Student Objects and Store them in a Dictionary
student_data_objects = {
    "okabe": Student("Okabe Rintarou", 95),
    "mayuri": Student("Shiina Mayuri", 90),
    "daru": Student("Itaru Hashida", 85),
    "kurisu": Student("Makise Kurisu", 80),
    "moeka": Student("Kiryu Moeka", 75),
    "ruka": Student("Urushibara Luka", 70),
    "rumiho": Student("Akiha Rumiho", 65),
    "suzuha": Student("Amane Suzuha", 60),
    "nae": Student("Tennoji Nae", 55)
}

# Display highest, lowest, average, pass the test

first_student_key,first_student_obj = next(iter(student_data_objects.items()))
#-----------------------------------------------------------------------
highest_score_found = first_student_obj.score
student_highest_score_found = first_student_obj.name

for key, student_obj in student_data_objects.items():
    if student_obj.score > highest_score_found:
        highest_score_found = student_obj.score
        student_highest_score_found = student_obj.name
    
print(f"Highest Score : {highest_score_found}")
print(f"Student with Highest Score : {student_highest_score_found}")
#-----------------------------------------------------------------------
lowest_score_found = first_student_obj.score
student_lowest_score_found = first_student_obj.name

for key, student_obj in student_data_objects.items():
    if student_obj.score < lowest_score_found:
        lowest_score_found = student_obj.score
        student_lowest_score_found = student_obj.name

print(f"Lowest Score : {lowest_score_found}")
print(f"Student with Lowest Score : {student_lowest_score_found}")
#-----------------------------------------------------------------------
total_score = 0
for key, student_obj in student_data_objects.items():
    total_score = total_score + student_obj.score

number_of_student = len(student_data_objects)
average_score = total_score / number_of_student

print(f"The Average Students Score is: {average_score}")
#-----------------------------------------------------------------------

print("\n--- Student Who Passed ---")

passing_students_names = []
passing_students_objects = []

for key, student_obj in student_data_objects.items():
    if student_obj.score >= 75:
        passing_students_names.append(student_obj.name)
        passing_students_objects.append(student_obj)

print(f"Students who Passed are : {passing_students_names}")

print("\n-- Full info of Passing Students ---")
for student in passing_students_objects:
    student.display_info()
"""
# Parent Class (Kelas Induk)
class Character:
    def __init__(self, name, health, attack_power):
        self.name = name
        self.health = health
        self.attack_power = attack_power
        print(f"{self.name} created with {self.health} health and {self.attack_power} attack.")

    def take_damage(self, damage_amount):
        self.health -= damage_amount
        print(f"{self.name} took {damage_amount} damage. Current health: {self.health}")
        if self.health <= 0:
            print(f"{self.name} has been defeated!")

    def attack(self, target):
        print(f"{self.name} attacks {target.name} for {self.attack_power} damage!")
        target.take_damage(self.attack_power)

# Child Class (Kelas Anak) - Mewarisi dari Character
class Warrior(Character):
    def __init__(self, name, health, attack_power, armor_type):
        # Memanggil konstruktor Parent Class
        super().__init__(name, health, attack_power)
        self.armor_type = armor_type
        print(f"{self.name} is a Warrior with {self.armor_type} armor.")

    def charge(self, target):
        print(f"{self.name} charges at {target.name} with great force!")
        # Warrior memberikan bonus damage saat charge
        target.take_damage(self.attack_power * 1.5)

# Child Class (Kelas Anak) - Mewarisi dari Character
class Mage(Character):
    def __init__(self, name, health, attack_power, spell_element):
        super().__init__(name, health, attack_power)
        self.spell_element = spell_element
        print(f"{self.name} is a Mage specializing in {self.spell_element} spells.")

    def cast_spell(self, target):
        print(f"{self.name} casts a {self.spell_element} spell at {target.name}!")
        # Mage memberikan damage berdasarkan elemen sihir
        if self.spell_element == "Fire":
            target.take_damage(self.attack_power * 2)
        else:
            target.take_damage(self.attack_power * 1.2)

# --- ALUR KERJA (WORKFLOW) KODE INI ---
print("\n--- Simulasi Pertarungan ---")

# Membuat objek dari Child Class
hero = Warrior("Arthur", 120, 15, "Plate") # Warrior mewarisi __init__ Character, lalu menambah armor_type
villain = Mage("Malakor", 80, 20, "Shadow") # Mage mewarisi __init__ Character, lalu menambah spell_element

print("\n--- Round 1 ---")
hero.attack(villain) # Method attack() diwarisi dari Character
villain.take_damage(5) # Method take_damage() diwarisi dari Character

print("\n--- Round 2 ---")
villain.cast_spell(hero) # Method unik Mage
hero.take_damage(10) # Method take_damage() diwarisi dari Character

print("\n--- Round 3 ---")
hero.charge(villain) # Method unik Warrior
villain.attack(hero) # Method attack() diwarisi dari Character








