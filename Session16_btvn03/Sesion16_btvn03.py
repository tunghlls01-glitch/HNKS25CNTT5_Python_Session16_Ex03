patients = [
	["BN001", "Nguyen Van A", "Nam", "Viem Phoi"],
	["BN002", "Tran Thi B", "Nu", "Sot Xuat Huyet"]
]
def display_patients(patient_list):
    if len(patient_list) == 0:
        print("Hiện không có bệnh nhân nào đang điều trị.")
    else:
        print("----- DANH SÁCH BỆNH NHÂN ĐANG ĐIỀU TRỊ -----")
        for index, value in enumerate(patient_list, start=1):
            print(f"{index}. Mã: {value[0]} | Tên: {value[1]} | Giới tính: {value[2]} | Bệnh: {value[3]}")
def validate_gender(gender_input):
    gender_input = gender_input.strip().lower()
    if gender_input == "nam" or gender_input == "nu":
        return True
    else:
        return False
def add_patient(patient_list):
    print("----- TIẾP NHẬN BỆNH NHÂN MỚI -----")
    id = input("Nhập mã bệnh nhân:").strip().upper()
    flag = False 
    for value in patient_list:
        if value[0] == id:
            flag = True
    if flag == True:
        print("Mã bệnh nhân đã tồn tại trong hệ thống, vui lòng kiểm tra lại!")
        return
    if id == "":
        print("Mã bệnh nhân không được để trống!")
        return
    name = input("Nhập tên bệnh nhân: ").strip().title()
    if name == "":
        print("Tên bệnh nhân không được để trống!")
        return
    while True:
        sex = input("Nhập giới tính Nam/Nu: ")
        if validate_gender(sex) == False:
            print("Giới tính không hợp lệ, vui lòng nhập lại!")
            continue
        break
    sick = input("Nhập chẩn đoán bệnh: ").strip()
    new_list = [id, name, sex, sick]
    patient_list.append(new_list)
    print("Tiếp nhận bệnh nhân thành công!")
def find_patient_index(patient_list, patient_id):
    for index, value in enumerate(patient_list):
        if patient_id == value[0]:
            return index
        else:
            index_false = -1
            return index_false
def update_diagnosis(patient_list):
    id = input("Nhập mã bệnh nhân:").strip().upper()
    if id == "":
        print("Mã bệnh nhân không được để trống!")
        return
    if find_patient_index(patient_list, id) == -1:
        print(f"Không tìm thấy hồ sơ mang mã {id}!")
    else:
        save_index = find_patient_index(patient_list, id)
        print(f"Tìm thấy bệnh nhân: {patient_list[save_index][1]}")
        print(f"Chẩn đoán hiện tại: {patient_list[save_index][3]}")
        new_sick = input("Nhập chẩn đoán mới: ").strip()
        if new_sick == "":
            print("Chẩn đoán bệnh không được để trống!")
            return
        patient_list[save_index][3] = new_sick
def search_by_disease(patient_list):
    print("----- TÌM KIẾM BỆNH NHÂN THEO TÊN BỆNH -----")
    keyword = input("Nhập từ khóa tên bệnh: ").strip()
    if keyword == "":
        print("Từ khóa tìm kiếm không được để trống!")
        return
    count = 0
    for value in patient_list:
        save_sick = value[3]
        if keyword.lower() in save_sick.lower():
            count += 1
            print(f"Mã: {value[0]} | Tên: {value[1]} | Giới tính: {value[2]} | Bệnh: {value[3]}")
        if count == 0:
            print("Không tìm thấy bệnh nhân nào phù hợp.")
    print(f"Có tổng cộng {count} bệnh nhân mắc bệnh liên quan đến '{keyword}'")
            
def main():
    while True:
        print("""===== HỆ THỐNG QUẢN LÝ BỆNH NHÂN RIKKEI =====
            1.Hiển thị danh sách bệnh nhân
            2.Tiếp nhận bệnh nhân mới
            3.Cập nhật chẩn đoán bệnh theo mã BN
            4.Tìm kiếm và thống kê theo tên bệnh
            5.Thoát chương trình
            ===========================================
            Nhập lựa chọn của bạn:""")
        choice = input("Mời bạn nhập lựa chọn: ")
        match choice:
            case "1":
                display_patients(patients)
            case "2":
                add_patient(patients)
            case "3":
                update_diagnosis(patients)
            case "4":
                search_by_disease(patients)
            case "5":
                print("Cảm ơn bác sĩ đã sử dụng hệ thống!")
                break
            case _: 
                print("Lựa chọn không hợp lệ")
main()