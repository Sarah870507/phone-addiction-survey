import streamlit as st
from ai_model import get_and_clean_dataset, get_model, get_prediction
import time
from typing import Dict, Any

# Page configuration
st.set_page_config(
    page_title="Phone Addiction Assessment",
    page_icon="📱",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Custom CSS styling
def apply_custom_styling():
    """Apply custom CSS styles to the app"""
    st.markdown("""
        <style>
        .main-container {
            max-width: 1000px;
            margin: 0 auto;
        }
        
        .form-container {
            border: 2px solid #4CAF50;
            border-radius: 15px;
            padding: 25px;
            background: linear-gradient(135deg, #f5f7fa 0%, #c3cfe2 100%);
            box-shadow: 0 8px 16px 0 rgba(0,0,0,0.1);
            margin-bottom: 20px;
        }
        
        .result-container {
            border-radius: 15px;
            padding: 20px;
            margin-top: 20px;
            box-shadow: 0 4px 8px 0 rgba(0,0,0,0.1);
        }
        
        .title-container {
            text-align: center;
            padding: 20px 0;
            background: linear-gradient(90deg, #667eea 0%, #764ba2 100%);
            border-radius: 10px;
            margin-bottom: 30px;
        }
        
        .title-container h1 {
            color: white;
            margin: 0;
            font-size: 2.5rem;
        }
        
        .title-container p {
            color: #f0f0f0;
            margin: 10px 0 0 0;
            font-size: 1.2rem;
        }
        
        .section-header {
            color: #2c3e50;
            border-bottom: 2px solid #3498db;
            padding-bottom: 5px;
            margin-bottom: 20px;
        }
        
        .stButton > button {
            background: linear-gradient(90deg, #4CAF50 0%, #45a049 100%);
            color: white;
            font-weight: bold;
            border: none;
            border-radius: 10px;
            padding: 15px 30px;
            font-size: 1.1rem;
            transition: all 0.3s;
        }
        
        .stButton > button:hover {
            transform: translateY(-2px);
            box-shadow: 0 4px 8px rgba(0,0,0,0.2);
        }
        
        .metric-card {
            background: white;
            padding: 20px;
            border-radius: 10px;
            box-shadow: 0 2px 4px rgba(0,0,0,0.1);
            margin: 10px 0;
        }
        </style>
    """, unsafe_allow_html=True)

@st.cache_resource
def load_model():
    """Load and cache the ML model"""
    try:
        df = get_and_clean_dataset()
        model = get_model(df)
        return model
    except Exception as e:
        st.error(f"Error loading model: {str(e)}")
        return None

def validate_inputs(form_data: Dict[str, Any]) -> bool:
    """Validate form inputs for consistency"""
    issues = []
    
    # Check if daily usage is reasonable compared to sleep
    if form_data['Daily_Usage_Hours'] + form_data['Sleep_Hours'] > 24:
        issues.append("Daily phone usage + sleep hours cannot exceed 24 hours")
    
    # Check if social media + gaming + education time is reasonable
    total_app_time = (form_data['Time_on_Social_Media'] + 
                      form_data['Time_on_Gaming'] + 
                      form_data['Time_on_Education'])
    if total_app_time > form_data['Daily_Usage_Hours']:
        issues.append("Total app usage time cannot exceed daily phone usage")
    
    # Check if weekend usage is consistent
    if abs(form_data['Weekend_Usage_Hours'] - form_data['Daily_Usage_Hours']) > 12:
        issues.append("Weekend usage seems inconsistent with daily usage")
    
    if issues:
        for issue in issues:
            st.warning(f"⚠️ {issue}")
        return False
    
    return True

def encode_categorical_variables(gender: str, grade: str, usage_purpose: str, parental_control: str) -> tuple:
    """Encode categorical variables for model input"""
    # Gender encoding
    gender_mapping = {"Female": 0, "Male": 1, "Other": 2}
    gender_encoded = gender_mapping.get(gender, 2)
    
    # School grade encoding
    grade_encoded = int(grade.replace('th', '').replace('st', '').replace('nd', '').replace('rd', ''))
    
    # Usage purpose encoding
    usage_mapping = {
        "Browsing": 0, 
        "Social Media": 1, 
        "Gaming": 2, 
        "Education": 3, 
        "Other": 4
    }
    usage_encoded = usage_mapping.get(usage_purpose, 4)
    
    # Parental control encoding
    parental_encoded = parental_control == "Yes"
    
    return gender_encoded, grade_encoded, usage_encoded, parental_encoded

def display_results(prediction_score: float):
    """Display prediction results with appropriate styling and recommendations"""
    st.markdown("---")
    
    if prediction_score >= 7.0:
        st.markdown('<div class="result-container" style="background-color: #ffebee;">', unsafe_allow_html=True)
        st.error("🔴 **High Addiction Level**")
        
        col1, col2 = st.columns([1, 2])
        with col1:
            st.image("https://www.primebusiness.africa/wp-content/uploads/2023/01/Phone-Addiction-1.jpg", 
                    use_container_width=True)
        
        with col2:
            st.markdown(f"""
            **Addiction Score: {prediction_score:.1f}/10**
            
            You show signs of significant phone addiction. This level of dependency can impact your:
            - Academic performance
            - Sleep quality
            - Social relationships
            - Mental health
            
            **Recommendations:**
            - Set specific phone-free hours (meals, before bed)
            - Use app timers and screen time controls
            - Find alternative activities (sports, reading, hobbies)
            - Consider talking to a counselor or trusted adult
            """)
        st.markdown('</div>', unsafe_allow_html=True)
        
    elif prediction_score >= 4.0:
        st.markdown('<div class="result-container" style="background-color: #fff3e0;">', unsafe_allow_html=True)
        st.warning("🟡 **Moderate Addiction Level**")
        
        col1, col2 = st.columns([1, 2])
        with col1:
            st.image("https://www.healthvectors.ai/blog/wp-content/uploads/2024/02/smartphone_addiction-1024x1024.jpg",
                    use_container_width=True)
        
        with col2:
            st.markdown(f"""
            **Addiction Score: {prediction_score:.1f}/10**
            
            You have a moderate relationship with your phone. While manageable, there's room for improvement.
            
            **Recommendations:**
            - Monitor your daily screen time
            - Create phone-free zones (bedroom, dining table)
            - Practice mindful phone usage
            - Gradually reduce non-essential app usage
            - Engage in more face-to-face social activities
            """)
        st.markdown('</div>', unsafe_allow_html=True)
        
    else:
        st.balloons()
        st.markdown('<div class="result-container" style="background-color: #e8f5e8;">', unsafe_allow_html=True)
        st.success("🟢 **Healthy Phone Usage**")
        
        col1, col2 = st.columns([1, 2])
        with col1:
            st.image("https://img.freepik.com/premium-vector/woman-reading-book-while-sitting-flat-style_1136371-148.jpg",
                    use_container_width=True)
        
        with col2:
            st.markdown(f"""
            **Addiction Score: {prediction_score:.1f}/10**
            
            Congratulations! You maintain a healthy relationship with your phone.
            
            **Keep it up by:**
            - Maintaining your current habits
            - Being mindful of gradual increases in usage
            - Helping friends develop healthy phone habits
            - Continuing to prioritize real-world activities
            """)
        st.markdown('</div>', unsafe_allow_html=True)

def main():
    """Main application function"""
    apply_custom_styling()
    
    # Header
    st.markdown("""
        <div class="title-container">
            <h1>📱 Phone Addiction Assessment</h1>
            <p>Discover your relationship with technology using AI analysis</p>
        </div>
    """, unsafe_allow_html=True)
    
    # Load model
    model = load_model()
    if model is None:
        st.error("Unable to load the prediction model. Please check your setup.")
        return
    
    # Main content
    col1, col2 = st.columns([1, 1.3], gap="large")
    
    with col1:
        st.markdown('<h3 class="section-header">About This Assessment</h3>', unsafe_allow_html=True)
        st.image(
            "https://lifelinefoundationindia.com/wp-content/uploads/2023/10/21413600_SMARTPHONE_ADDICTION-scaled.jpg",
            caption="Take our comprehensive assessment to understand your phone usage patterns",
            use_container_width=True
        )
        
        st.info("""
        This assessment uses machine learning to analyze your phone usage patterns and provide 
        personalized insights about your relationship with technology.
        
        **What we analyze:**
        - Usage patterns and time spent
        - Impact on sleep and academics  
        - Social and emotional factors
        - Behavioral indicators
        """)
    
    with col2:
        st.markdown('<h3 class="section-header">Assessment Form</h3>', unsafe_allow_html=True)
        
        with st.form(key="phone_addiction_form"):
            # Demographics
            st.markdown("**👤 Demographics**")
            col_demo1, col_demo2 = st.columns(2)
            
            with col_demo1:
                age = st.selectbox(
                    "Age", 
                    options=list(range(12, 19)),
                    help="Select your current age"
                )
                
                gender = st.radio(
                    "Gender", 
                    options=("Male", "Female", "Other"),
                    horizontal=True
                )
            
            with col_demo2:
                school_grade = st.selectbox(
                    "Grade Level",
                    options=("7th", "8th", "9th", "10th", "11th", "12th"),
                    help="Select your current grade"
                )
            
            st.markdown("---")
            st.markdown("**📱 Phone Usage Patterns**")
            
            col_usage1, col_usage2 = st.columns(2)
            with col_usage1:
                daily_usage_hours = st.slider(
                    "Daily phone usage (hours)", 
                    min_value=0, max_value=24, value=5,
                    help="Average hours per day on your phone"
                )
                
                weekend_usage_hours = st.slider(
                    "Weekend usage (hours)", 
                    min_value=0, max_value=24, value=6,
                    help="Average weekend phone usage"
                )
                
                phone_checks_per_day = st.slider(
                    "Daily phone checks", 
                    min_value=0, max_value=200, value=50,
                    help="How many times you check your phone daily"
                )
            
            with col_usage2:
                apps_used_daily = st.slider(
                    "Apps used daily", 
                    min_value=0, max_value=50, value=15,
                    help="Number of different apps used per day"
                )
                
                screen_time_before_bed = st.slider(
                    "Screen time before bed (hours)", 
                    min_value=0, max_value=6, value=1,
                    help="Hours spent on phone before sleeping"
                )
                
                phone_usage_purpose = st.selectbox(
                    "Primary usage purpose", 
                    options=("Social Media", "Browsing", "Gaming", "Education", "Other"),
                    help="What you mainly use your phone for"
                )
            
            st.markdown("---")
            st.markdown("**⏰ Time Allocation**")
            
            col_time1, col_time2 = st.columns(2)
            with col_time1:
                time_on_social_media = st.slider(
                    "Social media (hours/day)", 
                    min_value=0, max_value=12, value=2,
                    help="Daily hours on social media"
                )
                
                time_on_gaming = st.slider(
                    "Gaming (hours/day)", 
                    min_value=0, max_value=12, value=1,
                    help="Daily hours gaming on phone"
                )
            
            with col_time2:
                time_on_education = st.slider(
                    "Educational use (hours/day)", 
                    min_value=0, max_value=12, value=1,
                    help="Daily hours using phone for education"
                )
                
                sleep_hours = st.slider(
                    "Sleep (hours/day)", 
                    min_value=4, max_value=12, value=8,
                    help="Average hours of sleep per night"
                )
            
            st.markdown("---")
            st.markdown("**🎯 Performance & Well-being**")
            
            col_perf1, col_perf2 = st.columns(2)
            with col_perf1:
                academic_performance = st.slider(
                    "Academic performance (%)", 
                    min_value=0, max_value=100, value=75,
                    help="Your average academic performance"
                )
                
                social_interactions = st.slider(
                    "Daily social interactions", 
                    min_value=0, max_value=20, value=5,
                    help="Face-to-face interactions per day"
                )
                
                family_communication = st.slider(
                    "Family communication (hours/day)", 
                    min_value=0, max_value=10, value=2,
                    help="Hours spent communicating with family"
                )
            
            with col_perf2:
                anxiety_level = st.slider(
                    "Anxiety level (0-10)", 
                    min_value=0, max_value=10, value=3,
                    help="Average anxiety level"
                )
                
                depression_level = st.slider(
                    "Depression level (0-10)", 
                    min_value=0, max_value=10, value=2,
                    help="How often you feel depressed"
                )
                
                self_esteem = st.slider(
                    "Self-esteem (0-10)", 
                    min_value=0, max_value=10, value=7,
                    help="Your self-confidence level"
                )
            
            st.markdown("---")
            st.markdown("**👨‍👩‍👧‍👦 Family & Control**")
            
            parental_control = st.radio(
                "Do your parents control your phone usage?", 
                options=("Yes", "No"),
                help="Whether parents set restrictions on your phone"
            )
            
            addiction_level = st.slider(
                "Self-perceived addiction level (0-10)", 
                min_value=0, max_value=10, value=5,
                help="How addicted do you think you are?"
            )
            
            submit_button = st.form_submit_button(
                label="🔍 Analyze My Phone Usage",
                use_container_width=True
            )
    
    # Process form submission
    if submit_button:
        # Collect form data
        form_data = {
            'Daily_Usage_Hours': daily_usage_hours,
            'Sleep_Hours': sleep_hours,
            'Time_on_Social_Media': time_on_social_media,
            'Time_on_Gaming': time_on_gaming,
            'Time_on_Education': time_on_education,
            'Weekend_Usage_Hours': weekend_usage_hours
        }
        
        # Validate inputs
        if not validate_inputs(form_data):
            st.warning("Please review your inputs and try again.")
            return
        
        # Show loading animation
        with st.spinner("🤖 Analyzing your phone usage patterns..."):
            time.sleep(2)  # Reduced loading time
        
        # Encode categorical variables
        gender_encoded, grade_encoded, usage_encoded, parental_encoded = encode_categorical_variables(
            gender, school_grade, phone_usage_purpose, parental_control
        )
        
        try:
            # Get prediction
            prediction = get_prediction(
                model,
                age,
                gender_encoded,
                grade_encoded,
                daily_usage_hours,
                sleep_hours,
                academic_performance,
                social_interactions,
                anxiety_level,
                depression_level,
                self_esteem,
                parental_encoded,
                screen_time_before_bed,
                phone_checks_per_day,
                apps_used_daily,
                time_on_social_media,
                time_on_gaming,
                time_on_education,
                usage_encoded,
                family_communication,
                weekend_usage_hours
            )
            
            # Display results
            display_results(prediction[0])
            
        except Exception as e:
            st.error(f"Error making prediction: {str(e)}")
            st.info("Please check your inputs and try again.")

if __name__ == "__main__":
    main()