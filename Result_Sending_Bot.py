import pandas as pd
import undetected_chromedriver as uc
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.keys import Keys
import time

#----------GETS EMAIL ADDRESS AND GRADES FROM EXCEL SHEET------------------------
#(Do keep Column Names short, and avoid putting quotation marks or apostrophes in them)

df = pd.read_csv('Name Of Excel File.csv')
emails = df['Column Name With Emails'].values
grade = df['Column Name With Emails Grades'].values

#----------GOES TO GMAIL AND SIGNS IN-------------------
web = uc.Chrome()
web.get("https://mail.google.com/mail/u/0/#sent")

usern = web.find_element('xpath', '//*[@id="identifierId"]')
usern.send_keys('Your Gmail Address')
usern.send_keys(Keys.ENTER)

passw= WebDriverWait(web, 10).until(
                EC.presence_of_element_located(('xpath', '//*[@id="password"]/div[1]/div/div[1]/input'))
            )
passw.send_keys('Your Gmail Password')
passw.send_keys(Keys.ENTER)


for value1, value2 in zip(emails, grade):
    #----------COMPOSES EMAIL-------------------
    compose= WebDriverWait(web, 20).until(
                    EC.presence_of_element_located(('xpath', '/html/body/div[6]/div[3]/div/div[2]/div[1]/div[1]/div/div'))
                )
    compose.click()

    actions = ActionChains(web)

    #Recipients
    time.sleep(5)
    actions.send_keys(f"{value1}").perform()
    actions.send_keys(Keys.TAB).perform()
    actions.send_keys(Keys.TAB).perform()

    #Subject
    actions.send_keys("Your Grade").perform()
    actions.send_keys(Keys.TAB).perform()

    #Body
    actions.send_keys(f"Hello Sir/Ma'am,\n\nHere is your grade: {value2}\n\n\nKind Regards,\nTeacher's Name").perform()


    #Send email
    time.sleep(2)
    actions.send_keys(Keys.TAB).perform()
    actions.send_keys(Keys.ENTER).perform()

    print(f'Results have been sent to: {value1}!!!!')
    time.sleep(0.5)
    