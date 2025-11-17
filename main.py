# #N1

# Studentlar={}
# while True:
#     savol=int(input("""
# 1. Student qo'shish
# 2. Studentlarni chiqarish
# 3. Studentni chiqarish
# 4. Studentni o'chirish
# 5. Chiqish
# Buyruqlardan birini tanlang: """))
#     if savol==1:
#         id = input("Studentning idsini kiriting: ").lower()
#         ism = input("Ism kiriting : ").lower()
#         familiya = input("Familiya kiriting : ").lower()
#         guruh = input("Guruh kiriting : ").lower()

#         Studentlar[id] = {
#             "ism": ism,
#             "familiya": familiya,
#             "guruh": guruh
#         }

#         print("Student koshildi +1 : \n")
#         break
# #N2
#     elif savol==2:
#         if len(Studentlar) == 0:
#             print("student yoq\n")
#         else:
#             for said,informatsiya in Studentlar.items():
#                 print(f"id: {said} | ism: {informatsiya['ism']} | familiya: {informatsiya['familiya']} | guruh: {informatsiya['guruh']}")
#             print()
# #N3
#     elif savol==3:
#         id=input("ID kiriting: ")
#         if id in Studentlar:
#             info=Studentlar[id]
#             print(f"Ism: {informatsiya['ism']}, Familiya: {informatsiya['familiya']}, Guruh: {informatsiya['guruh']}\n")
#         else:
#             print("Bunaqa id yo'q!\n")
# #N4
#     elif savol==4:
#         id=input("udalyoni id kirting brat : ")
#         if id in Studentlar:
#             del Studentlar[id]
#             print("student ochirildi\n")
#         else:
#             print("hatto brat lashara \n")
# #N5
#     elif savol==5:
#         print("stop")
#         break

#     else:
#         print("notogri :( \n")