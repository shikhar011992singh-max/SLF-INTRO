# CHALLENG- SLF-INTRO SCRIPT GENRATOR(SLF INTRODUCTION)

import datetime

name = input("what is your name? ").strip()
age  = input("how old are you? ").strip()
city = input("which city you live in? ").strip()
proffession = input("what is your proffession? ").strip()
hobby = input("what is your hobby? ").strip()

intro_message = (
   f"Hello! my name is {name}, i'm {age} yrs old and live in {city}"
   f"I work as {proffession} and i enjoy {hobby} in my freetime"
   f"Nice to meet you!\n"  #"\n"--REPRSNTS NEW LINE..
)

current_date = datetime.date.today().isoformat()
intro_message += f"\n Logged on:{current_date}"

border = "*" * 70
final_output = f"{border}\n{intro_message}\n{border}"

print("\n" + final_output)