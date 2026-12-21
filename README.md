# Python Programming – Mini Project

**Title: Sets, Lists, Dictionaries and Strings**

## 1. Student Course Registration System

Write a menu-driven Python program to manage course registrations. Use a dictionary with the student name as the key and a set of courses as the value.

a) Get the student name as a string, remove extra spaces and convert it to title case.

b) Store the names in a list in the order of registration.

c) Add courses for each student without duplicates.

d) Search for a student by name and display their courses.

e) Display the common courses between two students.

f) Display all unique courses offered.

g) Remove a course from a student and show the updated details.

**Sample input:** "anu": Python, Java, Python; "ravi": Python, SQL

**Expected output:**
- Anu: Java, Python
- Ravi: Python, SQL
- Common courses: Python
- All courses: Java, Python, SQL

## 2. Text Message Analyzer

Write a Python program to analyze a paragraph entered by the user.

a) Convert the string to lowercase and remove punctuation.

b) Split the string into a list of words.

c) Display the total number of words.

d) Find the unique words using a set.

e) Count the frequency of each word using a dictionary.

f) Ignore the words "is" and "and", then display the most frequent word.

g) Display the words that occur only once as a sorted list.

**Sample input:** Python is easy and Python is fun.

**Expected output:**
- Total words: 7
- Unique words: 5
- Most frequent word: python (2 times)
- Words occurring once: ['and', 'easy', 'fun']

## 3. Library Book Management System

Write a menu-driven Python program to manage library books. Use a dictionary with the book ID as the key and the title, author and status as the value.

a) Get the book title and author, remove extra spaces and convert them to title case.

b) Add new books and reject duplicate book IDs.

c) Store the issued book titles in a list in the order of issue.

d) Store the unique author names in a set.

e) Search for books using part of the title.

f) Issue and return a book, updating its status.

g) Display all available books.

**Sample input:** 101: "python basics", "ravi"; 102: "data science", "ravi"; issue 101

**Expected output:**
- Issued books: ['Python Basics']
- Authors: Ravi
- Available books: Data Science

## 4. Online Shopping Cart

Write a menu-driven Python program for a shopping cart. Use a dictionary to store product names and prices.

a) Get the product name as a string and convert it to lowercase.

b) Add the selected products to a cart list.

c) Display the unique products in the cart using a set.

d) Count the quantity of each product using a dictionary.

e) Remove a product from the cart.

f) Calculate the total bill.

g) Apply a 10% discount if the total is above ₹1000.

**Sample input:** prices: pen 20, bag 600; cart: "Bag", "Pen", "Bag"

**Expected output:**
- Unique products: bag, pen
- Quantity: bag 2, pen 1
- Total: ₹1220
- Amount after discount: ₹1098
