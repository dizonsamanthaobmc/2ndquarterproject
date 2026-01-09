from pyscript import document

def Operation(event):
    first = document.getElementById("nameF1").value
    last = document.getElementById("nameL2").value

    try:
        ENG = float(document.getElementById("ENG").value)
        FIL = float(document.getElementById("FIL").value)
        MA = float(document.getElementById("MA").value)
        SCI = float(document.getElementById("SCI").value)
        PE = float(document.getElementById("PE").value)
        ICT = float(document.getElementById("ICT").value)
    except Exception:
        document.getElementById("result").innerText = "Please enter numbers in all subject fields."
        return

    result = (ENG + FIL + MA + SCI + PE + ICT) / 6

    document.getElementById("result").innerText = (
        f"Hello {first} {last}! Your GWA is: {result:.2f}"
    )