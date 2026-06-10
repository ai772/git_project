import pandas as pd
import re

# قراءة الملف
file_path = r"C:\Users\Owner\Desktop\date1.xlsx"
df = pd.read_excel(file_path)

# توحيد أسماء الأعمدة
df.columns = df.columns.str.strip().str.lower()

# تنظيف الاسم
df["name"] = df["name"].astype(str).str.strip().str.title()

# تنظيف الهاتف
def clean_phone(p):
    if pd.isna(p):
        return ""
    p = re.sub(r"\D", "", str(p))
    if p.startswith("7"):
        p = "967" + p
    return p

df["phone"] = df["phone"].apply(clean_phone)

# تنظيف الإيميل
def clean_email(e):
    if pd.isna(e) or str(e).strip() == "":
        return ""
    e = e.strip().lower().replace(" ", "")
    e = e.replace("gmail", "@gmail")
    if "@" not in e:
        return ""
    if "gmail" in e and not e.endswith(".com"):
        e += ".com"
    return e

df["email"] = df["email"].apply(clean_email)

# حذف التكرار (نفس الاسم + نفس الهاتف)
df = df.drop_duplicates(subset=["name", "phone"])

# حفظ الملف النظيف
clean_path = r"C:\Users\Owner\Desktop\data_cleaned.xlsx"
df.to_excel(clean_path, index=False)

print("✅ تم تنظيف البيانات وحفظ الملف بنجاح")
