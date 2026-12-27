পাইথনে গাণিতিক বা হিসাব-নিকাশের কাজ করার জন্য Arithmetic Operators (পাটিগণিত অপারেটর) ব্যবহার করা হয়

অপারেটর       নাম (Name)         কাজ(Operation)
+	             Addition         	যোগ করা
-	             Subtraction	      বিয়োগ করা
*	             Multiplication	    গুণ করা
/	             Division	          ভাগ করা (সবসময় Float বা দশমিক দেয়)
//	           Floor Division    	ভাগ করে শুধু পূর্ণসংখ্যা নেওয়া (দশমিক বাদ)
%              Modulus	          ভাগশেষ (Remainder) বের করা
**	           Exponentiation	    পাওয়ার বা সূচক (Power) হিসাব করা


Python-এ কোনো float সংখ্যার সাথে (int বা আরেকটি float-এর সাথে) +, -, *, /, বা % 

যা-ই করা হোক না কেন, ফলাফল সবসময় float-এই আসে।





  
+	             Addition         	যোগ করা
  
দুটি সাধারণ সংখ্যা যোগ করা

# দুটি সংখ্যার যোগফল
apple = 10
orange = 20

total_fruits = apple + orange
print("Total Fruits:", total_fruits)  # Output: 30


mango_price = 40
apple_price = 20

# sum = mango_price + apple_price
# print(f'Total sum = {sum}')

print(f"Total price is: {mango_price + apple_price}")



ইন্টারমিডিয়েট উদাহরণ: ইউজারের কাছ থেকে ইনপুট নিয়ে যোগ করা

ইউজার যখন input() দিয়ে কিছু দেয়, পাইথন সেটাকে টেক্সট (String) হিসেবে ধরে। 
তাই যোগ করার আগে আমাদের সেটাকে int() দিয়ে সংখ্যায় রূপান্তর (Type Cast) করে নিতে হয়।


# ইউজার থেকে ইনপুট নিয়ে যোগ
num1 = int(input("Enter first number: "))   # ধরুন ইনপুট  15
num2 = int(input("Enter second number: "))  # ধরুন ইনপুট  5

result = num1 + num2
print("The result is:", result)  # Output: 20




num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))

result = num1 + num2
print("The result is:", result)

যখন জানা থাকে না ইউজার পূর্ণসংখ্যা (int) দেবে নাকি দশমিক সংখ্যা (float) দেবে, 
তখন ইনপুটকে float() দিয়ে নেওয়াই সবচেয়ে সহজ ও নিরাপদ উপায়—কারণ float() পূর্ণসংখ্যা এবং দশমিক সংখ্যা দুটোই গ্রহণ করতে পারে।



num1 = float(input("Enter first number: "))   # ধরুন 15 বা 15.5
num2 = float(input("Enter second number: "))  # ধরুন 5 বা 5.2

result = num1 + num2
print(f"The result is: {result:g}")

Python-এর f-string-এ {result:g}-এর g মানে হলো general format।

এটি সংখ্যার মান দেখে নিজে থেকেই সবচেয়ে পরিষ্কারভাবে প্রিন্ট করার সিদ্ধান্ত নেয়:

পূর্ণসংখ্যা হলে .0 বাদ দেয়: 10.0 → 10

দশমিক হলে শেষের অপ্রয়োজনীয় শূন্য বাদ দেয়: 5.50 → 5.5

খুব বড় বা খুব ছোট সংখ্যা হলে scientific notation ব্যবহার করে: যেমন 1000000.0 → 1e+06 (ডিফল্টভাবে মোট 6টি significant digit রাখে)।


print(f"{10.0:g}")       # 10
print(f"{5.50:g}")       # 5.5
print(f"{1234567.0:g}")  # 1.23457e+06

ছোট্ট সতর্কতা

g ডিফল্টভাবে ৬টি গুরুত্বপূর্ণ অঙ্ক (significant digits) রাখে—তাই বড় সংখ্যায় (যেমন 1234567.0) সেটি 1.23457e+06 করে দেয়।
বেশি অঙ্ক রাখতে চাইলে :.10g বা :.15g দিতে পারেন, যেমন: print(f"{result:.15g}")।

খাতায় নোট করার এক লাইন:
f-string-এ :g (general format) অপ্রয়োজনীয় .0 ও শেষের শূন্য ছেঁটে দেয়, আর সংখ্যা খুব বড়/ছোট হলে scientific notation-এ দেখায়।


দশমিক বিন্দু (.) বাদে মোট অঙ্ক (significant digits) দেখায়, ডটসহ নয়।

:.3g মানে হলো মোট ৩টি গুরুত্বপূর্ণ অঙ্ক রাখবে, আর :.4g মানে মোট ৪টি গুরুত্বপূর্ণ অঙ্ক রাখবে।


num = 12.3456

print(f"{num:.3g}")  # 12.3   (মোট অঙ্ক ৩টি: 1, 2, 3)
print(f"{num:.4g}")  # 12.35  (মোট অঙ্ক ৪টি: 1, 2, 3, 5 — রাউন্ড হয়ে)


:.3f → দশমিকের পর কয়টি ঘর থাকবে (যেমন 12.3456 → 12.346)।

:.3g → পুরো সংখ্যায় (ডট ও শুরুর শূন্য বাদে) মোট কয়টি গুরুত্বপূর্ণ অঙ্ক থাকবে (যেমন 12.3456 → 12.3)।




try:
    num1 = float(input("Enter first number: "))
    num2 = float(input("Enter second number: "))
    result = num1 + num2
    print(f"The result is: {result:g}")
except ValueError:
    print("Please enter valid numbers only!")

এই কোডটির কাজ হলো ইউজার থেকে দুটি সংখ্যা (পূর্ণসংখ্যা বা দশমিক) নিয়ে যোগ করা এবং 
পরিষ্কারভাবে দেখানো—আর যদি কেউ সংখ্যা না লিখে ভুল কিছু (যেমন abc) দেয়, 
তাহলে লাল এরর দিয়ে প্রোগ্রাম ক্র্যাশ না করে সুন্দর একটি সতর্কবার্তা দেখানো।

try: ব্লক (নিরাপদ চেষ্টা):

num1 = float(input(...)) ও num2 = float(input(...)) — ইনপুট দুটোকে float-এ রূপান্তর করে।

result = num1 + num2 — যোগফল বের করে।

print(f"The result is: {result:g}") — অপ্রয়োজনীয় .0 বা শেষের শূন্য ছেঁটে সাধারণ ফরম্যাটে আউটপুট দেখায়।

except ValueError: ব্লক (এরর ধরা):

float() যখন ইনপুটকে সংখ্যায় বদলাতে পারে না (যেমন "abc" বা ফাঁকা ইনপুট), তখন ValueError তৈরি হয়।

প্রোগ্রাম মাঝপথে বন্ধ না হয়ে সরাসরি except-এ ঢুকে প্রিন্ট করে: Please enter valid numbers only!


সঠিক ইনপুট: 4 আর 6 → result = 10.0 → আউটপুট: The result is: 10

দশমিক ইনপুট: 3.5 আর 2 → result = 5.5 → আউটপুট: The result is: 5.5

ভুল ইনপুট: abc → ValueError → আউটপুট: Please enter valid numbers only!



try:-এর ভেতরে কী এরর উঠতে পারে

except ValueError: এর মধ্যে কোনটা ধরবে আর কোনটা ধরবে না

except ValueError:-এর নিচে (ব্লকের ভেতরে) কোনো এরর উঠলে কী হবে

১. try:-এর ভেতরে কী কী এরর উঠতে পারে?
ValueError: float("abc"), float(""), float("12..3") দিলে উঠে।

KeyboardInterrupt: ইউজার input() চলাকালীন Ctrl+C চাপলে উঠে।

EOFError: ইনপুট স্ট্রিম হঠাৎ শেষ হয়ে গেলে (যেমন Ctrl+D / Ctrl+Z বা পাইপড ইনপুট শেষ হলে) উঠে।

OverflowError: float রূপান্তর বা হিসাবের সীমা ছাড়ালে (খুব বিরল, সাধারণত inf হয়)।

TypeError: সরাসরি float()-এ None বা list পাস করলে উঠে (তবে input() সবসময় str দেয়, তাই এই কোডে সাধারণত ওঠে না)।

নোট: SyntaxError বা IndentationError try:-এর ভেতরে থাকলেও ধরা পড়ে না, কারণ কোড চালানোর আগেই (compile/parse সময়) আটকে যায়।

২. except ValueError: কোনটা ধরবে আর কোনটা ধরবে না?
ধরবে: শুধু ValueError (এবং এর subclass হলে)—যেমন "abc", "", "3,5", "$10"।

ধরবে না:

KeyboardInterrupt (Ctrl+C)

EOFError

ZeroDivisionError (এই কোডে ভাগ নেই, থাকলেও ধরত না)

MemoryError, SystemExit

"inf", "-inf", "nan" (এগুলো এররই না, বৈধ float হিসেবে ঢুকে যায়)

৩. except ValueError:-এর নিচে (print("Please enter valid number only!")-এর জায়গায়) কী এরর উঠতে পারে?

except ব্লক তখনই চলে যখন try:-এর ভেতরে ValueError ঘটে। এই ব্লকের ভেতরে নিজেও এরর উঠতে পারে—কিন্তু নিজের except সেটাকে ধরবে না (প্রোগ্রাম ক্র্যাশ করবে):

নিজের ব্লকের ভেতরে যেসব এরর উঠতে পারে:

NameError: ভুল ভেরিয়েবল নাম লিখলে (যেমন print(msg) যেখানে msg নেই)।

TypeError: যেমন print("err" + 1) বা ভুল ফরম্যাটিং দিলে।

UnicodeEncodeError / OSError: টার্মিনাল/আউটপুট স্ট্রিমে লেখা না গেলে (খুব বিরল)।

KeyboardInterrupt / SystemExit: প্রিন্ট/আউটপুট চলাকালীন ইন্টারাপ্ট হলে।

ভুল ধারণা পরিষ্কার করা: except ValueError:-এর নিচে print(...) চলার সময় যদি কোনো NameError বা TypeError হয়, 
তাহলে এই except ValueError: সেটাকে ধরবে না—কারণ except শুধু try: ব্লকের এরর ধরে, নিজের ভেতরের এরর নয়।


নোট করার এক লাইন
try:-এর ভেতরে ValueError উঠলেই except ValueError: ধরে (KeyboardInterrupt/EOFError ধরে না); আর except-এর ভেতরে নিজেই এরর উঠলে সেটা আর ধরা পড়ে না।



num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))

result = num1 + num2
if result.is_integer():
    print("The result is:", int(result))
else:
    print("The result is:", result)

এই কোডটির কাজ হলো ইউজার থেকে দুটি সংখ্যা (পূর্ণসংখ্যা বা দশমিক—যেকোনোটি) নিয়ে যোগ করা, এবং
যোগফল পূর্ণসংখ্যা হলে .0 বাদ দিয়ে পূর্ণসংখ্যা হিসেবে প্রিন্ট করা; আর দশমিক থাকলে যেমন আছে তেমনই প্রিন্ট করা।


num1 = float(input(...)) ও num2 = float(input(...)) — ইনপুট স্ট্রিংকে float-এ রূপান্তর করে (যেমন 3 → 3.0, 2.5 → 2.5)।

result = num1 + num2 — দুটো যোগ করে result-এ রাখে।

if result.is_integer(): — result-এর দশমিকের পর কি শুধু 0 আছে?

থাকলে (True): int(result) দিয়ে পূর্ণসংখ্যা বানিয়ে প্রিন্ট করে।

না থাকলে (False): else অংশে গিয়ে দশমিকসহ result প্রিন্ট করে।


উদাহরণ আউটপুট:

ইনপুট: 5 এবং 5 → result = 10.0 → is_integer() সত্য → The result is: 10

ইনপুট: 3.5 এবং 2 → result = 5.5 → is_integer() মিথ্যা → The result is: 5.5

ইনপুট: 2.5 এবং 2.5 → result = 5.0 → is_integer() সত্য → The result is: 5


ছোট্ট সতর্কতা;

ইউজার সংখ্যা না লিখে "abc" দিলে float()-এ ValueError আসবে।

খুব বড় দশমিক সংখ্যায় floating-point precision-এর কারণে মাঝে মাঝে হিসাব সূক্ষ্মভাবে বদলাতে পারে (আর্থিক বা নিখুঁত হিসাবের জন্য Decimal নিরাপদ)।

নোট করার এক লাইন:

float() দিয়ে ইনপুট নিয়ে যোগ করার পর result.is_integer() সত্য হলে .0 ছেঁটে পূর্ণসংখ্যা দেখায়, নইলে দশমিকসহ দেখায়।






স্ট্রিং বা টেক্সট জোড়া দেওয়া (String Concatenation)

প্রোগ্রামিংয়ের ভাষায়, যখন দুটি টেক্সটের মাঝে + , পাইথন তখন অংক না করে টেক্সট দুটিকে আঠার মতো একসাথে জোড়া লাগিয়ে দেবে। একে বলা হয় Concatenation।

first_name = "Mohammad"
last_name = "Abdullah"

# মাঝখানে একটি স্পেস " " সহ দুটি নাম জোড়া দেওয়া হচ্ছে
full_name = first_name + " " + last_name
print("Full Name:", full_name)  # Output: Mohammad Abdullah


first_name = "Mohammad"
last_name = "Abdullah"

print(f"Full-Name: {first_name} {last_name}")
# Output: Full-Name: Mohammad Abdullah        ## Right way


first_name = 'Mohammad'
last_name = "Abdullah"

print(f"Full-Name: {first_name + " " + last_name}")



first_name = "Mohammad"

full_Name = first_name += "Abdullah"

print(full_Name)


আগে first_name আপডেট করে তারপর full_name-এ নিতে চাইলে:

first_name = "Mohammad"
last_name = "Abdullah"

first_name += " " + last_name
full_name = first_name
print(full_name)  # Mohammad Abdullah


Python 3.8+-এ walrus operator (:=) দিয়ে এক লাইনে চাইলে (যদিও পঠনযোগ্যতার জন্য আলাদা লাইনই ভালো):

first_name = "Mohammad"
full_name = (first_name := first_name + " Abdullah")
print(full_name)  # Mohammad Abdullah

(খেয়াল করুন: কোডে last_name = "Abdullah" থাকলেও +=-এর পর "Abdullah" হার্ডকোড করা ছিল—মাঝখানে স্পেসও ছিল না।)



first_name = "Mohammad"
last_name = "Abdullah"

print("Full-Name:", first_name, last_name)
# Output: Full-Name: Mohammad Abdullah


first_name = "Mohammad"
last_name = "Abdullah"

full_name = " ".join([first_name, last_name])
print(f"Full-Name: {full_name}")
# Output: Full-Name: Mohammad Abdullah


.join() দিয়েও স্ট্রিং জোড়া লাগানো (str concatenation) যায়, বিশেষ করে যখন কাছে একাধিক স্ট্রিং বা একটি লিস্ট/টাপল থাকে এবং
তাদের মাঝে নির্দিষ্ট separator (যেমন স্পেস " ", কমা ", ", হাইফেন "-", বা খালি স্ট্রিং "") বসাতে

কীভাবে স্ট্রিং concat-এ .join() কাজ করে?

first_name = "Mohammad"
last_name = "Abdullah"

# দুটি অংশ স্পেস দিয়ে জোড়া
full_name = " ".join([first_name, last_name])
print(full_name)  # Mohammad Abdullah


# কোনো কিছু না দিয়ে সরাসরি জোড়া
joined_no_space = "".join([first_name, last_name])
print(joined_no_space)  # MohammadAbdullah


# কমা ও স্পেস দিয়ে জোড়া
parts = ["Dhaka", "Rangpur", "Sylhet"]
print(", ".join(parts))  # Dhaka, Rangpur, Sylhet


কখন .join() ব্যবহার, আর কখন + বা f-string ভালো?

.join() কখন সবচেয়ে ভালো:

লিস্ট বা টাপলের ভেতরে অনেকগুলো স্ট্রিং একসাথে জোড়া লাগাতে চাইলে।

লুপের ভেতর অনেক স্ট্রিং জমা করে শেষে একসাথে জোড়া লাগাতে চাইলে (+ বারবার করার চেয়ে এটি বেশি পরিষ্কার ও দ্রুত)।

f-string বা + কখন সহজ:

শুধু ২–৩টি ভেরিয়েবল বা লেখা সাজাতে চাইলে (f"{first_name} {last_name}") সাধারণত f-string পড়তে বেশি সহজ লাগে।





দুটি লিস্ট (List) জোড়া দেওয়া

পাইথনে প্লাস (+) চিহ্ন দিয়ে দুটি আলাদা তালিকাকে বা লিস্টকে জোড়া লাগিয়ে একটি বড় লিস্ট বানিয়ে ফেলা যায়।

bangladesh_cities = ["Dhaka", "Sylhet"]
india_cities = ["Kolkata", "Mumbai"]

# দুটি লিস্ট জোড়া দেওয়া হচ্ছে
all_cities = bangladesh_cities + india_cities
print(all_cities)  
# Output: ['Dhaka', 'Sylhet', 'Kolkata', 'Mumbai']


frontend_langs = ["HTML", "CSS", "JavaScript"]
backend_langs = ["Python", "C++"]

# দুটি লিস্ট জোড়া লাগিয়ে নতুন লিস্ট তৈরি
all_langs = frontend_langs + backend_langs
print(all_langs)
# Output: ['HTML', 'CSS', 'JavaScript', 'Python', 'C++']



fruits = ["Mango", "Banana"]
vegetables = ["Potato", "Tomato"]
drinks = ["Water", "Tea"]

# একসাথে একাধিক লিস্ট জোড়া লাগানো
shopping_list = fruits + vegetables + drinks
print(shopping_list)
# Output: ['Mango', 'Banana', 'Potato', 'Tomato', 'Water', 'Tea']



Python-এ + অপারেটর স্ট্রিং (str) এবং লিস্ট (list)—উভয়কেই জোড়া লাগাতে (concatenate) ব্যবহৃত হয়,
তবে শর্ত হলো উভয় পাশের ডেটা টাইপ এক হতে হবে (str + str অথবা list + list)।

first = "Mohammad"
last = "Abdullah"
full = first + " " + last
print(full)  # Mohammad Abdullah


a = [1, 2]
b = [3, 4]
c = a + b
print(c)  # [1, 2, 3, 4] 




⚠️ একটি সাধারণ ভুল

কখনোই একটি সংখ্যার সাথে একটি টেক্সট সরাসরি যোগ করা যায় না। যেমন: 5 + "Apple" দিলে পাইথন TypeError এরর দেখাবে।

যদি কখনো এমন করার প্রয়োজন হয়, তবে সংখ্যাটিকেও স্ট্রিং বানিয়ে নিতে হবে: str(5) + " Apple" ➔ আউটপুট আসবে: "5 Apple"।

কম্পিউটার বা পাইথনের কাছে সব সংখ্যা এক রকম নয়। পাইথন সংখ্যাকে প্রধানত দুই ভাগে ভাগ করে দেখে:

পূর্ণসংখ্যা (Integer): যেগুলোর সাথে কোনো দশমিক বিন্দু (.) থাকে না। যেমন: ১০, ৫, ১০০, -৫ ইত্যাদি। পাইথনের ভাষায় এদেরকে সংক্ষেপে বলা হয় int।

দশমিক সংখ্যা (Float): যেগুলোর সাথে দশমিক বিন্দু থাকে। যেমন: ১০.৫, ২.৭৫, ০.৫ ইত্যাদি। পাইথনের ভাষায় এদেরকে বলা হয় float।


fruit = "2"
num = 5

print(fruit * num)  # ✅ Output: 22222

# নিচেরগুলো সরাসরি চালালে ❌ TypeError আসবে:
# print(fruit + num)
# print(fruit - num)
# print(fruit / num)
# print(fruit % num)



গাণিতিক কাজ করতে চাইলে?
"2"-কে আগে int(fruit) দিয়ে সংখ্যা 2 বানিয়ে নিতে হবে:

fruit = int("2")
num = 5

print(fruit + num)  # 7
print(fruit - num)  # -3
print(fruit * num)  # 10
print(fruit / num)  # 0.4
print(fruit % num)  # 2




এটির ক্ষেত্রেও নিয়ম একদম একই—fruit = "Aplle" (একটি str) এবং num = 5 (একটি int)-এর মাঝে সরাসরি +, -, /, % কোনোটিই করা যাবে না; শুধু * কাজ করবে।


int ও float-এর পার্থক্য এবং সংখ্যা + স্ট্রিং সরাসরি যোগ করলে TypeError হওয়া) ঠিক রেখে নিচে ভুল (❌) এবং সঠিক (✅) উদাহরণ

পূর্ণসংখ্যা (int) + স্ট্রিং (str)

ভুল (❌):

count = 5
item = "Apple"

# int-এর সাথে সরাসরি str যোগ করা যায় না -> TypeError দেবে
print(count + " " + item)



সঠিক (✅):

count = 5
item = "Apple"

# str(5) দিয়ে সংখ্যাকে স্ট্রিং বানিয়ে নেওয়া হলো
print(str(count) + " " + item)
# Output: 5 Apple




দশমিক সংখ্যা (float) + স্ট্রিং (str)

ভুল (❌):

price = 10.5
currency = "BDT"

# float-এর সাথেও সরাসরি str যোগ করা যায় না -> TypeError দেবে
print(price + " " + currency)



সঠিক (✅):

price = 10.5
currency = "BDT"

# str(10.5) দিয়ে দশমিক সংখ্যাকে স্ট্রিং বানিয়ে নেওয়া হলো
print(str(price) + " " + currency)
# Output: 10.5 BDT




name = "Abdullah"

# স্ট্রিং + স্ট্রিং কাজ করে:
print(name + " Aziz")   # Output: Abdullah Aziz

# স্ট্রিং * পূর্ণসংখ্যা (int) কাজ করে (রিপিট হয়):
print(name * 3)         # Output: AbdullahAbdullahAbdullah

# নিচের সবগুলোই ❌ TypeError দেবে:
# print(name + 5)
# print(name - 5)
# print(name * 2.5)
# print(name / 5)
# print(name % 5)


স্ট্রিংয়ের ভেতরে সংখ্যা থাকলে (যেমন "20") কী করবেন?
স্ট্রিংয়ের ভেতর সংখ্যা থাকলেও সরাসরি গাণিতিক কাজ করা যায় না; আগে int() বা float() দিয়ে সংখ্যায় বদলে নিতে হবে:


s = "20"
num = int(s)

print(num + 5)   # 25
print(num - 5)   # 15
print(num * 5)   # 100
print(num / 5)   # 4.0
print(num % 3)   # 2

এক কথায়: কোনো সংখ্যার সাথে স্ট্রিংয়ের -, /, % বা + চলে না—শুধু পূর্ণসংখ্যা (int) দিয়ে * করলে স্ট্রিংটি রিপিট হয়, 
আর আরেকটি স্ট্রিংয়ের সাথে + করলে জোড়া লাগে।



দুটি দশমিক সংখ্যা (Float) যোগ করা

rice_price = 65.50     # এটি একটি Float (দশমিক সংখ্যা)
oil_price = 120.25     # এটিও একটি Float (দশমিক সংখ্যা)

total_bill = rice_price + oil_price
print(total_bill)      # আউটপুট: 185.75 (একটি দশমিক সংখ্যা)




একটি পূর্ণসংখ্যা ও একটি দশমিক সংখ্যা যোগ

যদি একটি পূর্ণসংখ্যার সাথে একটি দশমিক সংখ্যা যোগ করা হয়, পাইথন নিজে থেকেই বুঝে নেয় যে আউটপুটটি দশমিকের হওয়া উচিত।

shirt_price = 500      # এটি একটি Integer (পূর্ণসংখ্যা)
vat = 25.50            # এটি একটি Float (দশমিক সংখ্যা)

total_cost = shirt_price + vat
print(total_cost)      # আউটপুট: 525.5 (পাইথন উত্তরটি দশমিক বা Float বানিয়ে দিয়েছে)

পাইথনে দশমিক ছাড়া সংখ্যা (int) এবং দশমিক ওয়ালা সংখ্যা (float) 
সব ধরনের সংখ্যাই এই + চিহ্ন দিয়ে সরাসরি যোগ করা যাবে। পাইথন নিজে থেকেই হিসাব ঠিক রাখবে।





-	      Subtraction	      বিয়োগ করা

যোগের মতোই বিয়োগ অপারেটরটিও খুব সহজ, তবে ঋণাত্মক (Negative) সংখ্যা এবং দশমিকের ক্ষেত্রে পাইথন কীভাবে কাজ করে, তা জানা জরুরি।

দুটি সাধারণ সংখ্যা বিয়োগ করা

total_money = 500  
cost = 120         

remaining_money = total_money - cost
print("Remaining Money:", remaining_money)  # Output: 380



দশমিক সংখ্যা (Float) বিয়োগ করা

পাইথন পূর্ণসংখ্যা ও দশমিক সংখ্যার মধ্যে বিয়োগফল নিখুঁতভাবে হিসাব করতে পারে।

weight_before = 75.5  # আগের ওজন (Float)
weight_lost = 3.2     # কমে যাওয়া ওজন (Float)

current_weight = weight_before - weight_lost
print("Current Weight:", current_weight)  # Output: 72.3



ঋণাত্মক বা মাইনাস (Negative) আউটপুট
ছোট সংখ্যা থেকে বড় সংখ্যা বিয়োগ করলে পাইথন নিজে থেকেই উত্তরটি মাইনাস বা ঋণাত্মক চিহ্নে রূপান্তর করে দেয়।

bank_balance = 200
withdraw_amount = 500

# ২০০ টাকা থেকে ৫০০ টাকা বিয়োগ করলে উত্তর মাইনাসে আসবে
new_balance = bank_balance - withdraw_amount
print("New Balance:", new_balance)  # Output: -300


মাইনাসে মাইনাসে প্লাস (Negative Numbers)
গণিতের নিয়ম অনুযায়ী, যদি কোনো ঋণাত্মক সংখ্যা বিয়োগ করা হয়, তবে মাইনাসে মাইনাসে সেটি প্লাস বা যোগ হয়ে যায়। 
পাইথন এই ব্যাকরণ নিখুঁতভাবে মেনে চলে।

temperature = 5
drop = -3  # ঋণাত্মক সংখ্যা

# ৫ - (-৩) = ৫ + ৩ = ৮
final_temp = temperature - drop
print("Final Temperature:", final_temp)  # Output: 8



#  জমানো টাকা (পজিটিভ)
current_balance = 1000  

# লোন বা ঋণ (নেগেটিভ সংখ্যা)
loan = -300             

# ব্যাংক  অ্যাকাউন্ট থেকে লอนটি 'বিয়োগ' বা বাতিল করে দিল
# অর্থাৎ: ১০০০ - (-৩০০)
new_balance = current_balance - loan

print("New Balance:", new_balance)  # Output: 1300





পূর্ণসংখ্যা (Integer) থেকে দশমিক সংখ্যা (Float) বিয়োগ

পাইথনে যখন একটি int থেকে একটি float বিয়োগ করা হয়, পাইথন খুব বুদ্ধিমত্তার সাথে 
ফলাফলটিকে সবসময় একটি float বা দশমিক সংখ্যায় রূপান্তর করে দেয়, যাতে দশমিকের পরের কোনো মান হারিয়ে না যায়।

# ১. একটি পূর্ণসংখ্যা বা Integer (দশমিক ছাড়া)
number_int = 20  

# ২. একটি দশমিক সংখ্যা বা Float (দশমিক সহ)
number_float = 5.5  

# ৩. int থেকে float বিয়োগ করা হচ্ছে (২০ - ৫.৫)
result = number_int - number_float

# ৪. ফলাফল প্রিন্ট করা
print("বিয়োগফল:", result)          # Output: 14.5
print("ফলাফলের টাইপ:", type(result)) # Output: <class 'float'>


১. number_int = 20: পাইথন মেমোরিতে একটি পূর্ণসংখ্যা জমা রাখল।

২. number_float = 5.5: পাইথন মেমোরিতে একটি দশমিক সংখ্যা জমা রাখল।

৩. result = number_int - number_float: এখানে পাইথন একটি বিশেষ নিয়ম খাটিয়েছে,

যাকে অ্যাডভান্সড ভাষায় বলে Implicit Type Conversion (স্বয়ংক্রিয় ডেটা টাইপ পরিবর্তন)।


পাইথন দেখে যে, ২০ এর সাথে কোনো দশমিক নেই, কিন্তু ৫.৫ এর সাথে দশমিক আছে।

নিখুঁত হিসাবের জন্য পাইথন মনে মনে ২০-কে ২০.০ বানিয়ে নেয় (অর্থাৎ int-কে float বানিয়ে নেয়)।

এরপর সে সাধারণ বিয়োগ করে: 20.0 - 5.5 = 14.5।

৪. type(result): এটি দিয়ে যখন পরীক্ষা করা হল, পাইথন পরিষ্কার জানিয়ে দিল যে উত্তরটি কোনো int নয়, এটি একটি float।

সহজ কথা: পাইথনে int এবং float-এর মধ্যে যোগ বা বিয়োগ যা-ই করা হক, বড় এবং নিখুঁত ডেটা টাইপ হিসেবে আউটপুট সবসময় float-ই আসবে।



⚠️ একটি সাধারণ ভুল

যোগ অপারেটর (+) দিয়ে যেমন দুটি টেক্সট বা স্ট্রিং জোড়া দেওয়া যায় ("Hello" + "World"), 

বিয়োগ অপারেটর (-) দিয়ে কিন্তু টেক্সট বিয়োগ করা যায় না।


যেমন: "HelloWorld" - "World" লিখলে পাইথন TypeError এরর দেখাবে। 

স্ট্রিং থেকে কোনো অংশ বাদ দেওয়ার জন্য অন্য মেথড (যেমন .replace()) ব্যবহার করতে হয়, সরাসরি মাইনাস চিহ্ন কাজ করবে না।




*	 Multiplication	    গুণ করা

পাইথনে গুণ চিহ্ন হিসেবে কিবোর্ডের এস্টারিস্ক (*) চিহ্নটি ব্যবহার করা হয়। সংখ্যার গুণের পাশাপাশি পাইথনে এই * অপারেটরের আরও কিছু জাদুকরী ব্যবহার আছে।

দুটি সাধারণ সংখ্যা গুণ করা
price = 150    
quantity = 3  

total_cost = price * quantity
print("Total Cost:", total_cost)  # Output: 450



int এবং float গুণ করা

যোগ-বিয়োগের মতোই, যদি একটি পূর্ণসংখ্যার সাথে একটি দশমিক সংখ্যা গুণ করা হয়, 
পাইথন আউটপুটটি নিখুঁত রাখার জন্য সেটিকে float বানিয়ে দেবে।

per_kg_rice = 65.50  # চালের কেজি (Float)
kg_needed = 4        # ৪ কেজি(Integer)

total_bill = per_kg_rice * kg_needed
print("Total Bill:", total_bill)  # Output: 262.0 (ফলাফলটি একটি float)




স্ট্রিং বা টেক্সট গুণ করা (String Replication)

এটি পাইথনের একটি চমৎকার ফিচার। যদি কোনো টেক্সট বা স্ট্রিংকে একটি সংখ্যা দিয়ে গুণ করা হয়,

পাইথন সেই টেক্সটটিকে ততবার ডুপ্লিকেট বা রিপিট করে দেয়!

text = "Bangla! "

# টেক্সটটিকে ৩ দিয়ে গুণ করা হচ্ছে
result = text * 3
print(result)  # Output: Bangla! Bangla! Bangla!



লিস্ট (List) গুণ করা

স্ট্রিংয়ের মতোই,  যদি কোনো পাইথন লিস্টকে একটি সংখ্যা দিয়ে গুণ করা হয়, 

তবে লিস্টের ভেতরের উপাদানগুলো ততবার রিপিট হয়ে একটি বড় লিস্ট তৈরি করে।

my_list = [1, 2, 3]

# লিস্টকে ২ দিয়ে গুণ করা হচ্ছে
new_list = my_list * 2
print(new_list)  # Output: [1, 2, 3, 1, 2, 3]


⚠️ একটি সাধারণ ভুল

দুটি টেক্সট বা স্ট্রিং কখনোই একে অপরের সাথে গুণ করা যাবে না। যেমন: "Hello" * "World" 

লিখলে পাইথন TypeError দেখাবে। গুণ করার জন্য একপাশে অবশ্যই একটি পূর্ণসংখ্যা (Integer) থাকতে হবে।







/	   Division	    ভাগ করা-

পাইথনে যখনই সাধারণ ভাগ চিহ্ন (/) ব্যবহার করা হবে, দুটি সংখ্যা পূর্ণসংখ্যা (Integer) হওয়া সত্ত্বেও পাইথন আউটপুট সবসময় দশমিক সংখ্যা বা Float-এ দেবে।

Python 3-এ দুটি int সংখ্যাকে সাধারণ ভাগ (/) করলে ফলাফল সবসময় float আসে—এমনকি ভাগফল মিলে গেলেও (10 / 5 দিলে 2.0 আসবে, 2 নয়)।



total_chocolates = 10   # int
people = 5             # int

result = total_chocolates / people  # সাধারণ ভাগ (true division) -> 2.0 (float)
print(result)          # আউটপুট: 2.0
print(type(result))    # আউটপুট: <class 'float'>





দুটি পূর্ণসংখ্যা ভাগ করা

total_chocolates = 10
people = 5

# ১০ কে ৫ দিয়ে ভাগ করা হচ্ছে
share = total_chocolates / people
print("একেকজন পাবে:", share)          # Output: 2.0 (শুধু 2 কিন্তু আসেনি!)
print("ফলাফলের টাইপ:", type(share)) # Output: <class 'float'>



যখন ভাগশেষ বা দশমিকের মান থাকে
যেসব ভাগে সরাসরি মিলে যায় না, সেগুলোর দশমিকের পরের নিখুঁত মান পাইথন বের করে দেয়।

total_money = 15
friends = 4

# ১৫ টাকা ৪ জনের মধ্যে ভাগ করলে
each_gets = total_money / friends
print("সবাই পাবে:", each_gets)  # Output: 3.75



ঋণাত্মক (Negative) সংখ্যার ভাগ
ঋণাত্মক সংখ্যাকে ভাগ করলেও পাইথন দশমিকের নিয়ম ঠিক রাখে এবং উত্তর মাইনাস চিহ্নে দেয়।

temperature = -10
days = 4

average = temperature / days

print("গড় তাপমাত্রা:", average)  # Output: -2.5

⚠️ পাইথনে ভাগের ১টি মহাসত্য এবং ১টি মারাত্মক ভুল (যা জানা বাধ্যতামূলক):

ক) মহাসত্য (The Floating Rule):

পাইথনে যদি ৪ / ২ করা হয়, উত্তর আসবে 2.0। আবার যদি ১০০ / ১ করেন, উত্তর আসবে 100.0। 
অর্থাৎ, ভাগ মিলুক আর না মিলুক, সাধারণ ভাগ অপারেটর (/) ব্যবহার করলে পাইথন চোখ বন্ধ করে উত্তর float-এই দেবে।

খ) মারাত্মক ভুল (ZeroDivisionError):

গণিতের নিয়ম অনুযায়ী কখনোই কোনো সংখ্যাকে 0 (শূন্য) দিয়ে ভাগ করা যাবে না। 
পাইথনে এটি করলে কোড সাথে সাথে ক্র্যাশ করবে এবং একটি এরর দেখাবে।

# এটি করলে পাইথন এরর দেবে
print(10 / 0)  # ZeroDivisionError: division by zero

যদি  ভাগ করার পর দশমিকের পরের অংশটুকু একদম বাদ দিয়ে শুধু পূর্ণসংখ্যাটি (যেমন: 3.75 এর জায়গায় শুধু 3) নিতে
সেটির জন্যই তৈরি করা হয়েছে Floor Division (//) বা ফ্লোর ভাগ অপারেটর। 
এর কাজই হলো ভাগ করার পর দশমিকের পরের অংশটুকু জোর করে কেটে ফেলে দেওয়া এবং শুধু পূর্ণসংখ্যাটি (Integer) ফেরত দেওয়া।

# ১৫ টাকা ৪ জনের মধ্যে ভাগ করার উদাহরণ
total_money = 15
friends = 4

# ১. সাধারণ ভাগ (/) -> এটি দশমিকসহ পুরো মান দেবে
normal_division = total_money / friends
print("সাধারণ ভাগ (/) এর আউটপুট  :", normal_division)   # Output: 3.75

# ২. ফ্লোর ভাগ (//) -> এটি দশমিকের পরের অংশ বাদ দিয়ে দেবে
floor_division = total_money / friends
print("ফ্লোর ভাগ (//) এর আউটপুট :", floor_division)    # Output: 3

প্রোগ্রামিংয়ের ভাষায় Floor শব্দটির অর্থ হলো "মেঝে" বা নিচের দিকে নামা। পাইথন যখন ১৫ // ৪ হিসাব করে, তখন ব্যাকএন্ডে দুটি কাজ হয়:
১. সে প্রথমে সাধারণ ভাগ করে মান পায়: 3.75।

২. এরপর সে দেখে অপারেটরটি হলো //। তাই সে গ্রাফ বা স্কেলের নিচের দিকের পূর্ণসংখ্যায় নেমে আসে।

3.75 এর ঠিক নিচের পূর্ণসংখ্যাটি হলো 3। পাইথন দশমিকের পরের .75 অংশটুকু একদম ডিলিট করে দেয়


কাছে ১১টি চকলেট আছে। ৩ জন বাচ্চাকে সমান ভাগে দিতে চাইলে, কিন্তু চকলেট ভেঙে টুকরো ্করা যাবে না (আস্ত দিতে হবে)।

chocolates = 11
kids = 3

# প্রত্যেকে আস্ত চকলেট কয়টি করে পাবে?
each_kid_gets = chocolates // kids
print("একেকজন আস্ত পাবে:", each_kid_gets)  # Output: 3 (কারণ ৩ * ৩ = ৯, বাকি ২টা আস্ত দেওয়া যাবে না)

১১টি চকলেটের মধ্যে ৩ জন বাচ্চাকে ৩টি করে মোট ৯টি চকলেট দেওয়ার পর, বাকি ২টি চকলেট কিন্তু হাওয়া হয়ে যায়নি।

কোডিংয়ের ভাষায় এই যে বাকি রয়ে যাওয়া অংশ, একে বলা হয় ভাগশেষ বা অবশিষ্ট (Remainder)।

কোডে ফ্লোর ভাগ (//) ব্যবহার করায় পাইথন শুধু আস্ত চকলেটের সংখ্যা (৩) দেখিয়েছে, বাকি ২টির হিসাব সে ওই লাইনে দেয়নি।

এই বাকি ২টি চকলেট কোথায় গেল বা কতটি বাকি রইলো, তা পাইথনে খুঁজে বের করার জন্য 

আরেকটি বিশেষ অপারেটর আছে। তার নাম Modulus Operator এবং এর চিহ্নটি হলো পার্সেন্টেজ বা শতকরা চিহ্ন %।

chocolates = 11
kids = 3

# ১. প্রত্যেকে আস্ত চকলেট কয়টি করে পাবে (ফ্লোর ভাগ)
each_kid_gets = chocolates // kids
print("একেকজন আস্ত পাবে:", each_kid_gets)  # Output: 3

# ২. বাচ্চাদের দেওয়ার পর কয়টি চকলেট বাকি বা অবশিষ্ট থাকবে (Modulus)
left_over = chocolates % kids
print("চকলেট বাকি থাকবে :", left_over)       # Output: 2 ( খোঁজা সেই ২ এখানে!)




//	Floor Division  ভাগ করে শুধু পূর্ণসংখ্যা নেওয়া (দশমিক বাদ)

পাইথনে // অপারেটরের কাজ হলো দুটি সংখ্যাকে ভাগ করার পর দশমিকের পরের অংশটুকু চোখ বন্ধ করে কেটে ফেলে দেওয়া এবং
শুধু আগের পূর্ণসংখ্যাটি (Integer) ফেরত দেওয়া।  এটি কখনো রাউন্ড বা আসন্ন মান (যেমন: 3.75 কে 4 বানানো) হিসাব করে না, 
এটি সরাসরি মানটিকে নিচের দিকে নামিয়ে দেয়।

সাধারণ সংখ্যার ক্ষেত্রে (Integer Input)

# দুটি সংখ্যা নিচ্ছি
number1 = 17
number2 = 5

# সাধারণ ভাগ (/) বনাম ফ্লোর ভাগ (//)
normal_res = number1 / number2
floor_res = number1 // number2

print("সাধারণ ভাগ (/) এর উত্তর :", normal_res)  # Output: 3.4
print("ফ্লোর ভাগ (//) এর উত্তর:", floor_res)   # Output: 3 (দশমিকের .4 বাদ দেওয়া হয়েছে)



দশমিক সংখ্যার ক্ষেত্রে (Float Input)

যদি কোনো দশমিক সংখ্যা বা Float-কে ফ্লোর ভাগ করা হয়, তবে পাইথন দশমিকের পরের অংশ ঠিকই বাদ দেবে,

কিন্তু ডেটা টাইপটি বজায় রাখার জন্য উত্তরের শেষে একটি .0 বসিয়ে দেবে।

# একটি দশমিক সংখ্যাকে ৩ দিয়ে ফ্লোর ভাগ ি
total_length = 10.5

result = total_length // 3
print("দশমিক সংখ্যার ফ্লোর ভাগ:", result)  # Output: 3.0 (3.5 হওয়ার কথা ছিল, .5 বাদ গিয়েছে)
print("ফলাফলের ডেটা টাইপ     :", type(result))  # Output: <class 'float'>


ঋণাত্মক (Negative) সংখ্যার ম্যাজিক
ইন্টারভিউ বা অ্যাডভান্সড কোডিংয়ে এই প্রশ্নটি খুব বেশি করা হয়। ধনাত্মক সংখ্যার বেলা এটি শুধু দশমিক কেটে ফেলে দেয়,
কিন্তু ঋণাত্মক (Negative) সংখ্যার ক্ষেত্রে এটি সংখ্যার মানকে আরও কমিয়ে নিচের পূর্ণসংখ্যায় নিয়ে যায়।

# ঋণাত্মক সংখ্যার উদাহরণ
print(-7 / 4)   # সাধারণ ভাগে উত্তর আসে: -1.75
print(-7 // 4)  # ফ্লোর ভাগে উত্তর আসবে: -2

কেন -২ হলো?
কারণ সংখ্যা লাইনে (Number Line) -১.৭৫ এর চেয়ে ছোট বা নিচের দিকের পূর্ণসংখ্যাটি হলো -২ (ঋণাত্মক সংখ্যা যত বড় হয়, তার মান তত কম হয়)। 

যেহেতু এর নাম Floor (মেঝে), তাই এটি সবসময় নিচের দিকে নেমে যায়।


🛠️ রিয়েল লাইফ প্রজেক্টে // এর ব্যবহার:
একটি অ্যাপ বানানো হসছে যেখানে সেকেন্ডকে মিনিটে রূপান্তর করতে হবে।

total_seconds = 135

# কত মিনিট (পূর্ণসংখ্যায়)?
minutes = total_seconds // 60
# কত সেকেন্ড বাকি রইলো? (Modulus)
seconds = total_seconds % 60

print(f"{minutes} মিনিট {seconds} সেকেন্ড")  # Output: 2 মিনিট 15 সেকেন্ড 




%    Modulus	          ভাগশেষ

পাইথনে ভাগশেষ বের করার অপারেটর বা Modulus Operator (%) খুবই পাওয়ারফুল একটি অপারেটর।

সাধারণ মানুষ এটিকে পার্সেন্টেজ বা শতকরা চিহ্ন হিসেবে চিনলেও,

প্রোগ্রামিংয়ের ভাষায় এর একমাত্র কাজ হলো—দুটি সংখ্যা ভাগ করার পর নিচে যে ভাগশেষ বা অবশিষ্ট (Remainder) থাকে, শুধু সেটুকুকে খুঁজে বের করা।

সাধারণ সংখ্যার ভাগশেষ বের করা

# ১৪ কে ৪ দিয়ে ভাগ করলে কত অবশিষ্ট থাকে?
dividend = 14
divisor = 4

remainder = dividend % divisor
print("ভাগশেষ বা অবশিষ্ট হলো:", remainder)  # Output: 2



যদি কোনো ভাগশেষ না থাকে (পুরোপুরি মিলে যায়)

যখন একটি সংখ্যা আরেকটি সংখ্যা দ্বারা পুরোপুরি বিভাজ্য হয়, তখন কোনো ভাগশেষ থাকে না। অর্থাৎ আউটপুট আসে 0 (শূন্য)।

# ১৫ কে ৫ দিয়ে ভাগ করলে
result = 15 % 5
print("ভাগশেষ:", result)  # Output: 0 (কারণ ৫ * ৩ = ১৫, কোনো কিছু বাকি থাকে না)



অ্যাডভান্সড ও রিয়েল-লাইফ উদাহরণ:

বাস্তব জীবনের প্রজেক্টে বা ইন্টারভিউতে % অপারেটর মূলত দুটি কাজে সবচেয়ে বেশি ব্যবহার করা হয়:

ক) জোড় (Even) নাকি বিজোড় (Odd) সংখ্যা তা বের করা:

প্রোগ্রামিংয়ের দুনিয়ায় কোনো সংখ্যা জোড় নাকি বিজোড় তা চেনার সবচেয়ে সহজ উপায় হলো—

সংখ্যাটিকে ২ দিয়ে মডুলাস (% 2) করা। যদি ভাগশেষ ০ হয় তবে সেটি জোড়, আর যদি ১ হয় তবে সেটি বিজোড়।

number = 17

# ২ দিয়ে মডুলাস করা হচ্ছে
check = number % 2

print("ফলাফল (০ মানে জোড়, ১ মানে বিজোড়):", check)  # Output: 1 (অর্থাৎ ১৭ একটি বিজোড় সংখ্যা)


খ) বড় সংখ্যার শেষ ডিজিট বা সংখ্যাটি আলাদা করা:

হ্যাকিং স্ক্রিপ্ট বা যেকোনো অ্যালগরিদমে কোনো বড় সংখ্যার 

একদম শেষের ডিজিটটি আলাদা করতে চাইলে চোখ বন্ধ করে ১০ দিয়ে মডুলাস (% 10) করতে হয়।

user_id = 5849

# শেষের ডিজিটটি বের করা
last_digit = user_id % 10
print("ইউজার আইডি-র শেষ সংখ্যাটি হলো:", last_digit)  # Output: 9



⚠️ ঋণাত্মক (Negative) সংখ্যার ক্ষেত্রে একটি অ্যাডভান্সড ট্রিক:

পাইথনে নেগেটিভ সংখ্যার মডুলাস একটু ভিন্নভাবে কাজ করে। পাইথন সবসময় ভাজক বা Divisor (ডানের সংখ্যাটি) এর চিহ্ন অনুসরণ করে।

print(-5 % 3)  # Output: 1
print(5 % -3)  # Output: -1

(এটি পাইথনের ফ্লোর ডিভিশনের নিয়মের সাথে সম্পর্কিত, যা ব্যাকএন্ডে মাইনাস সংখ্যাকে নিচের দিকে রাউন্ড করে।)










**	  Exponentiation	পাওয়ার বা সূচক

পাইথনে পাওয়ার বা সূচক বের করার অপারেটর হলো ডাবল এস্টারিস্ক বা Exponentiation Operator

স্কয়ার (Square) বা বর্গ করা
কোনো সংখ্যার পাওয়ার ২ দেওয়া মানে হলো সেই সংখ্যাটিকে ঐ সংখ্যা দিয়েই গুণ করা।

# ৫ এর স্কয়ার বা ৫ এর পাওয়ার ২ (৫ * ৫)
base = 5
power = 2

result = base ** power
print("৫ এর পাওয়ার ২ হলো:", result)  # Output: 25


কিউব (Cube) বা বড় পাওয়ার হিসাব করা
পাওয়ার যত বেশি হবে, পাইথন পেছনের সংখ্যাটিকে ততবার নিজের সাথে গুণ করতে থাকবে।

# ২ এর পাওয়ার ৩ (২ * ২ * ২)
print(2 ** 3)  # Output: 8 (দুই দুগুনে চার, চার দুগুনে আট)

# ১০ এর পাওয়ার ৪ (১০ * ১০ * ১০ * ১০)
print(10 ** 4) # Output: 10000



রুট বা বর্গমূল (Square Root) বের করা

গণিতের নিয়ম অনুযায়ী,  যদি কোনো সংখ্যার পাওয়ারকে হাফ বা ০.৫ করে দেওয়া হয়, 

তবে সেটির বর্গমূল বা রুট (Square Root) বের হয়ে আসে। পাইথনে কোনো এক্সট্রা কোড ছাড়াই এটি করা যায়:

number = 25

# ২৫ এর রুট বা বর্গমূল বের করা (পাওয়ার ০.৫ দেওয়া)
square_root = number ** 0.5
print("২৫ এর বর্গমূল হলো:", square_root)  # Output: 5.0

(যেহেতু পাওয়ার হিসেবে দশমিক সংখ্যা ০.৫ ব্যবহার করা হয়েছে, তাই পাইথন আউটপুটটি float বা দশমিকে দিয়েছে।)

print(5 * 3) ➔ এর মানে ৫ কে ৩ দিয়ে গুণ করা (৫ * ৩ = ১৫)
print(5  3) ➔ এর মানে ৫ এর পাওয়ার ৩ (৫ * ৫ * ৫ = ১২৫)।
