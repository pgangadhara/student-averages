# Program to calculate average marks of students

students = {}  # Dictionary to store student names and average marks

try:
    n = int(input("Enter number of students: "))
    
    # Get number of subjects for flexibility
    num_subjects = int(input("Enter the number of subjects (e.g., 3, 5): "))
    
    if n <= 0 or num_subjects <= 0:
        print("Number of students and subjects must be positive.")
    else:
        for i in range(n):
            print(f"\n--- Student {i+1} ---")
            name = input("Enter name of student: ")
            
            total = 0
            for j in range(num_subjects):
                # Input validation for marks
                while True:
                    try:
                        mark = float(input(f"Enter marks for subject {j+1}: "))
                        if 0 <= mark <= 100:  # Assuming marks are out of 100
                            total += mark
                            break
                        else:
                            print("Marks should be between 0 and 100.")
                    except ValueError:
                        print("Invalid input. Please enter a number for the mark.")
                        
            average = total / num_subjects
            students[name] = average

        print("\n" + "="*20)
        print("  Student Averages")
        print("="*20)
        
        # Display all student averages
        for name, avg in students.items():
            print(f"**{name}**: **{avg:.2f}**")

        # Find top student (only if there are students)
        if students:
            topper = max(students, key=students.get)
            print("-" * 20)
           print(f"\n🎉 CONGRATS! Top student is **{topper}** with average **{students[topper]:.2f}**")
            print("-" * 20)
        
except ValueError:
    print("\nInvalid input for number of students or subjects. Please enter an integer.")
