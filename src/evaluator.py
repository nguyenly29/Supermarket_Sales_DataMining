import matplotlib.pyplot as plt
import seaborn as sns

class Evaluator:
    @staticmethod
    def plot_clusters(rfm_with_clusters):
        plt.figure(figsize=(10, 6))
        sns.scatterplot(
            data=rfm_with_clusters, 
            x='Recency', y='Monetary', 
            hue='Cluster', palette='viridis'
        )
        plt.title('Phân cụm khách hàng theo Recency và Monetary')
        plt.show()

    @staticmethod
    def plot_loss_curve(history):
        # Dành cho phần phân lớp hoặc chuỗi thời gian
        plt.plot(history)
        plt.title('Đường cong lỗi (Loss Curve)')
        plt.show()