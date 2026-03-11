import papermill as pm
import os

# Danh sách các notebook theo thứ tự
notebooks = [
    "notebooks/01_eda_preprocessing.ipynb",
    "notebooks/02_association_rules.ipynb",
    "notebooks/03_clustering.ipynb",
    "notebooks/04_classification_semisupervised.ipynb",
    "notebooks/05_timeseries_forecasting.ipynb"
]

def run():
    os.makedirs("data/processed", exist_ok=True)
    for nb in notebooks:
        print(f"--- Đang thực thi {nb} ---")
        # Papermill chạy file gốc và lưu kết quả vào chính nó (hoặc file mới)
        pm.execute_notebook(nb, nb) 
    print("Hoàn tất tái lập toàn bộ dự án!")

if __name__ == "__main__":
    run()