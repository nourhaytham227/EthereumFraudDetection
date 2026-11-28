import pandas as pd
from sqlalchemy import create_engine
from sklearn.preprocessing import StandardScaler
from sklearn.model_selection import train_test_split
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.dummy import DummyClassifier
from xgboost import XGBClassifier
from sklearn.svm import SVC
from sklearn.metrics import accuracy_score,confusion_matrix,f1_score, precision_score, recall_score


def calculate_metrics(y_true, y_pred):
    accuracy = accuracy_score(y_true, y_pred)
    precision = precision_score(y_true, y_pred, average='weighted')
    recall = recall_score(y_true, y_pred, average='weighted')
    f1 = f1_score(y_true, y_pred, average='weighted')
    cm = confusion_matrix(y_true, y_pred)
    
    return accuracy, precision, recall, f1, cm


def get_all_models_metrics():
    return {
        "Dummy Classifier": f"Accuracy: {models_metrics['Dummy Classifier'][0]:.2f}, Precision: {models_metrics['Dummy Classifier'][1]:.2f}, Recall: {models_metrics['Dummy Classifier'][2]:.2f}, F1 Score: {models_metrics['Dummy Classifier'][3]:.2f}",
        "Logistic Regression": f"Accuracy: {models_metrics['Logistic Regression'][0]:.2f}, Precision: {models_metrics['Logistic Regression'][1]:.2f}, Recall: {models_metrics['Logistic Regression'][2]:.2f}, F1 Score: {models_metrics['Logistic Regression'][3]:.2f}",
        "Decision Tree Classifier": f"Accuracy: {models_metrics['Decision Tree Classifier'][0]:.2f}, Precision: {models_metrics['Decision Tree Classifier'][1]:.2f}, Recall: {models_metrics['Decision Tree Classifier'][2]:.2f}, F1 Score: {models_metrics['Decision Tree Classifier'][3]:.2f}",
        "Random Forest Classifier": f"Accuracy: {models_metrics['Random Forest Classifier'][0]:.2f}, Precision: {models_metrics['Random Forest Classifier'][1]:.2f}, Recall: {models_metrics['Random Forest Classifier'][2]:.2f}, F1 Score: {models_metrics['Random Forest Classifier'][3]:.2f}",
        "Support Vector Machine": f"Accuracy: {models_metrics['Support Vector Machine'][0]:.2f}, Precision: {models_metrics['Support Vector Machine'][1]:.2f}, Recall: {models_metrics['Support Vector Machine'][2]:.2f}, F1 Score: {models_metrics['Support Vector Machine'][3]:.2f}",
        "XGBoost Classifier": f"Accuracy: {models_metrics['XGBoost Classifier'][0]:.2f}, Precision: {models_metrics['XGBoost Classifier'][1]:.2f}, Recall: {models_metrics['XGBoost Classifier'][2]:.2f}, F1 Score: {models_metrics['XGBoost Classifier'][3]:.2f}"
}


def get_data(username, password, host, port, database):
    engine = create_engine(f"postgresql://{username}:{password}@{host}:{port}/{database}")
    connection = engine.connect()
    query = "SELECT * FROM transactions"
    df= pd.read_sql(query, connection)

    connection.close()
    return df

def preprocess(df):
        features=["Avg min between sent tnx","Avg min between received tnx","Time Diff between first and last (Mins)","Sent tnx","Received Tnx","Number of Created Contracts"
                    ,"Unique Received From Addresses","Unique Sent To Addresses","max value received", "avg val received","max val sent","avg val sent","max val sent to contract",
                    "avg value sent to contract","total transactions (including tnx to create contract)","total Ether sent","total ether received","total ether sent contracts",
                    "Total ERC20 tnxs", "ERC20 total Ether received", "ERC20 total ether sent", "ERC20 total Ether sent contract", "ERC20 uniq sent addr", "ERC20 uniq rec addr", 
                    "ERC20 avg time between sent tnx","ERC20 avg time between rec tnx", "ERC20 avg time between contract tnx","ERC20 max val sent", "ERC20 avg val sent", 
                    "ERC20 max val sent contract", "ERC20 avg val sent contract"]
        
        #Separating X (features) and y (targets)
        X=df[features]
        y=df['FLAG']
        
        X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)

        imputer = SimpleImputer(strategy='median')
        X_train= pd.DataFrame(imputer.fit_transform(X_train))
        X_test= pd.DataFrame(imputer.transform(X_test))
        return X_train, X_test, y_train, y_test


username = "postgres"
password = "1811"
host = "localhost"
port = "5432"
database = "postgres"
    
df = get_data(username, password, host, port, database)
X_train, X_test, y_train, y_test = preprocess(df)

# Split before imputing or balancing to keep the test set representative.


models_metrics = {}
models=["Dummy Classifier", "Logistic Regression", "Decision Tree Classifier", "Random Forest Classifier", "Support Vector Machine", "XGBoost Classifier"]


#-----BASELINE MODEL: DUMMY CLASSIFIER-------

dummy=DummyClassifier(strategy='stratified', random_state=42)
dummy.fit(X_train, y_train)
y_baseline= dummy.predict(X_test)
models_metrics["Dummy Classifier"] = calculate_metrics(y_test, y_baseline)

#-----MODEL 1: XGBOOST-----
booster=XGBClassifier(enable_categorical=True, random_state=42)
booster.fit(X_train,y_train)
y_predboost=booster.predict(X_test)
models_metrics["XGBoost Classifier"] = calculate_metrics(y_test, y_predboost)


#Scaling features
sc= StandardScaler()
X_train=sc.fit_transform(X_train)
X_test=sc.transform(X_test)

#-----MODEL 2: LOGISTIC REGRESSION-----
regressor= LogisticRegression(random_state=42)
regressor.fit(X_train, y_train)
y_pred=regressor.predict(X_test)
models_metrics["Logistic Regression"] = calculate_metrics(y_test, y_pred)



#-----MODEL 3: SUPPORT VECTOR CLASSIFIER (SVC)-----
svc=SVC(kernel='rbf', random_state=42)
svc.fit(X_train, y_train)
y_predsvc=svc.predict(X_test)
models_metrics["Support Vector Machine"] = calculate_metrics(y_test, y_predsvc)

#-----MODEL 4: DECISION TREE-----
tree=DecisionTreeClassifier(max_depth=4, random_state=42)
tree.fit(X_train,y_train)
y_predtree=tree.predict(X_test)
models_metrics["Decision Tree Classifier"] = calculate_metrics(y_test, y_predtree)

#-----MODEL 5: RANDOM FOREST-----
forest= RandomForestClassifier(n_estimators=50, random_state=42)
forest.fit(X_train, y_train)
y_predforest=forest.predict(X_test)
models_metrics["Random Forest Classifier"] = calculate_metrics(y_test, y_predforest)


print(models_metrics)