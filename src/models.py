import pandas as pd
from sklearn.cluster import KMeans
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler

class ModelTrainer:
    def __init__(self, config):
        self.config = config

    def run_clustering(self, rfm_df):
        scaler = StandardScaler()
        # Chỉ lấy 3 cột số để phân cụm
        rfm_scaled = scaler.fit_transform(rfm_df[['Recency', 'Frequency', 'Monetary']])
        
        kmeans = KMeans(
            n_clusters=self.config['clustering']['n_clusters'],
            random_state=self.config['clustering']['random_state'],
            n_init=10
        )
        clusters = kmeans.fit_predict(rfm_scaled)
        
        result_df = rfm_df.copy()
        result_df['Cluster'] = clusters
        return result_df, kmeans
    
    def run_classification(self, df_rfm):
        X = df_rfm[['Recency', 'Frequency', 'Monetary']]
        y = df_rfm['Cluster']
        
        X_train, X_test, y_train, y_test = train_test_split(
            X, y, 
            test_size=self.config['models']['test_size'], 
            random_state=42
        )
        
        clf = RandomForestClassifier(
            n_estimators=self.config['models']['rf_estimators'],
            random_state=42
        )
        clf.fit(X_train, y_train)
        
        return clf, X_test, y_test