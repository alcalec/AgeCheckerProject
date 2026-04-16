def check_age(age):
    if age < 0:
        raise ValueError("Age cannot be negative.")
    
    if age >= 18:
        return "You are an adult"
    
    else:
        return "You are a minor"
    
# We use return because it has the abilityto store that can we can call it whenever
# It keeps the code more concise with the logic separate from the GUI code

if __name__ == "__main__":
    user_age = int(input("Enter your age: "))
    result = check_age(user_age)
    print(result)

# The __name__ = "__main__" keeps the input to only pop up if running this as the main file
# If it's imported from a different file, it won't run the input