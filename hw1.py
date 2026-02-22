books=[]

while True:
   book = {
        "bookName": input("Enter book name: "),
        "noPages": int(input("Enter number of pages: ")),
        "pDate": input("Enter publish date (yyyy-mm-dd): ")
          }
   books.append(book)
   exit=input("Enter another book? (yes/no) :")
   if exit=="no":
      break
 

search=input("Enter book name to search: ")
found=False
for x in books:
   if x["bookName"]==search:
      print("found")
      print(f"Book Name: {x["bookName"]}")
      print(f"Publish Date: {x["noPages"]}")
      print(f"Book Number of Pages: {x["pDate"]}")
      found=True
      break
if found==False:
   print("the book name not found")