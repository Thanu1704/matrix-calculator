import streamlit as st
import numpy as np
st.title("🧮 NumPy Matrix Calculator")
st.markdown("Perform operations like Add, Subtract, Multiply, Transpose, and Determinant on matrices.")
operation = st.selectbox("Choose Operation", 
                         ["Add", "Subtract", "Multiply", "Transpose", "Determinant"])
def input_matrix(name):
    rows = st.number_input(f"Enter number of rows for {name}", min_value=1, max_value=10, key=f"{name}_rows")
    cols = st.number_input(f"Enter number of columns for {name}", min_value=1, max_value=10, key=f"{name}_cols")
    matrix = []
    st.write(f"Enter values for {name} (row-wise):")
    for i in range(rows):
        row = st.text_input(f"{name} - Row {i+1} (space-separated)", key=f"{name}row{i}")
        try:
            row_vals = list(map(float, row.strip().split()))
            if len(row_vals) != cols:
                st.warning(f"Row {i+1} must have {cols} values.")
                return None
            matrix.append(row_vals)
        except:
            st.warning(f"Please enter valid numbers for {name} - Row {i+1}")
            return None
    return np.array(matrix)
if operation in ["Add", "Subtract", "Multiply"]:
    A = input_matrix("Matrix A")
    B = input_matrix("Matrix B")
    if A is not None and B is not None:
        try:
            if operation == "Add":
                result = A + B
            elif operation == "Subtract":
                result = A - B
            elif operation == "Multiply":
                result = A @ B
            st.success(f"Result of {operation}:")
            st.write(result)
        except Exception as e:
            st.error(f"Error: {e}")
elif operation == "Transpose":
    A = input_matrix("Matrix")
    if A is not None:
        st.success("Transpose:")
        st.write(A.T)
elif operation == "Determinant":
    A = input_matrix("Square Matrix")
    if A is not None:
        if A.shape[0] != A.shape[1]:
            st.error("Matrix must be square to calculate determinant.")
        else:
            det = round(np.linalg.det(A), 2)
            st.success(f"Determinant: {det}")