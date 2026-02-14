import streamlit as st
import random

subjects = [
    "Nayab",
    "Amna G",
    "Iram",
    "Toper Fiza",
    "A group of pagals",
    "A farmer Zuhaib",
    "Coder Abdullah"
]

actions = [
    "launches",
    "works",
    "eats",
    "looked",
    "forgets",
    "dances with",
    "jumps on"
]

place_or_things = [
    "doms cafe",
    "nathya gali farms",
    "toys",
    "halky dogs",
    "K2",
    "golgapy near sports cafe",
    "mirror and shocked"
]

st.title("📰 Fake Headline Generator")

st.write("Click the button to generate a funny breaking news headline 😄")

if st.button("Generate Headline"):
    subject = random.choice(subjects)
    action = random.choice(actions)
    place_or_thing = random.choice(place_or_things)

    headline = f"Breaking News: {subject} {action} {place_or_thing}"

    st.success(headline)

st.write("Thanks for using Fake Headline Generator 🎉")
