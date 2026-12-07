###1
#1
#path

#2
#query

#3
#body

#4
#query

#5
#body

###2
#path = https://api.kodkod.dev/students
#query = ?semester=2&limit=5
#parameters = 7/grades

###3
#https://api.x.com/students?city==haifa&limit=10
#https://api.x.com/students/7
#https://api.x.com/students/7/grades?semester=1

###4
#path params = /students/7
#query = ?notify=true
#body = {"name": "Dana Cohen", "age": 25}
# Header Content-Type = על מהת שנדע באיזה פורנט אנחנו מקבלים את הbody

###5
#1
#בעיה שid הוא מזהה ייחודי לאחד והוא לא נועד לסינון לסינון כל האחרים אלא להצביע אלא לשלוף אחד ספציפי וה בפרמטר
# GET /students/7

#2
#בעיה זה לא מזהה ייחודי של אדם אחד אלא זה מסנן של כמהמ אנשים וזה נמצא זquery
# GET /students/city?city=Haifa

#3
# הסיסמא לא אמורה להיות בתוך הquey אלא לבוא בheders 
#GET /login?user=dana

#4
# קודד בכתובת לכן צריך להשאיר ללא רווח הסימון של & ורווח נועד בשביל ל
#GET /search?q=rock

