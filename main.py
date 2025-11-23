from pyscript import document

def average_grade(event):
    num1 = float(document.getElementById("input1").value)
    num2 = float(document.getElementById("input2").value)
    num3 = float(document.getElementById("input3").value)
    num4 = float(document.getElementById("input4").value)
    num5 = float(document.getElementById("input5").value)
    num6 = float(document.getElementById("input6").value)
    firstname = str(document.getElementById("firstname").value)
    lastname = str(document.getElementById("lastname").value)
    
    result = (num1 + num2 + num3 + num4 + num5 + num6) / 6
    document.getElementById("output1").innerText = f" \n {firstname}  {lastname}\n Science:  {num1} \n  English:{num2} \n ICT: {num3}\n  Math: {num4}\n  Filipino: {num5}\n  PE: {num6} \n  Your average grade is: {result}"
   