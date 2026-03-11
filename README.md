# Phân tích và Dự báo Doanh số Siêu thị

Dự án thực hiện quy trình khai phá dữ liệu (Data Mining) hoàn chỉnh từ tiền xử lý, phân tích hành vi khách hàng đến dự báo doanh số.


## 1. Cấu trúc dự án
- `configs/`: File `params.yaml` chứa tham số cấu hình hệ thống.
- `data/`: 
    - `raw/`: Thư mục lưu file `train.csv` (người dùng tự thêm vào).
    - `processed/`: Dữ liệu đã làm sạch và các file đặc trưng sau xử lý.
- `notebooks/`: 5 Notebook thực hiện phân tích theo tuần tự.
- `src/`: Các module xử lý logic (`data_cleaner.py`, `models.py`, `evaluator.py`, `features.py`).
- `scripts/`: Chứa script thực thi tự động toàn bộ quy trình.

## 2. Dữ liệu
Dự án sử dụng bộ dữ liệu [Sales Forecasting](https://www.kaggle.com/datasets/rohitsahoo/sales-forecasting).
*Lưu ý:* File dữ liệu không được đính kèm trong repo. Hãy tải file `train.csv` và đặt vào thư mục `data/raw/train.csv` trước khi chạy chương trình.

## 3. Cài đặt môi trường
Cài đặt các thư viện cần thiết bằng lệnh:
```bash
pip install -r requirements.txt