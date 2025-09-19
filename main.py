from twilio.rest import Client
from datetime import datetime, timedelta
import time


# 2 part Code start from here. is there ny thing 

account_sid =""
auth_token  =""

client= Client(account_sid,auth_token)

# 2 send message define

def send_whatapp_message(recipent_number,message_body):
    try:
        message = client.message.create(
            from_= "whatsapp:+14155238886",
            body= message_body,
            to=f'whatsap:{recipent_number}'  
        )
        print("Mesaage Sent Successfully! Message SID{message.sid}")
    except Exception as e:
        print("An error occured")



# Step 4 user input from the user 

name = input("Enter the recipent name =")
recipient_number = input("Enter the recipient Whatsapp number with country code (e.g +12345):")
mesaage_body = input(f"Enter message you want to send to {name}:")


# step 5 pare date/time and calculate delay 

date_str = input("Enter the date to send the message(YYYY-MM-DD):")
time_str= input("Enter the time to send the message (HH:MM IN 24 hour Format):")

# date time module  strutcure

# schedule_datetime = datetime.strptime(f"{date_str} {time_str}","%Y-%m%d %H:%M")

schedule_datetime = datetime.strptime(f"{date_str} {time_str}", "%Y-%m-%d %H:%M")
current_datetime = datetime.now()

# calculate delay time 

time_difference = schedule_datetime - current_datetime
delay_seconds = time_difference.total_seconds()

if delay_seconds <=0:
    print("The specified time is in past. Please enter a future date and time:")
else:
    print(f"Message scheduled to be sent to {name} at {schedule_datetime}.")

    #wait untill the schedule time is ready

    time.sleep(delay_seconds)

    send_whatapp_message(recipient_number, mesaage_body)
