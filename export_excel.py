
import sqlite3
from openpyxl import Workbook

def export_excel():

    conn = sqlite3.connect("attendance.db")
    data = conn.execute(
        "SELECT name,date,time FROM attendance"
    )

    wb = Workbook()
    ws = wb.active

    ws.append(["Name","Date","Time"])

    for row in data:
        ws.append(row)

    wb.save("exports/attendance.xlsx")
