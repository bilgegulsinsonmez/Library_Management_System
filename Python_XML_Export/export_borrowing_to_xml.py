
# Borrowing Kayıtlarını XML'e Export Eden Python Script
# -----------------------------------------------
# Gereken Python modülü (ilk seferlik yüklemeniz gerekebilir):
# pip install mysql-connector-python
#
# Çalıştırmak için: python export_borrowing_to_xml.py
# Bu script, Borrowing kayıtlarını alır ve borrowing_records_updated.xml dosyasını oluşturur.

import mysql.connector
import xml.etree.ElementTree as ET

# MySQL bağlantı bilgileri (BURAYI KENDİNİZE GÖRE DÜZENLEYİN)
config = {
    "user": "root",
    "password": "",  # <-- MySQL şifrenizi buraya yazın
    "host": "localhost",
    "database": "LibraryDB",  # <-- Database adınızı buraya yazın
    "raise_on_warnings": True
}

# MySQL'e bağlan
conn = mysql.connector.connect(**config)
cursor = conn.cursor(dictionary=True)

# Borrowing kayıtlarını al
cursor.execute("SELECT Borrow_ID, Book_ID, Student_ID, Borrow_Date, Return_Date, Status FROM Borrowing")
borrowings = cursor.fetchall()

# XML dosyasını oluştur
root = ET.Element("BorrowingRecords")

for record in borrowings:
    borrow_elem = ET.SubElement(root, "Borrowing")
    for key, value in record.items():
        child = ET.SubElement(borrow_elem, key)
        child.text = str(value) if value is not None else ""

tree = ET.ElementTree(root)
tree.write("borrowing_records_updated.xml", encoding="utf-8", xml_declaration=True)

print("XML export tamamlandı: borrowing_records_updated.xml")

cursor.close()
conn.close()
