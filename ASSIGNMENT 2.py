"""----------------------------------ASSIGNMENT------------------------------------------
NAME: IFEANYICHUKWU PRECIOUS CHIGOZIRIM
1.EXERCISE 3 ------------STUDENT RANKING SYSTEM---------------------------"""
# STUDENT DATA
students = [('Hephzibah',[90],[50],[80],[89]),
            ('Agapelove',[79],[97],[69],[90]),
            ('Nmesoma',[76],[49],[67],[50]),
            ('Ada',[30],[20],[50],[49]),
            ('Ifeoma', [65],[55],[45],[50]),
            ('Beni',[50],[49],[59],[49])]
# AVERAGE FUNCTION
def calculate_average(scores):
    return sum(scores)/ len(scores)
#GRADE FUNCTION
def get_grade(avg):
    if avg>=70:
        return "A - Excellent"
    elif avg >=60:
        return "B - Very Good"
    elif avg >=50:
        return "C - Good"
    elif avg >=45:
        return "D - Fair"
    else:
        return "F - Fail"
# RANKING SYSTEM
def rank_students(students):
    results = []
    for student in students:
        name = student[0]
        scores = student[1]
        avg = calculate_average(scores)
        grade = get_grade(avg)
        results.append((name, avg, grade))
    for x in range(len(results)):
        for y in range(len(results)):
            if results [x][1]>results[y][1]:
                results[x],results[y] = results[y],results[x]
    position = 1 
    for r in results:
        print(position,r[0],round(r[1],2),r[2])
        position += 1
rank_students(students)




# 2. EXERCISE 1------------NAME CIPHER SYSTEM------------------------------

def encrypt_name(fullname,key):
    encrypted = ''
    for char in fullname:
        if char.isupper():
            encrypted += chr((ord(char)- 65 + key) % 26 + 65)
        elif char.islower():
            encrypted += chr((ord(char) - 97 + key) %  26 + 97)
        else:
            encrypted += char
    if key % 2 == 0:
        encrypted =encrypted[::-1]
    return encrypted
def decrypt_name(encrypted_text, key):
    if key % 2 ==0:
        encrypted_text =  encrypted_text[::-1]
    decrypted = '' 
    for char in encrypted_text:
        if char.isupper():
            decrypted += chr((ord(char)-65 - key) % 26 + 65)
        elif char.islower():
            decrypted += chr((ord(char) - 97 - key) % 26 + 97)
        else:
            decrypted += char
    return decrypted

name ='Ifeanyi Hephzibah'
key = len(name.split()[0])

encrypt = encrypt_name(name, key)
decrypt = decrypt_name(encrypt,key)
print(['Original Name:',name],["Encryted_name:",encrypt],['Decryted_name:', decrypt])





#3. EXERCISE 2 ---------SMART AGE AND LIFE STAGE ANALYZER-------------------
# NOTE: dob means DATE OF BIRTH,(cd,cm,cy means CURRENT DAY, MONTH AND YEAR)
def analyze_age(dob):
    day, month , year = dob
    cd, cm , cy = 21, 6, 2026 #CURRENT DATE
    age_years = cy - year
    age_months = cm - month
    age_days = cd - day

    if age_days < 0:
        age_months -= 1
        age_days += 30
    if age_months < 0:
        age_years -=1
        age_months += 12

# LIFE STAGE GROUPING
    if age_years < 13:
        stage = 'Child'
    elif age_years < 20:
        stage = 'Teen'
    elif age_years < 35:
        stage = 'Young Adult'
    elif age_years < 60:
        stage = 'Adult'
    elif age_years <70:
        stage = 'Senoir'
    else:
        stage = 'Elderly'
    report = (
        f"Age Report:\n"
        f"- Years:{age_years}\n"
        f"- Months:{age_months}\n"
        f"-Days:{age_days}\n"
        f"-Life Stage:{stage}"
     )
    return report
              
# COMPARING AGES OF PEOPLE TO FIND THE OLDEST AND YOUNGEST PERSONS
def compare_ages(people):
    oldest = people[0]
    youngest = people[0]
    for x in people:
        if x[1][2] < oldest[1][2]:
            oldest = x
        if x[1][2] > youngest[1][2]:
            youngest = x
    print('Oldest:', oldest[0])
    print("Youngest:",youngest[0])
#----------------FAMILY DATA------------------
people = [('Amarachi',(15,3,2009)),
          ('Chiboy',(3,7,2007)),
          ('Blessing',(29,6,2015)),
          ('Ariwodo',(30,10,1974)),
          ('Joyce',(30,12,1976)),
         ]
for person in people:
    print(person)
    name = person[0]
    dob = person[1]
    print(f"{name}:\n{analyze_age(dob)}\n")
    compare_ages(people)



# 4. EXERCISE 4: ROBUST PASSWORD AND USERNAME VALIDATOR
def validate_credentials(username, password):
    result = {}
#Checking the length,space and character of username
    if len(username)< 6 :
        result['username'] = 'Too short'
    elif " " in username:
        result['username'] = "Username must not contain space"
    elif  not username[0].isalpha():
        result['username'] = 'Username must contain letters'
    else:
        result['username'] = 'Valid'
#Checking the length, case and character type in password
    if len(password)<8:
        result['password'] = 'Too short'
    elif not any(c.isupper()for c in password ):
        result['password'] = 'Missing uppercase'
    elif not any(c.islower() for c in password):
        result['password'] = 'Missing lowercase'
    elif not any(c.isdigit() for c in password):
        result['password'] = 'Missing digits'
    elif not any(c in "!@#$%^&*" for c in password):
        result['password'] = 'Missing symbol'
    else:
        result['password'] = "Valid"
    return result

#-------------------SUGGESTION FUNCTION---------------------------
def suggested_password(password):
    suggestion = []
    if len(password) < 5 :
        suggestion.append('Use at least 8 characters')
    if not any(c.isupper() for c in password):
        suggestion.append('Add an upercase letter')
    if not any(c.islower() for c in password):
        suggestion.append('Add a lowercase letter')
    if not any(c.isdigit() for c in password):
        suggestion.append('Add a digit')
    if not any(c in '!@#$%^&*' for c in password):
        suggestion.append('Add a special character')
    return suggestion
# Testing the function
Customer = [
    ('Ziba',"10297608!"),
    ('Agapelove','love1236!'),
    ('Beni','ney enwa4#'),
    (' Nmesoma','soma%'),
    ('November',' nove3789'),
    ('Blessing','Love2021@1'),
    ]
for username, password in Customer:
    print('Username:',username)
    print('Password:',password)
    
    print(validate_credentials(username, password))
    if validate_credentials(username,password)['password'] != 'Valid':
        print('Suggestions:')
    print(suggested_password(password))
    print('-' * 40)

