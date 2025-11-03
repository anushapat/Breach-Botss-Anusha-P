#Breach Bot Starter Code
breachYear  = 2019

#Greets user
print("Hello! I'm BreachBot.")
userName = input("What is your name?\n")
print("Nice to meet you " + userName)

#Recounts start of Cybersecurity
todaysYear = input("What year is it?\n")
timePassed = int(todaysYear) - breachYear 
print("Wow! That means it has been " + str(timePassed) + " years since the Facebook Breach began!")
#Describes 
print("A databreach is when information is taken from an organization without consent from the organization's owner.")


#Introduces breach

print("Would you like to learn about the Facebook Breach?")
giveInfo = input("Type 'yes' or 'no'\n")

#Expl
while giveInfo.lower() == "yes":
  print("What would you like to learn more about? Enter the lowercase letter of the following options: \n(a) breach details (b) organization's response, (c) I would like to hear your response." )
  topic = input()

  if topic.lower() == "a":
    print("The breach took information of 530 million users of Facebook within 106 countries!")

  elif topic.lower() == "b":
    print("The organization believes that they do not have confidence knowing which affected users have to be alterned on their data breach and therefore do not have plans to notify. ")

  elif topic.lower() == "c":
    break

  else:
    print("Sorry, I didn't catch that. Choose one of the options listed.")

  input("Press enter to continue\n")

#Introuced mytake
print("\n I'm excited to share my perspective with you. Are you ready to hear my take? ")

giveInfo = input("Type 'yes' or 'no'\n")

#Shares my take
while giveInfo.lower() == "yes":
  print("What would you like to learn more about? Enter the lowercase letter of the following options: \n(a) relation to the CIA Triad (b) my reaction,  (c) my advice or (d) none." )
  topic = input()

  if topic.lower() == "a":
    print("The breach was not supported by the CIA Triad as confidentality of the users was violated, integreity of the infomration was not present, but the availability of the website was restricted when under attack.")

  elif topic.lower() == "b":
    print("I was appalled knowing how many people were impacted by this vast data breach.  ")

  elif topic.lower() == "c":
    print("Keep your data safe and use different passwords for each login.")
    
  elif topic.lower() == "d":
    break
  else:
    print("Sorry, I didn't catch that. Choose one of the options listed.")

  input("Press enter to continue\n")
#Chatbot ends conversation
print("Thanks for chatting with me, and I hope you learned something new!")