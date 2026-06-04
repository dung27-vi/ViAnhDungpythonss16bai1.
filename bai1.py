""" 
1 Vì String trong Python là immutable (bất biến), các hàm này tạo ra chuỗi mới chứ không sửa trực tiếp chuỗi cũ.
2 Phải gán kết quả cho biến : normalized = raw_diagnosis.strip().title()
3 extend() coi chuỗi là một tập hợp ký tự và thêm từng ký tự vào List.
4 Dùng append()
 """
# Danh sách chẩn đoán hiện tại của bệnh nhân Nguyễn Văn A
patient_diagnoses = ["Sốt Xuất Huyết"]

# Hàm chuẩn hóa tên bệnh và thêm vào hồ sơ
def add_diagnosis(raw_diagnosis, current_list):
    # Chuẩn hóa tên bệnh: loại bỏ khoảng trắng thừa và viết hoa đúng chuẩn
    normalized = raw_diagnosis.strip().title()
    # Thêm chẩn đoán vào danh sách bệnh án
    current_list.append(normalized)
    return current_list

# Bác sĩ nhập thêm một chẩn đoán mới
new_diagnosis = "  viEm phE QUan  "

# Gọi hàm để xử lý và cập nhật hồ sơ
updated_diagnoses = add_diagnosis(new_diagnosis, patient_diagnoses)
print("Hồ sơ bệnh án (Các chẩn đoán):", updated_diagnoses)

