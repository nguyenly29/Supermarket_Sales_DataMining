import pandas as pd

class FeatureBuilder:
    @staticmethod
    def build_rfm(df):
        # Giả định ngày hiện tại là sau ngày cuối cùng trong data 1 ngày
        snapshot_date = df['Order Date'].max() + pd.DateOffset(days=1)
        
        rfm = df.groupby('Customer ID').agg({
            'Order Date': lambda x: (snapshot_date - x.max()).days,
            'Order ID': 'count',
            'Sales': 'sum'
        })
        
        rfm.columns = ['Recency', 'Frequency', 'Monetary']
        return rfm

    @staticmethod
    def build_basket(df):
        # Tạo ma trận giỏ hàng (Basket) theo Order ID và Sub-Category
        basket = (df.groupby(['Order ID', 'Sub-Category'])['Sales']
                  .sum().unstack().reset_index().fillna(0)
                  .set_index('Order ID'))
        
        # Chuyển sang kiểu Boolean (True/False)
        return basket.applymap(lambda x: True if x > 0 else False)