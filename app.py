import pickle
import pandas as pd
import streamlit as st

# Load the trained model
loaded_model = pickle.load(open('C:/Users/user/Desktop/My dataset/weight_data.sav', 'rb'))

# Prediction function
def weight_data_prediction(Gender, Workout_Type, Age, Height_m):
    new_data = pd.DataFrame([{
        'Gender': Gender,
        'Workout_Type': Workout_Type,
        'Age': Age,
        'Height (m)': Height_m
    }])
    predicted_weight = loaded_model.predict(new_data)
    return predicted_weight[0]

# Streamlit app
def main():
    st.title("Personal Weight Prediction")

    # Use number inputs
    Gender = st.number_input('Gender (1 = Male, 0 = Female)', min_value=0, max_value=1, step=1)
    Workout_Type = st.number_input('Workout Type (1, 2, or 3)', min_value=1, max_value=3, step=1)
    Age = st.number_input('Age', min_value=0, max_value=120, step=1)
    Height_m = st.number_input('Height (m)', min_value=0.5, max_value=2.5, step=0.01)

    if st.button('Predict Weight'):
        weight = weight_data_prediction(Gender, Workout_Type, Age, Height_m)
        st.success(f'The predicted weight for the person is: {weight:.2f} kg')

if __name__ == "__main__":
    main()
