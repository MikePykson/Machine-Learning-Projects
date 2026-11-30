import pandas as pd
class Config:
    def __init__(self,data):
        self.data = pd.read_csv(data)

    def edit(self,index,title,change):
        self.data.iloc[index,self.data.columns.get_loc("rained")] = change