import openpyxl
wb=openpyxl.load_workbook(r"c:\Users\Dell\Downloads\Student_Marks.xlsx")
Student_Marks=wb.active
count=0
total=0
avg=0
for row in Student_Marks.iter_rows(min_row=2, values_only=True):
        print(row[2])
        total+=row[2]
        count+=1
print("Total:",total)
avg=total/count
print("Average:", avg)


        