import streamlit as st

st.title('Prime & Armstrong Verification Utility')

num = st.number_input(
    'Enter Positive Integer:',
    min_value=1,
    value=153,
    step=1,
)

col1, col2 = st.columns(2)

with col1:
    is_prime = True if num > 1 else False
    for i in range(2, int(num**0.5) + 1):
        if num % i == 0:
            is_prime = False
            break
    st.info(f'Is {num} Prime? -> **{is_prime}**')

with col2:
    digits = [int(d) for d in str(num)]
    power = len(digits)
    arm_sum = sum(d**power for d in digits)
    is_arm = arm_sum == num
    st.success(f'Is {num} Armstrong? -> **{is_arm}** (Sum: {arm_sum})')