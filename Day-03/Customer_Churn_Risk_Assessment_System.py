# This part collects customer information
customer_name = input("Customer name: ")
contract_type = input("Contract type: ")
monthly_charges = float(input("Monthly charges: "))
tenure_in_months = int(input("Tenure in months: "))
number_of_complaints =int(input("Number of complaints: "))

# Calculates customer churn risk score
risk_score =0

if contract_type == "Monthly":
    risk_score+=2

if tenure_in_months < 6:
    risk_score+=3

if monthly_charges > 800:
    risk_score+=2

if number_of_complaints >= 3:
    risk_score+=3

#Display customer information
print("========================================")

print("    CUSTOMER CHURN RISK ASSESSMENT    ")

print("========================================")

print(f"Customer Name: {customer_name}")
print(f"Contract Type: {contract_type}")
print(f"Monthly Charges: R{monthly_charges:.2f}")
print(f"Tenure: {tenure_in_months} months")
print(f"Number of Complaints: {number_of_complaints}")

print("----------------------------------------")
print("        ASSESSMENT RESULTS              ")
print("----------------------------------------")

print(f'Risk Score: {risk_score}/10')
if risk_score<=3:
    risk_category= "Low Risk"
    recommendation = "Maintain regular customer engagement."

elif risk_score<=6:
    risk_category= "Medium Risk"
    recommendation = "Offer a loyalty reward and monitor customer satisfaction."

else:
    risk_category="High Risk"
    recommendation = "Contact customer immediately and offer a retention discount."


#Classify customer risk and assign recommendation
print(f'Risk Category: {risk_category}')

print("\nRecommendation:")
print(recommendation)
print("========================================")
    

