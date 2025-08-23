import streamlit as st
from ai_model import get_and_clean_dataset, get_model, get_prediction
import time

st.set_page_config(
    page_title = "Phone_Addiction",
    page_icon = "😝",
    layout = "wide",
    initial_sidebar_state = "collapsed"
)


@st.cache_resource
def load_model():
    df = get_and_clean_dataset()
    model = get_model(df)
    return model

model = load_model()

st.markdown(
    """
    <style>
    # .stApp {
    #     background-color: #343d46;
    # }
    .st-emotion-cache-1y4p8pa {
        max-width: 900px;
    }
    .st-emotion-cache-1v0mbdj {
        border: 2px solid #90EE90;
        border-radius: 10px;
        padding: 20px;
        background-color: #FFFFFF;
        box-shadow: 0 4px 8px 0 rgba(0,0,0,0.2);
    }
    h1, h2, h3 {
        text-align: center;
        color: #2c3e50;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

st.title("How Addicted are You to Your Phone? 🤔")
st.subheader("Discover your phone addiction level with our AI Addictor!")
st.write("---")

col1, col2 = st.columns([1, 1.2], gap = "large")

with col1:
    st.image(
        "https://lifelinefoundationindia.com/wp-content/uploads/2023/10/21413600_SMARTPHONE_ADDICTION-scaled.jpg",
        caption = "Answer the questions to reveal how addicted you are to your devices",
        use_container_width = True
    )

with col2:
    st.subheader("Tell Us About Yourself...")

    with st.form(key = "phone_addiction_form"):
        num = st.number_input(
    label = "Enter the amount of phone checks you do a day",
    min_value = 0,
    max_value =10
)




        Age = st.selectbox(
            "How old are you?",
            ("12", "13", "14", "15", "16", "17", "18"),
            help = "Click on your age"
        )
        
        Gender = st.radio(
            "State your gender", ("Male", "Female", "Other"),
            horizontal = True, help = "Click on your gender."
        )

        School_Grade = st.selectbox(
        "What grade are you in?",
        ("7th", "8th", "9th", "10th", "11th", "12th"),
        help = "Click on your grade level."
        )
           
        Daily_Usage_Hours = st.slider(
            "On average, how many hours a day do you use your phone?", 0, 24,
            help = "Drag the slider to the the number of hours a day on your phone"
        )

        Sleep_Hours = st.slider(
            "On average, how many hours a day do you sleep?", 0, 24,
            help = "Drag the slider to the number of sleep hours"
        )

        Academic_Performance = st.slider(
            "How well do you perform in your academics?", 0, 100,
            help = "Drag the slider to the highest score you have in academics"
        )

        Social_Interactions = st.slider(
            "On average, how many times do you interact with other people?", 0, 10,
            help = "Drag the slider to number of times you've interacted with people"
        )
        Anxiety_Level = st.slider(
            "On a scale of 0–10, how anxious do you feel on average?", 0, 10,
            help = "Drag the slider to represent your average anxiety level"
        )

        Depression_Level = st.slider(
            "On a scale of 0–10, how often do you feel depressed?", 0, 10,
            help = "Drag the slider to represent your depression level"
        )

        Self_Esteem = st.slider(
            "On a scale of 0–10, how would you rate your self-esteem?", 0, 10,
            help = "Drag the slider to represent your confidence level"
        )

        Parental_Control = st.radio(
            "Do your parents control your phone?", ("Yes", "No"),
            help = "Click yes or no if your parents control your phone."
        )

        Screen_Time_Before_Bed = st.slider(
            "On average, how many hours do you spend on your phone before bed?", 0, 6,
            help = "Drag the slider to the number of hours before bed spent on your phone"
        )

        Phone_Checks_Per_Day = st.slider(
            "On average, how many times a day do you check your phone?", 0, 200,
            help = "Drag the slider to the approximate number of phone checks per day"
        )

        Apps_Used_Daily = st.slider(
            "On average, how many different apps do you use daily?", 0, 50,
            help = "Drag the slider to the number of apps you use in a day"
        )

        Time_on_Social_Media = st.slider(
            "On average, how many hours a day do you spend on social media?", 0, 12,
            help = "Drag the slider to the number of hours spent on social media"
        )

        Time_on_Gaming = st.slider(
            "On average, how many hours a day do you spend on gaming?", 0, 12,
            help = "Drag the slider to the number of hours spent gaming"
        )

        Time_on_Education = st.slider(
            "On average, how many hours a day do you spend on educational purposes?", 0, 12,
            help = "Drag the slider to the number of hours spent on education-related apps or activities"
        )

        Phone_Usage_Purpose = st.selectbox(
            "What do you use your phone for?", ("Browsing", "Social Media", "Gaming", "Education", "Other"),
            help = "Click on an option"
        )

        Family_Communication = st.slider(
            "On average, how many hours a day do you spend communicating with your family?", 0, 10,
            help = "Drag the slider to the number of hours spent talking with your family"
        )

        Weekend_Usage_Hours = st.slider(
            "On average, how many hours a day do you use your phone on weekends?", 0, 24,
            help = "Drag the slider to the average weekend phone usage"
        )

        Addiction_Level = st.slider(
            "On a scale of 0–10, how addicted do you feel to your phone?", 0, 10,
            help = "Drag the slider to represent your perceived level of phone addiction"
        )


        #st.write("") Add an extra space between the lines
        submit_button = st.form_submit_button(
            label = "Am I addicted?",
            use_container_width = True
        )

if submit_button:
    with st.spinner("Analzying your addiction..."):
        time.sleep(3)


        age = int(Age)
        gender = Gender
        if gender == "Female":
            gender = 0
        elif gender == "Male":
            gender = 1
        else:
            gender = 2

        school_grade = int(School_Grade.strip('th'))
        print(school_grade)

        phone_usage = Phone_Usage_Purpose
        if phone_usage == "Browsing":
            phone_usage = 0
        elif phone_usage == "Social_Media":
            phone_usage = 1
        elif phone_usage == "Gaming":
            phone_usage = 2
        elif phone_usage == "Education":
            phone_usage = 3
        else: 
            phone_usage = 4

        parental_control = True if Parental_Control == "Yes" else False
        
        prediction = get_prediction(
            model,
            age,
            gender,
            school_grade,
            Daily_Usage_Hours,
            Sleep_Hours,
            Academic_Performance,
            Social_Interactions,
            Anxiety_Level,
            Depression_Level,
            Self_Esteem,
            parental_control,
            Screen_Time_Before_Bed,
            Phone_Checks_Per_Day,
            Apps_Used_Daily,
            Time_on_Social_Media,
            Time_on_Gaming,
            Time_on_Education,
            phone_usage,
            Family_Communication,
            Weekend_Usage_Hours
        )

    st.write("---")

    if prediction[0] >= 7.0: #addicted
        st.header("Really addicted")
        col1_res, col2_res = st.columns([1,2])
        with col1_res:
            st.image("https://www.primebusiness.africa/wp-content/uploads/2023/01/Phone-Addiction-1.jpg")
        with col2_res:
            st.success(
                """
                **You are really addicted to your phone and needs to be near your phone AT ALL TIMES!!** You find it difficult to get off your phone. 
                """     
            )
    elif prediction [0] >= 4.0 and prediction[0] < 7.0:
        st.text('Kinda addicted')
        col1_res, col2_res = st.columns([1,2])
        with col1_res:
            st.image("https://www.healthvectors.ai/blog/wp-content/uploads/2024/02/smartphone_addiction-1024x1024.jpg")
        with col2_res:
            st.info(
                """
                **You are not that addicted to your phone** You CAN get off your phone at times but still finds it a little difficult to. 
                """     
            )
    else:
        st.snow()
        st.balloons()
        st.header("Not addicted")
        col1_res, col2_res = st.columns([1,2])
        with col1_res:
            st.image("https://img.freepik.com/premium-vector/woman-reading-book-while-sitting-flat-style_1136371-148.jpg")
        with col2_res:
            st.info(
                """
                **You are not addicted to your phone.** You don't use your phone that much and you have discipline. 
                """     
            )
            

