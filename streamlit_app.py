import json
import boto3
import streamlit as st

ENDPOINT_NAME = "spaceship-endpoint"

runtime = boto3.client(
    "sagemaker-runtime",
    region_name="us-east-1"
)

st.title(
    "🚀 Spaceship Titanic Prediction"
)

age = st.number_input(
    "Age",
    0.0
)

room_service = st.number_input(
    "Room Service",
    0.0
)

food_court = st.number_input(
    "Food Court",
    0.0
)

shopping_mall = st.number_input(
    "Shopping Mall",
    0.0
)

spa = st.number_input(
    "Spa",
    0.0
)

vr_deck = st.number_input(
    "VR Deck",
    0.0
)

if st.button("Predict"):

    payload = {
        "instances": [[
            age,
            room_service,
            food_court,
            shopping_mall,
            spa,
            vr_deck
        ]]
    }

    response = runtime.invoke_endpoint(

        EndpointName=
        ENDPOINT_NAME,

        ContentType=
        "application/json",

        Body=json.dumps(payload)
    )

    result = json.loads(
        response["Body"]
        .read()
        .decode()
    )

    prediction = result[
        "predictions"
    ][0]

    if prediction:

        st.success(
            "🟢 Passenger Transported"
        )

    else:

        st.error(
            "🔴 Passenger Not Transported"
        )