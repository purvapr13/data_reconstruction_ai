from rapidfuzz import process

dictionary = [
    "Total Payment Amount",
    "Invoice Amount",
    "Customer Payment"
]

query = "Tota1 Payrnent Arnount"
best = process.extractOne(query, dictionary)
print("Corrected words \n", best)