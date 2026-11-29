import random
secret = random.randint(1,50)
at = 0
while True:
    guess = int(input("请输入一个1-50数："))
    at += 1
    if at >= 5:
       print("对不起，超上限了，请重新开始")
       break 
    elif guess < secret:
        print("大小了，请重新输入")
    elif guess > secret:
        print("太大了，请重新输入")
    else:
        print(f"恭喜，答对了，用了{at}")
        break
