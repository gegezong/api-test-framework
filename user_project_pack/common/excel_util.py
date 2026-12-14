import pandas as pd
import os


class ExcelUtil:
    @staticmethod
    def read(sheet_name):
        # 自动获取项目根目录
        base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        file_path = os.path.join(base_dir, "data", "api_data.xlsx")
        df = pd.read_excel(file_path, sheet_name=sheet_name)
        df = df.fillna("")
        return df.to_dict("records")
