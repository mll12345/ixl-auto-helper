from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import NoSuchElementException, TimeoutException
from webdriver_manager.chrome import ChromeDriverManager
import os, time, sys
import colorama
from colorama import Fore, Style
colorama.init()

# 自动下载和管理 ChromeDriver
driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
wait = WebDriverWait(driver, 10)

def main4(argv):
    lesson = input('Enter lesson link for algebra: ')
    while True:
        driver.get(lesson)
        time.sleep(4)
        driver.refresh()
        time.sleep(4)
        q1 = driver.find_element(By.CLASS_NAME, 'yui3-practiceagent-content')
        q2 = q1.text
        print(repr(q2))
        driver.find_element(By.XPATH, '/html/body/div[9]/section/div[1]/div[1]/div[6]/div/div[1]/div/div[2]/button').click()
        time.sleep(4)
        driver.find_element(By.XPATH, '/html/body/div[1]/div/div/div[2]/div[2]/div/div/div[2]/div[2]/div/button[2]').click()
        time.sleep(4)
        answer = driver.find_element(By.XPATH, '/html/body/div[9]/section/div[1]/div[1]/div[6]/div/div[8]/div/div[1]/div[4]/div[2]/div/div/div[2]')
        ans = answer.text
        print(ans)
        driver.delete_all_cookies()
        driver.find_element(By.XPATH, '/html/body/div[9]/section/div[1]/div[1]/div[6]/div/div[8]/div/div[1]/div[1]/div[2]/button').click()

def main1(argv):
    lesson = input('Enter an 8th grade lesson link: ')
    while True:
        driver.get(lesson)
        time.sleep(4)
        driver.refresh()
        time.sleep(4)
        q1 = driver.find_element(By.CLASS_NAME, 'yui3-practiceagent-content')
        q2 = q1.text
        print(repr(q2))
        driver.find_element(By.XPATH, '/html/body/div[9]/section/div[1]/div[1]/div[6]/div/div[1]/div/div[2]/button').click()
        time.sleep(4)
        driver.find_element(By.XPATH, '/html/body/div[1]/div/div/div[2]/div[2]/div/div/div[2]/div[2]/div/button[2]').click()
        time.sleep(4)
        answer = driver.find_element(By.XPATH, '/html/body/div[9]/section/div[1]/div[1]/div[6]/div/div[8]/div/div[1]/div[4]/div[2]/div/div/div/div/div[9]')
        ans = answer.text
        print(ans)
        driver.delete_all_cookies()
        driver.find_element(By.XPATH, '/html/body/div[9]/section/div[1]/div[1]/div[6]/div/div[8]/div/div[1]/div[1]/div[2]/button').click()

def main2(argv):
    lesson = input('Please Enter A 7th Grade Lesson Link: ')
    while True:
        driver.get(lesson)
        time.sleep(4)
        driver.refresh()
        time.sleep(4)
        q1 = driver.find_element(By.CLASS_NAME, 'yui3-practiceagent-content')
        q2 = q1.text
        print(repr(q2))
        driver.find_element(By.XPATH, '/html/body/div[9]/section/div[1]/div[1]/div[6]/div/div[1]/div/div[2]/button').click()
        time.sleep(4)
        driver.find_element(By.XPATH, '/html/body/div[1]/div/div/div[2]/div[2]/div/div/div[2]/div[2]/div/button[2]').click()
        time.sleep(4)
        answer = driver.find_element(By.XPATH, '/html/body/div[9]/section/div[1]/div[1]/div[6]/div/div[8]/div/div[1]/div[4]/div[2]/div/div/div/div/div')
        ans = answer.text
        print(ans)
        driver.delete_all_cookies()
        driver.find_element(By.XPATH, '/html/body/div[9]/section/div[1]/div[1]/div[6]/div/div[8]/div/div[1]/div[1]/div[2]/button').click()

def main3(argv):
    lesson = input('Please Enter A 6th Grade Lesson Link: ')
    while True:
        driver.get(lesson)
        time.sleep(4)
        driver.refresh()
        time.sleep(4)
        q1 = driver.find_element(By.CLASS_NAME, 'yui3-practiceagent-content')
        q2 = q1.text
        print(repr(q2))
        driver.find_element(By.XPATH, '/html/body/div[9]/section/div[1]/div[1]/div[6]/div/div[1]/div/div[2]/button').click()
        time.sleep(4)
        driver.find_element(By.XPATH, '/html/body/div[1]/div/div/div[2]/div[2]/div/div/div[2]/div[2]/div/button[2]').click()
        time.sleep(4)
        answer = driver.find_element(By.XPATH, '/html/body/div[9]/section/div[1]/div[1]/div[6]/div/div[8]/div/div[1]/div[4]/div[2]/div/div/div/div')
        ans = answer.text
        print(ans)
        driver.delete_all_cookies()
        driver.find_element(By.XPATH, '/html/body/div[9]/section/div[1]/div[1]/div[6]/div/div[8]/div/div[1]/div[1]/div[2]/button').click()

def op1():
    os.system('cls' if os.name == 'nt' else 'clear')
    print('If any of these are incorrect, bot will fail.')
    username = input('Enter Username or Email: ')
    password = input('Enter Password: ')
    os.system('cls' if os.name == 'nt' else 'clear')
    
    print('Do not touch the window that has just popped up.')
    print('Smart score goes up and down a lot, just go afk or do something in background!')
    driver.get('https://www.ixl.com/math/grade-7/add-and-subtract-integers')
    time.sleep(5)
    
    # 等待登录框出现
    try:
        username_box = wait.until(EC.presence_of_element_located((By.NAME, 'username')))
        password_box = driver.find_element(By.NAME, 'password')
        username_box.send_keys(username)
        password_box.send_keys(password)
        driver.find_element(By.XPATH, '//button[@type="submit"]').click()
    except:
        # 尝试旧版选择器
        try:
            driver.find_element(By.ID, 'qlusername').send_keys(username)
            driver.find_element(By.ID, 'qlpassword').send_keys(password)
            driver.find_element(By.ID, 'qlsubmit').click()
        except:
            print('Login form not found. Please login manually in the browser.')
            input('Press Enter after you have logged in...')
    driver.execute_script('''window.open("","_blank");''')
    driver.switch_to.window(driver.window_handles[-1])
    driver.get('https://www.meta-calculator.com/scientific-calculator.php?panel-203-simple-calculator')
    driver.switch_to.window(driver.window_handles[0])

    while True:
        time.sleep(3)
        variable = driver.find_element(By.CLASS_NAME, 'old-space-indent').text
        print(variable)
        driver.switch_to.window(driver.window_handles[-1])
        time.sleep(3)
        box = driver.find_element(By.XPATH, '/html/body/div[1]/div[3]/div/div[1]/div[2]/div[2]/div[4]/div[1]/div[2]/input')
        box.send_keys(variable)
        box.send_keys(Keys.BACKSPACE)
        print('The bot will now pause for 150 seconds to generate some time.')
        time.sleep(150)
        box.send_keys(Keys.ENTER)
        answer = driver.find_element(By.XPATH, '/html/body/div[1]/div[3]/div/div[1]/div[2]/div[2]/div[4]/div[1]/div[1]/span[2]').text
        a = answer.replace("=", "")
        print(a)
        driver.find_element(By.XPATH, '/html/body/div[1]/div[3]/div/div[1]/div[2]/div[2]/div[4]/div[1]/div[2]/button[2]').click()
        driver.switch_to.window(driver.window_handles[0])
        driver.find_element(By.CLASS_NAME, 'fillIn').click()
        driver.find_element(By.CLASS_NAME, 'fillIn').send_keys(a)
        time.sleep(3)
        driver.find_element(By.CLASS_NAME, 'fillIn').send_keys(Keys.ENTER)
        driver.refresh()

def op2():
    os.system('cls' if os.name == 'nt' else 'clear')
    grade = input('Are you in 8th Grade? (Y/N): ')
    if grade.upper() == "Y":
        print('You are In 8th Grade')
        print('You will be asked to Enter Your Lesson Link')
        main1(sys.argv)
    else:
        grade2 = input('Are you in 7th Grade? (Y/N): ')
        if grade2.upper() == "Y":
            print('You are In 7th Grade')
            print('You will be asked to Enter Your Lesson Link')
            main2(sys.argv)
        else:
            grade3 = input('Are you in 6th Grade? (Y/N): ')
            if grade3.upper() == "Y":
                print('You are In 6th Grade')
                print('You will be asked to Enter Your Lesson Link')
                main3(sys.argv)
            else:
                print('Algebra')
                main4(sys.argv)

def op3():
    os.system('cls' if os.name == 'nt' else 'clear')
    print('Teacher Accounts feature - Not implemented yet')
    input('Press Enter to continue...')

def op4():
    os.system('cls' if os.name == 'nt' else 'clear')
    print('Auto Answer feature - Not implemented yet')
    input('Press Enter to continue...')

def op5():
    os.system('cls' if os.name == 'nt' else 'clear')
    print('Credits:')
    print('IXLMultiBot by debaet')
    input('Press Enter to continue...')

def main():
    while True:
        os.system('cls' if os.name == 'nt' else 'clear')
        print('Menu:')
        print('1. Add more time to your account')
        print('2. Scrape Answers (get answers)')
        print('3. Get Teacher Accounts')
        print('4. Auto Answer (some lessons work)')
        print('5. Credits')
        print('6. Exit')
        var = input('Enter an Option: ')

        if var == '1':
            op1()
        elif var == '2':
            op2()
        elif var == '3':
            op3()
        elif var == '4':
            op4()
        elif var == '5':
            op5()
        elif var == '6':
            break
        else:
            print('Please enter numbers only.')
            time.sleep(2)

print('Welcome to The First Functional IXL BOT.')
print('DO NOT CLOSE THE CHROME WINDOW THAT IS ABOUT TO POP UP.')
print('Please wait...')
time.sleep(3)
main()
driver.quit()
