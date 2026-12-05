from mon_imports import *
def charger_df():
    df = pd.read_csv('i_imt_txch_02_data.xlsx' , skiprows=1)
    return df