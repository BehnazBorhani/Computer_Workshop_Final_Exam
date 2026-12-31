try:
    # ایجاد فایل و ذخیره اطلاعات مخاطبان
    with open("contacts.txt", "w", encoding="utf-8") as file:

        file.write("Ali - 09123456789\n")
        file.write("Sara - 09123456780\n")
        file.write("Reza - 09123456781\n")

    print("اطلاعات مخاطبان با موفقیت ذخیره شد.")

    # باز کردن فایل و خواندن تمام خطوط
    with open("contacts.txt", "r", encoding="utf-8") as file:

        contacts = file.readlines()

    # نمایش محتوای فایل
    print("\nلیست مخاطبان:")

    for contact in contacts:
        print(contact.strip())

    # محاسبه تعداد مخاطبان
    print("\nتعداد مخاطبان ثبت شده:", len(contacts))

except FileNotFoundError:
    print("خطا: فایل مورد نظر پیدا نشد.")

except OSError:
    print("خطا در هنگام کار با فایل.")

except Exception as error:
    print("خطای غیرمنتظره:", error)