"""
Naveena Rajcumar 220285722: FINE 3300 ASSIGNMENT #2 
PART A: Loan Ammortization & Payment Schedule 
This program incorporates a mortgage payment class of which will embody a payment function that would take input from the user 
and calculate their mortgage payment 
Additionally, this program will includes a method which uses a data frame to build out said payment
schedule. This program uses myplotlib to generate a graph showing the loan balance decline. This program also uses openpyxl to download 
the payment schedule built.   
"""
#import pandas
import pandas as pd
#import matplotlib
import matplotlib.pyplot as plt 
#import open xl to download the excel file 
import os
# Create the class and name it MortgagePayment
class MortgagePayment:
    def __init__(self, rate_amt, years_amt, term_years):
        # store the rate as decimal
        self.rate_amt = rate_amt / 100
        # amortization in years
        self.years_amt = years_amt
        # term in years (new)
        self.term_years = term_years

    # define payment function
    def payments(self, principal_amt):
        # store the principal
        self.principal_amt = principal_amt

        # converting the semi-annual compounded interest rate into effective annual rate
        ear = (1 + (self.rate_amt / 2))**2 - 1
        # period rate for monthly payments
        r_monthly = (1 + ear)**(1/12) - 1
        # period rate for semi-monthly payments
        r_semi_monthly = (1 + ear)**(1/24) - 1
        # period rate for bi-weekly payments
        r_bi_weekly = (1 + ear)**(1/26) - 1
        # period rate for weekly payments
        r_weekly = (1 + ear)**(1/52) - 1

        # number of periods
        #number of periods in a month
        n_monthly = self.years_amt * 12
        #number of periods semi monthly 
        n_semi_monthly = self.years_amt * 24
        #number of periods bi weekly 
        n_bi_weekly = self.years_amt * 26
        #number of periods weekly 
        n_weekly = self.years_amt * 52

        # payment calculations
        #monthly payment calculations 
        monthly_pmt = self.principal_amt * r_monthly / (1 - (1 + r_monthly) ** (-n_monthly))
        #semi monthly payment calc 
        semi_monthly_pmt = self.principal_amt * r_semi_monthly / (1 - (1 + r_semi_monthly) ** (-n_semi_monthly))
        #by weekly payment calc 
        bi_weekly_pmt = self.principal_amt * r_bi_weekly / (1 - (1 + r_bi_weekly) ** (-n_bi_weekly))
        #weekly payment calc 
        weekly_pmt = self.principal_amt * r_weekly / (1 - (1 + r_weekly) ** (-n_weekly))
        #rapid bi weekly pmt calc 
        rapid_bi_weekly_pmt = monthly_pmt / 2
        #rapid weekly payment calc 
        rapid_weekly_pmt = monthly_pmt / 4

        # save each period rate in self so build_schedule can reuse them
        self.r_monthly = r_monthly
        self.r_semi_monthly = r_semi_monthly
        self.r_bi_weekly = r_bi_weekly
        self.r_weekly = r_weekly
        #save each payment schedule in self so that build_schedule method can use them 
        self.monthly_pmt = monthly_pmt
        self.semi_monthly_pmt = semi_monthly_pmt
        self.bi_weekly_pmt = bi_weekly_pmt
        self.weekly_pmt = weekly_pmt
        self.rapid_bi_weekly_pmt = rapid_bi_weekly_pmt
        self.rapid_weekly_pmt = rapid_weekly_pmt
        #return the payments 
        return (monthly_pmt,semi_monthly_pmt,bi_weekly_pmt,weekly_pmt,rapid_bi_weekly_pmt,rapid_weekly_pmt)

    # define a new payment schedule method that would build the schedule to use to make a graph
    def build_schedule(self, principal_amt, freq):
        # make sure payments and rates are ready
        self.payments(principal_amt)
        #establish an empty list in var rows 
        rows = []
        # choose the right rate, payment, and periods per year
        # if the freq of payments is monthly then perform the calculation for monthly payment using the corresponding rate and period 
        if freq == "monthly":
            r = self.r_monthly
            periods_per_year = 12
            payment = self.monthly_pmt
        # if the freq of payments is semi monthly then perform the calculation for monthly payment using the corresponding rate and period    
        elif freq == "semi_monthly":
            r = self.r_semi_monthly
            periods_per_year = 24
            payment = self.semi_monthly_pmt
        # if the freq of payments is bi weekly then perform the calculation for monthly payment using the corresponding rate and period
        elif freq == "bi_weekly":
            r = self.r_bi_weekly
            periods_per_year = 26
            payment = self.bi_weekly_pmt
       # if the freq of payments is weekly then perform the calculation for monthly payment using the corresponding rate and period
        elif freq == "weekly":
            r = self.r_weekly
            periods_per_year = 52
            payment = self.weekly_pmt
        # if the freq of payments is rapid bi weekly  then perform the calculation for monthly payment using the corresponding rate and period
        elif freq == "rapid_bi_weekly":
            r = self.r_bi_weekly
            periods_per_year = 26
            payment = self.rapid_bi_weekly_pmt
        # if the freq of payments is rapid weekly  then perform the calculation for monthly payment using the corresponding rate and period    
        elif freq == "rapid_weekly":
            r = self.r_weekly
            periods_per_year = 52
            payment = self.rapid_weekly_pmt
        #if none of the stated above freq recogized then print unknown frequency     
        else:
            print("Unknown frequency")

        # number of rows = term × payments per year
        total_rows = int(self.term_years * periods_per_year)
        #let balance var = principal amount 
        balance = principal_amt
        #for the amount of periods in the range ttoal rows + 1 do the following 
        for period in range(1, total_rows + 1):
            #calculate the interest amount 
            interest_amt = balance * r
            #calculate the reamining that needs to be paid after deducting the interest amount that needs to be paid 
            principal_paid = payment - interest_amt
            #calculate the ending balance by subtracting the balace after interest from the set payment amount 
            ending_bal = balance - principal_paid
            # if the ending balance is less than = let the ending balance = 0 
            if ending_bal < 0:
                ending_bal = 0
            #append the rows and round to the nearest hundreth  
            rows.append({
                "Period": period,
                "Starting Balance": round(balance, 2),
                "Interest": round(interest_amt, 2),
                "Payment": round(payment, 2),
                "Ending Balance": round(ending_bal, 2)
            })

            balance = ending_bal
        #create a data frame table from the calc of rows appended above 
        df = pd.DataFrame(rows)
        #return the dataframe 
        return df




# ask the user to input the principal amount 
principal_amt = float(input("Enter the mortgage principal amount ($): "))
# ask the user to input the semi-annual compounded rate they were quoted 
rate_amt = float(input("Enter the quoted interest rate (%): "))
# ask the user for the amount of years the mortgage will be amortized for 
years_amt = float(input("Enter the amount of years the payment will be amortized for: "))
# ask for the term
term_years = float(input("Enter the term of the mortgage in years: "))

# create mortgage object
mortgage = MortgagePayment(rate_amt, years_amt, term_years)

# get payments (like assignment 1)
monthly_pmt, semi_monthly_pmt, bi_weekly_pmt, weekly_pmt, rapid_bi_weekly_pmt, rapid_weekly_pmt = mortgage.payments(principal_amt)
#print the payment amounts 
#print("Monthly Payment:", round(monthly_pmt, 2))
#print("Semi-Monthly Payment:", round(semi_monthly_pmt, 2))
#print("Bi-Weekly Payment:", round(bi_weekly_pmt, 2))
#print("Rapid Bi-Weekly Payment:", round(rapid_bi_weekly_pmt, 2))
#print("Weekly Payment:", round(weekly_pmt, 2))
#print("Rapid Weekly Payment:", round(rapid_weekly_pmt, 2))

# build ONE schedule to test
monthly_df = mortgage.build_schedule(principal_amt, "monthly")
semi_monthly_df = mortgage.build_schedule(principal_amt, "semi_monthly")
bi_weekly_df = mortgage.build_schedule(principal_amt, "bi_weekly")
weekly_df = mortgage.build_schedule(principal_amt, "weekly")
rapid_bi_weekly_df = mortgage.build_schedule(principal_amt, "rapid_bi_weekly")
rapid_weekly_df = mortgage.build_schedule(principal_amt, "rapid_weekly")
#plot the figure 
plt.figure()
#plot the monthly data frame schedule (x axis = period, y axis = ending balance )
plt.plot(monthly_df['Period'], monthly_df["Ending Balance"], label="Monthly")
#plot the semi monthly data frame schedule (x axis = period, y axis = ending balance )
plt.plot(semi_monthly_df["Period"], semi_monthly_df["Ending Balance"], label="Semi-Monthly")
#plot the biweekly  data frame schedule (x axis = period, y axis = ending balance )
plt.plot(bi_weekly_df["Period"], bi_weekly_df["Ending Balance"], label="Bi-Weekly")
#plot the weekly data frame schedule (x axis = period, y axis = ending balance )
plt.plot(weekly_df["Period"], weekly_df["Ending Balance"], label="Weekly")
#plot the rapid bi weekly  data frame schedule (x axis = period, y axis = ending balance )
plt.plot(rapid_bi_weekly_df["Period"], rapid_bi_weekly_df["Ending Balance"], label="Rapid Bi-Weekly")
#plot the rapid weekly data frame schedule (x axis = period, y axis = ending balance )
plt.plot(rapid_weekly_df["Period"], rapid_weekly_df["Ending Balance"], label="Rapid Weekly")

# make it look nice
# give the plot a title 
plt.title("Mortgage Payment Schedule Graph")
#lable the x axis 
plt.xlabel("Period")
#label the y axis 
plt.ylabel("Ending Balance ($)")
#give the plot a legend 
plt.legend()
#give it a grid (easy to check accruacy of code when doing a test run )
plt.grid(True)

# save to file (for your assignment)
plt.savefig("mortgage_schedules.png")

plt.show()
# Save all schedules into one Excel file with multiple sheets using excel writer 

output_path = "Mortgage_Schedules.xlsx"  # corrected spelling

with pd.ExcelWriter(output_path, engine="openpyxl") as writer:
    monthly_df.to_excel(writer, sheet_name="Monthly Payment Schedule", index=False)
    semi_monthly_df.to_excel(writer, sheet_name="Semi-Monthly Payment Schedule", index=False)
    bi_weekly_df.to_excel(writer, sheet_name="Bi-Weekly Payment Schedule", index=False)
    weekly_df.to_excel(writer, sheet_name="Weekly Payment Schedule", index=False)
    rapid_bi_weekly_df.to_excel(writer, sheet_name="Rapid Bi-Weekly Payment Schedule", index=False)
    rapid_weekly_df.to_excel(writer, sheet_name="Rapid Weekly Payment Schedule", index=False)

#print("All mortgage schedules saved to 'Mortgage_Schedules.xlsx'.")

#print(monthly_df.head())
#print(semi_monthly_df.head())
#print(bi_weekly_df.head())
#print(weekly_df.head())
#print(rapid_bi_weekly_df.head())
#print(rapid_weekly_df.head())
#print(len(monthly_df))
