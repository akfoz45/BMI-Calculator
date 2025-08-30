import tkinter

window = tkinter.Tk()
window.title("BMI Calculator")
window.config(padx=30, pady=30)

#ui
weight_input_label = tkinter.Label(text="Enter Your Weight(kg)", font=("Arial", 10))
weight_input_label.pack(pady=5)

weight_input = tkinter.Entry(width=15)
weight_input.pack(pady=5)

height_input_label = tkinter.Label(text="Enter Your Height(cm)", font=("Arial", 10))
height_input_label.pack(pady=5)

height_input = tkinter.Entry(width=15)
height_input.pack(pady=5)

def calculate_bmi():
    height = height_input.get()
    weight = weight_input.get()

    if weight == "" or height == "":
        result_label.config(text="Please enter your weight/height.")
    else:
        try:
            bmi = float(weight) / ((float(height) / 100) ** 2)
            result_string = write_result(bmi)
            result_label.config(text=result_string)
        except ValueError:
            result_label.config(text="Please enter your weight/height.")


my_button = tkinter.Button(text="Calculate", command=calculate_bmi)
my_button.pack(pady=10)

result_label = tkinter.Label(text="Your BMI is", font=("Arial", 10))
result_label.pack(pady=10)

def write_result(bmi):
    result_string = f"Your BMI: {bmi:.2f}. You are "
    if bmi < 18.5:
        result_string += "thin."
    elif 18.5 <= bmi < 24.9:
        result_string += "normal."
    elif 25 <= bmi < 29.9:
        result_string += "overweight."
    elif 30 <= bmi < 34.9:
        result_string += "1. degree of obesity."
    elif 35 <= bmi < 39.9:
        result_string += "2. degree of obesity."
    elif 40 <= bmi:
        result_string += "3. degree of obesity."
    return result_string

window.mainloop()