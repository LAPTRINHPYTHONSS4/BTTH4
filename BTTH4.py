# Khởi tạo mã số bí ẩn cố định
ma_so_bi_an = 79
so_luot_toi_da = 5
da_trung_thuong = False  # Biến cờ để theo dõi trạng thái trúng thưởng

print("--- CHÀO MỪNG ĐẾN VỚI MINIGAME ĐOÁN SỐ ---")
print(f"Bạn có {so_luot_toi_da} lượt đoán để tìm ra mã số bí ẩn!")

# Quy tắc 1 & 3: Lặp tối đa 5 lần
for luot in range(1, so_luot_toi_da + 1):
    so_doan = int(input(f"\n[Lượt {luot}] Nhập con số bạn đoán: "))
    
    # Kiểm tra xem đoán trúng chưa
    if so_doan == ma_so_bi_an:
        da_trung_thuong = True
        break  # Quy tắc 3: Đoán trúng thì thoát vòng lặp ngay lập tức
    
    # Quy tắc 2: Gợi ý nếu đoán sai
    elif so_doan < ma_so_bi_an:
        print("Gợi ý: Số bạn vừa đoán NHỎ HƠN mã số bí ẩn rồi.")
    else:
        print("Gợi ý: Số bạn vừa đoán LỚN HƠN mã số bí ẩn rồi.")

# Quy tắc 4: Thông báo kết quả cuối cùng
print("\n--- KẾT QUẢ TRÒ CHƠI ---")
if da_trung_thuong:
    print("🎉 Quá đỉnh! Chúc mừng bạn đã đoán trúng và nhận được quà ĐẶC BIỆT!")
else:
    print(f"Rất tiếc bạn đã hết {so_luot_toi_da} lượt. Mã số bí ẩn là {ma_so_bi_an}. Chúc bạn may mắn lần sau nhé!")