#Import the 'pandas' library with alias 'pd'
import pandas as pd
#Import the 'pyplot' module from 'matplotlib' library with alias 'plt'
import matplotlib.pyplot as plt
#Import the 'datetime' library
import datetime
#Import CSV file as DataFrame
df1=pd.read_csv("brewery_data_complete.csv")
df2=pd.read_csv("brewery_data.csv")
#Booting interface 
print("======= Brewery Operations and Market Analysis =======")
print("Welcome to our brewery!!","This is where magic happens...","Now without further ado let's get straight to brewing ;)","..because it takes time to brew something good",sep="\n")
#Define required variables for the program 
oo="Operation Operated:"
dt=datetime.datetime.now()
yes="yesYES"
start=yes
#Create while loop for operations
while start in yes:
    print('''So which of the following operations would you like to perform?
1. Read CSV file
2. Data Manipulation
3. Data Analysis
4. Data Visualisation
5. Exit
Please enter the number corresponding to your choice (1/2/3/4/5)''')
    choice1=input()
##Read CSV file
    while choice1=="1":
        print('''Which file would you prefer to examine?
a. DataFrame 1
b. DataFrame 2
Please enter the respective alphabet (a/b)''')
        choice2=input()
#Read dataframe 1
        if choice2 in "aA":
            print(df1)
#Read dataframe 2
        elif choice2 in "bB":
            print(df2)
#When the user fails to enter a valid input
        else:
            print("Your input does not match accepted values, would you like to enter your choice again? (yes/no)")
            choice3=input()
            if choice3 in yes:
                  continue
            else:
                break
        print(oo,dt)
        break
##Data Manipulation
    while choice1=="2":
        print('''Which of the following operations would you like to perform?
a. Add a new row
b. Add a new column
c. Delete a row
d. Delete a column
e. Modify values of a row
f. Modify values of a column
g. Modify single value
Please enter the respective alphabet (a/b/c/d/e/f/g)''')
        choice4=input()
#Add a new row
        if choice4 in "aA":
            df1.loc[25000]=[5529707,"5/15/2020 22:17","Sour","Pints","Whitefield",11,16.49159163,4.902037863,1.07180117,4.958025202,57,17,"1:0.42:0.29",3350,18442.95723,7.138056568,86.78411461,4.156384909,2.769261963,2.133792061]
            print("New row added successfully.")
            print("Do you wish to see the change? (yes/no)")
            choice5=input()
            if choice5 in yes:
                print(df1)
#Add a new column
        elif choice4 in "bB":
            df1["Profit"]=(df1["Total_Sales"]*20)/100
            print("New column 'Profit' added successfully.")
            print("Do you wish to see the change? (yes/no)")
            choice6=input()
            if choice6 in yes:
                print(df1)
#Delete a row
        elif choice4 in "cC":
            choice7=int(input("Which row index is to be deleted? (0~24999)"))
            while choice7 not in range(0,25000):
                print("Please enter a valid row index from the range 0 to 25000")
                choice7=int(input())
            df1.drop(choice7,axis=0,inplace=True)
            print("Row on index",choice7,"deleted successfully.")
            print("Do you wish to see the change? (yes/no)")
            choice8=input()
            if choice8 in yes:
                print(df1)
#Delete a column
        elif choice4 in "dD":
            print(df1.columns)
            print("Which column is to be deleted? (let's be case sensitive for the aesthetic..)")
            choice9=input()
            while choice9 not in df1.columns:
                print("Please enter a valid column name for deletion")
                choice9=input()
            df1.drop(choice9,axis=1,inplace=True)
            print(choice9,"column deleted successfully.")
            print("Do you wish to see the change? (yes/no)")
            choice10=input()
            if choice10 in yes:
                print(df1)
#Modify values of a row
        elif choice4 in "eE":
            df1.iloc[0]=[8698143,"1/2/2020 11:08","Lager","Kegs","Marathahalli",15,19.22864132,5.089566336,1.049564219,5.30577924,30,13,"1:0.36:0.30",2209,17025.11132,7.406729092,82.5457725,3.022919836,1.832832546,4.472217932]
            print("Values of row on index '0' modified successfully.")
            print("Do you wish to see the change? (yes/no)")
            choice11=input()
            if choice11 in yes:
                print(df1)
#Modify values of a column
        elif choice4 in "fF":
            df1["Total_Sales"]+=(df1["Total_Sales"]*50)/100
            print("Values of column 'Total_Sales' added successfully.")
            print("Do you wish to see the change? (yes/no)")
            choice12=input()
            if choice12 in yes:
                print(df1)
#Modify single value
        elif choice4 in "gG":
            df1.loc[0:"SKU"]="Pints"
            print("Value of row index '0', column 'SKU' changes to 'Pints'")
            print("Do you wish to see the change? (yes/no)")
            choice13=input()
            if choice13 in yes:
                print(df1)
#When the user fails to enter a valid input
        else:      
            print("Your input does not match accepted values, would you like to enter your choice again? (yes/no)")
            choice14=input()
            if choice14 in yes:
                  continue
            else:
                break
        print(oo,dt)
        break
##Data Analysis
    while choice1=="3":
        print('''Which of the following tasks would you like to analyse?
a. Display first n rows
b. Display last n rows
c. Display even numbered rows
d. Display odd numbered columns
e. Display shape, size and information
f. Display asked value
Please enter the respective alphabet (a/b/c/d/e/f)''')
        choice15=input()
#Display first n rows
        if choice15 in "aA":
            print("How many rows would you like to be displayed?")
            n1=int(input())
            print(df1.head(n1))           
#Display last n rows
        elif choice15 in "bB":
            print("How many rows would you like to be displayed?")
            n2=int(input())
            print(df1.tail(n2))
#Display even numbered rows
        elif choice15 in "cC":
            print(df1.loc[::2])
#Display odd numbered columns
        elif choice15 in "dD":
            print(df1.iloc[:,1::2])
#DIsplay shape, size and information
        elif choice15 in "eE":
            print("Shape of dataframe",df1.shape,"\n","Size of dataframe",df1.size,"","Information of dataframe",df1.describe,sep="\n")
#Display asked value
        elif choice15 in "fF":
            print(df1.columns)
            choice16=input("Which column would you like to examine?")
            choice17=int(input("And which row index should be presented?"))
            print(df1.loc[choice17,choice16])
#When the user fails to enter a valid input
        else:
            print("Your input does not match accepted values, would you like to enter your choice again? (yes/no)")
            choice18=input()
            if choice18 in yes:
                  continue
            else:
                break
        print(oo,dt)
        break
##Data Visualisation
    while choice1=="4":
        df3=pd.read_csv("brewery.csv")
        print('''Which of the following graphical method would you like to visualise the data?
a. Bar chart
b. Line chart
c. Histogram
d. Pie chart
Please enter the respective alphabet (a/b/c/d)''')
        choice19=input()
#Bar Chart
        if choice19 in "aA":
            df3.loc[:,:"Quality_Score"].plot(kind="bar")
            plt.title("Characteristics of Different Beer Styles")
            plt.xticks(df3.index,df3.Beer_Style)
            plt.xlabel("Beer Style")
            plt.ylabel("Values")
            plt.show()
#Line Chart
        elif choice19 in "bB":
            df3.loc[:,:"Quality_Score"].plot(kind="line",linewidth=2)
            plt.title("Variation in Characteristics of Different Beer Styles")
            plt.xticks(df3.index,df3.Beer_Style)
            plt.xlabel("Beer Style")
            plt.ylabel("Values")
            plt.show()
#Histogram
        elif choice19 in "cC":
            df3.loc[:,:"Quality_Score"].plot(kind="hist",fill=False,linestyle="--",edgecolor="r")
            plt.show()
#Pie Chart
        elif choice19 in "dD":
            df3.index=df3.Beer_Style
            df3.plot(kind="pie",y="Volume_Produced",autopct="%.2f",legend=False)
            plt.title("Percentage of Volume Produced for Different Beer Styles")
            plt.ylabel("")
            plt.show()
#When the user fails to enter a valid input
        else:
            print("Your input does not match accepted values, would you like to enter your choice again? (yes/no)")
            choice20=input()
            if choice20 in yes:
                  continue
            else:
                break
        print(oo,dt)
        break
##Exit
    while choice1=="5":
        print("See you soon! Hope to brew something new next time :)")
        break
#When the user don't even know what they want
    if choice1 not in "12345":
        print("Your input does not match accepted values, would you like to enter your choice again? (yes/no)")
        choice21=input()
        if choice21 in yes:
            continue
        print("Ok bye.")
        break
#Go again? (Hell yes!!)
    if choice1!="5":
        print("Well wanna do some more brewing? (yes/no)")
        choice22=input()
        if choice22 in yes:
            continue
        print("See you soon! Hope to brew something new next time :)")   
    break
