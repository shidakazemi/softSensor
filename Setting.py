import  pandas as pd

class Setting():

    def group(self):

        df_group = pd.read_csv("projectFiles\\Grouping.csv",header=None, names=['key', 'value'])
        df_value=pd.DataFrame(df_group["value"].dropna())
        if df_value.size!=0:
            dic_group = df_group.set_index('key')['value'].to_dict()
            return dic_group
        else:
            return None


    def parasite(self):
        df_status_ms = pd.read_csv("projectFiles\\Parasite.csv", names=["parasite"])
        df_status_ms=Setting.remove_space(df_status_ms)
        list_parasite=list(df_status_ms.iloc[:,0])
        return list_parasite



    def status_MS(self):
        df_status_ms = pd.read_csv("projectFiles\\MSFlow.csv")
        # df_status_ms=pd.read_excel(self.setting_name, sheet_name="MSFlow")
        df_status_ms=Setting.remove_space(df_status_ms)
        MS_from_DVR=list(df_status_ms["MS_DVR"].dropna())
        MS_from_pattern=list(df_status_ms["MS_Pattern"].dropna())
        dic_ms={"MS_DVR":MS_from_DVR,"MS_Pattern":MS_from_pattern}
        return dic_ms


    @staticmethod
    def remove_space(df):
        # for col in df.columns:
            # df[col] = df[col].str.lstrip()
            # df[col] = df[col].str.rstrip()
            # df[col] = df[col].str.upper()
        return df

    # X_1=[]
    # X_1=["TBS 5717_P","TBS 5716_P","TBS 5715_P","TBS 5714_P","CGS 5688_P","CGS 5688_F"] #[سی جی اس جیم آباد،تپه سلام1،تپه سلام 2،جیم آباد،چغوکی]
    # X_2=["TBS 5760_P","TBS 5757_P","TBS 7257_P","TBS 4711_P","TBS 4807_P","TBS 4061_P","TBS 5436_P","TBS 9978_P","TBS 5916_P","CGS 5738_P","CGS 5738_F"]
    # X_3=["TBS 3878_P","TBS 5786_P","TBS 1536_P","CGS 5773_P","CGS 5773_F"] # [سی جی اس کلات،اراضی شاملو،بهمن،رسالت]