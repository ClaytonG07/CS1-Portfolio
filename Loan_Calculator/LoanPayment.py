#LoanPayment.py


def loan_payment(principal, interest, term):
    payment = ((principal) * (interest/12)) / (1 - ((1 + (interest / 12))**(-12*term)))
    return payment

def total_payments(principal, interest, term):
    total_pay = (loan_payment(principal, interest, term) * 12 * term)
    return total_pay

def total_interest(principal, interest, term):
    total_interest = total_payments(principal, interest, term) - principal
    return total_interest

def monthly_interest_rate(balance, interest):
    m_interest = (1/12) * interest * balance
    return m_interest

loan_principal = float(input("what is your loan principal"))
loan_interest = float(input("what is your loan interest rate as a decimal"))
loan_term = float(input("what is your loan's term in years"))

print()
print(f"Your loan payment will be ${loan_payment(loan_principal, loan_interest, loan_term):.2f}")
print(f"The total amount spent on your loan will be ${total_payments(loan_principal, loan_interest, loan_term):.2f}")
print(f"The total interest paid on your loan will be ${total_interest(loan_principal, loan_interest, loan_term):.2f}")
print()

print("Month Number", "\t", "Interest Payment", "\t", "Principle Payment", "\t", "Remaining Balance")
loan_balance = loan_principal
month_num = 0
for month in range(1,((12*int(loan_term)) + 1)):
    monthly_interest = monthly_interest_rate(loan_balance, loan_interest)
    monthly_principle = (loan_payment(loan_principal, loan_interest, loan_term)) - monthly_interest
    loan_balance -= monthly_principle
    month_num += 1
    
    print(f"{month_num}", end= "\t \t \t \t")
    print(f"{monthly_interest:.2f}", end= "\t \t \t \t")
    print(f"{monthly_principle:.2f}", end= "\t \t \t \t")
    print(f"{loan_balance:.2f}")