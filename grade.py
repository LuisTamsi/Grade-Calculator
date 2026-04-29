# BSIT - 2B
# Tamsi, Luis Miguel C.
# Dimarucut, Franchesca

#Define all the subjects on a single list
subjects = ["Net1", "Rizal", "PE", "WebDev", "Cisco"]

#Function that verify the grade if its not negative number or more than 100
def verify_grade(grade):
  #condition for input grade if negative or above 100
    if grade < 0 or grade > 100:
        print("Invalid grade input")
        return True
    return False

#Function that will ask for input grade for each subjects
def get_grade(subjects):
    #Create a empty list where it will store all the input grade
    grades = []
    
    #iterate to each subject and ask for grade then add to the empty grades variable
    for subject in subjects:
        valid_input = False
        
        #loop where it ask for input and if the input is invalid it ask it again
        while not valid_input:
            #input grade
            grade = float(input(f"Enter your grade in {subject}: "))
            
            #it use the verify_grade to validate the input
            if not verify_grade(grade):
              #if the condition is true, it add the grade into the empty grades list then the while loop break
                grades.append(grade)
                valid_input = True
    #return the grades 
    return grades

#function that compute the general average
def general_average(grades):
    #initize a sum variable with value of 0
    sum = 0
    
    #iterate the list grades, then add each other to get the sum
    for grade in grades:
        sum += grade
    #sum devide on how many subjects/grades then return the general everage
    return sum / len(grades)

# function the verify the status of the user
def student_status(average):
  #condition if the grade is obove 90: With Honor, if grade above 75 passed, and last if grade less than 75 failed
    if average > 90:
        return "With Honor"
    elif average >= 75:
        return "Passed"
    else:
        return "Failed"

#function that display all or the summary 
def display_all():
    #store the retured grades, general average and status into variable
    print("=" * 30)
    grades = get_grade(subjects)
    average = general_average(grades)
    status = student_status(average)
    print("=" * 30)
    for i in range(len(subjects)):
        print(f"{subjects[i]:<20} {grades[i]:.2f}")
    print("=" * 30)
    print(f"{'General Average:':<20} {average:.2f}")
    print(f"{'Status:':<20} {status}")

#call the function to display the summary
display_all()