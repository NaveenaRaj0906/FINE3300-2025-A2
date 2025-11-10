'''
Naveena Rajcumar 220285722: FINE 3300 ASSIGNMENT #2 
PART B: Consumer Price Index 
FINEThis program works with multiple csv files tied to CPI across canada and indiidual provinces. It generates a master data frame 
by attaching all the csv files into one and rearranging to only show the item, month,jursidiction, and cip in vertical form. 
additonally it uses that data frame in individual methods to report teh average month to month rate for food, shelter, and all items excluding food and energy
it also states which province experiences the highest avergage change in the same cats 
using all items in cpi number it reports the equivalent salary to $100,000 recieved in ontario for all provinces 
reports the highest and lowest nominal wage and the highest real minimum wage 
compute the annual change in cpi for services across canada and which region experinced the highest inflation in services 
This program uses pandas and numpy 
'''
import pandas as pd
import numpy as np

# establish the data folder that the files are located in: located in folder A2 Data_Locate which is located in folder A2 Data
data_folder = "A2 Data/A2 Data_Locate"

# Define class CPI data to read files and distinguish jusrisdictions 
class CPIData:
    def __init__(self, data_folder):
        # read all 11 CSVs Individually 
        # read Canadian CPI csv file (Holds all CPI info for the whole country all together) found in the data folder previously stated 
        self.df_can = pd.read_csv(f"{data_folder}/Canada.CPI.1810000401.csv")
        # read the CPI csv file for Alberta 
        self.df_AB  = pd.read_csv(f"{data_folder}/AB.CPI.1810000401.csv")
        # read the CPI csv file for British Colombia 
        self.df_BC  = pd.read_csv(f"{data_folder}/BC.CPI.1810000401.csv")
        # read the CPI csv file for Manitoba 
        self.df_MB  = pd.read_csv(f"{data_folder}/MB.CPI.1810000401.csv")
        # read the CPI csv file for New Brunswick 
        self.df_NB  = pd.read_csv(f"{data_folder}/NB.CPI.1810000401.csv")
        # read the CPI csv file for New Foundland 
        self.df_NL  = pd.read_csv(f"{data_folder}/NL.CPI.1810000401.csv")
        # read the CPI csv file for Nova Scotia 
        self.df_NS  = pd.read_csv(f"{data_folder}/NS.CPI.1810000401.csv")
        # read the CPI csv file for Ontario
        self.df_ON  = pd.read_csv(f"{data_folder}/ON.CPI.1810000401.csv")
        # read the CPI csv file for PEI
        self.df_PEI = pd.read_csv(f"{data_folder}/PEI.CPI.1810000401.csv")
        # read the CPI csv file for Quebec 
        self.df_QC  = pd.read_csv(f"{data_folder}/QC.CPI.1810000401.csv")
        # read the CPI csv file for Sascatchewan
        self.df_SK  = pd.read_csv(f"{data_folder}/SK.CPI.1810000401.csv")
        #read the minimum wages csv 
        self.df_wages = pd.read_csv(f"{data_folder}/MinimumWages.csv")
        # add Jurisdiction column for Canada 
        self.df_can["Jurisdiction"] = "Canada"
        # add the Jurisdiction column for Alberta
        self.df_AB["Jurisdiction"]  = "Alberta"
        # add the Jurisdiction column for British Columbia 
        self.df_BC["Jurisdiction"]  = "British Columbia"
        # add the Jursidiction column for Manitoba 
        self.df_MB["Jurisdiction"]  = "Manitoba"
        # add the Jurisdiction column for New Brunswick
        self.df_NB["Jurisdiction"]  = "New Brunswick"
        # add the Jurisdiction column for Newfoundland 
        self.df_NL["Jurisdiction"]  = "Newfoundland and Labrador"
        # add the Jurisdiction column for Nova Scotia 
        self.df_NS["Jurisdiction"]  = "Nova Scotia"
        # add the Jurisdiction column for Ontario
        self.df_ON["Jurisdiction"]  = "Ontario"
        # add the Jurisdiction column for PEI
        self.df_PEI["Jurisdiction"] = "Prince Edward Island"
        # add the Jurisdiction column for Quebec 
        self.df_QC["Jurisdiction"]  = "Quebec"
        # add the Jurisdiction column for Saskatchewan
        self.df_SK["Jurisdiction"]  = "Saskatchewan"

    # define a method to combine all the data frames that contain the CPI 
    def combine(self):
        # concatinate the dfs togehter and hold in the df_all variable to create one whole data frame 
        df_all = pd.concat([
            self.df_can,
            self.df_AB,
            self.df_BC,
            self.df_MB,
            self.df_NB,
            self.df_NL,
            self.df_NS,
            self.df_ON,
            self.df_PEI,
            self.df_QC,
            self.df_SK
        ], ignore_index=True)  # ignore the index to get rid of the row numbers from all the files that are combined 

        # reshape the new data frame made 
        month_cols = df_all.columns[1:-1]  # everything after 'Item' and before 'Jurisdiction'
        # use melt to transform the data : data from horizontal horizon to vertical 
        df_all = df_all.melt(
            id_vars=['Item', 'Jurisdiction'],  # keep these as-is
            value_vars=month_cols,             # melt the month columns straight down instead of across as shown in the excel
            var_name='Month',                  # new column name
            value_name='CPI'                   # new column name
        )

        # reorder columns and hold in the same variable 
        df_all = df_all[['Item', 'Month', 'Jurisdiction', 'CPI']]
        # return the data frame all variable 
        return df_all

    # New Method: calculate average month-to-month % change
    def avg_monthly_changes(self):
        """Calculate the average month-to-month percent change in Food, Shelter,
        and All-items excluding food and energy for Canada and each province."""
        # make a dictionary of all DataFrames in the class for a shortct use 
        dfs = {
            "Canada": self.df_can,
            "Alberta": self.df_AB,
            "British Columbia": self.df_BC,
            "Manitoba": self.df_MB,
            "New Brunswick": self.df_NB,
            "Newfoundland and Labrador": self.df_NL,
            "Nova Scotia": self.df_NS,
            "Ontario": self.df_ON,
            "Prince Edward Island": self.df_PEI,
            "Quebec": self.df_QC,
            "Saskatchewan": self.df_SK
        }

        # items we want to calculate
        items = ["Food", "Shelter", "All-items excluding food and energy"]
        province_avgs = {}
        # loop through each province for the amount of items listed 
        for region, df in dfs.items():
            #print the avergae month to month change for the region being looked at as a string 
            print("Average Month-to-Month Change for " + region + ":")
            #for each item in the items vairable do the following 
            for item in items:
                # pick that one item and store it in row vairable 
                row = df[df["Item"] == item]
                #if the row does not equal one of the items in the list to calculate then continue without doing anythign 
                if row.empty:
                    continue
                # find the month columns (everything except 'Item' and 'Jurisdiction')
                month_cols = row.columns[1:-1]
                # get CPI values as a list of floats
                values = row.iloc[0][month_cols].astype(float).values
                # calculate month-to-month % changes (new-old/old)
                pct_changes = ((values[1:] - values[:-1]) / values[:-1]) * 100
                # compute the average and round to 1 decimal
                avg_change = round(pct_changes.mean(), 1)
                #print the item that is being calculated and the corresponding average month to month change as a string 
                print(item + ": " + str(avg_change) + "%")
        # for each region in the data frame items         
        for region, df in dfs.items():
            #set the toal variable as 0 to be used later 
            total = 0
            #set the counter variable as 0 to be used later 
            count = 0
            #for each item in the items being calculated 
            for item in items:
                #pick one item and store it in the row variable only if that item is exactly the same as something in the list of items 
                row = df[df["Item"] == item]
                #if the item does not equal items then continue without doing anything 
                if row.empty:
                    continue
                #find th emont columns -- everything except item and jurisdiction (new and old )
                month_cols = row.columns[1:-1]
                #get the CPI values as a list of floats 
                values = row.iloc[0][month_cols].astype(float).values
                #calculate the month to month % changes (new-old/old)
                pct_changes = ((values[1:] - values[:-1]) / values[:-1]) * 100
                #get the average change 
                avg_change = pct_changes.mean()
                #add the average change to total 
                total += avg_change
                #add one to counter 
                count += 1
            # if count is greater than zero then divide the total by count     
            if count > 0:
                province_avgs[region] = total / count
        #declare a max_region and max_value variavle to look through the dictionary and pick the province with the highest value 
        max_region = max(province_avgs, key=province_avgs.get)
        max_value = round(province_avgs[max_region], 1)   
        #print the province with the highest overall average cpi change based on max region and concatentte to the corresponding value  
        print("\nProvince with the highest overall average CPI change: " + str(max_region) + " (" + str(round(max_value, 1)) + "%)")
    #define a new method to calculate the equivalents for each jurisdiction in relation to Ontario (base 100,000)    
    def salary_equivalent_dec2024(self, base_salary=100000):
       
        # map the names of the jurisdictions to the dataframes we already read in __init__
        dfs = {
           # "Canada": self.df_can,
            "Alberta": self.df_AB,
            "British Columbia": self.df_BC,
            "Manitoba": self.df_MB,
            "New Brunswick": self.df_NB,
            "Newfoundland and Labrador": self.df_NL,
            "Nova Scotia": self.df_NS,
            "Ontario": self.df_ON,
            "Prince Edward Island": self.df_PEI,
            "Quebec": self.df_QC,
            "Saskatchewan": self.df_SK
        }

        # this is the month/column that will be used to calculate the equivalent salaries 
        month_col = "24-Dec"  

        #hold the dataframe that read Ontario CPI in innit in a new variable 
        on_df = self.df_ON
       #all items row in ontario variable to get all the all items values in ontario 
        on_all_items_row = on_df[on_df["Item"] == "All-items"]
       #convert the data type gotten in on_all_items_row to a float and extract that one all items cpi number for ontario in december 2024
        on_cpi_dec = float(on_all_items_row[month_col].values[0])
        #print statement for equivalent salary: header to introduce the rest of the provinces values that are equivalent 
        print("\nEquivalent salary to $100,000 in Ontario (using All-items CPI, Dec 2024):")
        

        #loop through every province and scale the salary
        #for each region in data frames items
        for region, df in dfs.items():
            #variable to store the cpi for all items in the items column
            all_items_row = df[df["Item"] == "All-items"]
            #if the row in the items column does not == all items then continue the code without doing anyting 
            if all_items_row.empty:
                continue
            #get all items cpi value for december 2024 on the looped province         
            prov_cpi_dec = float(all_items_row[month_col].values[0])
            #calculate the equivalent salary 
            # salary = base_salary * (prov_cpi / ontario_cpi)
            equiv_salary = base_salary * (prov_cpi_dec / on_cpi_dec)

            # round to nearest dollar
            equiv_salary = round(equiv_salary, 0)
            #print the equivalent salary for each province relative to the ontario base of $100,000
            print(region + ": $" + str(round(equiv_salary)))
    #define a method to calculate the highest and lowest nominal minimum wage and the highest real minimum wage
    def min_wage_report(self):
        #put self data frame wages var from innit in a new wages variable to use in method 
        wages = self.df_wages.copy()
        #in the data frame wages read in the class the column minimum wage is now a type float 
        wages["Minimum Wage"] = wages["Minimum Wage"].astype(float)
        #find the maximum minimum wage usding the identify max forumla 
        max_nom_idx = wages["Minimum Wage"].idxmax()
        #find the lowest minimum wage using the identify minimum formula 
        min_nom_idx = wages["Minimum Wage"].idxmin()
        #fetch the entire row for the province with the highest nominal minimum wage 
        max_row = wages.loc[max_nom_idx]
        #fetch the entire row for the province with the lowest nominal minimum wage 
        min_row = wages.loc[min_nom_idx]

       #print the highest nominal minimum wage and show the wage by presenting row with the highest wage rounded to two decimals 
        print("Highest nominal minimum wage: " + str(max_row["Province"]) + " ($" + str(round(max_row["Minimum Wage"], 2)) + ")")
        #print the lowest nominal minimm wage and show the wage by presenting row with the lowest wage rounded to two decimals 
        print("Lowest nominal minimum wage: " + str(min_row["Province"]) + " ($" + str(round(min_row["Minimum Wage"], 2)) + ")")

        # map real minimum wage using Dec 2024 All-items CPI
        dfs = {
            "AB": self.df_AB,
            "BC": self.df_BC,
            "MB": self.df_MB,
            "NB": self.df_NB,
            "NL": self.df_NL,
            "NS": self.df_NS,
            "ON": self.df_ON,
            "PEI": self.df_PEI,
            "QC": self.df_QC,
            "SK": self.df_SK
        }
        #look for specific time: decempber 2024 
        month_col = "24-Dec"
        #establish a empty list 
        real_values = []
        #go through each row in wages using the pandas method iterrows 
        for i, row in wages.iterrows():
            #store whcih province each row is refering to from the province column in the province code variable 
            prov_code = row["Province"]
            nominal = float(row["Minimum Wage"])
            #if the provincial code is not in the cpi map continue without doing anything 
            if prov_code not in dfs:
                continue
            #df prov var set to hold the cpi map provincial codes 
            df_prov = dfs[prov_code]
            #if the item being looked at in the loop == All Items in the row of the CPI csv then do something 
            all_items_row = df_prov[df_prov["Item"] == "All-items"]
            #if they do not match then do nothing and let the code continue 
            if all_items_row.empty:
                continue
            #get all items CPI value for december 2024 in the current province and convert it to a float 
            prov_cpi_dec = float(all_items_row[month_col].values[0])
            # real = nominal / price level
            real_wage = nominal / prov_cpi_dec
            #put the province that is being looked at and the real wage together 
            real_values.append((prov_code, real_wage))
        #make sure that the list of real wage values are not empty 
        if len(real_values) > 0:
            # pick the province with highest real minimum wage
            highest_real = max(real_values, key=lambda x: x[1])
            prov_code = highest_real[0]
            real_wage = highest_real[1]
            #print the province wiht the highest real minimum wage with the real wage next to it 
            print("Highest real minimum wage: " + prov_code + " (" + str(round(real_wage, 4)) + ")")

    # define new method to calculate the change in CPI for Services (Jan 2024 to Dec 2024)
    def services_change_2024(self):
        # dictionary of all the CPI dataframes
        dfs = {
            "Canada": self.df_can,
            "Alberta": self.df_AB,
            "British Columbia": self.df_BC,
            "Manitoba": self.df_MB,
            "New Brunswick": self.df_NB,
            "Newfoundland and Labrador": self.df_NL,
            "Nova Scotia": self.df_NS,
            "Ontario": self.df_ON,
            "Prince Edward Island": self.df_PEI,
            "Quebec": self.df_QC,
            "Saskatchewan": self.df_SK
        }

        # columns for the months used in the calculation
        jan_col = "24-Jan"   # January 2024 column
        dec_col = "24-Dec"   # December 2024 column

        # print a header to introduce the return answers of the function 
        print("\nChange in CPI for Services (Jan 2024 to Dec 2024):")

        # dictionary to store each region's change so we can find the highest later
        service_changes = {}

        # loop through each province and Canada
        for region, df in dfs.items():
            # select only the row for Services
            row = df[df["Item"] == "Services"]
            # if there is no Services row, skip
            if row.empty:
                continue
            # make sure both columns exist in the data
            if jan_col not in row.columns or dec_col not in row.columns:
                print(region + ": missing 24-Jan or 24-Dec in file")
                continue
            # get the CPI values for January and December and report them as a float 
            jan_val = float(row[jan_col].values[0])
            dec_val = float(row[dec_col].values[0])

            # avoid division by zero errors by checking using a if statement 
            if jan_val == 0:
                print(region + ": cannot compute (Jan value is 0)")
                continue

            # calculate annual percent change using ((Dec - Jan) / Jan) * 100
            change_pct = ((dec_val - jan_val) / jan_val) * 100

            # round to 1 decimal place
            change_pct = round(change_pct, 1)

            # save it so we can pick the highest one later
            service_changes[region] = change_pct

            # print the result for the region
            print(region + ": " + str(change_pct) + "%")

        # after looping through everything, find the highest Services inflation
        #if the length of the services changes is greater than 0 then do something (look for the max inflation)
        if len(service_changes) > 0:
            #get the value of the serviice changes that is the largest out of all when the loop is ran 
            max_region = max(service_changes, key=service_changes.get)
            #round the max region value to the nearest tenth 
            max_value = round(service_changes[max_region], 1)
            #print the region with the highest inflation in services and the rate 
            print("\nRegion with the highest inflation in Services: " + max_region + " (" + str(max_value) + "%)")
        else:
            print("\nCould not calculate services inflation — missing data.")

# run the method created to produce the master data frame chart
# run the methods createds 
# if statement: IF file is being run directly not being imported elsewhere
if __name__ == "__main__":
    # create an object to use the innit created 
    cpi_obj = CPIData(data_folder)
    # call the combine method created 
    df_cpi_all = cpi_obj.combine()
    # print the first 12 rows of the master data frame created and ignore the counter index from the furtest left side that counts the rows
    print(df_cpi_all.head(12).to_string(index=False))

    # call average monthly changes method 
    cpi_obj.avg_monthly_changes()
    # call the equivalent salaries method 
    cpi_obj.salary_equivalent_dec2024(100000)
    # call the minimum wage method 
    cpi_obj.min_wage_report()
    # call the method that calculates the annual change in cpi for services 
    cpi_obj.services_change_2024()
