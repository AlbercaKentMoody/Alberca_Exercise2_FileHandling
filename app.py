def main():
    filename = "notes.txt"

    try:
        print("--- Step 1: Create a Note ---")
        first_note = input("Enter a short note/message: ")
        
        with open(filename, "w") as file:
            file.write(first_note + "\n")
        print("Message successfully saved to notes.txt.\n")

        print("--- Step 2: Read File ---")

        with open(filename, "r") as file:
            content = file.read()
            
        print("Current content of the file:")
        print(content)

        print("--- Step 3: Append Data ---")
        second_note = input("Enter another note: ")
        
        with open(filename, "a") as file:
            file.write(second_note + "\n")

        with open(filename, "r") as file:
            updated_content = file.read()
            
        print("\nUpdated content of the file:")
        print(updated_content)

    except FileNotFoundError:
        print(f"Error: The file '{filename}' was not found. Please ensure it was created successfully.")
    except PermissionError:
        print(f"Error: You do not have permission to write to or read from '{filename}'.")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")

if __name__ == "__main__":
    main()