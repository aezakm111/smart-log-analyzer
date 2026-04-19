import json
import csv
import os
class Storage:
    def __init__(self):
        self.default_json = "result.json"
        self.default_csv = "result.csv"
    def save_json(self,result,file_name: str) -> None:
        try:
            with open(file_name,'r',encoding='utf-8') as f:
                data=json.load(f)
        except FileNotFoundError:
            data=[]

        data.append(result)

        with open(file_name,'w',encoding='utf-8') as f:
            json.dump(data, f, indent=4, ensure_ascii=False)

    def save_csv(self,result,file_name: str) -> None:
        columns = list(result.keys())
        file_exists = os.path.isfile(file_name)
        with open(file_name,'a',newline='',encoding='utf-8') as f:
            writer = csv.DictWriter(f,fieldnames=columns)
            if not file_exists:
                writer.writeheader()
            writer.writerow(result)

    def read_json(self,file_name: str) ->list[dict]:
        try:
            with open(file_name,'r',encoding='utf-8') as f:
                return json.load(f)
        except FileNotFoundError:
            return []