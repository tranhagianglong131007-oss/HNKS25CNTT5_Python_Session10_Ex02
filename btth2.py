playlist = []

while True :
    print("""  
    ---- MENU QUẢN LÝ DANH SÁCH PHÁT ----
    1. Thêm bài hát vào danh sách phát
    2. Xem danh sách phát
    3. Xóa bài hát khỏi danh sách
    4. Sắp xếp và trích xuất danh sách
    5. Thoát chương trình
""")
    choice = input("Nhập lựa chọn của bạn : ")
    if not choice.isdigit():
                print("Lựa chọn không hợp lệ, vui lòng nhập số nguyên.")
                continue
    choice = int(choice)
    match choice :
        case 1 :
            print("--- Thêm bài hát ---")
            print("1. Thêm vào cuối danh sách")
            print("2. Chèn vào vị trí cụ thể ")
        
            choose = input("Nhập lựa chọn : ")
            if not choose.isdigit():
                print("Lựa chọn không hợp lệ, vui lòng nhập số nguyên.")
                continue
            choose = int(choose)
            match choose :
                case 1:
                    song = input("Nhập tên bài hát :")
                    playlist.append(song)
                    print(f"Đã thêm {song} vào danh sách , số lượng bài hát hiện tại là {len(playlist)} ")
                     
                case 2:
                    song = input("Nhập tên bài hát :")
                    index_input = input("Nhập vị trí muốn chèn : ")
                    index = int(index_input) - 1
                    if 0 <= index <= len(playlist) :
                        playlist.insert(index, song)
                    else : 
                        print("Vị trí không hợp lệ")
                
                case _:
                    print("Lựa chọn không hợp lệ ")
        
        case 2:
            if not playlist :
                print("Danh sách phát hiện đang trống!")
                
            else :
                print("--- Danh sách phát ---")
                for i , song in enumerate(playlist, start = 1):
                    print(f"{i}. {song}")
                    print(f"Tổng số bài hát : {len(playlist)}")
        
        case 3 :
            if not playlist :
                print("Danh sách phát hiện đang trống!")
                continue
            print("--- Xóa bài hát ---")
            print("1. Xóa theo tên bài hát")
            print("2. Xóa theo số thứ tự")
            
            choose = input("Nhập lựa chọn")
            if not choose.isdigit():
                print("Lựa chọn không hợp lệ, vui lòng nhập số nguyên.")
                continue
            choose = int(choose)
            match choose :
                case 1:
                    delete_song = input("Nhập tên bài hát muốn xóa :")
                    if delete_song in playlist :
                        playlist.remove(delete_song)
                        print(f"Đã xóa bài hát {delete_song} khỏi danh sách ! ")
                    else :
                        print("Không tìm thấy bài hát trong danh sách phát.")
                
                case 2:
                    delete_index = input("Nhập vị trí muốn xóa : ")
                    
                    index = int(delete_index) - 1
                    if 0 <= index < len(playlist):
                        removed_song = playlist.pop(index)
                        print(f"Đã xóa bài hát '{removed_song}' khỏi danh sách.\n")
                    else:
                        print("Vị trí không hợp lệ.\n")
                case _:
                    print("Lựa chọn không hợp lệ.\n")
        case 4:
            if not playlist :
                print("Danh sách phát hiện đang trống!")
                continue    
            print("--- SẮP XẾP VÀ TRÍCH XUẤT DANH SÁCH ---")
            print("1. Sắp xếp danh sách phát theo bảng chữ cái A-Z")
            print("2. Hiển thị 3 bài hát đầu tiên")
            
            choose = input("Nhập lựa chọn: ")
            if not choose.isdigit():
                print("Lựa chọn không hợp lệ, vui lòng nhập số nguyên.\n")
                continue
            sub_choice = int(choose)

            match sub_choice:
                case 1:
                    playlist.sort()
                    print("Danh sách đã được sắp xếp A-Z.")
                    print("--- DANH SÁCH PHÁT ---")
                    for i, song in enumerate(playlist, start=1):
                        print(f"{i}. {song}")
                    print(f"Tổng số bài hát: {len(playlist)}\n")
                    
                case 2:
                    print("\n3 bài hát đầu tiên:")
                    for i, song in enumerate(playlist[:3], start=1):
                        print(f"{i}. {song}")
                    print()
                case _:
                    print("Lựa chọn không hợp lệ.")

        case 5:
            print("Cảm ơn bạn đã sử dụng dịch vụ. Tạm biệt!")
            break

        case _:
            print("Lựa chọn không hợp lệ, vui lòng nhập số nguyên.")        
            
"""  
input :
    menu lựa chọn
    menu phụ
    tên bài hát : str
    vị trí bài hát : int
output:
    Thông báo trạng thái
        Thêm thành công
        Chèn thành công
        Xóa thành công
        Các trường hợp lỗi dữ liệu
    Hiển thị danh sách 
        Hiển thị toàn bộ playlist với số thứ tự (1, 2, 3...).
        Hiển thị tổng số bài hát hiện có.
        Hiển thị 3 bài hát đầu tiên khi chọn chức năng trích xuất.
        Hiển thị danh sách đã sắp xếp A-Z.
"""