class Case_data_Analysis:
    import pandas as pd
    import pandas as pd

    def __init__(self, file_path):
        self.file_path = file_path
        self.df = None

    @property
    def data_loader(self):
        try:
            # Setting low_memory=False to handle mixed data types in columns
            self.df = Case_data_Analysis.pd.read_csv(self.file_path, low_memory=False)
            print("Dataset loaded successfully.")
            print(f"The data has {self.df.shape[0]} observations and {self.df.shape[1]} variables.")
        except FileNotFoundError:
            print(f"Error: The file at {self.file_path} was not found.")
        except Exception as e:
            print(f"An error occurred while loading the file: {e}")

    def display_dataset(self, mode = None, n = None):
        self.mode = input('Please enter display format: (head, tail, sample): ')
        self.n = int(input('Please enter number of rows needed eg 5: '))
        if self.df is not None and not self.df.empty:
            if self.mode == 'head':
                print(f"\nFirst {self.n} rows of the DataFrame:")
                return self.df.head(self.n)
            elif self.mode == 'tail':
                print(f"\nLast {self.n} rows of the DataFrame:")
                return self.df.tail(self.n)
            elif self.mode == 'sample':
                print(f"\nA sample of {self.n} rows of the DataFrame:")
                return self.df.sample(self.n)
            elif self.mode == 'full':
                return self.df
            else:
                print(f"Invalid mode '{self.mode}'. Please use 'head', 'tail', or 'full'.")
        else:
            print("Error: No data loaded. Cannot display data.")


    @property
    def View_data_columns(self):
        try:
            if self.df is not None and not self.df.empty:
                print('The dataset columns are-;')
                for col in self.df.columns:
                    print(f'\t{col}')
        except FileNotFoundError:
            print(f"Error: The file at {self.file_path} was not found.")
        except Exception as e:
            print(f"An error occurred while loading the file: {e}")

    def Checking_missing_values(self,mode = None):
        try:
            self.mode = input('Please enter the output mode (numbers or %): ')
            if self.df is not None  and self.mode  == "numbers":
                for key, value in self.df.isna().sum().items():
                    print(f"{key}  -----------------------------------------------------------> {value}")
            elif self.df is not None and self.mode == '%':
                for key, value in (self.df.isna().sum() / len(self.df) * 100 ).items():
                    print(f'{key}  -----------------------------------------------------------> {value}')
        except FileNotFoundError:
            print(f"Error: The file at {self.file_path} was not found.")
        except Exception as e:
            print(f"An error occurred while loading the file: {e}")

    def check_duplicates(self):
        try:
            if self.df is not None and not self.df.empty:
                print(f"The dataset has {self.df.duplicated().sum()} duplicates")
                duplicated_df = input('Do you want to see the duplicated dataset (Yes or No): ')
                if duplicated_df == 'Yes':
                    print(f'The duplicated dataset is as below')
                    return self.df[self.df.duplicated()]
                elif duplicated_df == 'No':
                    return None
                else:
                    print('You entered a wrong choice')
        except FileNotFoundError:
            print(f'Error: The file at {self.file_path} was not found')
        except Exception as e:
            print(f'An error occurred while loading the file:  {e}') 

    @property
    def data_transformation(self):
        try:
            if self.df is not None and not self.df.duplicated().empty:
                self.df.drop_duplicates(inplace=True)
                print('Duplicates have been dropped successfully')
            else:
                print(f"The dataset has no duplicates")
        except FileNotFoundError:
            print(f"Error: The file {self.file_path} was not found")
        except Exception as e:
            print(f'An error occured while loading the file: {e}')