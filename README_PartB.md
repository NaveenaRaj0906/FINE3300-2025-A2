Part B of this project reads 12 csv files in a class method and is then followed by other methods that first builds a data frame and then after performs a series of calcuations under vairous other methods to answer a set of quesitons. This program takes the use of pandas, matplotlib, and numpy. To compare annual rates it uses January 2024 and December2024 values to determine which region experienced the specific change. 

the purpose is to help the user determine specifics of the CPI.  

The program runs as follows:
it imports the CP data for all the canadian provinces adn territories in a class innit
then it defines a method that builds the data frame by melting the combined csv files together.This reshapes the csv files to order vertically rather than horizontally. 

The next method is a calculation that calculates the percentage change on average for the indec items: food, shelter, and All-items exclusing food and energy. It reports the numbers up to one decimal. To determine the percentage change it subtracts january 2024 and december 2024 (new-old)/old. It iterates through the data frame and computes the change for each province storing it in a dictinary for easy reference 

Then it idenfies the reigio withthe highest average change in the same cats above. 

Still using All-items the program will look for the equivalnet salart to $100,000 recieved in Ontario in all other provinces or december 2024. This is an inflation measurement using Ontario as the reference point. 

The program then begins to work on wage based questions. in the innit class the program also read the minimum wages csv. using that and the CPI csvs the program will return the highest and lowest minimum wage to the user. To return the highest real minimum wage it takes the nominal wage and divides it by the CPI index for december 2024.

Then the program will compute the annual change in CPI for services across canada and all orher povinces. reporting the numbers up to one decimal place. it takes CPI december 2024 and subtracts it from CPI January 2024 and then divides it by CPI January 2024. 

Within the annual change in service CPI method, the program will at the end return the region that experienced the highest inflation rate to the user. 

To run the program:
Open the pythn file and click run 
The program will automatically run all the methods and functions within the class and print it at the end in the terminal window 



Author: Naveena Rajcumar 
Course: FINE 3300