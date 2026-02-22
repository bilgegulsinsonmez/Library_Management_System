-- ------------------------------

-- TABLES

-- ------------------------------


CREATE TABLE Books (
    Book_ID INT PRIMARY KEY AUTO_INCREMENT,
    Title VARCHAR(255),
    Author VARCHAR(255),
    Genre VARCHAR(100),
    ISBN VARCHAR(20),
    Copies_Available INT,
    Book_Metadata JSON
);



CREATE TABLE Students (
    Student_ID INT PRIMARY KEY AUTO_INCREMENT,
    Name VARCHAR(255),
    Email VARCHAR(255),
    Major VARCHAR(100)
);



CREATE TABLE Librarians (
    Librarian_ID INT PRIMARY KEY AUTO_INCREMENT,
    Name VARCHAR(255),
    Email VARCHAR(255)
);



CREATE TABLE Borrowing (
    Borrow_ID INT PRIMARY KEY AUTO_INCREMENT,
    Book_ID INT,
    Student_ID INT,
    Borrow_Date DATE,
    Return_Date DATE,
    Status VARCHAR(20),
    FOREIGN KEY (Book_ID) REFERENCES Books(Book_ID),
    FOREIGN KEY (Student_ID) REFERENCES Students(Student_ID)
);



CREATE TABLE Borrowing_Log (
    Log_ID INT PRIMARY KEY AUTO_INCREMENT,
    Borrow_ID INT,
    Book_ID INT,
    Student_ID INT,
    Action VARCHAR(50),
    Action_Date DATETIME
);


-- ------------------------------

-- INSERT DATA

-- ------------------------------

-- Add your book insert SQL here (insert_books_100_fixed.sql content)

-- Add your student insert SQL here (insert_students_50.sql content)

-- Add your librarian insert SQL here (insert_librarians_3.sql content)

-- Add your borrowing insert SQL here (insert_borrowing_75_fixed.sql content)

-- ------------------------------

-- UNIQUE ISBN

-- ------------------------------


ALTER TABLE Books
ADD CONSTRAINT unique_isbn UNIQUE (ISBN);


-- ------------------------------

-- TRIGGERS

-- ------------------------------


DELIMITER //

CREATE TRIGGER decrease_copies_after_borrow
AFTER INSERT ON Borrowing
FOR EACH ROW
BEGIN
    IF NEW.Status = 'borrowed' THEN
        UPDATE Books
        SET Copies_Available = Copies_Available - 1
        WHERE Book_ID = NEW.Book_ID;
    END IF;
END;
//

CREATE TRIGGER increase_copies_after_return
AFTER UPDATE ON Borrowing
FOR EACH ROW
BEGIN
    IF NEW.Status = 'returned' AND OLD.Status <> 'returned' THEN
        UPDATE Books
        SET Copies_Available = Copies_Available + 1
        WHERE Book_ID = NEW.Book_ID;
    END IF;
END;
//

CREATE TRIGGER prevent_borrow_when_no_copies
BEFORE INSERT ON Borrowing
FOR EACH ROW
BEGIN
    DECLARE available_copies INT;
    SELECT Copies_Available INTO available_copies FROM Books WHERE Book_ID = NEW.Book_ID;
    IF available_copies <= 0 THEN
        SIGNAL SQLSTATE '45000' SET MESSAGE_TEXT = 'Error: No copies available for this book.';
    END IF;
END;
//

CREATE TRIGGER limit_student_borrowing
BEFORE INSERT ON Borrowing
FOR EACH ROW
BEGIN
    DECLARE borrow_count INT;
    SELECT COUNT(*) INTO borrow_count FROM Borrowing WHERE Student_ID = NEW.Student_ID AND Status = 'borrowed';
    IF borrow_count >= 2 THEN
        SIGNAL SQLSTATE '45000' SET MESSAGE_TEXT = 'Error: Student has already borrowed 2 books.';
    END IF;
END;
//

CREATE TRIGGER log_borrow_insert
AFTER INSERT ON Borrowing
FOR EACH ROW
BEGIN
    INSERT INTO Borrowing_Log (Borrow_ID, Book_ID, Student_ID, Action, Action_Date)
    VALUES (NEW.Borrow_ID, NEW.Book_ID, NEW.Student_ID, 'INSERT', NOW());
END;
//

CREATE TRIGGER log_borrow_update
AFTER UPDATE ON Borrowing
FOR EACH ROW
BEGIN
    INSERT INTO Borrowing_Log (Borrow_ID, Book_ID, Student_ID, Action, Action_Date)
    VALUES (NEW.Borrow_ID, NEW.Book_ID, NEW.Student_ID, 'UPDATE', NOW());
END;
//

DELIMITER ;


-- ------------------------------

-- PROCEDURES

-- ------------------------------


DELIMITER //

CREATE PROCEDURE ListOverdueBooks()
BEGIN
    SELECT b.Borrow_ID, b.Book_ID, bo.Title, b.Student_ID, b.Borrow_Date, b.Return_Date
    FROM Borrowing b
    JOIN Books bo ON b.Book_ID = bo.Book_ID
    WHERE b.Status = 'borrowed'
      AND b.Borrow_Date < CURDATE() - INTERVAL 30 DAY;
END;
//

DELIMITER ;


