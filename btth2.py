# Dữ liệu đầu vào lựa chọn menu chính và menu phụ (str), Tên bài hát (str), Vị trí chèn/xóa (str - cần kiểm tra trước khi chuyển sang int)
# Dữ liệu đầu ra danh sách bài hát hiện tại đánh số từ 1, top 3 bài hát đầu tiên, thông báo thành công hoặc thông báo lỗi dữ liệu không hợp lệ
# Lưu trữ dùng list 
# Xử lý bẫy crash  Tại các bước yêu cầu người dùng nhập vị trí (vị trí chèn ở Case 1, vị trí xóa ở Case 3), nếu người dùng vô tình nhập chữ (ví dụ: "abc") thay vì số, việc ép kiểu trực tiếp int(input()) như code cũ sẽ gây ra lỗi và làm sập chương trình
# Biện pháp sử dụng phương thức .isdigit() để kiểm tra chuỗi có hoàn toàn là số hay không trước khi chuyển đổi sang số nguyên

playlist = []

while True:
    print("\n===== MUSIC PLAYLIST MANAGEMENT =====")
    print("1. Thêm bài hát")
    print("2. Xem danh sách phát")
    print("3. Xóa bài hát")
    print("4. Sắp xếp và trích xuất danh sách")
    print("5. Thoát")
    choice = input('Nhập lựa chọn của bạn: ').strip()

    match choice:
        case '1':
            print('\n---- THÊM BÀI HÁT ----')
            print('1. Thêm vào cuối danh sách')
            print('2. Chèn vào vị trí cụ thể')
            sub_choice = input('Nhập lựa chọn của bạn: ').strip()

            song_name = input('Nhập tên bài hát mới: ').strip().title()
            if not song_name:
                print('Tên bài hát không được để trống')
                continue

            if sub_choice == '1':
                playlist.append(song_name)
                print('Thêm bài hát thành công')
                print('Tổng số bài hát: ', len(playlist))

            elif sub_choice == '2':
                pos_raw = input('Nhập vị trí muốn chèn vào: ').strip()
                if not pos_raw.isdigit():
                    print('Vị trí phải là số nguyên')
                    continue
                
                pos = int(pos_raw)
                if pos < 0 or pos > len(playlist):
                    print('Vị trí nằm ngoài phạm vi danh sách')
                    continue
                else:
                    playlist.insert(pos, song_name)
                    print('Chèn bài hát thành công')
                    print('Tổng số bài hát: ', len(playlist))
            else:
                print('Lựa chọn không hợp lệ')

        case '2':
            if not playlist:
                print('Danh sách hiện đang trống')
                continue

            print('\n ==== DANH SÁCH PHÁT ====')
            for index, song in enumerate(playlist, start=1):
                print(f'{index}. {song}')
            
        case '3':
            if not playlist:
                print('Danh sách phát hiện đang trống')
                continue

            print('\n=== XÓA BÀI HÁT ===')
            print('1. Xóa theo tên')
            print('2. Xóa theo vị trí')
            sub_choice = input('Lựa chọn của bạn: ').strip()

            if sub_choice == '1':
                song_name = input('Nhập tên bài hát muốn xóa: ').strip().title()
                for song in playlist:
                    if song == song_name:
                        playlist.remove(song)
                        print(f'Đã xóa bài hát {song_name} khỏi danh sách')
                        break
                else:
                    print('Không tìm thấy bài hát cần xóa')

            elif sub_choice == '2':
                index_raw = input('Nhập vào vị trí cần xóa: ').strip()
                if not index_raw.isdigit():
                    print('Vị trí phải là số nguyên')
                    continue

                index = int(index_raw)
                if index <= 0 or index > len(playlist):
                    print("Vị trí không hợp lệ.")
                    continue
                
                removed_song = playlist.pop(index - 1)
                print(f'Đã xóa bài hát {removed_song}')
            else:
                print('Lựa chọn không hợp lệ')
        
        case '4':
            if not playlist:
                print("Danh sách phát hiện đang trống!")
                continue

            print('\n === SẮP XẾP VÀ TRÍCH XUẤT DANH SÁCH PHÁT ===')
            print('1. Sắp xếp danh sách phát theo bảng chữ cái A - Z')
            print('2. Hiển thị 3 bài hát đầu tiên')
            sub_choice = input('Lựa chọn của bạn: ').strip()

            if sub_choice == '1':
                playlist.sort()
                print('Danh sách sau khi đã sắp xếp: ')
                for index, song in enumerate(playlist, start=1):
                    print(f'{index}. {song}')
            
            elif sub_choice == '2':
                print('3 bài hát đầu tiên: ')
                for song in playlist[:3]:
                    print(song)
            else:
                print('Lựa chọn không hợp lệ')
        
        case '5':
            print('Đang thoát chương trình. Tạm biệt!')
            break
        
        case _:
            print('Lựa chọn không hợp lệ, vui lòng chọn từ 1-5')