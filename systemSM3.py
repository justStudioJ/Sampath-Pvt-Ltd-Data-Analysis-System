import matplotlib.pyplot as plt
import pandas as pd
from abc import ABC, abstractmethod

# Use your original file path
CSV_FILE_PATH = "F:\Esoft\Assessment 1\Pasindu_Sadaruwan\Sem_4\APDP\PY\APDP.csv"

class Analysis(ABC):
    @abstractmethod
    def performAnalysis(self):
        pass

class BranchAnalysis(Analysis):
    def performAnalysis(self):
        df = pd.read_csv(CSV_FILE_PATH)
        df.columns = df.columns.str.strip()  # Remove extra spaces from column names

        print("Columns in CSV:", df.columns)

        if 'Branch' not in df.columns or 'NoOfProducts' not in df.columns:
            print("Error: Required columns not found in the dataset!")
            return

        result = df.groupby('Branch')['NoOfProducts'].sum().reset_index()

        print(" ______________________________________")
        print(" ")
        print("       📊 MONTHLY SALES SUMMARY")
        print(" ______________________________________")
        print(result.to_string(index=False))

        plt.bar(result['Branch'], result['NoOfProducts'], width=0.6, color=['green', 'blue', 'red'])
        plt.xlabel("Branches")
        plt.ylabel("Sales")
        plt.title("Sales Analysis By Branch")
        plt.show()

class WeeklyAnalysis(Analysis):
    def performAnalysis(self):
        df = pd.read_csv(CSV_FILE_PATH)
        df.columns = df.columns.str.strip()

        if 'Branch' not in df.columns or 'NoOfProducts' not in df.columns or 'Day' not in df.columns:
            print("Error: Required columns (Branch, NoOfProducts, Day) not found!")
            return

        try:
            day1 = int(input("\nEnter the starting day of the week (1-31): "))
            if day1 < 1 or day1 > 31:
                raise ValueError
        except ValueError:
            print("Invalid input! Please enter a valid day between 1 and 31.")
            return

        day2 = day1 + 6
        filtered_df = df.loc[(df['Day'] >= day1) & (df['Day'] <= day2)]

        if filtered_df.empty:
            print(f"No data available for days {day1} to {day2}.")
            return

        result = filtered_df.groupby('Branch')['NoOfProducts'].sum().reset_index()

        print(" ______________________________________")
        print(" ")
        print("       📊 WEEKLY SALES SUMMARY")
        print(" ______________________________________")
        print(result.to_string(index=False))

        plt.bar(result['Branch'], result['NoOfProducts'], width=0.6, color=['green', 'blue', 'red'])
        plt.xlabel("Branches")
        plt.ylabel("Sales")
        plt.title("Weekly Sales Analysis By Branch")
        plt.show()

class PriceAnalysis(Analysis):
    def performAnalysis(self):
        df = pd.read_csv(CSV_FILE_PATH)
        df.columns = df.columns.str.strip()

        if 'Product' not in df.columns or 'Price' not in df.columns or 'Day' not in df.columns:
            print("Error: Required columns (Product, Price, Day) not found!")
            return

        product = input("Enter product name: ")
        filtered_df = df.loc[df['Product'] == product]

        if filtered_df.empty:
            print(f"No data found for the product: {product}")
            return

        x = filtered_df["Day"]
        y = filtered_df["Price"]

        print(" ______________________________________")
        print(" ")
        print("           📊 PRICE ANALYSIS")
        print(" ______________________________________")
        print(filtered_df.to_string(index=False))

        plt.plot(x, y, marker='o')
        plt.xlabel("Time Period")
        plt.ylabel("Price")
        plt.title(f"Price Analysis of {product}")
        plt.show()

class PreferenceAnalysis(Analysis):
    def performAnalysis(self):
        df = pd.read_csv(CSV_FILE_PATH)
        df.columns = df.columns.str.strip()

        if 'Product' not in df.columns or 'NoOfProducts' not in df.columns:
            print("Error: Required columns (Product, NoOfProducts) not found!")
            return

        result = df.groupby(['Product'])[['NoOfProducts']].sum().reset_index()

        print(" ______________________________________")
        print(" ")
        print("      📊 PRODUCT PREFERENCE ANALYSIS")
        print(" ______________________________________")
        print(result.to_string(index=False))

        plt.bar(result['Product'], result['NoOfProducts'], width=0.6, color=['red', 'green', 'blue'])
        plt.xlabel("Products")
        plt.ylabel("Sales")
        plt.title("Preference Analysis")
        plt.show()

class DistributionAnalysis(Analysis):
    def performAnalysis(self):
        df = pd.read_csv(CSV_FILE_PATH)
        df.columns = df.columns.str.strip()

        if 'Branch' not in df.columns or 'NoOfProducts' not in df.columns:
            print("Error: Required columns (Branch, NoOfProducts) not found!")
            return

        result = df.groupby(['Branch']).sum().reset_index()

        print(" ______________________________________")
        print("")
        print("       📊 DISTRIBUTION ANALYSIS    ")
        print(" ______________________________________")
        print(result.to_string(index=False))

        plt.pie(result["NoOfProducts"], labels=result["Branch"], autopct='%1.1f%%')
        plt.title("Distribution Analysis of Enrollments")
        plt.show()

class ProcessStrategy:
    def executeStrategy(self, analysis_object):
        analysis_object.performAnalysis()

class StrategySelector:
    def openMenu(self):
        while True:
            print(" ____________________________________________")
            print(" ")
            print("〽 SAMPATH PVT LTD - Data Analysis System 🔻🔺")
            print(" ____________________________________________")
            print("1 - Analysis By Branch")
            print("2 - Weekly Analysis of Sales")
            print("3 - Price Analysis of Products")
            print("4 - Product Preference Analysis")
            print("5 - Distribution Analysis of Enrollments")
            print("6 - ❌Exit")
            print(" ______________________________________")

            try:
                choice = int(input("Enter Choice (1 - 6): "))
                if choice < 1 or choice > 6:
                    raise ValueError
            except ValueError:
                print("\nInvalid Choice ⚠ Please enter a number between 1 and 6.")
                continue

            ps = ProcessStrategy()

            if choice == 1:
                ps.executeStrategy(BranchAnalysis())
            elif choice == 2:
                ps.executeStrategy(WeeklyAnalysis())
            elif choice == 3:
                ps.executeStrategy(PriceAnalysis())
            elif choice == 4:
                ps.executeStrategy(PreferenceAnalysis())
            elif choice == 5:
                ps.executeStrategy(DistributionAnalysis())
            elif choice == 6:
                print("〽️ SAMPATH (PVT) LTD.")
                print("▫️▫️▫️▫️▫️▫️▫️▫️")
                break

class Admin:
    def __init__(self, username, password):
        self.username = username
        self.password = password

    def login(self):
        print(" ______________________________________")
        print("")
        print("      〽 SAMPATH PVT LTD")
        print("         Data Analysis System")
        print(" ______________________________________")
        un = input("Enter User Name: ")
        pw = input("Enter Password: ")

        if un == self.username and pw == self.password:
            StrategySelector().openMenu()
        else:
            print("⚠️Incorrect User Name OR Password⚠️")

# Main Execution
admin = Admin("psi", "123")
admin.login()A
