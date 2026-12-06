Python-এ lambda দিয়ে তৈরি নামহীন (nameless) এবং এক লাইনের ছোট ফাংশনকেই Anonymous Function বলা হয়।

সাধারণ ফাংশন def দিয়ে বানাতে গেলে একটি নাম দিতে হয়, কিন্তু lambda দিয়ে বানালে কোনো নাম ছাড়াই সরাসরি ফাংশন তৈরি করা যায়।

১. গঠন (Syntax)

lambda parameters: expression

lambda: কীওয়ার্ড, যা দিয়ে নামহীন ফাংশন শুরু হয় (কোনো ব্র্যাকেট () লাগে না)।

parameters: ইনপুট ভ্যারিয়েবল (এক বা একাধিক হতে পারে, আবার নাও থাকতে পারে)।

expression: এক লাইনের কাজ বা রিটার্ন মান (এখানে return লিখতে হয় না, অটোমেটিক রিটার্ন হয়)।



সাধারণ ফাংশন (নাম আছে):

def add(a, b):
    return a + b



Anonymous Function (lambda — নাম নেই):
                    
lambda a, b: a + b





java_script
--------------
function calculate(x, y, cb) {
  console.log(cb(x, y));
}

calculate(10, 5, function(a, b) {
  return a + b;
}); 





def another(a, b):
  return a + b
def calculate(x, y, cb):
  print(cb(x, y))
  
calculate(10, 5, another)



                    
def calculate(x, y, cb):
    print(cb(x, y))

calculate(10, 5, lambda a, b: a + b)  # আউটপুট: 15








def run(cb):
    cb()

run(lambda: print("Hello!"))

run(cb) ফাংশনের ভেতরে আগে থেকে কোনো কাজ বা হিসাব করা নেই—যখন run(...) কল করা হচ্ছে, 
তখন আর্গুমেন্ট হিসেবে lambda: print("Hello!") (একটি নামহীন/anonymous ফাংশন) পাঠানো হচ্ছে, 
আর run ভেতর থেকে cb() চালিয়ে সেই পাঠানো ফাংশনটিকেই রান করছে।

১. কীভাবে কাজ করছে?

def run(cb):
  cb()


run(lambda: print("Hello!"))

run কল হলো: lambda: print("Hello!") ফাংশনটি আর্গুমেন্ট হিসেবে গিয়ে cb প্যারামিটারে জমা হলো।

run-এর ভেতরে cb() চলল: cb যেহেতু ওই lambda ফাংশনকে ধরে রেখেছে, তাই cb() চালানো মানে lambda: print("Hello!") রান হওয়া।

আউটপুট এলো: টার্মিনালে Hello! প্রিন্ট হলো।

২. কেন এই ধরনটা কাজে লাগে?

run ফাংশনটি নিজে জানে না যে কল করার সময় ভেতরে কী কাজ চালানো হবে। 
যখন run কল করছেন, তখন আপনিই ঠিক করে দিচ্ছেন কোন কাজটা ভেতরে চলবে (lambda: print("Hello!") বা অন্য কোনো ফাংশন)।
এতে একই run ফাংশন দিয়ে ভিন্ন ভিন্ন কাজের কলব্যাক চালানো যায়।



lambda: print("Hello!") নিজেই একটি ফাংশন অবজেক্ট। যখন এটিকে run(...)-এ আর্গুমেন্ট হিসেবে পাঠালেন, তখন cb প্যারামিটারটি সেই ফাংশনটিকেই ধরে রাখল।


def run(cb):
  # এখানে `cb` আসলে ওই lambda ফাংশনটিকেই নির্দেশ করছে
  cb()  # `cb`-এর শেষে `()` দেওয়ায় ওই lambda ফাংশনটি কল/রান হচ্ছে


run(lambda: print("Hello!"))

cb (বন্ধনী ছাড়া): একটি ফাংশন (যেটি lambda: print("Hello!")-কে পয়েন্ট করছে)।

cb() (বন্ধনীসহ): ওই ফাংশনটিকে কল করা—যার ফলে ভেতরের print("Hello!") চলে এবং Hello! প্রিন্ট হয়।


ফাংশনকে একটি ভ্যালু/আর্গুমেন্ট হিসেবে প্যারামিটারে পাঠানো হয়, আর প্যারামিটারের নামের শেষে () বসিয়ে সেই ফাংশনটি চালানো হয়।







def details(names, age, cb):
  names = "Abdullah"
  age = 30
  result = f"{names}\nAge: {age}"
  cb(result)
  
details("", 0, lambda my_name: print(my_name))



def get_my_name(my_name):
  print(my_name)
  
def details(names, age, cb):
  names = "Abdullah"
  age = 30
  result = f"{names}\nAge: {age}"
  cb(result)
  
details("", 0, get_my_name)


২. details("", 0, get_my_name)-এ "" এবং 0 কেন?

details(names, age, cb) ফাংশনে ৩টি প্যারামিটার আছে, তাই কল করার সময় ৩টি আর্গুমেন্ট দেওয়া বাধ্যতামূলক (না দিলে TypeError আসে)।

পজিশন অনুযায়ী "" যায় names-এ, 0 যায় age-এ, এবং get_my_name ফাংশনটি যায় cb-তে।

কিন্তু ফাংশনের ভেতরে names = "Abdullah" এবং age = 30 লিখে আগের মানকে overwrite (নতুন মান দিয়ে ঢেকে দেওয়া) হয়েছে।

যেহেতু ভেতরে নতুন মান বসিয়ে শুরুর আর্গুমেন্টগুলো আর ব্যবহার করা হচ্ছে না, তাই "" (empty string) এবং 0 (integer) 

শুধু পজিশন পূরণের placeholder হিসেবে কাজ করছে।

Best Practice: বাইরে থেকে মান পাঠাতে চাইলে ভেতরে overwrite না করে সরাসরি details("Abdullah", 30, get_my_name) কল করা ভালো।


৩. ধাপে ধাপে Dry Run

ধাপ ১ ও ২: get_my_name এবং details ফাংশন দুটি মেমোরিতে সংজ্ঞায়িত হয় (এখনো রান হয় না)।

ধাপ ৩: details("", 0, get_my_name) কল হলে প্যারামিটারে প্রাথমিক মান বসে: names = "", age = 0, cb = get_my_name।

ধাপ ৪: names = "Abdullah" লাইনটি "" মুছে names-এর মান "Abdullah" করে।

ধাপ ৫: age = 30 লাইনটি 0 মুছে age-এর মান 30 করে।

ধাপ ৬: result = f"{names}\nAge: {age}" লাইনটি \n (newline) ব্যবহার করে "Abdullah\nAge: 30" স্ট্রিং তৈরি করে।

ধাপ ৭: cb(result) চালানোর ফলে আসলে get_my_name("Abdullah\nAge: 30") কল হয়।

ধাপ ৮ ও ৯: my_name প্যারামিটারে ওই স্ট্রিং আসে এবং print(my_name) কনসোলে প্রিন্ট করে।

৪. আউটপুট

Abdullah
Age: 30


৫. মূল শেখার বিষয় (Key Takeaway)

ফাংশন আর্গুমেন্ট হিসেবে পাঠানোর সময় নামের পাশে () দেওয়া হয় না (get_my_name, get_my_name() নয়)।

details হলো Higher-Order Function (কারণ এটি cb প্যারামিটারে ফাংশন নেয়) এবং get_my_name হলো Callback Function (কারণ এটি ভেতর থেকে কল হয়)।







def details(name, cb):
    cb(name)

details("Abdullah", lambda me: print(f"My name is: {me}"))





def complete():
  print("Download 100% completed!")
  
def start_task(task_name, callback):
  print(f"Starting {task_name}...")
  callback()

start_task("download", complete)


def start_task(task_name, callback):
    print(f"Starting {task_name}...")
    callback()

start_task("download", lambda: print("Download 100% completed!"))




my_intro = lambda result: print(f'Result is: {result}')

def details(a, b, call):
  total = a + b
  call(total)
  
details(5, 5, my_intro)


def details(a, b, call):
  total = a + b
  call(total)
  
details(5, 5, lambda result: print(f'Result is: {result}'))






সাধারণ def ফাংশন বানিয়ে পাঠানো

def another(a, b):
  return a + b


def multiply(num1, num2, cb):
  result = cb(num1, num2)
  print(f"Result is: {result}")


multiply(5, 5, another)

কখন ভালো: কাজটি যদি বড় হয়, একাধিক লাইনের লজিক থাকে, বা প্রজেক্টের বিভিন্ন জায়গায় বারবার ব্যবহার করতে হয়।

সুবিধা: ফাংশনের নাম (another) ও ডকস্ট্রিং/ডিবাগিং ট্রেসব্যাক পরিষ্কার থাকে।


lambda-কে ভ্যারিয়েবলে রেখে পাঠানো

another = lambda a, b: a + b


def multiply(num1, num2, cb):
  result = cb(num1, num2)
  print(f"Result is: {result}")


multiply(5, 5, another)

কখন ভালো: ছোট কোনো লজিককে সাময়িকভাবে একটি নামে ধরে রেখে কয়েক জায়গায় পাঠাতে চাইলে।

পাইথনের প্রচলিত নিয়ম (PEP 8): সাধারণত কোনো lambda-কে ভ্যারিয়েবলে অ্যাসাইন করার চেয়ে 
সরাসরি def ব্যবহার করাকেই পাইথনে বেশি পরিষ্কার ধরা হয়, যদিও কোড একদম ঠিকভাবেই চলে।


সরাসরি কল করার সময় ইনলাইন lambda পাঠানো

def multiply(num1, num2, cb):
  result = cb(num1, num2)
  print(f"Result is: {result}")


multiply(5, 5, lambda a, b: a + b)

কখন ভালো: ফাংশনটি শুধু ওই একটি জায়গাতেই একবার ব্যবহার হবে—আলাদা নাম দিয়ে বাইরে রাখার দরকার নেই।

সুবিধা: কোড কম হয় এবং যে লাইনে multiply কল হচ্ছে, সেখানেই বোঝা যায় ভেতরে কী লজিক চলছে।







