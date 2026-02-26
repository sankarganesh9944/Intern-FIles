Email_text = input("Enter the email text: ").lower()


Risky_words = ["urgent", "verify", "password", "bank", "click","check","suspended","immediate action required","risky","safe","unsafe","free","touch link","send otp","offer","prize","win","limited time","congratulations","discount"]

for word in Risky_words:
    if word in Email_text:
        print("Warning ⚠️⚠️⚠️!!: This Email may be risky . Because,It is suspicious email!!!.")
        break
else:
    print("This Email looks safe.")
