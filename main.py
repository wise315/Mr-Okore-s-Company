print("--- Welcome to the Okoro & Sons Recruitment Portal ---")

while True:
    print("\n--- New Applicant Entry ---")
    name = input("Enter applicant's name (or type 'quit' to stop): ")
    
    # Allow the user to break the loop and end the program
    if name.lower() == 'quit':
        print("Closing the recruitment portal. Goodbye!")
        break
        
    age = int(input("Enter applicant's age: "))
    gender = input("Enter applicant's gender (M/F): ").strip().upper()

    # 1. The Guardrail: Check basic eligibility first
    if age < 18 or age > 50:
        print(f"Application Denied: Sorry {name}, you are not eligible based on the company's age policy.")
    
    # 2. If they are eligible, process their department placement
    else:
        # Check logic for Men
        if gender == 'M':
            if age < 25:
                department = "Customer Care"
            elif age < 45:
                department = "Engineering"
            else:
                department = "Security"
                
        # Check logic for Women
        elif gender == 'F':
            if age < 31:
                department = "Customer Care"
            else:
                department = "Admin"
                
        # Catch any typos in the gender input
        else:
            department = "Unknown"
            print("Error: Invalid gender entered. Please use 'M' or 'F'.")

        # 3. Print the final successful placement
        if department != "Unknown":
            print(f"Application Approved: {name} has been placed in the {department} department.")