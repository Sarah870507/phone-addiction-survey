import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score, confusion_matrix
from sklearn.linear_model import LinearRegression

file_path = "generated_teen_screentime_VALIDATED.csv"



def get_and_clean_dataset():
    df = pd.read_csv(file_path)

    df.drop(columns=["Name", "Location", "Exercise_Hours", "ID"], inplace=True)

    df["Gender"] = df["Gender"].map({"Female": 0, "Male": 1, "Other": 2})
    df["School_Grade"] = df["School_Grade"].map({"7th": 7, "8th": 8, "9th": 9, "10th": 10, "11th": 11, "12th": 12})
    df["Phone_Usage_Purpose"] = df["Phone_Usage_Purpose"].map({"Browsing": 0, "Social Media": 1, "Gaming": 2, "Education": 3, "Other": 4})


    return df


    






def get_model(df):
    y = df["Addiction_Level"]
    X = df.drop(["Addiction_Level"], axis=1)

    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

    #--Creating the model

    model = LinearRegression()

    #--Training the model

    print("Start training")
    model.fit(X_train, y_train)
    print("Training complete")
    return model

def get_prediction(
        model,
        Age,
        Gender,
        School_Grade,
        Daily_Usage_Hours,
        Sleep_Hours,
        Academic_Performance,
        Social_Interactions, 
        Anxiety_Level,
        Depression_Level,
        Self_Esteem,
        Parental_Control,
        Screen_Time_Before_Bed,
        Phone_Checks_Per_Day,
        Apps_Used_Daily,
        Time_on_Social_Media,
        Time_on_Gaming,
        Time_on_Education,
        Phone_Usage_Purpose,
        Family_Communication,
        Weekend_Usage_Hours


):
    input_data = pd.DataFrame([{
        'Age': Age,
        'Gender': Gender,
        'School_Grade': School_Grade,
        'Daily_Usage_Hours': Daily_Usage_Hours,
        'Sleep_Hours': Sleep_Hours,
        'Academic_Performance': Academic_Performance,
        'Social_Interactions': Social_Interactions, 
        'Anxiety_Level': Anxiety_Level,
        'Depression_Level': Depression_Level,
        'Self_Esteem': Self_Esteem,
        'Parental_Control': Parental_Control,
        'Screen_Time_Before_Bed': Screen_Time_Before_Bed,
        'Phone_Checks_Per_Day': Phone_Checks_Per_Day,
        'Apps_Used_Daily': Apps_Used_Daily,
        'Time_on_Social_Media': Time_on_Social_Media,
        'Time_on_Gaming': Time_on_Gaming,
        'Time_on_Education': Time_on_Education,
        'Phone_Usage_Purpose': Phone_Usage_Purpose,
        'Family_Communication': Family_Communication,
        'Weekend_Usage_Hours': Weekend_Usage_Hours
    }])

    user_prediction = model.predict(input_data)
    return user_prediction

df = get_and_clean_dataset()

print(df.info())
print(df.describe())

model = get_model(df)

prediction = get_prediction(
    model,
    Age=16,
    Gender=1,
    School_Grade=10,
    Daily_Usage_Hours=5,
    Sleep_Hours=7,
    Academic_Performance=95,
    Social_Interactions=3,
    Anxiety_Level=2,
    Depression_Level=1,
    Self_Esteem=10,
    Parental_Control=1,
    Screen_Time_Before_Bed=1,
    Phone_Checks_Per_Day=20,
    Apps_Used_Daily=8,
    Time_on_Social_Media=2,
    Time_on_Gaming=1,
    Time_on_Education=5,
    Phone_Usage_Purpose=1,
    Family_Communication=3,
    Weekend_Usage_Hours=6
)

print(prediction)