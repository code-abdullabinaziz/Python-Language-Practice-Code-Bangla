পাইথনে আলাদা করে "Callback" কোনো নির্দিষ্ট টপিক বা কিওয়ার্ড নেই কেন?

১. ফাংশন হলো পাইথনের প্রথম শ্রেণির নাগরিক (First-Class Citizens):

অন্যান্য অনেক প্রোগ্রামিং ভাষায় (যেমন সি বা পুরনো জাভা) কোনো ফাংশনকে অন্য ফাংশনে পাস করতে হলে বিশেষ কিছু হ্যাসেল পোহাতে হয় বা পয়েন্টার ব্যবহার করতে হয়।

কিন্তু পাইথনে যেকোনো সাধারণ ফাংশনই হলো ফার্স্ট-ক্লাস অবজেক্ট। এর মানে হলো, 

একটি সাধারণ ভেরিয়েবলের মতো যেকোনো ফাংশনকে অন্য ফাংশনে আর্গুমেন্ট হিসেবে খুব সহজে পাস করা যায়। 

যেহেতু এটি পাইথনের একদম স্বাভাবিক এবং মৌলিক বৈশিষ্ট্য, তাই এর জন্য পাইথনে আলাদা কোনো জটিল বা বিশেষ সিনট্যাক্সের প্রয়োজন হয় না।

২. কলব্যাক আসলে আলাদা কিছু নয়, এটি ব্যবহারের একটি কৌশল (Design Pattern):

পাইথনে যখন অন্য কোনো ফাংশনের ভেতরে একটি ফাংশনকে আর্গুমেন্ট হিসেবে পাস করেন এবং পরবর্তী সময়ে সেটি রান করান,

তখন প্রোগ্রামিংয়ের ভাষায় তাকেই Callback বলা হয়। পাইথন নিজে থেকে একে আলাদা কোনো নাম দেয়নি; এটি কেবল কোড সাজানোর একটি কৌশল মাত্র।

৩. বিল্ট-ইন মেথডগুলোতে এর প্রচুর ব্যবহার রয়েছে:


যেমন পাইথনের map(), filter() কিংবা sorted() ফাংশনের ভেতরে যখন আমরা অন্য কোনো ফাংশন পাস করে দিই, সেটিও কিন্তু একধরনের কলব্যাক ফাংশন।

উদাহরণস্বরূপ:

numbers = [1, 2, 3, 4]
# এখানে lambda x: x * 2 একটি কলব্যাক ফাংশন হিসেবে কাজ করছে যা map এর ভেতরে পাস করা হয়েছে
squared = list(map(lambda x: x * 2, numbers))

সংক্ষেপে বলতে গেলে:

অন্যান্য ভাষায় (যেমন জাভাস্ক্রিপ্ট) এসিনক্রোনাস কাজ সামলানোর জন্য কলব্যাক বা ইভেন্ট হ্যান্ডেলিং বেশ জটিল হওয়ায় একে আলাদা আলাদা টপিক হিসেবে পড়ানো হয়। 

কিন্তু পাইথনে যেহেতু যেকোনো ফাংশনকেই যেকোনো জায়গায় আর্গুমেন্ট হিসেবে পাঠিয়ে দেওয়া পানির মতো সহজ,

তাই পাইথন ডেভেলপাররা একে আলাদা কোনো কঠিন টপিক মনে না করে ফাংশন ব্যবহারের একটি সাধারণ স্বাভাবিক নিয়ম হিসেবেই দেখে থাকেন।


"কলব্যাক" এবং "Higher-Order Function" (উচ্চ-স্তরের ফাংশন) এই দুটি টার্ম একে অপরের সাথে ওতপ্রোতভাবে জড়িত, তবে এদের কাজ এবং ভূমিকা দুই রকম।



১. Higher-Order Function (উচ্চ-স্তরের ফাংশন):

যে ফাংশনটি অন্য কোনো ফাংশনকে নিজের ভেতরে আর্গুমেন্ট হিসেবে গ্রহণ করে অথবা অন্য কোনো ফাংশনকে রিটার্ন করে, তাকে Higher-Order Function বলা হয়।

২. Callback Function (কলব্যাক ফাংশন):

যে ফাংশনটিকে আপনি অন্য কোনো ফাংশনের ভেতরে আর্গুমেন্ট হিসেবে পাস করছেন, তাকে কলব্যাক ফাংশন বলে।

সহজ কথায়, যখন কোনো ফাংশনে কলব্যাক পাস করেন, তখন যে প্রধান ফাংশনটি সেই কলব্যাককে রিসিভ করে এবং নিজের ভেতর থেকে রান করায়,

তাকেই টেকনিক্যাল ভাষায় Higher-Order Function বলা হয়।


# এটি হলো কলব্যাক ফাংশন
def my_callback():
    print("Task finished successfully.")

# এটি হলো Higher-Order Function 
# (কারণ এটি সাধারণ কোনো সংখ্যা বা স্ট্রিং নয়, বরং সরাসরি আরেকটি ফাংশনকে প্যারামিটার হিসেবে নিচ্ছে)
def process_data(callback_func):
    print("Processing data...")
    callback_func()

# এখানে process_data হলো Higher-Order Function 
# এবং my_callback হলো Callback Function
process_data(my_callback)


Processing data...
Task finished successfully. 






def details_print(my_details):
  print(my_details)
  
  
def details(name, age, callback):
  name = "Abdullah"
  age = 30
  result = f'{name} {age}'
  callback(result)
  
details("", 0, details_print)


def details_print(my_details):
    print(my_details)

def details(name, age, callback):
    result = f"{name} {age}"
    callback(result)

details("Abdullah", 30, details_print)





def details_print(my_details):
  print(my_details)
  
  
def details(callback):
  name = "Abdullah"
  age = 30
  height = 5.25
  callback(f'My name is: {name}')
  callback(f"My age is: {age}")
  callback(f"My height is: {height:.1f}")

  
details(details_print)
  




def details_print(label, value):
  print(f"{label} {value}")
  
  
def details(callback):
  name = "Abdullah Aziz"
  age = 30
  height = 5.22
  
  callback("Name:", name)
  callback("Age:", 30)
  callback("Height: ", f"{height:.1f}")
  
details(details_print)
  



def double_value(result):
  print(f'The value is: {result}')

def calculate(number, callback):
  double = number * 2
  callback(double)
  
calculate(5, double_value)


def double_value(result):
  print(f'The value is: {result}')

def calculate(number, callback):
  callback(number * 2)
calculate(5, double_value)




    


def my_intro(result):
  print(f"Result is: {result}")


def details(a, b, call):
  total = a + b
  call(total)


details(5, 5, my_intro)


Callback Function: my_intro (কারণ এটাকে আর্গুমেন্ট হিসেবে পাঠানো হয়েছে এবং ভেতর থেকে ডাকা হচ্ছে)।

Higher-Order Function: details (কারণ এটা প্যারামিটার হিসেবে আরেকটা ফাংশন my_intro-কে নিচ্ছে)।



    

এটিকে "Higher-Order" বা উচ্চ-স্তরের বলার কারণ কী?

সাধারণ প্রোগ্রামিংয়ে আমরা একটি ফাংশনে ডেটা হিসেবে পাঠাই সংখ্যা, টেক্সট, লিস্ট বা ডিকশনারি।

কিন্তু যখন কোনো ফাংশন অন্য আরেকটি পুরো ফাংশনকে নিজের আর্গুমেন্ট বানিয়ে নেয় বা নিয়ন্ত্রণ করে, 

তখন কম্পিউটার সাইন্স এবং গণিতের ভাষায় সেটিকে সাধারণ ফাংশনগুলোর চেয়ে এক ধাপ ওপরে বা "Higher-Order" হিসেবে গণ্য করা হয়।

অর্থাৎ,  যখনই কোনো ফাংশনে কলব্যাক ফাংশন ব্যবহার করবেন, তখন সেই মূল ফাংশনটি নিজে থেকেই একটি Higher-Order Function-এ পরিণত হয়ে যায়!





print_result = lambda result: print("Result is:", result)

def add_number(a, b, callback):
  sum = a + b
  callback(sum)
  
add_number(5, 5, print_result)

Higher-Order Function: add_Number (কারণ এটা আর্গুমেন্ট হিসেবে আরেকটা ফাংশন callback নিচ্ছে)।

Callback Function: print_result (কারণ এটাকে আর্গুমেন্ট হিসেবে পাঠানো হয়েছে এবং ভেতর থেকে ডাকা হচ্ছে)।

পাইথনের নামকরণের সাধারণ নিয়ম (PEP 8) অনুযায়ী ফাংশনের নাম ছোট হাতের অক্ষরে আন্ডারস্কোর দিয়ে লিখলে বেশি ভালো হয়
(যেমন add_number), তবে add_Number লিখলেও কোড চলতে কোনো সমস্যা নেই।






def print_output(data):
  print(f"Calculated value: {data}" )

def do_math(a, b, callback):
  result = a * b
  callback(result)
  
do_math(5, 5, print_output)






def greet(result):
  print("Hello", result)
  
def get_user(cb):
  names = "Abdullah"
  cb(names)
  
get_user(greet)






def show_message(user):
  print(f"Welcome {user} your account creation was successfull.")

def create_account(user_name, callback):
  print(f"Processing database for: {user_name}")
  callback(user_name)
  
create_account("Abdullah", show_message)


create_account("Abdullah", show_message) কল হওয়া:

user_name প্যারামিটারে গেল "Abdullah"।

callback প্যারামিটারে গেল show_message ফাংশনটি।

প্রথম print লাইন:Processing database for: Abdullah প্রিন্ট হলো।

callback(user_name) চালানো:

যেহেতু callback মানে এখন show_message এবং user_name-এর মান "Abdullah", তাই ভেতরে আসলে show_message("Abdullah") কল হলো।

show_message রান হওয়া:user প্যারামিটারে "Abdullah" ঢুকে f-string দিয়ে প্রিন্ট করল:Welcome Abdullah your account creation was successfull.




( def send_welcome_email(user):
  print(f"Email sent to {user}")

create_account("Abdullah", show_message)
create_account("Abdullah", send_welcome_email) )






def add_cash_back(total_bil):
  saving = 50
  print(f'Orginal Bill: {total_bil} Tk')
  print(f'Cashback applied! you saved {saving} Tk')
  
def process_payment(item_price, qty, callback):
  amount = item_price * qty
  callback(amount)
  
process_payment(200, 3, add_cash_back)





def mark_present(student_name):
  print(f'Status: {student_name} is present day.')

def check_attendance(id, name, callback):
  print(f'Checking database for id: {id}...')
  callback(name)
  
check_attendance(101, "Abdullah", mark_present)




def serve_to_customer(drink):
  print(f"☕ Here is your {drink}, enjoy!")

def send_by_rider(drink):
  print(f"🛵 {drink} has been handed over to the rider.")

def make_drink(drink_name, delivery_method): 
  print(f"1. Preparing {drink_name}...")
  delivery_method(drink_name)

make_drink("Coffee", serve_to_customer)
make_drink("Milk Tea", send_by_rider)





def apply_ten_percent_discount(amount):
    discount = amount * 0.10
    final_amount = amount - discount
    print(f"🎉 Final bill after 10% discount: {final_amount} TK.")

# 2. Main Function (calculates total bill amount)
def calculate_total(price, quantity, discount_calculator):
    total = price * quantity
    print(f"Total bill: {total} TK.")
    
    # Calculation finished, calling the discount function with total bill
    discount_calculator(total)

# Calling the function (Product price: 100 TK, Quantity: 3)
calculate_total(100, 3, apply_ten_percent_discount)
