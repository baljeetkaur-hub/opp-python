# Smart Library Management System

This is a comprehensive Library Management System built using **Object-Oriented Programming (OOP)** in Python. The system allows users to manage physical books, ebooks, members, and borrowing transactions while ensuring data persistence using JSON.

## 🚀 Features
- **Book Hierarchy**: Supports both Physical Books (limited copies) and EBooks (digital).
- **Member Management**: Register members and track their borrowed books.
- **Borrowing System**: Prevents borrowing unavailable books or duplicate borrowing.
- **Data Persistence**: Save and Load library state from a `data.json` file.
- **Error Handling**: Custom exceptions for missing books, members, or unavailable items.
- **Clean Interface**: A simple, user-friendly text-based console menu.

---

## 📂 Project Structure
```text
project-root/
├── library/
│   ├── __init__.py        # Makes the folder a Python package
│   ├── book.py            # Book hierarchy (Abstraction & Inheritance)
│   ├── member.py          # Member class (Encapsulation)
│   ├── loan.py            # Loan class (Composition)
│   ├── library.py         # Main system controller (Logic & JSON)
│   └── exceptions.py      # Custom exception classes
├── main.py                # Console Menu (User Interface)
├── README.md              # Project documentation
└── data.json              # Saved application data (Auto-created)

## How to run
1. Open terminal in `project-root`.
2. Run command: `python main.py`.

## Data
Data is saved in `data.json` automatically when you exit using option 7.


Aapke final project ke liye ek proper README.md file niche di gayi hai. Aap ise copy karke apne project-root folder mein save kar sakte hain. Isme "How to run" aur project ki details bilkul waisi hain jaisi requirements mein maangi gayi hain.
README.md (Copy and paste the content below)
code
Markdown
# Smart Library Management System

This is a comprehensive Library Management System built using **Object-Oriented Programming (OOP)** in Python. The system allows users to manage physical books, ebooks, members, and borrowing transactions while ensuring data persistence using JSON.

## 🚀 Features
- **Book Hierarchy**: Supports both Physical Books (limited copies) and EBooks (digital).
- **Member Management**: Register members and track their borrowed books.
- **Borrowing System**: Prevents borrowing unavailable books or duplicate borrowing.
- **Data Persistence**: Save and Load library state from a `data.json` file.
- **Error Handling**: Custom exceptions for missing books, members, or unavailable items.
- **Clean Interface**: A simple, user-friendly text-based console menu.

---

## 📂 Project Structure
```text
project-root/
├── library/
│   ├── __init__.py        # Makes the folder a Python package
│   ├── book.py            # Book hierarchy (Abstraction & Inheritance)
│   ├── member.py          # Member class (Encapsulation)
│   ├── loan.py            # Loan class (Composition)
│   ├── library.py         # Main system controller (Logic & JSON)
│   └── exceptions.py      # Custom exception classes
├── main.py                # Console Menu (User Interface)
├── README.md              # Project documentation
└── data.json              # Saved application data (Auto-created)
🛠️ How to Run the Application
Prerequisites
Make sure you have Python 3.x installed on your system.
Steps to Run
Navigate to the Project Directory:
Open your terminal or command prompt and go to the project-root folder:
code
Bash
cd path/to/your/project-root
Run the Main Script:
Execute the following command:
code
Bash
python main.py
Interacting with the Menu:
Use the numbers 1-9 to select options from the menu. Follow the on-screen prompts to add books, borrow items, etc.
📖 Usage Examples
1. Adding a Book
Select Option 1.
Choose 1 for Physical Book or 2 for EBook.
Enter details like ID, Title, Author, and Copies (for Physical) or File Size (for EBook).
2. Borrowing a Book
Select Option 3.
Enter the Member ID and the Book ID.
The system will check availability and confirm the loan.
3. Saving & Loading
To Save: Select Option 7. This writes all current data into data.json.
To Load: Select Option 8. This restores all data from data.json so you can continue where you left off.