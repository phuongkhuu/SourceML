import pandas as pd
import matplotlib.pyplot as plt

# ========================
# 1. LOAD DATA
# ========================
file_path = "Cau_2.xlsx" 

df = pd.read_excel(file_path)

column_name = "Theo bạn, điểm tốt nhất của môn học hoặc giảng viên là gì? Ví dụ: Giảng viên giải thích rất rõ, Bài tập thực tế, Nhiều ví dụ minh họa"

# đổi tên cột cho dễ dùng
df = df.rename(columns={column_name: "text"})

# ========================
# 2. KEYWORD DICTIONARY (BƯỚC 3)
# ========================
label_keywords = {
    "phuong_phap_giang_day": [
        "giảng", "giải thích", "dễ hiểu", "khó hiểu",
        "nhanh", "chậm", "ví dụ", "minh họa","trình bày"
    ],
    "noi_dung_mon_hoc": [
        "nội dung", "kiến thức", "chương", "môn học",
        "bài học", "lý thuyết"
    ],
    "danh_gia": [
        "bài tập", "thi", "đề", "quiz",
        "chấm điểm", "điểm"
    ],
    "thai_do_giang_vien": [
        "nhiệt tình", "thân thiện", "hỗ trợ",
        "quan tâm", "giúp đỡ"
    ],
    "tai_lieu": [
        "slide", "tài liệu", "giáo trình",
        "file", "pdf"
    ],
    "co_so_vat_chat": [
        "wifi", "phòng", "máy chiếu",
        "lớp", "cơ sở vật chất"
    ],
    "chuong_trinh_dao_tao": [
        "chương trình",  "lộ trình",
        "môn học nhiều", "phân bổ",        
        "chương trình đào tạo","chương trình học",
        "cấu trúc chương trình","lộ trình",
        "môn học quá nhiều","môn học ít",
        "phân bổ môn","sắp xếp môn","thứ tự môn",
        "nên học trước","nên học sau","khối lượng môn",
        "quá nhiều môn","ít môn",
        "chương trình chưa hợp lý",
        "chương trình chưa phù hợp"
    ],    
    "khong_co_y_kien": [
        "không có ý kiến", "không ý kiến", "tốt", "không có"
    ]
}

# ========================
# 3. RULE-BASED LABELING (BƯỚC 4)
# ========================
def rule_label(text):
    if pd.isna(text):
        return None

    text = str(text).lower()

    # ưu tiên cao nhất
    if "không có ý kiến" in text:
        return "khong_co_y_kien"

    scores = {}

    for label, keywords in label_keywords.items():
        scores[label] = sum(kw in text for kw in keywords)

    best_label = max(scores, key=scores.get)

    if scores[best_label] == 0:
        return None

    return best_label

# áp dụng
df["label"] = df["text"].apply(rule_label)

# ========================
# 4. THỐNG KÊ
# ========================
counts = df["label"].value_counts(dropna=False)

print("\n📊 Thống kê nhãn:")
print(counts)

# ========================
# 5. VẼ BIỂU ĐỒ
# ========================
plt.figure()
counts.plot(kind="bar")
plt.title("Phân bố nhãn phản hồi sinh viên")
plt.xlabel("Label")
plt.ylabel("Số lượng")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

# ========================
# 6. LƯU FILE
# ========================
output_file = "Cau_2_labeled.xlsx"
df.to_excel(output_file, index=False)

print(f"\n✅ Đã lưu file: {output_file}")