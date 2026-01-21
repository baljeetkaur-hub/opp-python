import sys
from library.library import Library
from library.book import PhysicalBook, EBook
from library.member import Member

def main():
    lib = Library()
    # Note: Requirement says "Load library" is a separate option (8), 
    # so we don't auto-load here unless you want to.

    while True:
        print("\n=== SMART LIBRARY MANAGEMENT SYSTEM ===")
        print("1. Add book")
        print("2. Add member")
        print("3. Borrow book")
        print("4. Return book")
        print("5. List books")
        print("6. List members")
        print("7. Save library")
        print("8. Load library")
        print("9. Exit")
        
        choice = input("\nSelect an option (1-9): ")

        try:
            if choice == "1":
                print("\n1. Physical Book | 2. EBook")
                b_type = input("Choose type: ")
                bid = input("Enter Book ID: ")
                title = input("Enter Title: ")
                author = input("Enter Author: ")
                
                if b_type == "1":
                    copies = int(input("Enter Available Copies: "))
                    lib.add_book(PhysicalBook(bid, title, author, copies))
                    print("Physical Book added successfully.")
                elif b_type == "2":
                    size = float(input("Enter File Size (MB): "))
                    lib.add_book(EBook(bid, title, author, size))
                    print("EBook added successfully.")
                else:
                    print("Invalid book type.")

            elif choice == "2":
                mid = input("Enter Member ID: ")
                name = input("Enter Member Name: ")
                lib.add_member(Member(mid, name))
                print("Member registered successfully.")

            elif choice == "3":
                m_id = input("Enter Member ID: ")
                b_id = input("Enter Book ID: ")
                result = lib.borrow_book(m_id, b_id)
                print(f"Result: {result}")

            elif choice == "4":
                m_id = input("Enter Member ID: ")
                b_id = input("Enter Book ID: ")
                if lib.return_book(m_id, b_id):
                    print("Book returned successfully.")
                else:
                    print("Return failed. Check ID and borrowed status.")

            elif choice == "5":
                print("\n--- List of Books ---")
                for book_str in lib.get_all_books():
                    print(book_str)

            elif choice == "6":
                print("\n--- List of Members ---")
                for member_str in lib.get_all_members():
                    print(member_str)

            elif choice == "7":
                lib.save_to_file("data.json")
                print("Library data saved to 'data.json'.")

            elif choice == "8":
                lib.load_from_file("data.json")
                print("Library data loaded from 'data.json'.")

            elif choice == "9":
                print("Exiting... Goodbye!")
                sys.exit()

            else:
                print("Invalid input! Please enter a number between 1 and 9.")

        except ValueError:
            print("Error: Please enter a valid numeric value for copies/size.")
        except Exception as e:
            print(f"An unexpected error occurred: {e}")

if __name__ == "__main__":
    main()