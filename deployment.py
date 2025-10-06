import streamlit as st
import pandas as pd
import joblib
import datetime

# Load your trained model and inputs
Model = joblib.load("Model.pkl")
Inputs = joblib.load("Inputs.pkl")

# Prediction function
def Prediction(Airline, Date_of_Journey, Source, Destination, dep_hour, dep_minute, Arrival_hour, Arrival_minute, Total_Stops):
    # Convert Date_of_Journey to the number of days from today (or other relevant transformation)
    journey_date = pd.to_datetime(Date_of_Journey)
    today = datetime.datetime.today()
    days_to_journey = (journey_date - today).days
    
    # Create a DataFrame and populate it with the input values
    df = pd.DataFrame(columns=Inputs)
    df.at[0, "Airline"] = Airline
    df.at[0, "Date_of_Journey"] = days_to_journey  # Use days to journey instead of exact date
    df.at[0, "Source"] = Source
    df.at[0, "Destination"] = Destination
    df.at[0, "dep_hour"] = dep_hour
    df.at[0, "dep_minute"] = dep_minute
    df.at[0, "Arrival_hour"] = Arrival_hour
    df.at[0, "Arrival_minute"] = Arrival_minute
    df.at[0, "Total_Stops"] = Total_Stops
    
    # Prediction
    result = Model.predict(df)
    return result[0]

# Main Streamlit app
def Main():
    # Set page configuration (e.g., title, icon, and layout)
    st.set_page_config(page_title="Flight Price Prediction", page_icon="✈️", layout="centered")
    
    # Add custom CSS for styling
    st.markdown("""
        <style>
        @import url('https://fonts.googleapis.com/css2?family=Roboto:wght@400;500;700&display=swap');  /* Importing Roboto font */
        
        .stApp {
            background-color: #f7f0e1;  /* Creamy background */
            font-family: 'Roboto', sans-serif;  /* Apply Roboto font to the entire app */
        }
        .sidebar .sidebar-content {
            background-color: #800020;  /* Burgundy sidebar */
            color: white;
        }
        .stButton>button {
            background-color: #800020;  /* Burgundy button */
            color: white;
            border-radius: 10px;
            font-size: 16px;
            padding: 10px 20px;
        }
        .stButton>button:hover {
            background-color: #A7002A;  /* Lighter burgundy on hover */
        }
        h1 {
            color: #800020;  /* Burgundy title */
            text-align: center;
            font-family: 'Roboto', sans-serif;  /* Apply Roboto font */
        }
        h3 {
            color: #800020;  /* Burgundy headings */
            font-family: 'Roboto', sans-serif;  /* Apply Roboto font */
        }
        .stMarkdown {
            color: #333333;
        }
        .stSlider>div>div {
            background-color: #800020;  /* Burgundy slider */
        }
        </style>
    """, unsafe_allow_html=True)
    
    # Inputs section with more descriptive labels
    st.title("🛫 Flight Price Prediction")
    st.markdown("This app predicts the flight price based on various input features.")
    
    Airline = st.selectbox("Select Airline", 
                           ["IndiGo", "Air India", "Jet Airways", "SpiceJet", "Vistara", "Multiple carriers", 
                            "Air Asia", "GoAir", "Multiple carriers Premium economy", "Jet Airways Business", 
                            "Vistara Premium economy", "Trujet"], key="airline")
    
    Source = st.selectbox("Select Departure City", ["Delhi", "Kolkata", "Bangalore", "Mumbai", "Chennai"], key="source")
    Destination = st.selectbox("Select Destination City", ["Delhi", "Cochin", "Bangalore", "New Delhi", "Hyderabad", "Kolkata"], key="destination")
    
    Date_of_Journey = st.date_input("Date of Journey", min_value=datetime.date.today(), key="journey_date")
    dep_hour = st.slider("Departure Hour", min_value=0, max_value=23, step=1, key="dep_hour")
    dep_minute = st.slider("Departure Minute", min_value=0, max_value=59, step=5, key="dep_minute")
    Arrival_hour = st.slider("Arrival Hour", min_value=0, max_value=23, step=1, key="arrival_hour")
    Arrival_minute = st.slider("Arrival Minute", min_value=0, max_value=59, step=5, key="arrival_minute")
    Total_Stops = st.slider("Total Stops", min_value=0, max_value=4, step=1, key="total_stops")

    # Add some explanatory text
    st.markdown("""
    **Note:**
    - Choose the flight's departure and arrival times.
    - The model predicts the price based on your selected flight details.
    """)

    # Predict button
    if st.button("Predict", key="predict_button"):
        try:
            result = Prediction(Airline, Date_of_Journey, Source, Destination, dep_hour, dep_minute, Arrival_hour, Arrival_minute, Total_Stops)
            
            # Display the result with some formatting
            st.markdown(f"### Predicted Flight Price: ₹{result:,.2f}")
            
            # Optional: Show additional details or a chart if necessary
            st.markdown("#### Flight Details:")
            st.write(f"**Airline**: {Airline}")
            st.write(f"**Source**: {Source}  ->  **Destination**: {Destination}")
            st.write(f"**Departure**: {Date_of_Journey} at {dep_hour}:{dep_minute:02d}")
            st.write(f"**Arrival**: {Arrival_hour}:{Arrival_minute:02d}")
            st.write(f"**Total Stops**: {Total_Stops}")

        except Exception as e:
            st.error(f"Error in prediction: {e}")

# Run the main function
if __name__ == "__main__":
    Main()
