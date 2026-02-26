Trusted_domain = ["google.com","facebook.com","mountzion.ac.in","itm.ac.in","amazon.com","microsoft.com","wikipedia.org","mozilla.org","slideshare.net","usa.gov","india.gov.in","flipkart.in","courses.online"]
Email = input("Enter email id: ").lower()

Parts = Email.split("@")
Domain = Parts[1]
                  
if Domain in Trusted_domain :
    print("Domains are exactly same and unsuspicious domain.")
else:
    print("Domains are different and suspicious domain ⚠️⚠!!.️")    

