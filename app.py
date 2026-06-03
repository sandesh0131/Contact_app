# json supports strings, numbers, arrays, boolean
import requests
import streamlit as st
import pandas as pd
# streamlit.public.io


# responce = requests.get("https://jsonplaceholder.typicode.com/users")

# # print(responce)    # gets only information no data
# users = responce.json()

# for user in users:
#     print(user["id"])
#     print(user["name"])
#     print(user["email"])
#     print("=============================================")

st.set_page_config(page_title = "Contact App", page_icon ="🖤" )

st.title("Contact App Using API")
st.write("Click the button bellow to fetch the users data from API")
if st.button("Fetch Details"):
    # print("Button is Clicked")
    responce = requests.get("https://jsonplaceholder.typicode.com/users")

    # # print(responce)    # gets only information no data
    users = responce.json()
    st.success("Data Fetched Successfully")
    # st.warning("This is Warning")
    # st.error("This is error")
    user_list = []

    for user in users:
        user_data = {
            "ID" : user["id"],
            "Name" : user["name"],
            "User_Name" : user["username"],
            "Email_Id" : user["email"],
            "Phone" : user["phone"],
            "City" : user["address"]["city"],
            "Company" : user["company"]
        }
        user_list.append(user_data)
    df = pd.DataFrame(user_list)
    st.subheader("User_Information")
    st.dataframe(df, use_container_width = True)

    