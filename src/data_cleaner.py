import pandas as pd
import yaml
import os # Thêm thư viện này

class DataCleaner:
    def __init__(self, config_path):
        with open(config_path, 'r') as f:
            self.config = yaml.safe_load(f)
            
    def load_data(self):
        # Lưu ý: paths trong params.yaml nên dùng đường dẫn phù hợp với nơi chạy notebook
        df = pd.read_csv(self.config['paths']['raw_data'])
        for col in self.config['data_cleaning']['date_columns']:
            df[col] = pd.to_datetime(df[col], dayfirst=True)
        return df

    def clean(self, df):
        df = df.fillna(self.config['data_cleaning']['fill_na_cols'])
        df = df.drop_duplicates()
        return df

    def save_processed(self, df):
        # Lấy đường dẫn từ config
        file_path = self.config['paths']['processed_data']
        
        # Tự động tạo thư mục cha (data/processed) nếu nó chưa tồn tại
        directory = os.path.dirname(file_path)
        if not os.path.exists(directory):
            os.makedirs(directory)
            print(f"Đã tạo thư mục: {directory}")
            
        # Lưu file
        df.to_csv(file_path, index=False)
        print(f"Đã lưu dữ liệu sạch tại: {file_path}")