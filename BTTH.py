from datetime import datetime

patient_name = input("tên bệnh nhân: ")
birth_year = int(input("năm sinh: "))
patient_day = int(input("số ngày bệnh: "))
celsisus = float(input("nhiệt độ cơ thể: "))
price = int(input("chi phí khám: "))

if patient_name == "" :
    print("tên không được để trống")
if birth_year < 1900 and birth_year > datetime.now().year :
    print("năm sinh không nằm trong khoảng hợp lệ") 
if patient_day < 0 :
    print("số ngày bệnh phải lớn hơn hoặc bằng 0")
if price < 0 :
    print("chi phí khám phải lớn hơn 0")
    
    
patient_age = datetime.now().year - birth_year
surcharge = price * 0.1
total_price = price + surcharge


if celsisus > 38 and patient_day > 3 :
    status = "nguy hiểm"
elif celsisus > 38 :
    status = "sốt cao"
elif celsisus > 37.5 :
    status = "sốt nhẹ"
else :
    status = "bình thường"
    
    

if celsisus > 38 and patient_day > 3 :
    if patient_age > 60 :
      level =  "cấp cứu"
    else :
        level =  "ưu tiên cao"
else :
    level =  "bình thường"
    
    
if total_price > 500000 :
    level_price = "cao"
else :
    level_price = "thấp"
    

print("\n------KẾT QUẢ------\n")

print (f" tên bạnh nhân: {patient_name}\n tuổi: {patient_age}\n nhiệt độ: {celsisus} °C\n số ngày bệnh: {patient_day}\n\n tình trạng: {status}\n mức độ ưu tiên: {level}\n\n tổng chi phí: {total_price} VNĐ\n mức chi phí: {level_price}")


     

