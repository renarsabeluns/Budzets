import csv
with open('revolutseptember.csv', newline='', encoding='utf-8') as csvfile:
    transactions = csv.DictReader(csvfile, delimiter=',')
    outgoing = 0.00
    incoming = 0.00
    for row in transactions:
        if row['Type'] != 'Transfer' and row['Type'] != 'Topup':
            outgoing += float(row['Amount'])
            print(row['Type'], row['Product'], row['Started Date'], row['Description'], row['Amount'])
        if row['Type'] == 'Topup':
            incoming += float(row['Amount'])
            print(row['Type'], row['Product'], row['Started Date'], row['Description'], row['Amount'])
    print('Outgoing money is :',outgoing)
    print('Incoming money is :',incoming)




